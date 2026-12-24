"""Verify age bands and map artwork through the publication helpers."""

import math
import re
import unicodedata
from pathlib import Path
from xml.etree import ElementTree

import publication
import pymupdf
import pytest
import yaml
from typeset import age_range

import build


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        pytest.param("6–8", range(6, 9), id="inclusive-en-dash"),
        pytest.param("10-12", range(10, 13), id="inclusive-hyphen"),
        pytest.param("9–9", range(9, 10), id="single-year"),
    ],
)
def test_age_range_includes_both_endpoints(value: str, expected: range) -> None:
    """Include the last year when a lab reaches an age band at its lower boundary."""
    assert age_range(value) == expected


@pytest.mark.parametrize("value", [None, "", "7", "12–7", "7–9 extra"])
def test_age_range_rejects_missing_or_invalid_values(value: str | None) -> None:
    """Reject ages without two ordered endpoints."""
    with pytest.raises(ValueError, match="age range"):
        age_range(value)


def test_age_count_includes_each_overlapping_band_once() -> None:
    """Count boundary years and broad ranges while excluding ages outside the project bands."""
    groups = build.read(build.CONTENT / "project.yaml")["age_groups"]
    ages = [age_range(value) for value in ("4–12", "6–7", "7–9", "9–9", "10–10", "13–14")]
    assert [publication.age_count(ages, group) for group in groups] == [2, 4, 2]


def test_book_cover_shows_counts_from_published_lab_ages() -> None:
    """Draw all three real book counts using the main activity ages and distinct lab references."""
    project = build.read(build.CONTENT / "project.yaml")
    labels = build.read(build.CONTENT / "langs/cs.yaml")
    project["name"] = labels["book_name"]
    refs = {ref for path in build.CHAPTERS.glob("*/chapter.yaml") for ref in build.read(path)["labs"]}
    meta = [build.read(build.LABS / ref / "meta.yaml") for ref in refs]
    ages = [age_range(lab["age"]) for lab in meta]
    # Enumerate ages independently so a parser or counting error cannot supply its own expectation.
    endpoints = [tuple(map(int, lab["age"].replace("–", "-").split("-"))) for lab in meta]
    expected = [
        sum(any(low <= year <= high for year in range(group["min"], group["max"] + 1)) for low, high in endpoints)
        for group in project["age_groups"]
    ]
    with pymupdf.open() as doc:
        page = doc.new_page(width=publication.A4[0], height=publication.A4[1])
        publication.cover(page, project, labels, ages)
        counts = [int(word[4]) for word in page.get_text("words") if word[4].isdecimal()]
    assert counts == expected


def test_map_art_hides_decorative_shapes_and_preserves_cover() -> None:
    """Remove only the marked background from a real vector cover."""
    source = build.LABS / "trail-bends/drawings/cover.svg"
    original = source.read_bytes()
    before = ElementTree.fromstring(original)
    after = ElementTree.fromstring(publication.map_art(source))
    expected = [shape for shape in before if shape.get("data-map") != "hide"]
    assert len(expected) < len(before)
    assert after.attrib == before.attrib
    assert [ElementTree.tostring(shape).strip() for shape in after] == [
        ElementTree.tostring(shape).strip() for shape in expected
    ]
    assert source.read_bytes() == original


def test_map_art_handles_marked_paths_without_removing_foreground(tmp_path: Path) -> None:
    """Keep paint definitions and foreground paths when stripping a decorative path."""
    source = tmp_path / "cover.svg"
    prefix = b'<svg xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="fill"/></defs>'
    foreground = b'<path fill="url(#fill)" d="M1 1L2 2"/>'
    source.write_bytes(prefix + b'<path data-map="hide" d="M0 0L3 3"/>' + foreground + b"</svg>")
    assert publication.map_art(source) == prefix + foreground + b"</svg>"


READING_CHAPTERS = sorted(path.parents[1] for path in build.CHAPTERS.glob("*/langs/cs.yaml"))


def chapter_copy(chapter: Path, language: str) -> dict:
    """Read the localized text of one chapter."""
    return build.read(chapter / f"langs/{language}.yaml")


def answer_boxes(page: pymupdf.Page) -> list[pymupdf.Rect]:
    """Find the frames for a drawing or an answer by their colour and full width."""
    frame = [round(value, 2) for value in publication.rgb("sketch")]
    return [
        item["rect"]
        for item in page.get_drawings()
        if item["type"] == "s" and (round(item["rect"].x0), round(item["rect"].x1)) == (44, 550)
        if [round(value, 2) for value in item["color"]] == frame
    ]


def has_empty_panel(page: pymupdf.Page) -> bool:
    """Find a row of cases whose longest text ends well above the edge of its panel."""
    fill = tuple(round(value, 2) for value in publication.rgb("everyday"))
    lines = [pymupdf.Rect(line["bbox"]) for block in page.get_text("dict")["blocks"] for line in block.get("lines", [])]
    rows: dict[int, float] = {}
    for item in page.get_drawings():
        panel = item["rect"]
        if item["fill"] and tuple(round(value, 2) for value in item["fill"]) == fill and panel.width > 100:
            ends = [line.y1 for line in lines if panel.contains(line.tl) and line.y1 <= panel.y1 + 1]
            spare = panel.y1 - max(ends)
            rows[round(panel.y0)] = min(spare, rows.get(round(panel.y0), spare))
    return not rows or max(rows.values()) > 24


@pytest.mark.parametrize("language", ["cs", "en"])
@pytest.mark.parametrize("chapter", READING_CHAPTERS, ids=lambda path: path.name)
def test_chapter_readings_fit_their_pages(chapter: Path, language: str) -> None:
    """Typeset every reading in both languages, because routine builds use Czech only."""
    settings = build.read(build.CONTENT / "project.yaml")
    labels = build.read(build.CONTENT / f"langs/{language}.yaml")
    manifest = build.read(chapter / "chapter.yaml")
    with pymupdf.open() as document:
        publication.introduction(
            document,
            manifest,
            chapter_copy(chapter, language),
            labels,
            settings | {"name": labels["book_name"]},
            chapter / "drawings",
        )
        copy = chapter_copy(chapter, language)
        assert [page.number + 1 for page in document if has_empty_panel(page)] == []
        boxes = [answer_boxes(page) for page in document]
        # A question is printed only with room for an answer. A transfer question always has it.
        assert sum(map(len, boxes)) >= sum("check" in lesson for lesson in copy["lessons"].values())
        assert all(box.height >= publication.ANSWER_MINIMUM - 1 for page in boxes for box in page)
        # A reading alone on its page has space for a question.
        titles = [unicodedata.normalize("NFKC", lesson["title"]) for lesson in copy["lessons"].values()]
        for page, found in zip(document, boxes, strict=True):
            # Undo the ligatures and hard spaces of the typeset text.
            printed = " ".join(unicodedata.normalize("NFKC", page.get_text()).split())
            assert found or sum(title in printed for title in titles) > 1, f"Page {page.number + 1} needs a question."


@pytest.mark.parametrize("chapter", READING_CHAPTERS, ids=lambda path: path.name)
def test_readings_have_at_most_one_prompt_and_readable_labels(chapter: Path) -> None:
    """Ask for a drawing or an answer, and keep the numbers in a paired picture at 10 pt or more."""
    for language in ("cs", "en"):
        lessons = chapter_copy(chapter, language)["lessons"]
        assert [key for key, lesson in lessons.items() if "sketch" in lesson and "check" in lesson] == []
        # The sans-serif fallback of the page has no colour emoji, so a symbol would print as a gap.
        assert not re.search(
            "[\U0001f000-\U0001faff\u2600-\u27bf\u23f0-\u23ff]", yaml.dump(lessons, allow_unicode=True)
        )
    small = []
    for key in lessons:
        source = (chapter / f"drawings/{key}.svg").read_text(encoding="utf-8")
        _, _, width, height = map(float, source.split('viewBox="')[1].split('"')[0].split())
        scale = min(241 / width, 122 / height)
        sizes = [float(size) * scale for size in re.findall(r'<text[^>]*font-size="([\d.]+)"', source)]
        small += [key] if sizes and min(sizes) < 10 else []
    assert small == []


@pytest.mark.parametrize("count", range(1, 61))
def test_play_sheets_share_the_labs_evenly(count: int) -> None:
    """A last sheet with a single game leaves most of the page empty."""
    places = publication.play_places(count)
    sizes = [sum(place[0] == sheet for place in places) for sheet in range(places[-1][0] + 1)]
    assert len(places) == count
    assert len(sizes) == math.ceil(count / publication.PLAYS_PER_PAGE)
    assert max(sizes) <= publication.PLAYS_PER_PAGE
    assert max(sizes) - min(sizes) <= 1
    if count >= 16:
        assert min(sizes) >= publication.PLAYS_PER_PAGE - 1
