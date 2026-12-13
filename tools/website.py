"""Prepare the bilingual book catalogue for MkDocs.

Purpose: Reuse the publication's artwork, translations and actual PDF page numbers.
Scope: Publish vector and illustrated books and standalone chapters in both languages.
Usage: Run make docs or make docs-serve, optionally setting ARTIFACTS to a workflow download directory.
Outputs: Write selected PDFs and web previews into the clean MkDocs site directory.
Failure: Reject missing downloads, mismatched bookmarks and missing chapter illustrations.
Used by: The MkDocs theme through the on_env hook.
"""

import logging
import os
import shutil
from pathlib import Path

import pymupdf

from build import CONTENT, ROOT, catalogue, ordered_chapters, read


def pdf_source(language: str, chapter: str = "", *, illustrated: bool = False) -> Path:
    """Select exactly one input tree so partial CI runs cannot publish local leftovers."""
    artifacts = os.environ.get("ARTIFACTS")
    if chapter:
        directory = Path("build/chapters") / language
        artifact = f"chapter-{chapter}-{language}-illustrated"
        filename = f"chapter-{chapter}.pdf"
    else:
        edition = "illustrated" if illustrated else "vector"
        directory = Path("build") / edition / language
        artifact = f"book-{language}-{edition}"
        filename = "book.pdf"
    source = (Path(artifacts) / artifact if artifacts else directory) / filename
    if not source.is_file():
        raise FileNotFoundError(f"Missing publication PDF: {source}")
    return source


def chapter_pages(pdf: pymupdf.Document, titles: list[str]) -> list[int]:
    """Match chapter headings in publication order before linking to physical pages."""
    starts = [(title, page) for level, title, page in pdf.get_toc() if level == 1]
    if [name for name, _ in starts[: len(titles)]] != titles:
        raise ValueError(f"{pdf.name}: expected chapter bookmarks {titles}")
    return [page for _, page in starts[: len(titles)]]


# MkDocs cleans its temporary site on every edit. Keep only the latest JPEGs per chapter in memory.
_previews: dict[str, tuple[tuple[str, int, int, int], dict[str, bytes]]] = {}


def write_previews(pdf: pymupdf.Document, start: int, images: Path, stem: str) -> None:
    """Render the opening spread and the first lab, skipping variable-length introductions."""
    if pdf.name:
        info = Path(pdf.name).stat()
        key = (pdf.name, info.st_mtime_ns, info.st_size, start)
        cached = _previews.get(stem)
        if cached and cached[0] == key:
            for filename, data in cached[1].items():
                (images / filename).write_bytes(data)
            return

    # A missing lab must never borrow a sample from the following chapter.
    for level, _, first_lab in pdf.get_toc():
        if first_lab > start and level <= 2:
            break
    else:
        raise ValueError(f"{stem}: missing lab bookmark")
    if level != 2 or first_lab <= start + 1:
        raise ValueError(f"{stem}: missing lab bookmark")
    samples = {}
    for kind, number in (("cover", start), ("map", start + 1), ("lab", first_lab)):
        page = pdf[number - 1]
        samples[f"{stem}-{kind}.jpg"] = page.get_pixmap(matrix=pymupdf.Matrix(2, 2)).tobytes("jpg", jpg_quality=88)
    if pdf.name:
        _previews[stem] = (key, samples)
    for filename, data in samples.items():
        (images / filename).write_bytes(data)


def illustrated_book(language: str, vector: Path) -> Path | None:
    """Allow a local preview with only vector books.

    Require matching editions from CI.
    """
    try:
        book = pdf_source(language, illustrated=True)
    except FileNotFoundError:
        if os.environ.get("ARTIFACTS"):
            raise
        return None
    with pymupdf.open(book) as full, pymupdf.open(vector) as outline:
        # Page numbers can differ across editions. Their chapter and lab identities must agree.
        if full[0].get_images() and [r[:2] for r in full.get_toc()] == [r[:2] for r in outline.get_toc()]:
            return book
    if os.environ.get("ARTIFACTS"):
        raise ValueError(f"{book}: illustrated edition does not match {vector}")
    logging.getLogger("mkdocs").info("Skipping outdated local edition %s", book)
    return None


def standalone_chapter(language: str, slug: str, titles: list[str]) -> Path | None:
    """Ignore incomplete local English drafts and require every chapter in a full CI run."""
    optional = language == "en" and not os.environ.get("ARTIFACTS")
    try:
        source = pdf_source(language, slug)
    except FileNotFoundError:
        if optional:
            return None
        raise
    with pymupdf.open(source) as pdf:
        if [name for level, name, _ in pdf.get_toc() if level == 2] == titles:
            return source
    if optional:
        return None
    raise ValueError(f"{source}: chapter does not match the book")


def on_env(env, *, config, files):
    """Populate localized cards after MkDocs has cleaned its output directory."""
    site = Path(config.site_dir)
    images = site / "images"
    images.mkdir(parents=True, exist_ok=True)
    _labs, paths = catalogue()
    chapters = ordered_chapters(paths)
    editions = {}
    for language in ("cs", "en"):
        downloads = site / "downloads" / language
        downloads.mkdir(parents=True, exist_ok=True)
        labels = read(CONTENT / "langs" / f"{language}.yaml")
        cards = []
        for slug, chapter in chapters:
            text = read(paths[slug].parent / "langs" / f"{language}.yaml")
            cards.append(
                {"slug": slug, "number": chapter["number"], "title": text["title"], "question": text["question"]}
            )
        book = pdf_source(language)
        full = illustrated_book(language, book)
        if full:
            shutil.copyfile(full, downloads / "illustrated.pdf")
        with pymupdf.open(full or book) as pdf:
            pages = chapter_pages(pdf, [card["title"] for card in cards])
            toc = pdf.get_toc()
            ends = pages[1:] + [len(pdf) + 1]
            for card, page, end in zip(cards, pages, ends, strict=True):
                card["page"] = page
                slug = card["slug"]
                titles = [title for level, title, number in toc if level == 2 and page <= number < end]
                source = standalone_chapter(language, slug, titles)
                card["standalone"] = source is not None
                if source:
                    with pymupdf.open(source) as illustrated:
                        chapter_pages(illustrated, [card["title"]])
                        cover = illustrated[0]
                        artwork = cover.get_images()
                        if not artwork:
                            raise ValueError(f"{source}: missing illustrated cover")
                        if language == "cs":
                            picture = pymupdf.Pixmap(illustrated, artwork[0][0])
                            if picture.width > 1000:
                                picture.shrink(1)
                            picture.save(images / f"{slug}.jpg", jpg_quality=90)
                        write_previews(illustrated, 1, images, f"{slug}-{language}")
                    shutil.copyfile(source, downloads / source.name)
                else:
                    write_previews(pdf, page, images, f"{slug}-en")
        shutil.copyfile(book, downloads / "book.pdf")
        editions[language] = {
            "labels": labels,
            "cards": cards,
            "size": round(book.stat().st_size / 1_000_000),
            "illustrated_size": round(full.stat().st_size / 1_000_000) if full else None,
        }
    env.globals.update(
        editions=editions,
        total=len({lab for _, data in chapters for lab in data["labs"]}),
        project=read(CONTENT / "project.yaml"),
        colors=read(ROOT / "templates/style.yaml")["colors"],
    )
    return env


def on_post_build(*, config):
    """Stop oversized Pages uploads while allowing local print-quality editions."""
    if os.environ.get("ARTIFACTS"):
        size = sum(path.stat().st_size for path in Path(config.site_dir).rglob("*") if path.is_file())
        if size > 1_000_000_000:
            raise ValueError(f"GitHub Pages site exceeds 1 GB ({size} bytes)")
