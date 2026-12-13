"""Check that public downloads come from the requested build."""

from pathlib import Path

import pymupdf
import pytest
from website import chapter_pages, pdf_source, standalone_chapter, write_previews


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
    chapter = Path("run/chapter-vehicles-cs-illustrated/chapter-vehicles.pdf")
    chapter.parent.mkdir(parents=True)
    chapter.touch()
    assert pdf_source("cs", "vehicles") == chapter


def test_preview_uses_translated_bookmarks():
    with pymupdf.open() as pdf:
        for _ in range(5):
            pdf.new_page()
        pdf.set_toc([[1, "Sound", 2], [2, "Whistle", 3], [1, "Space", 4], [1, "Contents", 5]])
        assert chapter_pages(pdf, ["Sound", "Space"]) == [2, 4]
        with pytest.raises(ValueError, match="Space"):
            chapter_pages(pdf, ["Space", "Sound"])


def test_previews_stop_at_the_next_chapter(tmp_path: Path):
    with pymupdf.open() as pdf:
        for index in range(7):
            pdf.new_page(width=100 + index, height=150)
        pdf.set_toc([[1, "Sound", 1], [1, "Space", 3], [2, "Sundial", 7]])
        with pytest.raises(ValueError, match="missing lab"):
            write_previews(pdf, 1, tmp_path, "sound-en")
        write_previews(pdf, 3, tmp_path, "space-en")
        for kind, width in (("cover", 204), ("map", 206), ("lab", 212)):
            assert pymupdf.Pixmap(str(tmp_path / f"space-en-{kind}.jpg")).width == width


def test_live_reload_reuses_previews_until_pdf_changes(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    source = tmp_path / "chapter.pdf"
    with pymupdf.open() as pdf:
        for _ in range(3):
            pdf.new_page(width=100, height=150)
        pdf.set_toc([[1, "Sound", 1], [2, "Whistle", 3]])
        pdf.save(source)

    rendered = []
    render = pymupdf.Page.get_pixmap

    def track(page, **kwargs):
        rendered.append(page.number)
        return render(page, **kwargs)

    monkeypatch.setattr(pymupdf.Page, "get_pixmap", track)
    for folder in ("initial", "theme-edit", "pdf-edit"):
        if folder == "pdf-edit":
            with source.open("ab") as stream:
                stream.write(b"\n")
        output = tmp_path / folder
        output.mkdir()
        with pymupdf.open(source) as pdf:
            write_previews(pdf, 1, output, "sound-en")
        assert len(list(output.glob("*.jpg"))) == 3
        assert rendered == [0, 1, 2] * (2 if folder == "pdf-edit" else 1)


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
    folder = Path("run/chapter-space-en-illustrated")
    folder.mkdir(parents=True)
    chapter.rename(folder / chapter.name)
    with pytest.raises(ValueError, match="chapter-space"):
        standalone_chapter("en", "space", ["Sundial", "Eclipse"])
