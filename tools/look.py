"""Pack pictures into one sheet, small enough to read cheaply and large enough to judge.

Usage: look.py <slug> pages [2-3]     the built Czech vector pages, two on a sheet; one page alone comes larger
       look.py <slug> illustrated     the built Czech illustrated pages
       look.py <slug> drawings [name ...]   all or the named drawings, packed without empty space
       look.py hands                  every shared hand with its contact point
Each call prints the paths of the sheets it wrote in .temp/look/<slug>/.
"""

import re
import sys
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / ".temp/look"
WIDE = 1500  # Longest side of a sheet. A larger picture costs more and shows nothing more.


def draw(items: list[tuple[str, pymupdf.Page]], target: Path, columns: int, wide: int = WIDE) -> None:
    """Place labelled pages in rows.

    Each row is as high as its tallest picture.
    """
    cell = wide / columns
    rows = [items[i : i + columns] for i in range(0, len(items), columns)]
    sheets: list[list[tuple[list[tuple[str, pymupdf.Page]], float, float]]] = [[]]
    row_sizes = [0.0]
    for row in rows:
        high = max((cell - 8) * page.rect.height / page.rect.width for _, page in row) + 16
        if sheets[-1] and row_sizes[-1] + high > WIDE:
            sheets.append([])
            row_sizes.append(0.0)
        sheets[-1].append((row, row_sizes[-1], high))
        row_sizes[-1] += high
    for number, (sheet, height) in enumerate(zip(sheets, row_sizes, strict=True), 1):
        out = pymupdf.open()
        page = out.new_page(width=wide, height=height)
        for row, top, high in sheet:
            for i, (name, source) in enumerate(row):
                box = pymupdf.Rect(i * cell + 4, top + 2, (i + 1) * cell - 4, top + high - 14)
                page.show_pdf_page(box, source.parent, source.number)
                page.insert_text((i * cell + 8, top + high - 3), name, fontsize=11)
        path = target if number == 1 else target.with_stem(f"{target.stem}-{number}")
        page.get_pixmap(dpi=72).save(path)
        print(path)


def svg(path: Path) -> pymupdf.Page:
    """Convert one SVG to a page."""
    return pymupdf.open("pdf", pymupdf.open("svg", path.read_bytes()).convert_to_pdf())[0]


def main() -> None:
    """Write the requested sheets."""
    slug, mode, names = sys.argv[1], (sys.argv[2:] or [""])[0], sys.argv[3:]
    if slug == "hands":
        paths = sorted((ROOT / "content/guide/hands").glob("*.svg"))
        WORK.mkdir(parents=True, exist_ok=True)
        contacts = [re.findall(r'data-anchor="([^"]+)"', path.read_text(encoding="utf-8")) for path in paths]
        draw(
            [(f"{p.stem}  contact {c[0]}", svg(p)) for p, c in zip(paths, contacts, strict=True)], WORK / "hands.png", 6
        )
        return
    folder = WORK / slug
    folder.mkdir(parents=True, exist_ok=True)
    if mode in ("pages", "illustrated"):
        book = pymupdf.open(ROOT / "build/labs" / ("vector/cs" if mode == "pages" else "cs") / f"{slug}.pdf")
        first, last = 1, len(book)
        if names:
            first, last = (int(n) for n in (names[0].split("-") * 2)[:2])
        # One page alone fills the sheet, so that contacts, thread ends and small labels can be judged.
        name = f"{mode}-at-{names[0]}" if names else mode
        items = [(f"{slug} page {i + 1}", book[i]) for i in range(first - 1, last)]
        draw(items, folder / f"{name}.png", min(2, len(items)), WIDE if len(items) > 1 else 1050)
        return
    paths = sorted((ROOT / "content/labs" / slug / "drawings").glob("*.svg"))
    if names:
        paths = [p for p in paths if p.stem in names]
    draw(
        [(p.stem, svg(p)) for p in paths],
        folder / ("some.png" if names else "drawings.png"),
        min(3, max(1, len(paths))),
    )


if __name__ == "__main__":
    main()
