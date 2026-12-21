"""Create the smaller illustrated download from the finished book.

Purpose: Recompress lossless colour renders as JPEG at quality 92 without reducing their pixel dimensions.
Scope: Work on a separate PDF after assembly, keeping the original print edition and its vector sheets intact.
Usage: Run python tools/compact.py build/illustrated/cs/book.pdf build/compact/cs/book.pdf from the checkout.
Outputs: Replace the destination only after reopening and comparing the compact copy with the source.
Failure: Exit unsuccessfully for an unreadable book, an ineffective size reduction or changed navigation or layout.
Used by: The Build book workflow before artifact upload for each language. The release publisher and the local
download site consume the resulting book.pdf alongside the original illustrated and vector editions.
"""

import argparse
from pathlib import Path
from tempfile import TemporaryDirectory

import pymupdf


def _page_signature(page: pymupdf.Page) -> tuple:
    """Compare visible geometry and link destinations independently of PDF object numbering."""
    images = [(im["bbox"], im["width"], im["height"]) for im in page.get_image_info()]
    links = [
        (link["kind"], link["from"], link.get("page"), link.get("to"), link.get("uri")) for link in page.get_links()
    ]
    return page.rect, images, links


def compress(source: Path, output: Path) -> None:
    """Write a smaller book without overwriting the original or publishing a partial copy."""
    if source.resolve() == output.resolve():
        raise ValueError("Choose a separate output for the compact book")
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=output.parent) as folder:
        candidate = Path(folder) / "book.pdf"
        with pymupdf.open(source) as book:
            # A lossless cover alone can shrink enough to hide already compressed chapter parts.
            for page in book:
                if any(image[8] == "DCTDecode" for image in page.get_images()):
                    raise ValueError(f"Unexpected JPEG in original on page {page.number + 1}")
            book.rewrite_images(quality=92, lossy=False, gray=False, bitonal=False)
            book.save(candidate, garbage=1, deflate=True)
        if candidate.stat().st_size >= source.stat().st_size:
            raise ValueError("Compact book must be smaller than the illustrated original")
        with pymupdf.open(source) as full, pymupdf.open(candidate) as small:
            if len(full) != len(small) or full.get_toc() != small.get_toc():
                raise ValueError("Compact book changed the page count or bookmarks")
            for page, copy in zip(full, small, strict=True):
                if _page_signature(page) != _page_signature(copy):
                    raise ValueError(f"Compact book changed layout or links on page {page.number + 1}")
        candidate.replace(output)
    print(f"{output}: {source.stat().st_size:,} → {output.stat().st_size:,} bytes")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Create a compact illustrated book at JPEG quality 92.")
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    compress(args.source, args.output)
