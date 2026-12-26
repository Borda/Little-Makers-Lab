"""Check the taped photo that opens a lab in the illustrated and the vector edition."""

import random
from pathlib import Path

import compact
import pymupdf
import pytest
import typeset
from typeset import rgb

RENDER = (320, 200)
COVER = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 300">'
    '<rect width="400" height="300" fill="#1C62A4"/><circle cx="200" cy="150" r="60" fill="#BC3B25"/></svg>'
)


@pytest.fixture
def folder(tmp_path: Path) -> Path:
    """Prepare a working copy with one noisy render and one drawing."""
    for name in ("out", "drawings"):
        (tmp_path / name).mkdir()
    (tmp_path / "drawings/cover.svg").write_text(COVER, encoding="utf-8")
    pixels = random.Random(7).randbytes(RENDER[0] * RENDER[1] * 3)
    render = pymupdf.Pixmap(pymupdf.csRGB, *RENDER, pixels, False)
    # Blender saves an opaque alpha channel with each render.
    pymupdf.Pixmap(render, 1).save(tmp_path / "out/lab.png")
    return tmp_path.resolve()


def mount(folder: Path, illustrated: bool) -> pymupdf.Document:
    """Compose the opening from the source that the edition uses."""
    source = "out/lab.png" if illustrated else typeset._illustration(folder, "drawings/cover.svg", "cover")
    return pymupdf.open(folder / typeset._taped_photo(folder, source))


def strips(page: pymupdf.Page) -> list[dict]:
    """Find the pieces of tape in the order of the corners, clockwise from the top left."""
    return [item for item in page.get_drawings() if item["fill"] == pytest.approx(rgb("gold"), abs=0.001)]


@pytest.mark.parametrize(("illustrated", "ratio"), [(True, 200 / 320), (False, 300 / 400)])
def test_photo_takes_height_of_plain_picture(folder: Path, illustrated: bool, ratio: float) -> None:
    """Keep the proportions of the picture, so a full page still fits with the frame."""
    with mount(folder, illustrated) as pdf:
        assert len(pdf) == 1
        assert pdf[0].rect.height / pdf[0].rect.width == pytest.approx(ratio, abs=0.0001)


def test_roomy_photo_prints_larger_picture(folder: Path) -> None:
    """Add the frame around the picture, so it stays wider than on the compact photo."""
    widths = []
    for roomy in (False, True):
        with pymupdf.open(folder / typeset._taped_photo(folder, "out/lab.png", roomy=roomy)) as pdf:
            (image,) = pdf[0].get_image_info()
            box = pymupdf.Rect(image["bbox"])
            assert box.height / box.width == pytest.approx(200 / 320, abs=0.001)
            widths.append(box.width)
    assert widths[1] == pytest.approx(typeset.PHOTO_WIDTH - 2 * (typeset.PHOTO_INSET + typeset.PHOTO_BORDER), abs=0.1)
    assert widths[1] > widths[0]


@pytest.mark.parametrize("pages", [1, 2])
def test_full_page_falls_back_to_compact_photo(folder: Path, monkeypatch: pytest.MonkeyPatch, pages: int) -> None:
    """Keep the larger photo only while the lab stays within its pages."""
    tried = []

    def compile_page(_: Path, tex: str) -> None:
        tried.append(tex)
        with pymupdf.open() as pdf:
            for _page in range(pages if len(tried) == 1 else 1):
                pdf.new_page()
            pdf.save(folder / "out/lab.pdf")

    monkeypatch.setattr(typeset, "_compile", compile_page)
    monkeypatch.setattr(typeset, "_fill_template", lambda layout, body, fields: fields["imagepath"])
    typeset._fit_pages(folder, "card", "", {"imagepath": "compact", "roomypath": "roomy"}, 1)
    assert tried == ["roomy", "compact"][:pages]


def test_render_fills_white_card_evenly(folder: Path) -> None:
    """Leave the same white border on all four sides without stretching the picture."""
    with mount(folder, True) as pdf:
        (card,) = (item["rect"] for item in pdf[0].get_drawings() if item["fill"] == (1, 1, 1))
        (image,) = pdf[0].get_image_info()
        picture = pymupdf.Rect(image["bbox"])
        assert picture.height / picture.width == pytest.approx(200 / 320, abs=0.001)
        borders = [picture.x0 - card.x0, picture.y0 - card.y0, card.x1 - picture.x1, card.y1 - picture.y1]
        assert borders == pytest.approx([typeset.PHOTO_BORDER] * 4, abs=0.3)


@pytest.mark.parametrize("illustrated", [True, False])
@pytest.mark.parametrize("corner", range(4))
def test_tape_holds_corner(folder: Path, illustrated: bool, corner: int) -> None:
    """Turn a see-through strip by 45 degrees and lay it partly on the photo and partly on the page."""
    with mount(folder, illustrated) as pdf:
        page = pdf[0]
        assert len(strips(page)) == 4
        strip = strips(page)[corner]
        card = next(item["rect"] for item in page.get_drawings() if item["fill"] == (1, 1, 1))
        box = strip["rect"]
        assert strip["fill_opacity"] == pytest.approx(0.82, abs=0.001)
        # A strip has a square box only when it is turned by 45 degrees.
        assert box.width == pytest.approx(box.height, abs=0.01)
        assert box in page.rect + (-0.01, -0.01, 0.01, 0.01)
        assert box.intersects(card)
        assert box not in card
        tip = [card.tl, card.tr, card.br, card.bl][corner]
        assert tip in box


def test_render_keeps_every_pixel(folder: Path) -> None:
    """Embed the original render once, without resampling or lossy compression."""
    with mount(folder, True) as pdf:
        ((xref, _, *size, _, _, _, _, method),) = pdf[0].get_images()
        assert tuple(size) == RENDER
        assert method == "FlateDecode"
        original = pymupdf.Pixmap(pymupdf.Pixmap(folder / "out/lab.png"), 0)
        assert pymupdf.Pixmap(pdf, xref).samples == original.samples


def test_vector_photo_has_no_bitmap(folder: Path) -> None:
    """Draw the card, its shadow and the tape without pixels in the vector edition."""
    with mount(folder, False) as pdf:
        assert not pdf[0].get_images()
        assert not pdf[0].get_image_info()


def test_compact_book_recompresses_mounted_render(folder: Path) -> None:
    """Let the smaller download recompress a picture nested inside the opening."""
    source = folder / "book.pdf"
    with mount(folder, True) as photo, pymupdf.open() as book:
        page = book.new_page()
        page.show_pdf_page(photo[0].rect + (40, 40, 40, 40), photo)
        book.save(source, deflate=True)
    compact.compress(source, folder / "compact.pdf")
    with pymupdf.open(folder / "compact.pdf") as small:
        (art,) = small[0].get_images()
        assert art[2:4] == RENDER
        assert art[8] == "DCTDecode"
