"""Verify that the checked-in lab and chapter sources can be used in either edition."""

import hashlib
import json
import sys
from pathlib import Path
from xml.etree import ElementTree

import pymupdf
import pytest
from typeset import age_range

import build

LABS = sorted(build.LABS.glob("*/meta.yaml"))
CHAPTERS = sorted(build.CHAPTERS.glob("*/chapter.yaml"))
LAB_NAMES = {path.parent.name for path in LABS}
YOUNGEST = build.read(build.CONTENT / "project.yaml")["age_groups"][0]


def _translation_shape(value: object) -> object:
    """Keep translated fields and item positions while omitting the prose."""
    if isinstance(value, dict):
        return {key: _translation_shape(item) for key, item in value.items()}
    if isinstance(value, list):
        return [_translation_shape(item) for item in value]
    return str if type(value) in (str, int, float) else type(value)


@pytest.mark.parametrize(
    "source",
    [pytest.param(path.parent, id=path.parent.name) for path in LABS + CHAPTERS],
)
def test_translations_keep_fields_and_item_counts(source: Path) -> None:
    """Prevent missing fields, missing list entries and mismatched field types across editions."""
    czech = build.read(source / "langs/cs.yaml")
    english = build.read(source / "langs/en.yaml")
    assert _translation_shape(czech) == _translation_shape(english)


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


def test_list_json_preserves_publication_order(
    chapters: dict[Path, dict], monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    """Expose all languages and ordered chapter contents to automated builds."""
    monkeypatch.setattr(sys, "argv", ["build.py", "list", "--json"])
    build.main()
    result = json.loads(capsys.readouterr().out)
    ordered = sorted(chapters, key=lambda path: chapters[path]["number"])
    assert sorted(result) == ["chapters", "languages"]
    assert result["languages"] == sorted(path.stem for path in (build.CONTENT / "langs").glob("*.yaml"))
    assert list(result["chapters"].items()) == [(path.parent.name, chapters[path]["labs"]) for path in ordered]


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
    english = build.read(folder / "langs/en.yaml")["lessons"]
    assert 2 <= len(czech) <= 20
    assert tuple(czech) == tuple(english)
    assert [tuple(lesson["cases"]) for lesson in czech.values()] == [
        tuple(lesson["cases"]) for lesson in english.values()
    ]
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
    files = sorted(drawings.glob("build-*.svg"))
    assert [path.name for path in files] == [f"build-{i}.svg" for i in range(1, 5)]
    stages = build.read(folder / "langs/cs.yaml")["construction"]
    translated = build.read(folder / "langs/en.yaml")["construction"]
    signatures = set()
    for path, stage, translation in zip(files, stages, translated, strict=True):
        assert len(stage) == len(translation) == 2
        for symbol in ("🧑", "💡", "💥"):
            assert (symbol in stage[1]) == (symbol in translation[1])
        with pymupdf.open("svg", path.read_bytes()) as drawing:
            preview = drawing[0].get_pixmap(matrix=pymupdf.Matrix(0.6, 0.6))
            assert not preview.is_unicolor
            signatures.add(preview.digest)
    assert len(signatures) == 4


@pytest.mark.parametrize("manifest", [pytest.param(path, id=path.parent.name) for path in CHAPTERS])
def test_local_reuse_link(manifest: Path) -> None:
    """Keep the original build identifiable from a separately exported chapter in both languages."""
    labs = build.read(manifest)["labs"]
    for slug in labs:
        source = build.LABS / slug
        reuse = build.read(source / "meta.yaml").get("reuse")
        if reuse:
            assert reuse in labs and reuse != slug
            for lang in ("cs", "en"):
                path = Path("langs") / f"{lang}.yaml"
                assert build.read(build.LABS / reuse / path)["title"] in (source / path).read_text(encoding="utf-8")
