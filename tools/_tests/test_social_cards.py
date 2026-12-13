"""Check the downloadable site's localized social previews."""

from pathlib import Path

import pymupdf
from social_cards import write_card


def test_card_preserves_image_edges_and_czech_accents(tmp_path: Path) -> None:
    """Keep both ends of a wide panorama and render Czech glyphs distinctly."""
    image = tmp_path / "panorama.jpg"
    with pymupdf.open() as pdf:
        page = pdf.new_page(width=800, height=200)
        page.draw_rect((0, 0, 40, 200), color=None, fill=(1, 0, 0))
        page.draw_rect((760, 0, 800, 200), color=None, fill=(0, 0, 1))
        page.get_pixmap().save(image)

    output = tmp_path / "card.jpg"
    write_card(output, image, "Čáry a úhly", "Měření", "Dílna malých kutilů")
    assert output.read_bytes().startswith(b"\xff\xd8")
    assert output.stat().st_size < 140_000
    card = pymupdf.Pixmap(output)
    assert (card.width, card.height) == (1200, 630)
    assert card.pixel(610, 315)[0] > 230 and card.pixel(610, 315)[1] < 30
    assert card.pixel(1120, 315)[2] > 230 and card.pixel(1120, 315)[1] < 30

    write_card(output, image, "Čáry a úhly", "Měření", "Dílna malých kutilú")
    assert pymupdf.Pixmap(output).digest != card.digest
