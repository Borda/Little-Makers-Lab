"""Check the publication tree independently of TeX and Blender."""

import sys
from pathlib import Path

import pymupdf
import pytest

import build


@pytest.mark.parametrize(
    ("arguments", "expected"),
    [
        pytest.param(
            ["book", "--vector"],
            {
                "vector/cs/book.pdf",
                "chapters/vector/cs/chapter-vehicles.pdf",
                "labs/vector/cs/rubber-band-car.pdf",
                "labs/vector/cs/rubber-band-car-template.pdf",
            },
            id="vector-book-keeps-artifacts-separate",
        ),
        pytest.param(
            ["chapter", "vehicles", "--language", "en"],
            {"chapters/en/chapter-vehicles.pdf", "labs/en/rubber-band-car.pdf", "labs/en/rubber-band-car-template.pdf"},
            id="illustrated-chapter-in-english",
        ),
        pytest.param(["illustrated"], {"illustrated/cs/book.pdf"}, id="book-only"),
        pytest.param(
            ["lab", "rubber-band-car", "--pages", "2-3", "--vector"],
            {"labs/vector/cs/parts/rubber-band-car-2-3.pdf"},
            id="extract-only",
        ),
    ],
)
def test_export_tree(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, arguments: list[str], expected: set[str]) -> None:
    """Route a mixed batch by artifact type and keep extracts separate from the complete guide."""

    def stage(scope: str, name: str, language: str, work: Path, illustrated: bool) -> None:
        files = ["rubber-band-car", "rubber-band-car-template"]
        if scope != "lab":
            files.append("chapter-vehicles")
        if scope in {"illustrated", "book"}:
            files.append("book")
        for stem in files:
            with pymupdf.open() as doc:
                for _ in range(3):
                    doc.new_page(width=595.276, height=841.89)
                if stem == "chapter-vehicles":
                    doc.set_toc([[1, "Vozidla" if language == "cs" else "Vehicles", 1]])
                if illustrated and stem in {"rubber-band-car", "book"}:
                    pixel = pymupdf.Pixmap(pymupdf.csRGB, pymupdf.IRect(0, 0, 1, 1), False)
                    pixel.clear_with(255)
                    doc[0].insert_image((30, 30, 50, 50), pixmap=pixel)
                    if stem == "book":
                        doc[0].insert_link({"kind": pymupdf.LINK_GOTO, "from": pymupdf.Rect(30, 30, 50, 50), "page": 1})
                doc.save(work / f"{stem}.pdf")

    content = tmp_path / "content"
    lab = content / "labs/rubber-band-car"
    (lab / "langs").mkdir(parents=True)
    english = "en" in arguments
    language = "en" if english else "cs"
    (lab / f"langs/{language}.yaml").write_text("title: Test car")
    override = arguments[0] == "chapter"
    (lab / "meta.yaml").write_text("version: v2.10" if override else "{}")
    monkeypatch.setattr(build, "LABS", content / "labs")
    monkeypatch.setattr(build, "ROOT", tmp_path)
    monkeypatch.setattr(build, "build", stage)
    monkeypatch.setattr(sys, "argv", ["build.py", *arguments])
    build.main()
    root = tmp_path / "build"
    assert {p.relative_to(root).as_posix() for p in root.rglob("*.pdf")} == expected
    book = "Little Makers Lab" if english else "Dílna malých kutilů"
    illustrated = "Illustrated edition" if english else "Ilustrované vydání"
    edition = "Vektorové vydání" if "--vector" in arguments else illustrated
    titles = {
        "book": book,
        "chapter-vehicles": f"{book} · Vehicles" if english else f"{book} · Vozidla",
        "rubber-band-car": f"{book} · Test car",
        "rubber-band-car-template": f"{book} · Test car · " + ("Template" if english else "Šablona"),
        "rubber-band-car-2-3": f"{book} · Test car · str. 2–3",
    }
    for path in root.rglob("*.pdf"):
        with pymupdf.open(path) as pdf:
            assert pdf.metadata["title"] == f"{titles[path.stem]} · {edition}"
            assert pdf.metadata["author"] == "Borovec et al."
            assert "CC BY 4.0" in pdf.metadata["subject"]
            assert "https://creativecommons.org/licenses/by/4.0/" in pdf.metadata["subject"]
            assert ("Family Workshop" if english else "Rodinná dílna") in pdf.metadata["keywords"]
    for path in (root / "labs").rglob("*.pdf"):
        with pymupdf.open(path) as guide:
            for page in guide:
                assert len(page.search_for("v2.10" if override else "v1.0", clip=(303, 13, 551, 30))) == 1


def test_lab_revision() -> None:
    """Keep double-digit fixes intact and print them smaller than the linked lab title."""
    version = build.lab_version({"version": "v1.10"}, "v1.0")
    with pymupdf.open() as doc:
        doc.new_page()
        page = doc.new_page()
        build.publication.lab_header(page, "Stavby", "Papírový most", 1, version=version, in_chapter=True)
        spans = [s for block in page.get_text("dict")["blocks"] for line in block["lines"] for s in line["spans"]]
        sizes = {s["text"].strip(): s["size"] for s in spans}
        assert sizes["v1.10"] == pytest.approx(8)
        assert sizes["v1.10"] < sizes["Papírový most"]


@pytest.mark.parametrize(
    "value",
    [
        pytest.param(None, id="empty"),
        pytest.param(1.1, id="decimal"),
        pytest.param("1.2", id="missing-prefix"),
        pytest.param("v1.02", id="padded-fix"),
        pytest.param("v1.2.3", id="extra-component"),
    ],
)
def test_invalid_revision(value: object) -> None:
    """Reject ambiguous versions before printing them."""
    with pytest.raises(ValueError, match="version"):
        build.lab_version({"version": value}, "v1.0")


@pytest.mark.parametrize(
    "fault",
    [
        pytest.param(None, id="complete-navigation"),
        pytest.param("bookmark", id="wrong-bookmark"),
        pytest.param("map", id="missing-map-link"),
        pytest.param("map label", id="wrong-map-label"),
        pytest.param("contents", id="missing-contents-link"),
    ],
)
def test_chapter_navigation(tmp_path: Path, fault: str | None) -> None:
    """Require a reachable lab from both navigation pages even when a footer points to that lab."""
    path = tmp_path / "chapter-example.pdf"
    with pymupdf.open() as pdf:
        for _ in range(4):
            pdf.new_page()
        pdf.set_toc([[1, "Chapter", 1], [2, "Lab", 2 if fault == "bookmark" else 3], [1, "Contents", 4]])
        for index, role in [(1, "map"), (3, "contents")]:
            page = pdf[index]
            build.publication.jump(page, (20, 803, 60, 824), 3)
            page.insert_text((22, 115), "Other" if fault == role + " label" else "Lab")
            if fault != role:
                build.publication.jump(page, (20, 100, 60, 120), 3)
        pdf.save(path)
    if fault:
        with pytest.raises(ValueError, match=fault):
            build.validate_chapter(path, {"example": ("Lab", 3)})
    else:
        build.validate_chapter(path, {"example": ("Lab", 3)})


def test_book_parts_require_localized_lab_order(tmp_path: Path):
    section_path = tmp_path / "vehicles-en.pdf"
    with pymupdf.open() as section:
        for _ in range(5):
            section.new_page()
        section.new_page()
        section.new_page()
        build.publication.jump(section[1], (379, 63, 551, 94), 4)
        section.set_toc([[1, "Vehicles", 1], [2, "Car", 5], [3, "Assembly", 6], [2, "Bus", 7]])
        section.save(section_path)
    with pymupdf.open(section_path) as section:
        assert build.part_bookmarks(section, "Vehicles", ["Car", "Bus"])[2] == [3, "Assembly", 6]
        with pytest.raises(ValueError, match="vehicles-en"):
            build.part_bookmarks(section, "Vehicles", ["Bus", "Car"])
        with pytest.raises(ValueError, match="vehicles-en"):
            build.part_bookmarks(section, "Vozidla", ["Car", "Bus"])


def test_related_experiment_stays_on_last_reading() -> None:
    """Place cross-chapter suggestions before the play sheets, even in a merged book."""
    with pymupdf.open() as pdf, pymupdf.open() as section:
        pdf.new_page()
        refs = ["one", "two", "three", "four", "five", "six"]
        chapter = {"number": 1, "labs": refs, "related_lab": "boat"}
        toc = [[1, "Water", 1], *[[2, ref, index + 6] for index, ref in enumerate(refs)]]
        for _ in range(11):
            section.new_page()
        build.publication.jump(section[1], (379, 63, 551, 94), 4)
        book = build._Book(pdf)
        book.append_section(section, toc, chapter, Path("cover.svg"), [])
        assert book.related == [(3, "boat")]


def test_reject_prebuilt_chapter_without_play_sheets() -> None:
    """An old part can have the right lab bookmarks but no longer fit the reading offsets."""
    with pymupdf.open() as section:
        for _ in range(5):
            section.new_page()
        section.set_toc([[1, "Water", 1], [2, "Boat", 5]])
        with pytest.raises(ValueError, match="play"):
            build.part_bookmarks(section, "Water", ["Boat"])
        build.publication.jump(section[1], (379, 63, 551, 94), 4)
        build.publication.jump(section[3], (44, 164, 551, 187), 5)
        assert build.part_bookmarks(section, "Water", ["Boat"])[1] == [2, "Boat", 5]
