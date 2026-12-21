"""Exercise rolling book releases against a local GitHub API double."""

import io
import json
import sys
from email.message import Message
from hashlib import sha256
from pathlib import Path
from typing import Any
from urllib.error import HTTPError
from urllib.parse import parse_qs, urlsplit
from urllib.request import Request

import book_downloads
import publish_books
import pytest

FIRST = "a" * 40
SECOND = "b" * 40
CS = "published-cs"
EN = "published-en"
ILLUSTRATED = "little-makers-lab-cs.pdf"
VECTOR = "little-makers-lab-cs-vector.pdf"
COMPACT = "little-makers-lab-cs-compact.pdf"


class _Response(io.BytesIO):
    """Provide the status and JSON stream used by the REST client."""

    def __init__(self, value: object = None, status: int = 200) -> None:
        super().__init__(json.dumps(value).encode())
        self.status = status


class _GitHub:
    """Model GitHub draft, tag, digest and unique asset-name behavior offline."""

    def __init__(self) -> None:
        self.head = FIRST
        self.tags: dict[str, str] = {}
        self.releases: dict[int, dict[str, Any]] = {}
        self.assets: dict[int, dict[int, dict[str, Any]]] = {}
        self.writes: list[tuple[str, str, str | None]] = []
        self.bad_digest_for = ""
        self.fail_rename_to = ""
        self.interrupt_rename_to = ""
        self.advance_head_on_rename = ""
        self.fail_after_release_patch = False
        self.next_asset_id = 100

    def open(self, request: Request, *, timeout: int) -> _Response:
        """Return synthetic REST results using the same serialized requests as production."""
        assert timeout == 120
        assert request.get_header("Authorization") == "Bearer offline-test-token"
        method = request.get_method()
        url = urlsplit(request.full_url)
        prefix = f"/repos/{book_downloads.REPOSITORY}"
        assert url.path.startswith(prefix + "/")
        route = url.path.removeprefix(prefix)
        upload = url.hostname == "uploads.github.com"
        assert url.hostname in ("api.github.com", "uploads.github.com")
        data = {}
        if request.data is not None and not upload:
            assert isinstance(request.data, bytes)
            data = json.loads(request.data)
        name = parse_qs(url.query)["name"][0] if upload else data.get("name")
        if method != "GET":
            self.writes.append((method, route, name))
        if route == "/git/ref/heads/main":
            return _Response({"object": {"sha": self.head}})
        if route.startswith("/git/ref/tags/"):
            tag = route.rsplit("/", 1)[1]
            if tag not in self.tags:
                self._error(request, 404)
            return _Response({"object": {"sha": self.tags[tag]}})
        if route == "/releases":
            if method == "GET":
                return _Response(list(self.releases.values()))
            assert method == "POST" and data["make_latest"] == "false"
            release_id = len(self.releases) + 1
            release = dict(data, id=release_id, immutable=False)
            self.releases[release_id] = release
            self.assets[release_id] = {}
            return _Response(release, 201)
        parts = route.split("/")
        if parts[2] == "assets":
            asset_id = int(parts[3])
            assets = next(group for group in self.assets.values() if asset_id in group)
            if method == "DELETE":
                del assets[asset_id]
                return _Response(status=204)
            assert method == "PATCH"
            if name == self.fail_rename_to:
                self.fail_rename_to = ""
                self._error(request, 503)
            if name == self.interrupt_rename_to:
                self.interrupt_rename_to = ""
                raise KeyboardInterrupt
            assert all(asset["name"] != name for asset in assets.values())
            assets[asset_id]["name"] = name
            if name == self.advance_head_on_rename:
                self.head = "c" * 40
            return _Response(assets[asset_id])
        release_id = int(parts[2])
        release = self.releases[release_id]
        if len(parts) == 3:
            if method == "PATCH":
                assert data["make_latest"] == "false"
                if release["draft"] and data.get("draft") is False:
                    self.tags[release["tag_name"]] = data["target_commitish"]
                else:
                    assert "target_commitish" not in data
                release.update(data)
                if self.fail_after_release_patch:
                    self.fail_after_release_patch = False
                    self._error(request, 503)
            return _Response(release)
        assets = self.assets[release_id]
        if method == "GET":
            return _Response(list(assets.values()))
        assert upload and method == "POST"
        assert isinstance(request.data, io.BufferedReader)
        contents = request.data.read()
        declared_size = request.get_header("Content-length")
        assert isinstance(declared_size, str) and len(contents) == int(declared_size)
        assert isinstance(name, str)
        assert all(asset["name"] != name for asset in assets.values())
        digest = sha256(contents).hexdigest()
        if self.bad_digest_for and name.startswith(self.bad_digest_for):
            digest = "0" * 64
        asset_id = self.next_asset_id
        self.next_asset_id += 1
        assets[asset_id] = {
            "id": asset_id,
            "name": name,
            "state": "uploaded",
            "download_count": 0,
            "size": len(contents),
            "digest": f"sha256:{digest}",
        }
        return _Response(assets[asset_id], 201)

    @staticmethod
    def _error(request: Request, status: int) -> None:
        """Simulate a GitHub REST error."""
        raise HTTPError(request.full_url, status, "offline example error", Message(), None)

    def release(self, tag: str) -> dict[str, Any]:
        """Get the test release record for a tag."""
        return next(release for release in self.releases.values() if release["tag_name"] == tag)

    def by_name(self, tag: str) -> dict[str, dict[str, Any]]:
        """Index all test assets for a release by their current names."""
        return {asset["name"]: asset for asset in self.assets[self.release(tag)["id"]].values()}


def _write_books(root: Path, commit: str) -> None:
    """Create distinct artifact bytes for every language and edition."""
    for language in ("cs", "en"):
        for edition in ("illustrated", "vector", "compact"):
            folder = root / f"book-{language}-{edition}"
            folder.mkdir(exist_ok=True)
            (folder / "book.pdf").write_bytes(f"%PDF-1.7\n{commit} {language} {edition}\n%%EOF\n".encode())


@pytest.fixture
def github(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> _GitHub:
    """Configure a production-shaped CLI invocation against the offline release store."""
    github = _GitHub()
    monkeypatch.setattr(publish_books, "urlopen", github.open)
    monkeypatch.setattr(sys, "argv", ["publish_books.py", str(tmp_path)])
    monkeypatch.setenv("GITHUB_REPOSITORY", book_downloads.REPOSITORY)
    monkeypatch.setenv("GITHUB_EVENT_NAME", "push")
    monkeypatch.setenv("GITHUB_REF", "refs/heads/main")
    monkeypatch.setenv("GITHUB_SHA", FIRST)
    monkeypatch.setenv("GH_TOKEN", "offline-test-token")
    _write_books(tmp_path, FIRST)
    return github


def _second_run(github: _GitHub, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Publish a baseline, then prepare a new push and changed books."""
    publish_books.main()
    github.head = SECOND
    github.writes.clear()
    monkeypatch.setenv("GITHUB_SHA", SECOND)
    _write_books(tmp_path, SECOND)


def test_rollover_stages_all_pdfs_before_swapping_and_keeps_original_tags(
    github: _GitHub, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Replace both language editions with verified files while keeping the first tags and accurate notes."""
    _second_run(github, tmp_path, monkeypatch)
    github.release(CS)["body"] = github.release(CS)["body"].replace("\n", "\r\n")
    previous = github.by_name(CS)[ILLUSTRATED]["id"]

    publish_books.main()

    assert [method for method, _, _ in github.writes[:7]] == ["POST"] * 6 + ["PATCH"]
    assert github.tags == {CS: FIRST, EN: FIRST}
    assert SECOND in github.release(CS)["body"] and SECOND in github.release(EN)["body"]
    assert github.release(CS)["prerelease"] is True and github.release(CS)["draft"] is False
    assert set(github.by_name(CS)) == {ILLUSTRATED, VECTOR, COMPACT}
    assert github.by_name(CS)[ILLUSTRATED]["id"] != previous
    assert (
        github.by_name(CS)[VECTOR]["digest"]
        == "sha256:" + sha256((tmp_path / "book-cs-vector/book.pdf").read_bytes()).hexdigest()
    )
    github.writes.clear()
    publish_books.main()
    assert github.writes == []


def test_bad_staged_digest_leaves_both_releases_intact(
    github: _GitHub, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Fail before any stable rename if even the last uploaded PDF has a wrong digest."""
    _second_run(github, tmp_path, monkeypatch)
    github.bad_digest_for = "little-makers-lab-en-compact.pdf"
    previous = github.by_name(CS)[ILLUSTRATED].copy()

    with pytest.raises(SystemExit, match="1"):
        publish_books.main()

    assert "did not confirm the staged PDF digest" in capsys.readouterr().err
    assert [method for method, _, _ in github.writes] == ["POST"] * 6
    assert github.by_name(CS)[ILLUSTRATED] == previous
    assert FIRST in github.release(EN)["body"]


def test_failed_compact_rename_restores_old_pdfs_and_rerun_finishes(
    github: _GitHub, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Recover an interrupted swap and promote the staged assets on a retry."""
    _second_run(github, tmp_path, monkeypatch)
    previous = {name: asset.copy() for name, asset in github.by_name(CS).items()}
    github.fail_rename_to = COMPACT

    with pytest.raises(SystemExit, match="1"):
        publish_books.main()

    restored = {name: github.by_name(CS)[name] for name in previous}
    assert restored == previous
    assert FIRST in github.release(CS)["body"]
    assert len(github.by_name(CS)) == 6
    github.writes.clear()
    publish_books.main()
    assert all(method != "POST" for method, _, _ in github.writes)
    assert set(github.by_name(CS)) == set(previous)
    assert SECOND in github.release(CS)["body"]


def test_ambiguous_patch_response_keeps_committed_assets(
    github: _GitHub, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Use durable release notes to settle a write whose response was lost."""
    _second_run(github, tmp_path, monkeypatch)
    previous = github.by_name(CS)[ILLUSTRATED]["id"]
    github.fail_after_release_patch = True

    with pytest.raises(SystemExit, match="1"):
        publish_books.main()

    assert SECOND in github.release(CS)["body"]
    assert set(github.by_name(CS)) == {ILLUSTRATED, VECTOR, COMPACT}
    assert github.by_name(CS)[ILLUSTRATED]["id"] != previous
    assert FIRST in github.release(EN)["body"]
    publish_books.main()
    assert SECOND in github.release(EN)["body"]


def test_new_push_recovers_after_interruption_and_cleans_abandoned_uploads(
    github: _GitHub, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Reconcile renamed backups and discard staged files from an interrupted previous run."""
    _second_run(github, tmp_path, monkeypatch)
    github.by_name(CS)[ILLUSTRATED]["download_count"] = 11
    github.interrupt_rename_to = VECTOR

    with pytest.raises(KeyboardInterrupt):
        publish_books.main()

    # This file never became part of a completed release.
    github.by_name(CS)[ILLUSTRATED]["download_count"] = 5
    assert VECTOR not in github.by_name(CS)
    assert sum(".previous-" in name for name in github.by_name(CS)) == 2
    latest = "c" * 40
    github.head = latest
    monkeypatch.setenv("GITHUB_SHA", latest)
    _write_books(tmp_path, latest)
    publish_books.main()

    assert github.tags == {CS: FIRST, EN: FIRST}
    assert "Previous PDF downloads (illustrated 11, vector 0, compact 0)" in github.release(CS)["body"]
    assert latest in github.release(CS)["body"] and latest in github.release(EN)["body"]
    assert set(github.by_name(CS)) == {ILLUSTRATED, VECTOR, COMPACT}
    assert set(github.by_name(EN)) == {
        "little-makers-lab-en.pdf",
        "little-makers-lab-en-vector.pdf",
        "little-makers-lab-en-compact.pdf",
    }


def test_main_change_during_swap_restores_previous_edition(
    github: _GitHub, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Restore all stable files if main changes before the release notes can be committed."""
    _second_run(github, tmp_path, monkeypatch)
    previous = {name: asset.copy() for name, asset in github.by_name(CS).items()}
    github.advance_head_on_rename = VECTOR

    with pytest.raises(SystemExit, match="1"):
        publish_books.main()

    assert {name: github.by_name(CS)[name] for name in previous} == previous
    assert FIRST in github.release(CS)["body"] and FIRST in github.release(EN)["body"]


@pytest.mark.parametrize(
    "fields",
    [pytest.param({"immutable": True}, id="immutable"), pytest.param({"body": "Manual"}, id="unrelated")],
)
def test_release_conflict_stops_before_writing(
    github: _GitHub, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, fields: dict[str, Any]
) -> None:
    """Keep both releases unchanged if a later language is immutable or owned elsewhere."""
    _second_run(github, tmp_path, monkeypatch)
    github.release(EN).update(fields)

    with pytest.raises(SystemExit, match="1"):
        publish_books.main()

    assert github.writes == []


def test_orphan_release_tag_stops_before_writing(github: _GitHub) -> None:
    """Keep an existing tag out of a new rolling release."""
    github.tags[EN] = FIRST

    with pytest.raises(SystemExit, match="1"):
        publish_books.main()

    assert github.writes == []
    assert github.tags == {EN: FIRST}


def test_stale_push_stops_before_writing(github: _GitHub) -> None:
    """Refuse artifacts from an earlier commit after main has advanced."""
    github.head = SECOND

    with pytest.raises(SystemExit, match="1"):
        publish_books.main()

    assert github.writes == []


def test_incomplete_local_batch_never_calls_github(
    tmp_path: Path, github: _GitHub, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Reject missing artifacts before any authenticated request."""
    (tmp_path / "book-en-compact/book.pdf").unlink()
    monkeypatch.setattr(publish_books, "urlopen", lambda *args, **kwargs: pytest.fail("unexpected GitHub request"))

    with pytest.raises(SystemExit, match="1"):
        publish_books.main()

    assert github.writes == []


def test_upgrade_preserves_two_edition_history(
    github: _GitHub, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Add the first compact download without losing earlier illustrated or vector counts."""
    _second_run(github, tmp_path, monkeypatch)
    release = github.release(CS)
    del github.assets[release["id"]][github.by_name(CS)[COMPACT]["id"]]
    release["body"] = release["body"].split("\n\nPrevious PDF downloads")[0] + (
        "\n\nPrevious PDF downloads (illustrated 19, vector 12)"
    )
    github.by_name(CS)[ILLUSTRATED]["download_count"] = 3
    github.by_name(CS)[VECTOR]["download_count"] = 2

    publish_books.main()

    assert "Previous PDF downloads (illustrated 22, vector 14, compact 0)" in release["body"]
    assert (
        github.by_name(CS)[COMPACT]["digest"]
        == "sha256:" + sha256((tmp_path / "book-cs-compact/book.pdf").read_bytes()).hexdigest()
    )


def test_failed_upgrade_restores_only_previous_editions(
    github: _GitHub, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Return a newly promoted compact PDF to staging if main advances during the first upgrade."""
    _second_run(github, tmp_path, monkeypatch)
    release = github.release(CS)
    del github.assets[release["id"]][github.by_name(CS)[COMPACT]["id"]]
    github.advance_head_on_rename = COMPACT
    previous = {name: asset.copy() for name, asset in github.by_name(CS).items()}

    with pytest.raises(SystemExit, match="1"):
        publish_books.main()

    assert COMPACT not in github.by_name(CS)
    assert {name: github.by_name(CS)[name] for name in previous} == previous
    assert any(name.startswith(f"{COMPACT}.pending-") for name in github.by_name(CS))


def test_downloads_survive_rollovers_and_lost_response(
    github: _GitHub, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Count each retired asset once, even when the publication response is lost."""
    _second_run(github, tmp_path, monkeypatch)
    # Start with a release created before counters were recorded.
    github.release(CS)["body"] = github.release(CS)["body"].split("\n\nPrevious PDF downloads")[0]
    github.by_name(CS)[ILLUSTRATED]["download_count"] = 17
    github.by_name(CS)[COMPACT]["download_count"] = 8
    github.by_name(CS)[VECTOR]["download_count"] = 3
    github.by_name(EN)["little-makers-lab-en.pdf"]["download_count"] = 29
    github.fail_after_release_patch = True
    with pytest.raises(SystemExit, match="1"):
        publish_books.main()
    github.by_name(CS)[COMPACT]["download_count"] = 2
    github.by_name(CS)[VECTOR]["download_count"] = 4
    publish_books.main()
    assert "Previous PDF downloads (illustrated 17, vector 3, compact 8)" in github.release(CS)["body"]
    assert "Previous PDF downloads (illustrated 29, vector 0, compact 0)" in github.release(EN)["body"]
    github.release(CS)["body"] = (
        github.release(CS)["body"].replace("\n", "\r\n").replace("Previous PDF downloads", "  Previous PDF downloads")
    )
    github.head = "c" * 40
    monkeypatch.setenv("GITHUB_SHA", github.head)
    _write_books(tmp_path, github.head)
    publish_books.main()
    assert "Previous PDF downloads (illustrated 17, vector 7, compact 10)" in github.release(CS)["body"]
    assert "Previous PDF downloads (illustrated 29, vector 0, compact 0)" in github.release(EN)["body"]


@pytest.mark.parametrize(
    "history",
    [
        pytest.param("Previous PDF downloads (illustrated 2, vector 0, compact -1)", id="negative-compact"),
        pytest.param("Previous PDF downloads (illustrated -2, vector 0)", id="negative"),
        pytest.param("Previous PDF downloads (illustrated 1, vector 0)\n" * 2, id="duplicate"),
    ],
)
def test_invalid_download_history_stops_before_writing(
    github: _GitHub, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, history: str
) -> None:
    """Never silently reset a damaged published counter."""
    _second_run(github, tmp_path, monkeypatch)
    github.release(EN)["body"] = github.release(EN)["body"].split("\n\nPrevious PDF downloads")[0] + "\n\n" + history
    with pytest.raises(SystemExit, match="1"):
        publish_books.main()
    assert github.writes == []
