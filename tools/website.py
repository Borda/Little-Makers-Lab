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
import re
import shutil
import tempfile
from pathlib import Path

import publication
import pymupdf
from book_downloads import REPOSITORY, book_urls
from social_cards import write_card
from typeset import age_range, styled_svg

from build import CONTENT, ROOT, catalogue, languages, ordered_chapters, play_prompts, prepare, read


def analytics_settings() -> tuple[str, str]:
    """Expose public analytics destinations only in a production Pages build."""
    if os.getenv("GITHUB_EVENT_NAME") != "push" or os.getenv("GITHUB_REF") != "refs/heads/main":
        return "", ""
    code = os.getenv("GA_MEASUREMENT_ID", "")
    if code and not re.fullmatch(r"G-[A-Z0-9]{10}", code):
        raise ValueError("GA_MEASUREMENT_ID must contain only a GA4 measurement ID such as G-XXXXXXXXXX.")
    site = os.getenv("GOATCOUNTER_SITE", "")
    if site and not re.fullmatch(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?", site):
        raise ValueError("GOATCOUNTER_SITE must be a hosted site name without the domain.")
    return code, f"https://{site}.goatcounter.com/count" if site else ""


def site_languages() -> list[str]:
    """Publish enabled editions with site copy, keeping the image source and fallback available."""
    codes = [
        code
        for code in languages()
        if (ROOT / "docs/langs" / f"{code}.yaml").is_file() and (ROOT / "docs/pages" / code / "index.md").is_file()
    ]
    if not {"cs", "en"}.issubset(codes):
        raise ValueError("The site needs Czech artwork and an English fallback.")
    return codes


def pdf_source(language: str, chapter: str = "", *, illustrated: bool = False) -> Path:
    """Select exactly one input tree so partial CI runs cannot publish local leftovers."""
    artifacts = os.environ.get("ARTIFACTS")
    if chapter:
        directory = Path("build/chapters") / language
        artifact = f"chapter-{chapter}-illustrated/{language}"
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


def compact_book(language: str, original: Path) -> Path | None:
    """Only offer a compact copy with the same page destinations as the illustrated original."""
    artifacts = os.getenv("ARTIFACTS")
    directory = Path(artifacts) / f"book-{language}-compact" if artifacts else Path("build/compact") / language
    book = directory / "book.pdf"
    if not book.is_file():
        if artifacts:
            raise FileNotFoundError(f"Missing publication PDF: {book}")
        return None
    with pymupdf.open(book) as compact, pymupdf.open(original) as full:
        if len(compact) == len(full) and compact[0].get_images() and compact.get_toc() == full.get_toc():
            return book
    if artifacts:
        raise ValueError(f"{book}: compact edition does not match {original}")
    logging.getLogger("mkdocs").info("Skipping outdated local edition %s", book)
    return None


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
    """Ignore incomplete local translation drafts and require every chapter in a full CI run."""
    optional = language != "cs" and not os.environ.get("ARTIFACTS")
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


def lab_ranges(toc: list[list], start: int, end: int) -> list[tuple[str, int, int]]:
    """Return one-based, end-exclusive guide ranges within the selected PDF chapter."""
    end = next((p for level, _, p in toc if level == 1 and start < p < end), end)
    openings = [(title, page) for level, title, page in toc if level == 2 and start < page < end]
    return [(title, first, last) for (title, first), (_, last) in zip(openings, openings[1:] + [("", end)])]


def lab_data(slug: str, language: str) -> dict:
    """Expose the same instructions and numeric filter boundaries as the printed activity."""
    folder = CONTENT / "labs" / slug
    meta = read(folder / "meta.yaml")
    copy = read(folder / "langs" / f"{language}.yaml")
    ages = age_range(meta["age"])
    prefix = f"{language}/"
    return {
        "slug": slug,
        "title": copy["title"],
        "text": copy,
        "meta": meta,
        "url": f"{prefix}labs/{slug}/",
        "image": f"images/lab-{slug}.jpg",
        "age_min": ages.start,
        "age_max": ages.stop - 1,
        "minutes_max": int(str(meta["minutes"]).replace("–", "-").split("-")[-1]),
        "steps": [" ".join(step) if isinstance(step, list) else step for step in copy["steps"]],
    }


def lab_art(site: Path, lab: dict) -> dict:
    """Publish language-neutral diagrams once, using the print build for calculated parts."""
    slug, meta = lab["slug"], lab["meta"]
    source = CONTENT / "labs" / slug
    guide = meta["layout"] == "guide"

    with tempfile.TemporaryDirectory() as work:
        folder = source
        if "generator" in meta:
            folder = Path(work).resolve() / slug
            prepare(source, folder, meta)

        def publish(name: str) -> str:
            """Copy only the referenced local SVG, never the generator or its working files."""
            if not name:
                return ""
            path = (folder / name).resolve()
            if not path.is_relative_to(folder / "drawings") or path.suffix != ".svg" or not path.is_file():
                raise ValueError(f"{slug}: invalid diagram {name}")
            relative = Path("images") / slug / path.relative_to(folder / "drawings")
            target = site / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(styled_svg(path.read_bytes()))
            return relative.as_posix()

        walkthrough = (folder / "drawings/walkthrough.svg").is_file()
        return {
            "cover": publish(meta["image"]) if not guide and not walkthrough else "",
            "construction": [
                publish(f"drawings/build-{i}.svg") for i in range(1, len(lab["text"].get("construction", [])) + 1)
            ],
            "steps": [publish(name) for name in meta.get("illustrations", [])],
            "walkthrough": publish("drawings/walkthrough.svg") if walkthrough else "",
            "comparison": publish(meta.get("comparison", "")),
            "extension": publish(meta.get("extension", "")),
            "faults": [publish(hint["image"]) for hint in meta.get("troubleshooting", [])],
            "principle": publish("drawings/principle.svg") if lab["text"].get("principle_hint") else "",
            "everyday": publish("drawings/everyday.svg") if guide else "",
        }


def chapter_labs(pdf, start, end, refs, card, language, site, labels):
    """Match guide slugs to bookmarks in the actual download, including all template sheets."""
    ranges = lab_ranges(pdf.get_toc(), start, end)
    result = []
    for ref, (title, first, stop) in zip(refs, ranges, strict=True):
        lab = lab_data(ref, language)
        if lab["title"] != title:
            raise ValueError(f"{pdf.name}: wrong lab at page {first}, expected {ref}")
        lab.update(chapter_title=card["title"], chapter_url=card["url"], pdf=f"{card['pdf']}#page={first}")
        # Only cutting sheets need a facsimile. Keep their chapter-relative PDF offsets.
        sheets = int("sheet" in lab["meta"]) + int("craft" in lab["meta"])
        lab["sheets"] = [""] * (stop - first)
        for page in range(stop - sheets, stop):
            name = f"images/{ref}-{language}-{page - first + 1}.jpg"
            lab["sheets"][page - first] = name
            pdf[page - 1].get_pixmap(matrix=pymupdf.Matrix(1.6, 1.6)).save(site / name, jpg_quality=84)
        if language == "cs":
            artwork = pdf[first - 1].get_images()
            if len(artwork) != 1:
                raise ValueError(f"{ref}: expected one rendered opening image")
            picture = pymupdf.Pixmap(pdf, artwork[0][0])
            if picture.width > 1200:
                picture.shrink(1)
            picture.save(site / lab["image"], jpg_quality=88)
        meta = lab["meta"]
        subtitle = f"{meta['age']} {labels['years']} · {meta['minutes']} min · {labels['difficulty_names'][meta['difficulty']]}"
        lab["share"] = f"images/share-{language}-{ref}.jpg"
        write_card(site / lab["share"], site / lab["image"], title, subtitle, labels["book_name"])
        result.append(lab)
    for index, lab in enumerate(result):
        others = result[index + 1 :] + result[:index]
        reuse = lab["meta"].get("reuse")
        lab["related"] = sorted(others, key=lambda other: other["slug"] != reuse)[:3]
    return result


def chapter_cards(site, language, chapters, paths, labels, book, full):
    """Use chapter-local bookmarks for standalone PDFs and global bookmarks for book fallbacks."""
    prefix = f"{language}/"
    cards = []
    for slug, chapter in chapters:
        copy = read(paths[slug].parent / "langs" / f"{language}.yaml")
        cards.append(
            {
                "slug": slug,
                "number": chapter["number"],
                "title": copy["title"],
                "question": copy["question"],
                "invitation": copy.get("invitation", ""),
                "url": f"{prefix}chapters/{slug}/",
            }
        )
    with pymupdf.open(full or book) as pdf:
        pages = chapter_pages(pdf, [card["title"] for card in cards])
        toc = pdf.get_toc()
        for card, (_, chapter), page, end in zip(cards, chapters, pages, pages[1:] + [len(pdf) + 1], strict=True):
            slug = card["slug"]
            titles = [title for level, title, number in toc if level == 2 and page <= number < end]
            source = standalone_chapter(language, slug, titles)
            card.update(page=page, standalone=source is not None, image=f"images/{slug}.jpg")
            name = source.name if source else "illustrated.pdf" if full else "book.pdf"
            card["pdf"] = f"downloads/{language}/{name}"
            if source:
                shutil.copyfile(source, site / card["pdf"])
                with pymupdf.open(source) as illustrated:
                    chapter_pages(illustrated, [card["title"]])
                    artwork = illustrated[0].get_images()
                    if not artwork:
                        raise ValueError(f"{source}: missing illustrated cover")
                    if language == "cs":
                        picture = pymupdf.Pixmap(illustrated, artwork[0][0])
                        if picture.width > 1000:
                            picture.shrink(1)
                        picture.save(site / card["image"], jpg_quality=90)
                    write_previews(illustrated, 1, site / "images", f"{slug}-{language}")
                    card["labs"] = chapter_labs(
                        illustrated, 1, len(illustrated) + 1, chapter["labs"], card, language, site, labels
                    )
            else:
                write_previews(pdf, page, site / "images", f"{slug}-{language}")
                card["labs"] = chapter_labs(pdf, page, end, chapter["labs"], card, language, site, labels)
            card["share"] = f"images/share-chapter-{language}-{slug}.jpg"
            write_card(
                site / card["share"],
                site / card["image"],
                card["title"],
                f"{labels['chapter']} {card['number']}",
                labels["book_name"],
            )
    return cards


# Live reload cleans its output directory on every edit. Only the server keeps a private
# snapshot of the PDF-derived files. An ordinary build always reads its own inputs.
_preview_dir: tempfile.TemporaryDirectory | None = None
_preview_editions: dict = {}


def on_startup(*, command: str, dirty: bool) -> None:
    """Keep generated sheets outside the live server's disposable output directory."""
    global _preview_dir
    if command == "serve":
        _preview_dir = tempfile.TemporaryDirectory(prefix="makers-preview-")


def on_shutdown() -> None:
    """Release the live preview snapshot after the server stops."""
    global _preview_dir
    if _preview_dir:
        _preview_dir.cleanup()
        _preview_dir = None
        _preview_editions.clear()


def release_links(language: str) -> dict[str, str]:
    """Keep local, fork, PR and manual builds usable without any published releases."""
    if (
        _preview_dir
        or not os.getenv("ARTIFACTS")
        or os.getenv("GITHUB_REPOSITORY") != REPOSITORY
        or os.getenv("GITHUB_EVENT_NAME") != "push"
        or os.getenv("GITHUB_REF") != "refs/heads/main"
    ):
        return {}
    return book_urls(language)


def book_downloads(
    language: str, downloads: Path, releases: dict[str, str], book: Path, full: Path | None, compact: Path | None
) -> list[dict]:
    """List downloads in preference order and copy only the files served by this site."""
    # The first available edition is the primary download and the structured Book URL.
    books: list[dict] = []
    for key, source, name in (
        ("compact", compact, "compact.pdf"),
        ("illustrated", full, "illustrated.pdf"),
        ("vector", book, "book.pdf"),
    ):
        if releases:
            books.append({"key": key, "url": releases[key], "size": None})
        elif key == "illustrated" and os.getenv("ARTIFACTS"):
            # Two lossless originals alone exceed the self-contained preview's 1 GB limit.
            continue
        elif source:
            shutil.copyfile(source, downloads / name)
            books.append(
                {
                    "key": key,
                    "url": f"downloads/{language}/{name}",
                    "size": round(source.stat().st_size / 1_000_000),
                }
            )
    return books


def repository_counts() -> tuple[int, int] | None:
    """Show the upstream GitHub snapshot only when both counters are available."""
    stars = os.getenv("REPO_STARS", "")
    forks = os.getenv("REPO_FORKS", "")
    if os.getenv("GITHUB_REPOSITORY") != REPOSITORY or not stars.isdecimal() or not forks.isdecimal():
        return None
    return int(stars), int(forks)


def play_sheets(cards: list[dict], language: str, chapters: Path, output: Path, site_url: str) -> None:
    """Pair each online activity with its two prompts and the corresponding printable chapter sheet."""
    labels = read(CONTENT / "langs" / f"{language}.yaml")
    project = read(CONTENT / "project.yaml")
    project["name"] = labels["book_name"]
    toc = []
    with pymupdf.open() as pdf:
        for card in cards:
            source = chapters / card["slug"] / "langs" / f"play.{language}.yaml"
            prompts = play_prompts(source, [lab["slug"] for lab in card["labs"]])
            card["play_page"] = len(pdf) + 1
            toc.append([1, card["title"], card["play_page"]])
            for index, lab in enumerate(card["labs"]):
                lab["play"] = prompts[lab["slug"]]
                if index % publication.PLAYS_PER_PAGE == 0:
                    page = publication.play_page(pdf, card, labels, project)
                    publication.text(
                        page, (250, 804, 345, 820), str(len(pdf)), publication.SIZES["footer"], centre=True
                    )
                lab["play_page"] = len(pdf)
                bounds = publication.play_row(page, index, lab["title"], lab["meta"]["age"], lab["play"], labels)
                uri = site_url.rstrip("/") + "/" + lab["url"]
                page.insert_link({"kind": pymupdf.LINK_URI, "from": pymupdf.Rect(bounds), "uri": uri})
        pdf.set_toc(toc)
        pdf.set_metadata({"title": labels["play_title"], "author": project["credit"]})
        pdf.subset_fonts()
        pdf.save(output, garbage=4, deflate=True)


def on_env(env, *, config, files):
    """Populate localized cards after MkDocs has cleaned its output directory."""
    env.globals["analytics_id"], env.globals["goatcounter"] = ("", "") if _preview_dir else analytics_settings()
    site = Path(_preview_dir.name) if _preview_dir else Path(config.site_dir)
    images = site / "images"
    images.mkdir(parents=True, exist_ok=True)
    _labs, paths = catalogue()
    chapters = ordered_chapters(paths)
    editions = _preview_editions if _preview_dir else {}
    artwork: dict[str, dict] = {}
    for language in site_languages():
        downloads = site / "downloads" / language
        downloads.mkdir(parents=True, exist_ok=True)
        labels = read(CONTENT / "langs" / f"{language}.yaml")
        book = pdf_source(language)
        if language in editions and labels == editions[language]["labels"]:
            continue
        releases = release_links(language)
        full = None if releases else illustrated_book(language, book)
        compact = compact_book(language, full) if full else None
        books = book_downloads(language, downloads, releases, book, full, compact)
        cards = chapter_cards(site, language, chapters, paths, labels, book, full)
        for card in cards:
            for lab in card["labs"]:
                slug = lab["slug"]
                if slug not in artwork:
                    artwork[slug] = lab_art(site, lab)
                lab["art"] = artwork[slug]
        editions[language] = {"books": books, "labels": labels, "cards": cards}
    # Reload prompt text even when the preview server reuses the expensive book artwork.
    for language, edition in editions.items():
        output = site / "downloads" / language / "play.pdf"
        play_sheets(edition["cards"], language, CONTENT / "chapters", output, config.site_url)
    if _preview_dir:
        shutil.copytree(site, config.site_dir, dirs_exist_ok=True)
    env.globals.update(
        repo_counts=repository_counts(),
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
        print(f"GitHub Pages: {size:,} bytes used, {1_000_000_000 - size:,} bytes remaining")
        if size > 1_000_000_000:
            raise ValueError(f"GitHub Pages site exceeds 1 GB ({size} bytes)")
