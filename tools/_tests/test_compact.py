"""Check compact downloads against a small illustrated book with a linked print sheet."""

import random
from pathlib import Path

import compact
import pymupdf
import pytest


def test_compact_book(tmp_path: Path) -> None:
    """Compress RGB artwork without resampling, changing links or rasterising the template."""
    source = tmp_path / "book.pdf"
    output = tmp_path / "compact/book.pdf"
    with pymupdf.open() as book:
        book.new_page()
        page = book.new_page()
        page.draw_rect((60, 60, 200, 200))
        page.insert_text((60, 40), "Print at 100%")
        image = pymupdf.Pixmap(pymupdf.csRGB, 320, 200, random.Random(12).randbytes(320 * 200 * 3), False)
        book[0].insert_image((30, 30, 350, 230), pixmap=image)
        book[0].insert_link({"kind": pymupdf.LINK_GOTO, "from": pymupdf.Rect(30, 30, 350, 230), "page": 1})
        book.set_toc([[1, "Trial", 1], [2, "Template", 2]])
        book.save(source, deflate=True)
    original = source.read_bytes()
    compact.compress(source, output)
    assert source.read_bytes() == original
    assert output.stat().st_size < len(original)
    with pymupdf.open(source) as full, pymupdf.open(output) as small:
        assert len(small) == 2
        assert small.get_toc() == full.get_toc()
        assert small[0].get_links()[0]["page"] == 1
        (art,) = small[0].get_images()
        assert art[2:4] == (320, 200)
        assert art[8] == "DCTDecode"
        # Compare the first JPEG quantisation table, independent of encoder metadata.
        reference = image.tobytes("jpg", jpg_quality=92)
        start = reference.index(b"\xff\xdb")
        length = int.from_bytes(reference[start + 2 : start + 4], "big")
        assert reference[start : start + 2 + length] in small.xref_stream_raw(art[0])
        assert not small[1].get_images()
        assert small[1].get_pixmap().digest == full[1].get_pixmap().digest
        assert small[1].get_text().strip() == "Print at 100%"


def test_reject_unchanged_book(tmp_path: Path) -> None:
    """Do not replace an earlier compact edition when no image can be compressed."""
    source = tmp_path / "book.pdf"
    output = tmp_path / "compact.pdf"
    output.write_bytes(b"previous")
    with pymupdf.open() as book:
        book.new_page()
        book.save(source)
    with pytest.raises(ValueError, match="smaller"):
        compact.compress(source, output)
    assert output.read_bytes() == b"previous"


def test_reject_precompressed_chapter(tmp_path: Path) -> None:
    """A lossless cover must not hide an already compressed chapter from assembly."""
    source = tmp_path / "book.pdf"
    image = pymupdf.Pixmap(pymupdf.csRGB, 320, 200, random.Random(12).randbytes(320 * 200 * 3), False)
    with pymupdf.open() as book:
        book.new_page().insert_image((30, 30, 350, 230), pixmap=image)
        book.new_page().insert_image((30, 30, 350, 230), stream=image.tobytes("jpg", jpg_quality=90))
        book.save(source, deflate=True)
    with pytest.raises(ValueError, match="JPEG.*page 2"):
        compact.compress(source, tmp_path / "compact.pdf")
