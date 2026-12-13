"""Compose bilingual link previews from the book's existing illustrations.

Purpose: Give each chapter and activity a legible title alongside the complete illustration.
Scope: Fit localized labels and a single JPEG into a landscape card for the website.
Usage: Call write_card with a destination in the site's image directory, the original preview,
    title, short summary and localized book name. All artwork stays local during the build.
Outputs: Write one 1200 by 630 pixel JPEG, leaving the input preview untouched.
Failure: Report unreadable artwork and titles that cannot fit at a readable size to the build.
Used by: The website catalogue when preparing images for shared links.
"""

import re
from pathlib import Path

import pymupdf
from typeset import rgb

from build import ROOT

# TextWriter uses the embedded font's Unicode glyphs, including Czech letters outside WinAnsi.
_BOLD = pymupdf.Font("hebo")
with pymupdf.open(ROOT / "docs/theme/plane.svg") as plane:
    _PLANE = plane[0].get_pixmap(matrix=pymupdf.Matrix(2, 2), alpha=True)


def _title_lines(title: str) -> tuple[int, list[str]]:
    """Fit the title into three lines without splitting words or crossing the artwork."""
    # Keep one-letter Czech prepositions and conjunctions with the next word.
    words = re.split(r"(?<!\b[A-Za-z])\s+", title.strip())
    for size in range(72, 29, -2):
        lines = [""]
        for word in words:
            candidate = f"{lines[-1]} {word}".strip()
            if _BOLD.text_length(candidate, fontsize=size) <= 510:
                lines[-1] = candidate
            elif _BOLD.text_length(word, fontsize=size) <= 510:
                lines.append(word)
            else:
                break
        else:
            if len(lines) <= 3:
                return size, lines
    raise ValueError(f"Title too long for social card: {title}")


def write_card(destination: Path, image: Path, title: str, subtitle: str, brand: str) -> None:
    """Frame the uncropped preview and center the title between the book name and activity details."""
    size, lines = _title_lines(title)
    with pymupdf.open() as pdf:
        page = pdf.new_page(width=1200, height=630)
        page.draw_rect(page.rect, color=None, fill=rgb("paper"))
        page.draw_polyline([(770, 0), (1200, 0), (1200, 630), (630, 630)], color=None, fill=rgb("tools"))
        page.insert_image((56, 61, 143, 130), pixmap=_PLANE)
        frame = pymupdf.Rect(600, 78, 1130, 552)
        page.insert_image(frame, filename=str(image))
        page.draw_line((60, 476), (155, 476), color=rgb("gold"), width=10)

        labels = pymupdf.TextWriter(page.rect)
        for label, x, y, width, maximum in ((brand, 160, 107, 410, 32), (subtitle, 60, 550, 510, 30)):
            point_size = min(maximum, width / max(1, _BOLD.text_length(label, fontsize=1)))
            labels.append((x, y), label, font=_BOLD, fontsize=point_size)
        labels.write_text(page, color=rgb("teal"))

        heading = pymupdf.TextWriter(page.rect)
        for index, line in enumerate(lines):
            baseline = 309 + size * (0.32 + 1.12 * (index - (len(lines) - 1) / 2))
            heading.append((58, baseline), line, font=_BOLD, fontsize=size)
        heading.write_text(page, color=rgb("ink"))
        page.get_pixmap().save(destination, jpg_quality=84)
