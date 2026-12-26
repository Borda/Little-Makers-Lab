"""Check that public downloads come from the requested build."""

import re
from pathlib import Path
from urllib.parse import parse_qs, urlsplit
from xml.etree import ElementTree

import book_downloads
import discovery
import pymupdf
import pytest
import website
import yaml
from website import chapter_pages, lab_data, lab_ranges, pdf_source, standalone_chapter


def test_artifacts_never_fall_back_to_local_build(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    monkeypatch.chdir(tmp_path)
    local = Path("build/vector/en/book.pdf")
    local.parent.mkdir(parents=True)
    local.touch()
    monkeypatch.delenv("ARTIFACTS", raising=False)
    assert pdf_source("en") == local
    monkeypatch.setenv("ARTIFACTS", "run")
    with pytest.raises(FileNotFoundError, match="book-en-vector"):
        pdf_source("en")
    chapter = Path("run/chapter-vehicles-illustrated/cs/chapter-vehicles.pdf")
    chapter.parent.mkdir(parents=True)
    chapter.touch()
    assert pdf_source("cs", "vehicles") == chapter
    with pytest.raises(FileNotFoundError, match="illustrated/en/"):
        pdf_source("en", "vehicles")
    english = chapter.parent.parent / "en" / chapter.name
    english.parent.mkdir()
    english.touch()
    assert pdf_source("en", "vehicles") == english


def test_preview_uses_translated_bookmarks():
    with pymupdf.open() as pdf:
        for _ in range(5):
            pdf.new_page()
        pdf.set_toc([[1, "Sound", 2], [2, "Whistle", 3], [1, "Space", 4], [1, "Contents", 5]])
        assert chapter_pages(pdf, ["Sound", "Space"]) == [2, 4]
        with pytest.raises(ValueError, match="Space"):
            chapter_pages(pdf, ["Space", "Sound"])


def test_full_run_requires_illustrated_books(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    monkeypatch.chdir(tmp_path)
    local = Path("build/illustrated/en/book.pdf")
    local.parent.mkdir(parents=True)
    local.touch()
    monkeypatch.setenv("ARTIFACTS", "run")
    with pytest.raises(FileNotFoundError, match="book-en-illustrated"):
        pdf_source("en", illustrated=True)
    remote = Path("run/book-en-illustrated/book.pdf")
    remote.parent.mkdir(parents=True)
    remote.touch()
    assert pdf_source("en", illustrated=True) == remote


def test_partial_local_chapter_is_never_offered_as_a_complete_download(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("ARTIFACTS", raising=False)
    chapter = Path("build/chapters/en/chapter-space.pdf")
    chapter.parent.mkdir(parents=True)
    with pymupdf.open() as pdf:
        for _ in range(4):
            pdf.new_page()
        pdf.set_toc([[1, "Space", 1], [2, "Sundial", 3], [1, "Contents", 4]])
        pdf.save(chapter)
    assert standalone_chapter("en", "space", ["Sundial"]) == chapter
    assert standalone_chapter("en", "space", ["Sundial", "Eclipse"]) is None
    monkeypatch.setenv("ARTIFACTS", "run")
    folder = Path("run/chapter-space-illustrated/en")
    folder.mkdir(parents=True)
    chapter.rename(folder / chapter.name)
    with pytest.raises(ValueError, match="chapter-space"):
        standalone_chapter("en", "space", ["Sundial", "Eclipse"])


def test_lab_pages_exclude_contents_and_keep_templates():
    """Page ranges must include every guide page up to the next lab or chapter."""
    toc = [[1, "Sound", 1], [2, "Whistle", 4], [3, "Template", 6], [2, "Echo", 7], [1, "Contents", 9]]
    assert lab_ranges(toc, 1, 10) == [("Whistle", 4, 7), ("Echo", 7, 9)]
    assert lab_ranges(toc, 1, 9) == [("Whistle", 4, 7), ("Echo", 7, 9)]


def test_lab_data_preserves_ranges_and_guide_instructions():
    """Keep title and detail for multistep guides, including adult help."""
    car = lab_data("rubber-band-car", "en")
    assert (car["age_min"], car["age_max"], car["minutes_max"]) == (10, 12, 150)
    assert "Trace chassis A" in car["steps"][0] and "Are its sides 5 cm?" in car["steps"][0]
    assert any("adult" in step.lower() for step in car["steps"])
    assert car["url"] == "en/labs/rubber-band-car/"
    bridge = lab_data("paper-bridge", "cs")
    assert bridge["minutes_max"] == 20
    assert "15" in bridge["steps"][0]
    assert bridge["url"] == "cs/labs/paper-bridge/"


def test_draft_site_waits_for_both_home_and_topics(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """An incomplete website must not block or expose an otherwise publishable book translation."""
    monkeypatch.setattr(website, "ROOT", tmp_path)
    monkeypatch.setattr(website, "languages", lambda: ["cs", "en", "de", "fr"])
    for code in ("cs", "en", "de", "fr", "it"):
        home = tmp_path / "docs/pages" / code / "index.md"
        topics = tmp_path / "docs/langs" / f"{code}.yaml"
        home.parent.mkdir(parents=True)
        topics.parent.mkdir(exist_ok=True)
        if code != "de":
            home.touch()
        if code != "fr":
            topics.touch()
    assert website.site_languages() == ["cs", "en"]
    (tmp_path / "docs/pages/de/index.md").touch()
    assert website.site_languages() == ["cs", "en", "de"]
    (tmp_path / "docs/pages/en/index.md").rename(tmp_path / "draft.md")
    with pytest.raises(ValueError, match="English fallback"):
        website.site_languages()


def test_analytics_only_in_production(monkeypatch: pytest.MonkeyPatch) -> None:
    """Never include the production identifier in a local, manual or pull request build."""
    monkeypatch.setenv("GOATCOUNTER_SITE", "example")
    monkeypatch.setenv("GA_MEASUREMENT_ID", "G-TEST123456")
    monkeypatch.delenv("GITHUB_EVENT_NAME", raising=False)
    monkeypatch.delenv("GITHUB_REF", raising=False)
    assert website.analytics_settings() == ("", "")
    monkeypatch.setenv("GITHUB_REF", "refs/heads/main")
    for event in ("pull_request", "workflow_dispatch"):
        monkeypatch.setenv("GITHUB_EVENT_NAME", event)
        assert website.analytics_settings() == ("", "")
    monkeypatch.setenv("GITHUB_EVENT_NAME", "push")
    monkeypatch.setenv("GITHUB_REF", "refs/heads/preview")
    assert website.analytics_settings() == ("", "")
    monkeypatch.setenv("GITHUB_REF", "refs/heads/main")
    assert website.analytics_settings() == ("G-TEST123456", "https://example.goatcounter.com/count")
    monkeypatch.delenv("GA_MEASUREMENT_ID")
    assert website.analytics_settings() == ("", "https://example.goatcounter.com/count")
    monkeypatch.delenv("GOATCOUNTER_SITE")
    assert website.analytics_settings() == ("", "")
    monkeypatch.setenv("GA_MEASUREMENT_ID", "G-TEST123456")
    assert website.analytics_settings() == ("G-TEST123456", "")


@pytest.mark.parametrize("site", ["example.org", "example/path", "example@host", "-bad"])
def test_goatcounter_requires_a_site_name(site: str, monkeypatch: pytest.MonkeyPatch) -> None:
    """Keep the endpoint on the hosted GoatCounter service."""
    monkeypatch.setenv("GITHUB_REF", "refs/heads/main")
    monkeypatch.setenv("GITHUB_EVENT_NAME", "push")
    monkeypatch.setenv("GOATCOUNTER_SITE", site)
    with pytest.raises(ValueError, match="GOATCOUNTER_SITE"):
        website.analytics_settings()


@pytest.mark.parametrize("value", ["GTM-TEST1234", "G-TEST123456\nother", "ID:G-TEST123456", "<script>"])
def test_invalid_analytics_secret_is_never_published(value: str, monkeypatch: pytest.MonkeyPatch) -> None:
    """Reject container IDs and malformed values without echoing the secret."""
    monkeypatch.setenv("GITHUB_REF", "refs/heads/main")
    monkeypatch.setenv("GITHUB_EVENT_NAME", "push")
    monkeypatch.setenv("GA_MEASUREMENT_ID", value)
    with pytest.raises(ValueError, match="GA_MEASUREMENT_ID") as error:
        website.analytics_settings()
    assert value not in str(error.value)


def test_native_art_uses_construction_and_trial_sequences(tmp_path: Path) -> None:
    """Keep cut-and-build drawings separate from the experiment and generate missing guide parts."""
    pinwheel = website.lab_art(tmp_path, lab_data("paper-pinwheel", "cs"))
    stages = len(pinwheel["construction"])
    assert stages >= 4
    assert [Path(p).name for p in pinwheel["construction"]] == [f"build-{i}.svg" for i in range(1, stages + 1)]
    assert Path(pinwheel["walkthrough"]).name == "walkthrough.svg"
    assert not pinwheel["steps"]
    car = lab_data("rubber-band-car", "en")
    art = website.lab_art(tmp_path, car)
    assert len(art["steps"]) == len(car["steps"]) + len(car["text"]["trial_steps"])
    assert len(art["faults"]) == len(car["text"]["checks"])
    for path in [*art["steps"], *art["faults"], art["everyday"]]:
        assert (tmp_path / path).read_text(encoding="utf-8").lstrip().startswith("<svg")
    assert not list(tmp_path.rglob("*.py"))


def test_repository_counts(monkeypatch: pytest.MonkeyPatch) -> None:
    """Keep zero counts visible and never attach missing or fork data to the upstream link."""
    monkeypatch.setenv("GITHUB_REPOSITORY", book_downloads.REPOSITORY)
    monkeypatch.setenv("REPO_STARS", "12")
    monkeypatch.delenv("REPO_FORKS", raising=False)
    assert website.repository_counts() is None
    monkeypatch.setenv("REPO_FORKS", "0")
    assert website.repository_counts() == (12, 0)
    monkeypatch.setenv("REPO_STARS", "0")
    monkeypatch.setenv("REPO_FORKS", "5")
    assert website.repository_counts() == (0, 5)
    monkeypatch.setenv("GITHUB_REPOSITORY", "another/fork")
    assert website.repository_counts() is None


def test_book_destinations(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Use release assets only for the production deployment, keeping previews self-contained."""
    monkeypatch.setenv("ARTIFACTS", "run")
    monkeypatch.setenv("GITHUB_REPOSITORY", "Borda/Little-Makers-Lab")
    monkeypatch.setenv("GITHUB_REF", "refs/heads/main")
    monkeypatch.setenv("GITHUB_EVENT_NAME", "push")
    prefix = "https://github.com/Borda/Little-Makers-Lab/releases/download/published-en/"
    assert website.release_links("en") == {
        "compact": prefix + "little-makers-lab-en-compact.pdf",
        "vector": prefix + "little-makers-lab-en-vector.pdf",
        "illustrated": prefix + "little-makers-lab-en.pdf",
    }
    for key, value in [
        ("GITHUB_EVENT_NAME", "pull_request"),
        ("GITHUB_EVENT_NAME", "workflow_dispatch"),
        ("GITHUB_REPOSITORY", "some/fork"),
        ("GITHUB_REF", "refs/heads/test"),
        ("ARTIFACTS", ""),
    ]:
        with monkeypatch.context() as change:
            change.setenv(key, value)
            assert not website.release_links("en")
    monkeypatch.setattr(website, "_preview_dir", tmp_path)
    assert not website.release_links("en")


def test_book_urls_use_named_release_assets() -> None:
    """Keep all three downloads on the same language-specific release."""
    base = "https://github.com/Borda/Little-Makers-Lab/releases/download/published-cs"
    assert book_downloads.book_urls("cs") == {
        "illustrated": f"{base}/little-makers-lab-cs.pdf",
        "compact": f"{base}/little-makers-lab-cs-compact.pdf",
        "vector": f"{base}/little-makers-lab-cs-vector.pdf",
    }


def test_local_compact_download(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Prefer a matching compact PDF and reject missing or stale preview artifacts."""
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("ARTIFACTS", raising=False)
    full = tmp_path / "full.pdf"
    compact = Path("build/compact/en/book.pdf")
    compact.parent.mkdir(parents=True)
    with pymupdf.open() as pdf:
        page = pdf.new_page()
        page.insert_image(page.rect, pixmap=pymupdf.Pixmap(pymupdf.csRGB, (0, 0, 2, 2), 0))
        pdf.set_toc([[1, "Sound", 1]])
        pdf.save(full)
        assert website.compact_book("en", full) is None
        pdf.save(compact)
        assert website.compact_book("en", full) == compact
        monkeypatch.setenv("ARTIFACTS", "run")
        with pytest.raises(FileNotFoundError, match="book-en-compact"):
            website.compact_book("en", full)
        remote = Path("run/book-en-compact/book.pdf")
        remote.parent.mkdir(parents=True)
        pdf.new_page()
        pdf.save(remote)
        with pytest.raises(ValueError, match="compact"):
            website.compact_book("en", full)


def test_play_sheets_pair_prompts_by_slug_across_pages(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Keep family and discovery prompts with the right lab when their source order differs."""
    labs: list[dict] = [
        {"meta": {"age": "7–9"}, "slug": f"lab-{i}", "title": f"Test {i}", "url": f"cs/labs/lab-{i}/"} for i in range(9)
    ]
    drawing = b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 9 9"><circle cx="4" cy="4" r="3"/></svg>'
    monkeypatch.setattr(website, "play_art", lambda lab: drawing)
    chapter = {"number": 2, "slug": "craft", "title": "Dílna", "labs": labs}
    folder = tmp_path / "craft" / "langs"
    folder.mkdir(parents=True)
    (folder / "play.cs.yaml").write_text(
        "".join(f"lab-{i}: {{family: Hra {i}, discovery: Pokus {i}}}\n" for i in reversed(range(9))), encoding="utf-8"
    )
    output = tmp_path / "play.pdf"
    website.play_sheets([chapter], "cs", tmp_path, output, "https://example.org/books/")
    with pymupdf.open(output) as pdf:
        assert len(pdf) == 2
        assert pdf.get_toc()[0][1:] == ["Dílna", 1]
        assert pdf[0].search_for("7–9 let")
        assert pdf[0].search_for("Hra 0")
        assert not pdf[0].search_for("Pokus 8")
        assert pdf[1].search_for("Test 8") and pdf[1].search_for("Pokus 8")
        assert "https://example.org/books/cs/labs/lab-8/" in {link["uri"] for link in pdf[1].get_links()}
        assert not pdf[0].get_images()
    assert labs[0]["play"]["family"] == "Hra 0"
    assert labs[8]["play_page"] == 2


@pytest.mark.parametrize(
    ("slug", "calculated"),
    [pytest.param("piston-crank", True, id="calculated"), pytest.param("steering-axle", False, id="fixed")],
)
def test_play_art_reads_the_drawing_of_a_published_lab(slug: str, calculated: bool) -> None:
    """Prepare a picture for the download even where a script calculates the drawing."""
    meta = website.read(website.CONTENT / "labs" / slug / "meta.yaml")
    assert ("generator" in meta) is calculated
    assert ElementTree.fromstring(website.play_art({"slug": slug, "meta": meta})).tag.endswith("svg")


@pytest.mark.parametrize(
    "source",
    [
        pytest.param("other: {family: Try, discovery: Count}", id="wrong-lab"),
        pytest.param("boat: {family: Try, discovery: ' '}", id="blank-question"),
        pytest.param("boat: {family: Try}", id="missing-question"),
    ],
)
def test_play_sheets_reject_incomplete_chapter(tmp_path: Path, source: str) -> None:
    """Fail before publishing a sheet with mismatched or empty activities."""
    chapter = {"number": 1, "slug": "water", "title": "Water", "labs": [{"slug": "boat"}]}
    folder = tmp_path / "water" / "langs"
    folder.mkdir(parents=True)
    (folder / "play.en.yaml").write_text(source, encoding="utf-8")
    with pytest.raises(ValueError, match="water"):
        website.play_sheets([chapter], "en", tmp_path, tmp_path / "play.pdf", "https://example.org/")


def test_site_downloads_keep_large_original_out_of_pages(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    """Offer three release URLs, but keep the self-contained preview under the Pages budget."""
    vector, full, compact = (tmp_path / name for name in ("vector", "original", "compact"))
    for source in (vector, full, compact):
        source.write_bytes(source.name.encode())
    folder = tmp_path / "downloads"
    folder.mkdir()
    monkeypatch.setenv("ARTIFACTS", "run")
    options = website.book_downloads("en", folder, {}, vector, full, compact)
    assert [item["key"] for item in options] == ["compact", "vector"]
    assert options[0]["url"] == "downloads/en/compact.pdf"
    assert (folder / "compact.pdf").read_bytes() == b"compact"
    assert not (folder / "illustrated.pdf").exists()
    releases = book_downloads.book_urls("en")
    options = website.book_downloads("en", folder, releases, vector, None, None)
    assert [item["url"] for item in options] == [releases[key] for key in ("compact", "illustrated", "vector")]
    assert all(item["size"] is None for item in options)
    monkeypatch.delenv("ARTIFACTS")
    options = website.book_downloads("en", folder, {}, vector, full, None)
    assert [item["key"] for item in options] == ["illustrated", "vector"]


def interface(language: str) -> dict:
    """Read the interface labels kept in the front matter of a homepage."""
    source = (website.ROOT / "docs/pages" / language / "index.md").read_text(encoding="utf-8")
    return yaml.safe_load(source.split("---\n", 2)[1])


def test_interface_labels_match_and_cover_the_theme() -> None:
    """A label missing from one language would leave a silent gap on every page."""
    czech, english = interface("cs"), interface("en")
    assert czech.keys() == english.keys()
    for key in ("jump", "shortcuts"):
        assert czech[key].keys() == english[key].keys()
    assert set(czech["shortcuts"]) == set(discovery.HOME_SHORTCUTS)
    assert [r.keys() for r in czech["responses"]] == [r.keys() for r in english["responses"]]
    theme = "".join(path.read_text(encoding="utf-8") for path in (website.ROOT / "docs/theme").glob("*.html"))
    assert set(re.findall(r"\bui\.([a-z_]+)", theme)) <= czech.keys()


@pytest.mark.parametrize("language", ["cs", "en"])
def test_feedback_links_carry_the_page_and_stay_short(language: str) -> None:
    """Open the right place with the guide filled in and no parameter that needs repository rights."""
    lab = {"title": "Rubber band car", "version": "v2.0"}
    page = f"https://example.org/{language}/labs/rubber-band-car/"
    links = {link["kind"]: link["url"] for link in discovery.feedback_links(interface(language), page, lab)}
    assert list(links) == ["show", "stuck", "idea"]
    assert urlsplit(links["show"]).path.endswith("/discussions/new")
    assert parse_qs(urlsplit(links["show"]).query)["category"] == ["show-and-tell"]
    for kind in ("stuck", "idea"):
        fields = parse_qs(urlsplit(links[kind]).query)
        assert fields.keys() == {"title", "body"}
        assert page in fields["body"][0] and "v2.0" in fields["body"][0]
        assert len(links[kind]) < 4000
