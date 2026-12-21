"""Publish the main branch's illustrated, vector and compact books to GitHub Releases.

Purpose: Keep the book downloads at stable, language-specific URLs while recording their exact build commit.
Scope: Accept only complete production artifacts from a push to main in the Borda/Little-Makers-Lab repository.
Usage: Run PYTHONPATH=tools python .github/scripts/publish_books.py build/artifacts with the GitHub Actions environment and GH_TOKEN.
Outputs: Publish three verified PDF assets on each language's continuous prerelease without moving existing tags.
Failure: Refuse stale or unrelated runs and keep recoverable copies of assets during replacement. Exit with an error
when a complete publication cannot be confirmed.
Used by: The Build book workflow on the main branch.
"""

import argparse
import json
import logging
import os
import re
from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path
from typing import IO, Any
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from book_downloads import REPOSITORY, asset_names, release_tag

MANIFEST = Path(__file__).resolve().parents[2] / "content/langs/editions.txt"
LOGGER = logging.getLogger(__name__)


@dataclass(frozen=True)
class _Book:
    """Local identity of a checked PDF."""

    path: Path
    size: int
    digest: str


@dataclass
class _Release:
    """Remote state used for release ownership and interrupted swaps."""

    id: int
    draft: bool
    transaction: str | None
    assets: dict[str, dict[str, Any]]
    previous_downloads: dict[str, int]


class _GitHub:
    """Use only the repository release and Git ref endpoints."""

    def __init__(self, token: str) -> None:
        """Store the job token for GitHub REST requests."""
        self._token = token

    def request(
        self,
        method: str,
        path: str,
        *,
        payload: dict[str, Any] | None = None,
        upload: IO[bytes] | None = None,
        size: int = 0,
        missing: bool = False,
    ) -> Any:
        """Send a bounded request, optionally accepting a missing tag ref."""
        host = "uploads.github.com" if upload is not None else "api.github.com"
        request = Request(f"https://{host}/repos/{REPOSITORY}{path}", method=method)
        request.add_unredirected_header("Authorization", f"Bearer {self._token}")
        request.add_header("Accept", "application/vnd.github+json")
        request.add_header("X-GitHub-Api-Version", "2022-11-28")
        if upload is not None:
            request.data = upload
            request.add_header("Content-Type", "application/pdf")
            request.add_header("Content-Length", str(size))
        elif payload is not None:
            request.data = json.dumps(payload).encode()
            request.add_header("Content-Type", "application/json")
        try:
            with urlopen(request, timeout=120) as response:
                return None if response.status == 204 else json.load(response)
        except HTTPError as error:
            if missing and error.code == 404:
                return None
            raise RuntimeError(f"GitHub {method} {path} returned HTTP {error.code}") from error
        except (URLError, TimeoutError) as error:
            raise RuntimeError(f"GitHub {method} {path} could not complete: {error}") from error

    def list(self, path: str) -> list[dict[str, Any]]:
        """Read all pages so an older owned release or asset can be found."""
        results = []
        page = 1
        while True:
            batch = self.request("GET", f"{path}?per_page=100&page={page}")
            results.extend(batch)
            if len(batch) < 100:
                return results
            page += 1


def _books(root: Path) -> dict[str, dict[str, _Book]]:
    """Read the ordered language list and validate every local publication artifact."""
    languages = MANIFEST.read_text(encoding="utf-8").splitlines()
    if (
        not languages
        or languages[0] != "cs"
        or len(languages) != len(set(languages))
        or any(not re.fullmatch(r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*", code) for code in languages)
    ):
        raise ValueError(f"Invalid publication languages in {MANIFEST}")
    books: dict[str, dict[str, _Book]] = {}
    for language in languages:
        books[language] = {}
        for edition, name in asset_names(language).items():
            path = root / f"book-{language}-{edition}" / "book.pdf"
            size = path.stat().st_size
            with path.open("rb") as pdf:
                if size < 12 or size >= 2**31 or pdf.read(5) != b"%PDF-":
                    raise ValueError(f"Invalid publication PDF: {path}")
                pdf.seek(max(0, size - 1024))
                if not pdf.read().rstrip().endswith(b"%%EOF"):
                    raise ValueError(f"Incomplete publication PDF: {path}")
                pdf.seek(0)
                digest = sha256()
                for block in iter(lambda: pdf.read(1024 * 1024), b""):
                    digest.update(block)
            books[language][name] = _Book(path, size, f"sha256:{digest.hexdigest()}")
    return books


def _notes(language: str, transaction: str | None, commit: str) -> str:
    """Mark release ownership and record the commit that rendered its files."""
    marker = f"<!-- Little Makers Lab published:{language}:{transaction or 'pending'} -->"
    if not transaction:
        return f"{marker}\n\nThe book PDFs are being prepared."
    return (
        f"{marker}\n\nIllustrated, vector and compact PDFs for Little Makers Lab ({language}).\n\n"
        f"Built from [`{commit}`](https://github.com/{REPOSITORY}/commit/{commit})."
    )


def _id(resource: dict[str, Any]) -> int:
    """Validate server-provided IDs before placing them in routes."""
    identifier = resource.get("id")
    if type(identifier) is not int or identifier <= 0:
        raise ValueError("GitHub returned an invalid release or asset ID")
    return identifier


def _state(api: _GitHub, language: str, release: dict[str, Any]) -> _Release:
    """Read assets for a mutable prerelease managed by this publisher."""
    body: str = release.get("body") or ""
    marker = body.partition("\n")[0].removesuffix("\r")
    ownership = re.fullmatch(rf"<!-- Little Makers Lab published:{language}:(pending|[0-9a-f]{{64}}) -->", marker)
    if not ownership or release.get("tag_name") != release_tag(language) or release.get("prerelease") is not True:
        raise ValueError(f"Refusing unrelated release {release_tag(language)}")
    if release.get("immutable"):
        raise ValueError(f"Release {release_tag(language)} is immutable")
    pending = ownership[1] == "pending"
    draft = release.get("draft")
    if not isinstance(draft, bool) or draft != pending:
        raise ValueError(f"Release {release_tag(language)} has inconsistent publication state")
    # Legacy releases have no snapshot. A malformed snapshot must never reset a published total.
    history = [line.strip() for line in body.splitlines() if line.lstrip().startswith("Previous PDF downloads")]
    totals = {"illustrated": 0, "vector": 0, "compact": 0}
    if history:
        counts = re.fullmatch(
            r"Previous PDF downloads \(illustrated ([0-9]+), vector ([0-9]+)(?:, compact ([0-9]+))?\)", history[0]
        )
        if len(history) != 1 or not counts:
            raise ValueError(f"Invalid download history for {release_tag(language)}")
        totals = {"illustrated": int(counts[1]), "vector": int(counts[2]), "compact": int(counts[3] or 0)}
    release_id = _id(release)
    assets = {}
    for asset in api.list(f"/releases/{release_id}/assets"):
        name = asset["name"]
        if name in assets:
            raise ValueError(f"Duplicate asset {name} in release {release_tag(language)}")
        _id(asset)
        assets[name] = asset
    return _Release(release_id, pending, None if pending else ownership[1], assets, totals)


def _check_main(api: _GitHub, commit: str) -> None:
    """Stop an outdated workflow before changing release assets."""
    actual = api.request("GET", "/git/ref/heads/main")["object"]["sha"]
    if actual != commit:
        raise ValueError(f"Stale book build {commit}: main is now {actual}")


def _backups(release: _Release, name: str) -> list[tuple[str, int, dict[str, Any]]]:
    """Recognize recoverable backups by stable name, transaction and promoted asset ID."""
    pattern = re.compile(rf"{re.escape(name)}\.previous-([0-9a-f]{{64}})-([1-9][0-9]*)")
    return [
        (match[1], int(match[2]), asset) for key, asset in release.assets.items() if (match := pattern.fullmatch(key))
    ]


def _uploaded(asset: dict[str, Any]) -> bool:
    """Require GitHub's proof of a complete upload before using a backup or stable asset."""
    return bool(
        asset.get("state") == "uploaded"
        and asset.get("size", 0) > 0
        and re.fullmatch(r"sha256:[0-9a-f]{64}", asset.get("digest") or "")
    )


def _matches(asset: dict[str, Any], book: _Book) -> bool:
    """Compare GitHub's complete upload to the local bytes."""
    return _uploaded(asset) and asset["size"] == book.size and asset["digest"] == book.digest


def _recovery(release: _Release, names: dict[str, _Book]) -> list[tuple[int, str | None]]:
    """Validate and plan restoration or cleanup for all interrupted swaps in a release."""
    updates: list[tuple[int, str | None]] = []
    for name in names:
        current = release.assets.get(name)
        backups = _backups(release, name)
        if (current and not _uploaded(current)) or len(backups) > 1:
            raise ValueError(f"Unexpected stable asset or backup for {name}")
        if not backups:
            continue
        transaction, promoted_id, previous = backups[0]
        if not _uploaded(previous) or (current and _id(current) != promoted_id):
            raise ValueError(f"Conflicting recovery assets for {name}")
        if release.transaction == transaction:
            if not current:
                raise ValueError(f"Committed asset {name} is missing, with backup still available")
            updates.append((_id(previous), None))
        else:
            if current:
                staged_name = f"{name}.pending-{transaction}"
                if staged_name in release.assets:
                    raise ValueError(f"Conflicting staged asset for {name}")
                updates.append((_id(current), staged_name))
            updates.append((_id(previous), name))
    return updates


def _change_asset(api: _GitHub, asset_id: int, name: str | None) -> None:
    """Rename an asset or delete a verified obsolete backup or staged upload."""
    path = f"/releases/assets/{asset_id}"
    if name is None:
        api.request("DELETE", path)
    else:
        updated = api.request("PATCH", path, payload={"name": name})
        if updated["name"] != name or _id(updated) != asset_id:
            raise ValueError(f"GitHub did not rename asset {asset_id} to {name}")


def _remove_staging(api: _GitHub, release: _Release, names: dict[str, _Book]) -> None:
    """Discard obsolete uploads after checking the matching stable PDFs."""
    for name in names:
        pattern = re.compile(rf"{re.escape(name)}\.pending-[0-9a-f]{{64}}")
        for key, asset in release.assets.items():
            if pattern.fullmatch(key):
                _change_asset(api, _id(asset), None)


def _stage(api: _GitHub, release: _Release, names: dict[str, _Book], transaction: str) -> dict[str, int]:
    """Keep stable assets in place while uploading and verifying all replacements."""
    staged = {}
    for name, book in names.items():
        temporary = f"{name}.pending-{transaction}"
        asset = release.assets.get(temporary)
        if asset and not _matches(asset, book):
            _change_asset(api, _id(asset), None)
            asset = None
        if not asset:
            query = urlencode({"name": temporary})
            with book.path.open("rb") as pdf:
                asset = api.request("POST", f"/releases/{release.id}/assets?{query}", upload=pdf, size=book.size)
        if asset["name"] != temporary or not _matches(asset, book):
            raise ValueError(f"GitHub did not confirm the staged PDF digest for {name}")
        staged[name] = _id(asset)
        LOGGER.info("Verified staged PDF %s (%s)", name, book.digest)
    return staged


def _promote(
    api: _GitHub,
    language: str,
    release: _Release,
    names: dict[str, _Book],
    staged: dict[str, int],
    transaction: str,
    commit: str,
) -> None:
    """Swap stable filenames and commit their source record, keeping backups until then."""
    release_path = f"/releases/{release.id}"
    try:
        for name, asset_id in staged.items():
            if current := release.assets.get(name):
                _change_asset(api, _id(current), f"{name}.previous-{transaction}-{asset_id}")
            _change_asset(api, asset_id, name)
        updated = _state(api, language, api.request("GET", release_path))
        for name, book in names.items():
            current = updated.assets.get(name, {})
            if not _matches(current, book) or _id(current) != staged[name]:
                raise ValueError(f"GitHub did not confirm the promoted PDF digest for {name}")
        # Snapshot only retired IDs after the swap. Saving the counters with the transaction
        # marker keeps a retry after an ambiguous PATCH from adding the same counts twice.
        totals = release.previous_downloads.copy()
        for edition, name in asset_names(language).items():
            if name not in release.assets:
                continue
            backup = updated.assets.get(f"{name}.previous-{transaction}-{staged[name]}", {})
            count = backup.get("download_count")
            if _id(backup) != _id(release.assets[name]) or type(count) is not int or count < 0:
                raise ValueError(f"Invalid download snapshot for {name}")
            totals[edition] += count
        history = (
            f"Previous PDF downloads (illustrated {totals['illustrated']}, vector {totals['vector']}, "
            f"compact {totals['compact']})"
        )
        body = f"{_notes(language, transaction, commit)}\n\n{history}"
        payload: dict[str, Any] = {"body": body, "make_latest": "false"}
        if release.draft:
            if api.request("GET", f"/git/ref/tags/{release_tag(language)}", missing=True) is not None:
                raise ValueError(f"Tag {release_tag(language)} appeared before the draft could be published")
            payload.update(draft=False, target_commitish=commit)
        _check_main(api, commit)
        published = api.request("PATCH", release_path, payload=payload)
        if published.get("body") != payload["body"] or published.get("draft"):
            raise ValueError(f"GitHub did not confirm publication of {release_tag(language)}")
    except Exception:
        # A failed request can have reached GitHub. Inspect the durable release state before deciding how to recover.
        try:
            current_release = _state(api, language, api.request("GET", release_path))
            for asset_id, replacement in _recovery(current_release, names):
                _change_asset(api, asset_id, replacement)
            # A newly introduced edition has no backup. Undo only our own promotion
            # if the release notes prove the previous transaction is still current.
            if current_release.transaction == release.transaction:
                for name in staged.keys() - release.assets.keys():
                    promoted = current_release.assets.get(name)
                    if promoted and _id(promoted) == staged[name]:
                        _change_asset(api, staged[name], f"{name}.pending-{transaction}")
        except (OSError, ValueError, RuntimeError, KeyError, TypeError) as error:
            LOGGER.error("Recovery of %s is pending: %s", release_tag(language), error)
        raise

    current_release = _state(api, language, api.request("GET", release_path))
    for asset_id, replacement in _recovery(current_release, names):
        _change_asset(api, asset_id, replacement)
    _remove_staging(api, current_release, names)
    LOGGER.info("Published %s from %s", release_tag(language), commit)


def _publish(api: _GitHub, books: dict[str, dict[str, _Book]], commit: str) -> None:
    """Preflight every release, stage a complete batch, then publish each language."""
    _check_main(api, commit)
    listed = api.list("/releases")
    releases = {}
    transactions = {}
    for language, names in books.items():
        transaction = sha256(" ".join([commit, *(book.digest for book in names.values())]).encode()).hexdigest()
        transactions[language] = transaction
        tag = release_tag(language)
        matches = [release for release in listed if release["tag_name"] == tag]
        tag_exists = api.request("GET", f"/git/ref/tags/{tag}", missing=True) is not None
        if len(matches) > 1 or (not matches and tag_exists):
            raise ValueError(f"Refusing unrelated or ambiguous tag {tag}")
        if matches:
            release = _state(api, language, matches[0])
            if release.draft == tag_exists:
                raise ValueError(f"Release {tag} has an unexpected tag state")
            if release.transaction == transaction and not all(
                _matches(release.assets.get(name, {}), book) for name, book in names.items()
            ):
                raise ValueError(f"Previously published assets are missing or altered in {tag}")
            releases[language] = (release, _recovery(release, names))

    _check_main(api, commit)
    batch = []
    for language, names in books.items():
        if language in releases:
            release, recovery = releases[language]
            for asset_id, name in recovery:
                _change_asset(api, asset_id, name)
            if recovery:
                release = _state(api, language, api.request("GET", f"/releases/{release.id}"))
        else:
            created = api.request(
                "POST",
                "/releases",
                payload={
                    "tag_name": release_tag(language),
                    "target_commitish": commit,
                    "name": f"Little Makers Lab ({language})",
                    "body": _notes(language, None, commit),
                    "draft": True,
                    "prerelease": True,
                    "make_latest": "false",
                },
            )
            release = _state(api, language, created)
        transaction = transactions[language]
        if release.transaction == transaction:
            _remove_staging(api, release, names)
            LOGGER.info("Already published %s from %s", release_tag(language), commit)
            continue
        staged = _stage(api, release, names, transaction)
        batch.append((language, release, names, staged, transaction))

    for language, release, names, staged, transaction in batch:
        _check_main(api, commit)
        _promote(api, language, release, names, staged, transaction, commit)
    _check_main(api, commit)


def main() -> None:
    """Validate Actions context before accessing the network and publish all enabled books."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("artifacts", type=Path)
    args = parser.parse_args()
    if (
        os.environ.get("GITHUB_REPOSITORY") != REPOSITORY
        or os.environ.get("GITHUB_REF") != "refs/heads/main"
        or os.environ.get("GITHUB_EVENT_NAME") != "push"
    ):
        parser.exit(1, f"Book publishing requires a push to main in {REPOSITORY}.\n")
    commit = os.environ.get("GITHUB_SHA", "")
    token = os.environ.get("GH_TOKEN", "")
    if not re.fullmatch(r"[0-9a-f]{40}", commit) or not token:
        parser.exit(1, "Book publishing requires GITHUB_SHA and GH_TOKEN.\n")
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    try:
        _publish(_GitHub(token), _books(args.artifacts), commit)
    except (OSError, ValueError, RuntimeError) as error:
        parser.exit(1, f"Book publication failed: {error}\n")


if __name__ == "__main__":
    main()
