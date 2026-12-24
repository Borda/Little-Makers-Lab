"""Verify content sources and the catalogue used by the published editions."""

import hashlib
import json
import re
import sys
from pathlib import Path
from xml.etree import ElementTree

import pymupdf
import pytest
import website
from typeset import age_range

import build

LABS = sorted(build.LABS.glob("*/meta.yaml"))
CHAPTERS = sorted(build.CHAPTERS.glob("*/chapter.yaml"))
LAB_NAMES = {path.parent.name for path in LABS}
YOUNGEST = build.read(build.CONTENT / "project.yaml")["age_groups"][0]
LANGUAGES = build.languages()


def _translation_shape(value: object) -> object:
    """Keep translated fields and item positions while omitting the prose."""
    if isinstance(value, dict):
        return {key: _translation_shape(item) for key, item in value.items()}
    if isinstance(value, list):
        return [_translation_shape(item) for item in value]
    return str if type(value) in (str, int, float) else type(value)


@pytest.mark.parametrize(
    "folder",
    [pytest.param(path.parent / "langs", id=path.parent.name) for path in LABS + CHAPTERS],
)
@pytest.mark.parametrize("language", LANGUAGES[1:])
def test_translations_keep_fields_and_item_counts(folder: Path, language: str) -> None:
    """Prevent missing fields, missing list entries and mismatched field types across editions."""
    czech = build.read(folder / "cs.yaml")
    translated = build.read(folder / f"{language}.yaml")
    assert _translation_shape(czech) == _translation_shape(translated)


@pytest.mark.parametrize("language", LANGUAGES[1:])
def test_shared_translations_keep_fields_and_template_terms(language: str) -> None:
    """Preserve shared labels used for typesetting, including template-link keywords."""
    folder = build.CONTENT / "langs"
    czech = build.read(folder / "cs.yaml")
    translated = build.read(folder / f"{language}.yaml")
    # Template keywords have a different number of inflected forms in each language.
    terms = translated.pop("sheet_terms")
    assert isinstance(terms, list) and terms and all(isinstance(term, str) and term.strip() for term in terms)
    czech.pop("sheet_terms")
    assert _translation_shape(czech) == _translation_shape(translated)


def _young_card(path: Path) -> bool:
    """Select cards whose full activity overlaps the youngest published age band."""
    meta = build.read(path)
    if meta["layout"] != "card":
        return False
    ages = age_range(meta["age"])
    return ages.start <= YOUNGEST["max"] and ages.stop > YOUNGEST["min"]


@pytest.mark.parametrize(
    "source",
    [pytest.param(path.parent, id=path.parent.name) for path in LABS if _young_card(path)],
)
def test_young_cards_have_renderable_vector_walkthrough(source: Path) -> None:
    """Require a local, valid SVG with visible vector drawings for each youngest-age card."""
    drawings = source / "drawings"
    walkthrough = drawings / "walkthrough.svg"
    assert walkthrough.resolve().is_relative_to(drawings.resolve())
    assert walkthrough.is_file(), f"Missing picture sequence for {source.name}"
    assert ElementTree.parse(walkthrough).getroot().tag == "{http://www.w3.org/2000/svg}svg"
    with (
        pymupdf.open("svg", walkthrough.read_bytes()) as drawing,
        pymupdf.open("pdf", drawing.convert_to_pdf()) as proof,
    ):
        assert proof[0].get_drawings()
        assert not proof[0].get_image_info()


@pytest.fixture(scope="module")
def chapters() -> dict[Path, dict]:
    """Read each manifest once for checks involving multiple chapters."""
    return {path: build.read(path) for path in CHAPTERS}


@pytest.mark.parametrize("language", website.site_languages())
def test_site_collections_only_pick_published_labs(language: str, chapters: dict[Path, dict]) -> None:
    """Keep retired and draft labs out of the website's chapter-based catalogue."""
    topics = build.read(build.ROOT / "docs/langs" / f"{language}.yaml")
    published = {ref for chapter in chapters.values() for ref in chapter["labs"]}
    missing = {(slug, ref) for slug, topic in topics.items() for ref in topic.get("picks", []) if ref not in published}
    assert not missing


def test_list_json_preserves_publication_order(
    chapters: dict[Path, dict], monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Expose published languages and ordered chapter contents to automated builds."""
    monkeypatch.setattr(sys, "argv", ["build.py", "list", "--json"])
    build.main()
    result = json.loads(capsys.readouterr().out)
    ordered = sorted(chapters, key=lambda path: chapters[path]["number"])
    assert sorted(result) == ["chapters", "languages"]
    assert result["languages"] == LANGUAGES
    assert list(result["chapters"].items()) == [(path.parent.name, chapters[path]["labs"]) for path in ordered]


def test_list_json_excludes_unlisted_languages(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Publish enabled languages in their reviewed order while ignoring YAML drafts."""
    folder = tmp_path / "langs"
    folder.mkdir()
    (folder / "editions.txt").write_text("cs\nfr\nen\n", encoding="utf-8")
    (folder / "cs.yaml").touch()
    (folder / "en.yaml").touch()
    (folder / "fr.yaml").touch()
    (folder / "de.yaml").touch()
    monkeypatch.setattr(build, "CONTENT", tmp_path)
    monkeypatch.setattr(sys, "argv", ["build.py", "list", "--json"])

    build.main()

    assert json.loads(capsys.readouterr().out)["languages"] == ["cs", "fr", "en"]


@pytest.mark.parametrize(
    ("config", "error"),
    [
        pytest.param("", "start with cs", id="empty"),
        pytest.param("en\ncs\n", "start with cs", id="czech-not-first"),
        pytest.param("cs\nen\nen\n", "Duplicate language code: en", id="duplicate"),
        pytest.param("cs\n../de\n", "Invalid language code: ../de", id="path-traversal"),
        pytest.param("cs\npt--br\n", "Invalid language code: pt--br", id="empty-subtag"),
    ],
)
def test_invalid_edition_lists_are_rejected(
    config: str, error: str, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Reject catalogue settings that cannot safely identify published languages."""
    folder = tmp_path / "langs"
    folder.mkdir()
    (folder / "editions.txt").write_text(config, encoding="utf-8")
    monkeypatch.setattr(build, "CONTENT", tmp_path)

    with pytest.raises(SystemExit, match=error):
        build.languages()


@pytest.fixture
def draft_sources(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> tuple[Path, Path, Path, Path]:
    """Prepare Czech sources for each format and content collection."""
    lab = tmp_path / "labs/example-lab"
    chapter = tmp_path / "chapters/example-chapter"
    sources = (
        tmp_path / "langs/cs.yaml",
        tmp_path / "guide/langs/cs.md",
        lab / "langs/cs.yaml",
        chapter / "langs/cs.yaml",
    )
    for source in sources:
        source.parent.mkdir(parents=True)
        source.write_text(f"name: Český {source.parent.parent.name}\n", encoding="utf-8")
    (lab / "meta.yaml").touch()
    (chapter / "chapter.yaml").touch()
    (tmp_path / "langs/editions.txt").write_text("cs\nen\n", encoding="utf-8")
    monkeypatch.setattr(build, "CONTENT", tmp_path)
    monkeypatch.setattr(build, "LABS", tmp_path / "labs")
    monkeypatch.setattr(build, "CHAPTERS", tmp_path / "chapters")
    return sources


def test_translation_scaffold_fills_missing_files_and_preserves_edits(
    draft_sources: tuple[Path, Path, Path, Path], monkeypatch: pytest.MonkeyPatch
) -> None:
    """Copy Czech starting points without enabling the edition or rewriting a draft."""
    labels, guide, lab, chapter = draft_sources
    play = chapter.with_name("play.cs.yaml")
    play.write_text("family: Hra\n", encoding="utf-8")
    unrelated = guide.with_name("de.md")
    unrelated.write_text("Entwurf.\n", encoding="utf-8")
    monkeypatch.setattr(sys, "argv", ["build.py", "translation", "--language", "pt-br"])

    build.main()

    assert labels.with_name("pt-br.yaml").read_bytes() == labels.read_bytes()
    assert lab.with_name("pt-br.yaml").read_bytes() == lab.read_bytes()
    assert chapter.with_name("pt-br.yaml").read_bytes() == chapter.read_bytes()
    assert play.with_name("play.pt-br.yaml").read_bytes() == play.read_bytes()
    assert guide.with_name("pt-br.md").read_bytes() == guide.read_bytes()
    assert unrelated.read_text(encoding="utf-8") == "Entwurf.\n"
    assert build.languages() == ["cs", "en"]

    lab_draft = lab.with_name("pt-br.yaml")
    lab_draft.write_text("name: Experimento\n", encoding="utf-8")
    build.main()
    assert lab_draft.read_text(encoding="utf-8") == "name: Experimento\n"


@pytest.mark.parametrize(
    ("language", "error"),
    [
        pytest.param("cs", "Set LANG_CODE to a translation language", id="source-language"),
        pytest.param("../de", "Expected a language code", id="path-traversal"),
        pytest.param("DE", "Expected a language code", id="uppercase"),
    ],
)
def test_translation_rejects_source_or_unsafe_language(
    language: str,
    error: str,
    draft_sources: tuple[Path, Path, Path, Path],
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Reject Czech and malformed path components before creating translation files."""
    before = {path for source in draft_sources for path in source.parent.rglob("*")}
    monkeypatch.setattr(sys, "argv", ["build.py", "translation", "--language", language])

    with pytest.raises(SystemExit) as exc:
        build.main()
    assert exc.value.code == 2
    assert error in capsys.readouterr().err
    assert {path for source in draft_sources for path in source.parent.rglob("*")} == before


def test_chapter_fingerprint_tracks_manifest_and_ordered_render_inputs(
    chapters: dict[Path, dict], monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Invalidate the chapter cache when even the final lab's render inputs change."""
    manifest = CHAPTERS[0]
    labs = chapters[manifest]["labs"]
    inputs = {build.LABS / slug: hashlib.sha256(slug.encode()).hexdigest() for slug in labs}
    monkeypatch.setattr(build, "render_fingerprint", inputs.__getitem__)
    monkeypatch.setattr(sys, "argv", ["build.py", "fingerprint", manifest.parent.name])
    build.main()
    original = capsys.readouterr().out.strip()
    assert original == hashlib.sha256(manifest.read_bytes() + "".join(inputs.values()).encode()).hexdigest()

    inputs[build.LABS / labs[-1]] = hashlib.sha256(b"changed").hexdigest()
    build.main()
    assert capsys.readouterr().out.strip() != original


def test_chapter_numbers_are_positive_and_unique(chapters: dict[Path, dict]) -> None:
    """Ensure every chapter has its own valid position in the publication."""
    numbers = [chapter["number"] for chapter in chapters.values()]
    assert numbers
    assert all(type(number) is int and number > 0 for number in numbers)
    assert len(set(numbers)) == len(numbers)


@pytest.mark.parametrize("manifest", [pytest.param(path, id=path.parent.name) for path in CHAPTERS])
def test_chapter_references_resolve_to_distinct_local_labs(manifest: Path, chapters: dict[Path, dict]) -> None:
    """Keep chapter maps, cover selections and cross-chapter examples pointed at published labs."""
    chapter = chapters[manifest]
    labs = chapter["labs"]
    cover = chapter.get("cover", [])
    related = chapter.get("related_lab")
    other_labs = {lab for path, other in chapters.items() if path != manifest for lab in other["labs"]}
    assert isinstance(labs, list) and labs
    assert len(set(labs)) == len(labs)
    assert set(labs) <= LAB_NAMES
    assert isinstance(cover, list)
    assert len(set(cover)) == len(cover) <= 8
    assert set(cover) <= set(labs)
    assert related is None or related in other_labs - set(labs)


@pytest.mark.parametrize("manifest", [pytest.param(path, id=path.parent.name) for path in CHAPTERS])
def test_chapter_readings_keep_order_and_three_illustrated_cases(manifest: Path) -> None:
    """Preserve reading and example order where it controls page layout and lab links."""
    folder = manifest.parent
    czech = build.read(folder / "langs/cs.yaml")["lessons"]
    assert 2 <= len(czech) <= 20
    readings = {lang: build.read(folder / f"langs/{lang}.yaml")["lessons"] for lang in LANGUAGES[1:]}
    assert all(tuple(czech) == tuple(translated) for translated in readings.values())
    cases = [tuple(lesson["cases"]) for lesson in czech.values()]
    assert all(cases == [tuple(lesson["cases"]) for lesson in translated.values()] for translated in readings.values())
    assert all(len(lesson["cases"]) == 3 for lesson in czech.values())
    assert all((folder / "drawings" / f"{topic}.svg").is_file() for topic in czech)


@pytest.mark.parametrize(
    "folder",
    [
        pytest.param(path.parent, id=path.parent.name)
        for path in LABS
        if any((path.parent / "drawings").glob("build-*.svg"))
    ],
)
def test_stage_drawings_and_cues(folder: Path) -> None:
    """Reject missing, repeated or blank stages and dropped adult cues across languages."""
    drawings = folder / "drawings"
    copy = build.read(folder / "langs/cs.yaml")
    stages = copy["construction"]
    assert stages and (len(stages) % 4 == 0 or "checks" in copy)
    files = [drawings / f"build-{i}.svg" for i in range(1, len(stages) + 1)]
    assert set(files) == set(drawings.glob("build-*.svg"))
    translations = [build.read(folder / f"langs/{lang}.yaml")["construction"] for lang in LANGUAGES[1:]]
    signatures = set()
    for path, stage, *translated in zip(files, stages, *translations, strict=True):
        assert len(stage) == 2 and all(len(entry) == 2 for entry in translated)
        for symbol in ("🧑", "💡", "💥"):
            assert all((symbol in stage[1]) == (symbol in entry[1]) for entry in translated)
        with pymupdf.open("svg", path.read_bytes()) as drawing:
            preview = drawing[0].get_pixmap(matrix=pymupdf.Matrix(0.6, 0.6))
            assert not preview.is_unicolor
            signatures.add(preview.digest)
    assert len(signatures) == len(stages)


@pytest.mark.parametrize("manifest", [pytest.param(path, id=path.parent.name) for path in CHAPTERS])
def test_local_reuse_link(manifest: Path) -> None:
    """Keep the original build identifiable from a separately exported chapter in each edition."""
    labs = build.read(manifest)["labs"]
    for slug in labs:
        source = build.LABS / slug
        reuse = build.read(source / "meta.yaml").get("reuse")
        if reuse:
            assert reuse in labs and reuse != slug
            for lang in LANGUAGES:
                path = Path("langs") / f"{lang}.yaml"
                assert build.read(build.LABS / reuse / path)["title"] in (source / path).read_text(encoding="utf-8")


@pytest.mark.parametrize(
    ("language", "outline"),
    [pytest.param("cs", "content/langs/outline.cs.md", id="cs"), pytest.param("en", "OUTLINE.md", id="en")],
)
def test_ticked_outline_entries_use_lab_titles(language: str, outline: str, chapters: dict[Path, dict]) -> None:
    """Keep each chapter's ticked outline names identical to the titles of its published labs."""
    text = (build.ROOT / outline).read_text(encoding="utf-8")
    parts = re.split(r"(?m)^#{3,4} (?=\d\d\b)", text)[1:]
    for part, chapter in zip(parts, sorted(chapters.values(), key=lambda item: item["number"]), strict=True):
        ticked = re.findall(r"^- ✓ \*\*(?:🧑 )?(.+?)\*\*", part, re.MULTILINE)
        titles = [build.read(build.LABS / slug / f"langs/{language}.yaml")["title"] for slug in chapter["labs"]]
        assert sorted(map(str.casefold, ticked)) == sorted(title.replace("\xa0", " ").casefold() for title in titles), (
            chapter["number"]
        )


def test_sentence_split_by_a_colon_stops_the_build() -> None:
    """An unquoted colon must not reach the page as a piece of code."""
    build.reject_split_sentences({"steps": ["Cut: slowly."], "tools": [{"name": "Scissors"}]}, "lab")
    with pytest.raises(SystemExit, match="steps of lab"):
        build.reject_split_sentences({"steps": ["Fold.", {"Cut": "slowly."}]}, "lab")


@pytest.mark.parametrize("folder", ["labs", "chapters", "guide", "langs"])
def test_yaml_keys_appear_once(folder):
    """Report a key written twice at the start of a line, because the reader silently keeps only the last copy."""
    repeated = []
    for path in (build.ROOT / "content" / folder).rglob("*.yaml"):
        keys = re.findall(r"^([\w/-]+):", path.read_text(encoding="utf-8"), re.MULTILINE)
        repeated += [f"{path.relative_to(build.ROOT)}: {key}" for key in set(keys) if keys.count(key) > 1]
    assert not repeated


@pytest.mark.parametrize(
    "folder", sorted(path.parent for path in build.LABS.glob("*/meta.yaml")), ids=lambda path: path.name
)
def test_changelog_starts_with_the_printed_version(folder: Path) -> None:
    """Keep the lab history when the README is rewritten, and name the version that the page prints."""
    history = (folder / "README.md").read_text(encoding="utf-8").split("## 📝 Changelog\n")
    assert len(history) == 2, f"{folder.name} needs one changelog."
    assert history[1].lstrip().startswith(f"- **{build.read(folder / 'meta.yaml')['version']}**")


# These hosts refused the hosted link check with 403, an untrusted certificate or no answer on 2026-12-24.
REFUSING_HOSTS = {
    "chicagoacs.org",
    "cushman.host.dartmouth.edu",
    "home.nps.gov",
    "image-ppubs.uspto.gov",
    "sail.usc.edu",
    "wiki.physics.wisc.edu",
    "www.exploratorium.edu",
    "www.mdpi.com",
    "www.osha.gov",
    "www.usgs.gov",
    "www.woodlandtrust.org.uk",
}


def test_sources_avoid_hosts_that_refuse_the_link_check() -> None:
    """A source must open for the hosted check as well as in a browser."""
    faults = [
        f"{path.relative_to(build.CONTENT)}: {host}"
        for path in sorted(build.CONTENT.rglob("*.md"))
        for host in re.findall(r"https?://([^/\s)>]+)", path.read_text(encoding="utf-8"))
        if host in REFUSING_HOSTS
    ]
    assert not faults, "\n".join(faults)
