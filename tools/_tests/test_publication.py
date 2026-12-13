"""Verify age bands and map artwork through the publication helpers."""

from pathlib import Path
from xml.etree import ElementTree

import publication
import pymupdf
import pytest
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
    assert [ElementTree.tostring(shape) for shape in after] == [ElementTree.tostring(shape) for shape in expected]
    assert source.read_bytes() == original


def test_map_art_handles_marked_paths_without_removing_foreground(tmp_path: Path) -> None:
    """Keep paint definitions and foreground paths when stripping a decorative path."""
    source = tmp_path / "cover.svg"
    prefix = b'<svg xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="fill"/></defs>'
    foreground = b'<path fill="url(#fill)" d="M1 1L2 2"/>'
    source.write_bytes(prefix + b'<path data-map="hide" d="M0 0L3 3"/>' + foreground + b"</svg>")
    assert publication.map_art(source) == prefix + foreground + b"</svg>"
