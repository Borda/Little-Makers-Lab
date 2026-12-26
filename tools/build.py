"""Publish individual experiments, chapters and complete editions from source.

Purpose: Let editors assemble the same activity in several chapters without duplicating files.
Scope: Resolve chapter membership and translations, render both shared layouts in disposable working directories,
    typeset the learning introductions and assemble bookmarked A4 PDFs.
Usage: Use make cs, make chapter vehicles, make lab paper-bridge or make list at the repository root.
Outputs: Publish books under build/, chapters under build/chapters/ and activities under build/labs/.
    Separate editions by language and rendering mode. Keep scenes under build/models/<lab>/.
Failure: Reject unknown selections, missing translations and broken references. Surface failed lab commands and
    keep previously published PDFs when a source cannot be built.
Used by: The root Makefile. The same lab metadata drives every selection.
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass, field
from functools import cache
from hashlib import sha256
from pathlib import Path

import publication
import pymupdf
import yaml
from typeset import SIZES, age_range, typeset

ROOT = Path(__file__).resolve().parents[1]
#: Word stems that decide the picture beside a supply item.
SUPPLIES = ROOT / "content/guide/supplies.yaml"
#: Pictures of the supply lists that `tools/props.py` can also model.
PROP_PICTURES = {
    "supplies/pencil": "pencil",
    "supplies/string": "string",
    "supplies/towel": "towel",
    "actions/cut": "scissors",
    "actions/measure": "ruler",
    "actions/tape": "tape",
}
CONTENT = ROOT / "content"
LABS = CONTENT / "labs"
CHAPTERS = CONTENT / "chapters"
MODELS = ROOT / "build/models"
LANGUAGE_CODE = re.compile(r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*")
IGNORE = shutil.ignore_patterns(
    "out", "samples", "art", "generated", "__pycache__", "*.blend", "*.pdf", "*.log", "*.aux"
)


def read(path: Path) -> dict:
    """Load a single metadata or translation file with a useful missing-file error."""
    if not path.is_file():
        raise SystemExit(f"Missing source: {path.relative_to(ROOT)}")
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def artwork_tool(directory: Path, name: str) -> Path:
    """Resolve a YAML name within the owning lab’s scripts or the chapter scene directory."""
    if not isinstance(name, str) or not re.fullmatch(r"[a-z][a-z0-9-]*", name):
        raise SystemExit(f"Invalid script name in {directory}: {name}")
    path = (directory / (name.replace("-", "_") + ".py")).resolve()
    if path.parent != directory or not path.is_file():
        raise SystemExit(f"Unknown script in {directory}: {name}")
    return path


@cache
def _supply_stems() -> tuple:
    """Compile the word stems once, because every fingerprint reads them."""
    return tuple((re.compile(rf"(?<!\w)(?:{words})", re.IGNORECASE), name) for name, words in read(SUPPLIES).items())


def supply_props(source: Path) -> list[str]:
    """Name the tools of a lab's Czech supply list that the renderer can lay beside the build.

    Args:
        source: Lab directory. A directory without `langs/cs.yaml` lists nothing.

    Returns:
        Sorted names known to `tools/props.py`.

    Examples:
        >>> supply_props(ROOT / "content/labs/no-such-lab")
        []
    """
    path = source / "langs/cs.yaml"
    if not path.is_file():
        return []
    stems = _supply_stems()
    text = read(path)
    found = set()
    for entry in [*(text.get("materials") or []), *(text.get("tools") or [])]:
        # One entry may list several things. Tools reserved for the adult stay out of the child's picture.
        for words in re.split(r"[,+]| a |(?=[^\w\s()×.,/–-])", str(entry.get("item", ""))):
            matches = [(hit.start(), name, hit.group()) for stem, name in stems if (hit := stem.search(words))]
            if not matches or "dospěl" in words:
                continue
            _, name, word = min(matches, key=lambda match: match[0])
            kind = PROP_PICTURES.get(name)
            if kind and not (kind == "ruler" and not word.lower().startswith("pravít")):
                found.add(kind)
    return sorted(found)


def prepare(source: Path, folder: Path, meta: dict) -> None:
    """Isolate authored inputs and share one set of measurements between drawings and Blender."""
    shutil.copytree(source, folder, ignore=IGNORE)
    out = folder / "out"
    out.mkdir()
    dimensions = source / "dimensions.yaml"
    if dimensions.is_file():
        data = read(dimensions)
        (out / "geometry.json").write_text(json.dumps(data), encoding="utf-8")
    if "generator" in meta:
        generator = artwork_tool(source / "scripts", meta["generator"])
        subprocess.run([sys.executable, generator], cwd=folder, check=True)


def blender_executable() -> str:
    """Find the Blender installation used for rendering and cache validation."""
    blender = shutil.which("blender") or "/Applications/Blender.app/Contents/MacOS/Blender"
    if not Path(blender).is_file():
        raise SystemExit("Install Blender via make install or use VECTOR=1 for PDF builds.")
    return blender


@cache
def blender_version() -> str:
    """Identify the installed Blender build once per illustrated build."""
    return subprocess.check_output([blender_executable(), "--version"], text=True).strip()


def run_blender(folder: Path, *options: str) -> None:
    """Run the studio with isolated preferences and output files."""
    args = [blender_executable(), "--background", "--factory-startup"]
    # Concurrent authors can share CPU capacity without changing a solo render.
    threads = os.environ.get("BLENDER_THREADS")
    if threads is not None:
        if not re.fullmatch(r"[0-9]{1,4}", threads) or int(threads) > 1024:
            raise SystemExit("BLENDER_THREADS must be an integer from 0 to 1024.")
        args.extend(["--threads", threads])
    args.extend(["--python-exit-code", "1", "-P", str(ROOT / "tools/studio.py"), "--", *options])
    env = os.environ.copy()
    env.update(HOME=str(folder), BLENDER_USER_RESOURCES=str(folder / "out/blender"))
    subprocess.run(args, cwd=folder, env=env, check=True)


def build_model(source: Path, render: bool, *, preview: bool = True) -> None:
    """Check a lab’s dimensions and build the 3D scene in a clean working copy."""
    fingerprint = render_fingerprint(source) if render else None
    meta = read(source / "meta.yaml")
    model = artwork_tool(source / "scripts", meta.get("model", ""))
    if not (source / "dimensions.yaml").is_file():
        raise SystemExit(f"Missing dimensions.yaml for {source.name}.")
    target = MODELS / source.name
    target.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=target) as temp:
        folder = Path(temp) / source.name
        prepare(source, folder, meta)
        out = folder / "out"
        (out / "views.json").write_text(json.dumps(meta["views"]), encoding="utf-8")
        if kinds := supply_props(source):
            (out / "supplies.json").write_text(json.dumps(kinds), encoding="utf-8")
        options = ["--model", str(model)]
        if render:
            options.append("--render")
            if preview:
                options.append("--preview")
        run_blender(folder, *options)
        outputs = ["model.blend"]
        if render:
            outputs.append("lab.png")
            if preview:
                outputs.append("preview.png")
            for image in outputs[1:]:
                with pymupdf.open(out / image) as rendered:
                    if rendered[0].rect.is_empty:
                        raise SystemExit(f"Empty render for {source.name}.")
        for name in outputs:
            if not (out / name).stat().st_size:
                raise SystemExit(f"Empty {name} for {source.name}.")
        if render:
            # Publish the manifest last. An old preview must never certify a new lab-only render.
            if fingerprint != render_fingerprint(source):
                raise SystemExit(f"Inputs for {source.name} changed during rendering. Rebuild the lab.")
            manifest = {"inputs": fingerprint}
            for image in outputs[1:]:
                manifest[image] = sha256((out / image).read_bytes()).hexdigest()
            (out / "render.json").write_text(json.dumps(manifest), encoding="utf-8")
            outputs.append("render.json")
        for name in outputs:
            (out / name).replace(target / name)
            print((target / name).relative_to(ROOT))


def render_fingerprint(source: Path) -> str:
    """Hash the inputs that affect the scene, independent of checkout times and translations."""
    meta = read(source / "meta.yaml")
    settings = {key: meta.get(key) for key in ("model", "views", "generator", "craft")}
    digest = sha256(json.dumps([blender_version(), settings], sort_keys=True).encode())
    scripts = sorted((source / "scripts").glob("*.py"))
    inputs = [source / "dimensions.yaml", ROOT / "tools/studio.py", ROOT / "tools/staging.py", *scripts]
    code = "\n".join(script.read_text(encoding="utf-8") for script in scripts)
    for module in ("playroom", "basin", "liquids", "garden", "geometry"):
        if f"from {module} import " in code:
            inputs.append(ROOT / f"tools/{module}.py")
    if "craft" in meta:
        inputs.append(source / "drawings/craft.svg")
    if "import pymupdf" in code:
        digest.update(json.dumps(pymupdf.version).encode())
    if "drawings/cover.svg" in code:
        inputs.append(source / "drawings/cover.svg")
    if kinds := supply_props(source):
        digest.update(json.dumps(kinds).encode())
        inputs.append(ROOT / "tools/props.py")
    for path in inputs:
        digest.update(path.name.encode())
        digest.update(sha256(path.read_bytes()).digest())
    return digest.hexdigest()


def render_views(source: Path, *, preview: bool = False) -> Path:
    """Reuse verified renders even when CI restored only the PNGs and their manifest."""
    target = MODELS / source.name
    manifest = target / "render.json"
    required = ["lab.png", "preview.png"] if preview else ["lab.png"]
    if manifest.is_file():
        try:
            saved = json.loads(manifest.read_bytes())
        except (json.JSONDecodeError, UnicodeDecodeError):
            saved = None
        if (
            isinstance(saved, dict)
            and saved.get("inputs") == render_fingerprint(source)
            and all(
                (target / name).is_file() and saved.get(name) == sha256((target / name).read_bytes()).hexdigest()
                for name in required
            )
        ):
            return target
    if os.environ.get("REUSE_RENDERS") == "1":
        raise SystemExit(f"Missing or invalid render for {source.name}. Build the first language again.")
    build_model(source, render=True, preview=preview)
    return target


def reject_split_sentences(text: dict, name: str) -> None:
    """Stop when an unquoted colon turned a sentence of a list into a mapping, which would print as code."""
    for key, value in text.items():
        if key in {"materials", "tools"} or not isinstance(value, list):
            continue
        if broken := next((item for item in value if isinstance(item, dict)), None):
            raise SystemExit(f"Quote the sentence with a colon in {key} of {name}: {broken}")


def render_lab(
    source: Path, work: Path, language: str, labels: dict, project: dict, illustrated: bool, *, preview: bool = False
) -> Path:
    """Run a lab in isolation and collect only the freshly generated guide and optional template."""
    target = work / f"{source.name}.pdf"
    if target.exists():
        return target

    text = read(source / f"langs/{language}.yaml")
    title = text.get("title")
    if not isinstance(title, str) or sum(any(char.isalpha() for char in word) for word in title.split()) < 2:
        raise SystemExit(f"Use at least two words for the {language} title of {source.name}.")
    reject_split_sentences(text, f"{source.name} ({language})")
    print(f"Building {source.name} ({language})", flush=True)
    folder = work / source.name
    meta = read(source / "meta.yaml")
    if "next" in meta:
        text["next_title"] = next_title(source, meta, language)
    prepare(source, folder, meta)
    try:
        if illustrated:
            shutil.copyfile(render_views(source, preview=preview) / "lab.png", folder / "out/lab.png")
        typeset(folder, meta, text, labels, project, illustrated)
    except (KeyError, ValueError, TypeError) as error:
        raise SystemExit(f"Invalid {source.name} ({language}) data: {error}") from error
    (folder / "guide.pdf").replace(target)
    template = folder / "out/template.pdf"
    if template.exists():
        template.replace(work / f"{source.name}-template.pdf")
    return target


def next_title(source: Path, meta: dict, language: str) -> str:
    """Read the title of the lab that continues this one."""
    follow = source.parent / meta["next"]
    if follow == source or not (follow / "meta.yaml").is_file():
        raise SystemExit(f"{source.name} needs another existing lab as next: {meta['next']}")
    title: str = read(follow / f"langs/{language}.yaml")["title"]
    return title


def link_next(pdf: pymupdf.Document, labs: dict[str, Path], openings: dict[str, int], label: str) -> None:
    """Point the line about the next lab at its opening, when this publication contains it."""
    starts = sorted(set(openings.values()))
    for ref, first in openings.items():
        target = openings.get(read(labs[ref] / "meta.yaml").get("next", ""))
        if target is None:
            continue
        end = next((start for start in starts if start > first), len(pdf) + 1)
        for number in range(first - 1, end - 1):
            page = pdf[number]
            found = [box for box in page.search_for(label) if box.y0 > page.rect.height / 2]
            if found:
                publication.jump(page, (44, found[-1].y0 - 2, 551, found[-1].y1 + 2), target)
                pdf.reload_page(page)
                break
        else:
            raise ValueError(f"{ref} does not print the line about its next lab.")


def cover_labs(guides, selection) -> list[str]:
    """Choose real guides in this edition, keeping the editor's favourites first."""
    if not isinstance(selection, list) or not all(isinstance(item, str) for item in selection):
        raise ValueError("Cover selections must be a list of lab names.")
    if len(selection) > 8 or len(set(selection)) != len(selection):
        raise ValueError("Choose up to eight distinct cover labs.")
    missing = set(selection).difference(guides)
    if missing:
        raise ValueError(f"Unknown cover labs: {sorted(missing)}")
    chosen = selection.copy()
    limit = len(selection) if len(selection) >= 5 else 6
    for ref in guides:
        if len(chosen) >= limit:
            break
        if ref not in chosen:
            chosen.append(ref)
    return chosen


def cover_art(page, guides, chosen, illustrated, work, *, book=False):
    """Place the views requested when building the selected guides."""
    pictures = []
    for ref in chosen:
        source = LABS / ref if illustrated else work.resolve() / ref
        if illustrated:
            image = MODELS / ref / "preview.png"
        else:
            image = (source / read(source / "meta.yaml")["image"]).resolve()
            if not image.is_relative_to(source / "drawings") or image.suffix != ".svg" or not image.is_file():
                raise SystemExit(f"Invalid cover for {ref}.")
        pictures.append((image, *guides[ref]))
    publication.collage(page, pictures, book=book)


def lab_version(meta: dict, initial: str) -> str:
    """Resolve the printed feature and fix numbers without decimal conversion."""
    value = meta.get("version", initial)
    if not isinstance(value, str) or not re.fullmatch(r"v(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)", value):
        raise ValueError(f"Expected lab version vX.y, got {value!r}")
    return value


def validate_chapter(path: Path, labs: dict[str, tuple[str, int]], play_start: int | None = None) -> None:
    """Check that the saved chapter still links to every lab from each printed index."""
    with pymupdf.open(path) as pdf:
        toc = pdf.get_toc()
        if not toc or [(title, page) for level, title, page in toc if level == 2] != list(labs.values()):
            raise ValueError(f"{path.name}: lab bookmarks differ from the chapter manifest.")
        contents = toc[-1][2]
        targets = {page: title for title, page in labs.values()}
        if toc[-1][0] != 1 or not targets or not 2 < min(targets) <= max(targets) < contents <= len(pdf):
            raise ValueError(f"{path.name}: invalid contents or lab destination.")
        indexes = {"map": range(1, 2), "contents": range(contents - 1, len(pdf))}
        if play_start is not None:
            indexes["play"] = range(play_start - 1, min(targets) - 1)
            if not any(link.get("page") == play_start - 1 and link["from"].y0 < 100 for link in pdf[1].get_links()):
                raise ValueError(f"{path.name}: chapter map missing link to play sheets.")
        for label, pages in indexes.items():
            # Footer arrows can reach a neighbouring lab even when its card or contents entry is missing.
            linked = set()
            for index in pages:
                page = pdf[index]
                # Expand font ligatures and ignore line wrapping when matching a card to its bookmark.
                text = page.get_textpage(flags=0)
                for link in page.get_links():
                    if link["kind"] != pymupdf.LINK_GOTO or link["from"].y0 >= 800:
                        continue
                    target = link["page"] + 1
                    if label == "map" and target == play_start and link["from"].y0 < 100:
                        continue
                    if label == "contents" and target == 1:
                        continue
                    caption = page.get_textbox(link["from"], textpage=text)
                    if target not in targets or "".join(targets[target].split()) not in "".join(caption.split()):
                        raise ValueError(f"{path.name}: {label} label does not match page {target}.")
                    linked.add(target)
            if missing := targets.keys() - linked:
                raise ValueError(f"{path.name}: {label} missing links to pages {sorted(missing)}.")


def catalogue() -> tuple[dict[str, Path], dict[str, Path]]:
    """Validate all Make selectors before listing, fingerprinting or building content."""
    labs = {p.parent.name: p.parent for p in LABS.glob("*/meta.yaml")}
    chapters = {p.parent.name: p for p in CHAPTERS.glob("*/chapter.yaml")}
    reserved = {
        "install",
        "docs",
        "docs-serve",
        "lint",
        "test",
        "cs",
        "en",
        "book",
        "chapter",
        "lab",
        "list",
        "fingerprint",
        "model",
        "render",
        "illustrated",
        "translation",
    }
    for slug in labs.keys() | chapters.keys():
        if not re.fullmatch("[a-z][a-z0-9-]*", slug) or slug in reserved:
            raise SystemExit(f"Invalid or reserved name: {slug}")
    for slug in labs:
        if not re.fullmatch(r"[a-z][a-z0-9]*(?:-[a-z][a-z0-9]*)+", slug):
            raise SystemExit(f"Use at least two hyphen-separated English words for the lab name: {slug}")
        if slug.startswith("chapter-") or slug.endswith("-template"):
            raise SystemExit(f"Lab name conflicts with generated file names: {slug}")
    return labs, chapters


def languages() -> list[str]:
    """Return the reviewed catalogue of published languages in its declared order."""
    manifest = CONTENT / "langs/editions.txt"
    if not manifest.is_file():
        raise SystemExit(f"Missing language list: {manifest}")
    codes = manifest.read_text(encoding="utf-8").splitlines()
    if not codes or codes[0] != "cs":
        raise SystemExit(f"{manifest} must start with cs.")
    seen = set()
    for code in codes:
        if not LANGUAGE_CODE.fullmatch(code):
            raise SystemExit(f"Invalid language code: {code} in {manifest}")
        if code in seen:
            raise SystemExit(f"Duplicate language code: {code} in {manifest}")
        seen.add(code)
    return codes


def _scaffold_translation(language: str) -> None:
    """Create missing Czech starting points for a draft translation."""
    labs, chapters = catalogue()
    sources = (
        CONTENT / "langs/cs.yaml",
        CONTENT / "guide/langs/cs.md",
        *(manifest.parent / "langs/cs.yaml" for manifest in sorted(chapters.values())),
        *(manifest.parent / "langs/play.cs.yaml" for manifest in sorted(chapters.values())),
        *(lab / "langs/cs.yaml" for lab in sorted(labs.values())),
    )
    created = 0
    for source in sources:
        target = source.with_name(source.name.replace("cs.", f"{language}."))
        original = source.read_bytes()
        # Exclusive creation preserves drafts even if a second invocation reaches the same file first.
        try:
            with target.open("xb") as draft:
                draft.write(original)
        except FileExistsError:
            continue
        created += 1
    print(f"Created {created} translation files for {language}. Review their Czech text before publication.")


def ordered_chapters(chapters: dict[str, Path], name: str | None = None) -> list[tuple[str, dict]]:
    """Use the same publication order for automation and printed editions."""
    selected = [(slug, read(path)) for slug, path in chapters.items() if not name or slug == name]
    if not selected:
        raise SystemExit("No chapters found.")
    numbers = [chapter["number"] for _, chapter in selected]
    if any(type(n) is not int or n < 1 for n in numbers) or len(set(numbers)) != len(numbers):
        raise SystemExit("Each chapter needs a unique positive integer number.")
    selected.sort(key=lambda pair: pair[1]["number"])
    return selected


def first_play_sheet(section: pymupdf.Document) -> int | None:
    """Return the page number of the first play sheet, which the head of the chapter map links to."""
    pages = [link["page"] + 1 for link in section[1].get_links() if link.get("page", -1) >= 0 and link["from"].y0 < 100]
    return pages[0] if pages else None


def part_bookmarks(section: pymupdf.Document, title: str, labs: list[str]) -> list[list]:
    """Reject standalone exports, wrong translations and reordered chapters before merging."""
    toc = section.get_toc()
    headings = [(level, name) for level, name, _ in toc if level <= 2]
    if headings != [(1, title), *((2, lab) for lab in labs)] or toc[0][2] != 1:
        raise ValueError(f"{section.name}: unexpected chapter or lab bookmarks")
    # An older part can match every title while lacking the pages used to locate the last reading.
    openings = [page for level, _, page in toc if level == 2]
    first = first_play_sheet(section)
    if first is None or not 4 <= first < openings[0]:
        raise ValueError(f"{section.name}: rebuild the chapter with its play sheets")
    return toc


@dataclass(frozen=True)
class _Edition:
    """Hold the selection and shared settings of one chapter or book build."""

    scope: str
    language: str
    work: Path
    illustrated: bool
    labs: dict[str, Path]
    project: dict
    labels: dict
    parts: Path | None
    chapter_covers: dict[str, list[str]]
    book_cover: list[str]
    previews: set[str]


@dataclass
class _Book:
    """Collect merged sections with their bookmarks, lab destinations and lab metadata."""

    pdf: pymupdf.Document
    cards: list[tuple] = field(default_factory=list)
    bookmarks: list[list] = field(default_factory=list)
    ages: dict[str, range] = field(default_factory=dict)
    versions: dict[str, str] = field(default_factory=dict)
    destinations: dict[str, tuple[str, int]] = field(default_factory=dict)
    related: list[tuple[int, str]] = field(default_factory=list)

    def append_section(
        self, section: pymupdf.Document, toc: list[list], chapter: dict, drawing: Path, chapter_ages: list[range]
    ) -> None:
        """Rebase local destinations identically for live and previously typeset sections."""
        offset = len(self.pdf)
        openings = [(title, page + offset) for level, title, page in toc if level == 2]
        for ref, destination in zip(chapter["labs"], openings, strict=True):
            self.destinations.setdefault(ref, destination)
        if "related_lab" in chapter:
            # Both live chapters and prebuilt parts place the play sheets after the last reading.
            first = first_play_sheet(section)
            if first is None:
                raise ValueError(f"{toc[0][1]}: chapter map missing link to play sheets.")
            self.related.append((offset + first - 2, chapter["related_lab"]))
        self.cards.append((chapter["number"], toc[0][1], offset + 1, drawing, chapter_ages))
        self.bookmarks.extend([level, title, page + offset] for level, title, page in toc)
        self.pdf.insert_pdf(section)


def _chapter_labs(edition: _Edition, book: _Book, slug: str, chapter: dict) -> list[str]:
    """Check the chapter's lab list and read the ages and version of each lab on first use."""
    refs = chapter["labs"]
    if not isinstance(refs, list) or not refs or len(set(refs)) != len(refs):
        raise SystemExit(f"{slug} needs a nonempty list of distinct labs.")
    for ref in refs:
        if ref not in edition.labs:
            raise SystemExit(f"Unknown lab in {slug}: {ref}")
        if ref not in book.ages:
            try:
                meta = read(edition.labs[ref] / "meta.yaml")
                book.ages[ref] = age_range(meta.get("age"))
                book.versions[ref] = lab_version(meta, edition.project["initial_lab_version"])
            except ValueError as error:
                raise SystemExit(f"Invalid metadata in {ref}: {error}") from error
    return refs


def _insert_labs(
    edition: _Edition, book: _Book, section: pymupdf.Document, chapter: dict, copy: dict
) -> tuple[list[list], dict[str, tuple[str, int]], dict[str, int]]:
    """Append each lab guide to the chapter with headers linking back to the chapter map."""
    labels = edition.labels
    local_labs = {}
    last_pages = {}
    toc = [[1, copy["title"], 1]]
    for ref in chapter["labs"]:
        guide_path = render_lab(
            edition.labs[ref],
            edition.work,
            edition.language,
            labels,
            edition.project,
            edition.illustrated,
            preview=ref in edition.previews,
        )
        title = read(edition.labs[ref] / f"langs/{edition.language}.yaml")["title"]
        offset = len(section)
        toc.append([2, title, offset + 1])
        local_labs[ref] = (title, offset + 1)
        with pymupdf.open(guide_path) as guide:
            toc.extend([3, name, offset + page] for _, name, page in guide.get_toc()[1:])
            section.insert_pdf(guide)
        last_pages[ref] = len(section) - 1
        chapter_label = f"{labels['chapter']} {chapter['number']:02}  /  {copy['title']}"
        for page_index in range(offset, len(section)):
            publication.lab_header(
                section[page_index],
                chapter_label,
                title,
                offset + 1,
                version=book.versions[ref],
                in_chapter=True,
            )
    return toc, local_labs, last_pages


def _map_tiles(
    work: Path,
    section: pymupdf.Document,
    local_labs: dict[str, tuple[str, int]],
    last_pages: dict[str, int],
    cases: list,
) -> list[tuple]:
    """Describe each local lab for the chapter map and queue a link from each conversion to its base."""
    tiles = []
    for ref, (title, destination) in local_labs.items():
        source = work.resolve() / ref
        meta = read(source / "meta.yaml")
        if "reuse" in meta:
            reused = meta["reuse"]
            if reused == ref or reused not in local_labs:
                raise ValueError(f"{ref} needs a different lab in this chapter to reuse.")
            source_title, _ = local_labs[reused]
            # An optional printable net follows the conversion instructions.
            page_index = last_pages[ref] - int("craft" in meta)
            (bounds,) = section[page_index].search_for(source_title)
            cases.append((page_index, bounds, reused))
        drawing = (source / meta["image"]).resolve()
        if not drawing.is_relative_to(source / "drawings") or drawing.suffix != ".svg":
            raise ValueError(f"Invalid map image for {ref}.")
        tiles.append((meta, title, destination, drawing, source / "out/difficulty.pdf"))
    return tiles


def _link_cases(section: pymupdf.Document, cases: list, local_labs: dict[str, tuple[str, int]]) -> None:
    """Point each linked reading case and conversion at the local opening of its lab."""
    # Resolve cases against this chapter before copying it into the book. A repeated
    # lab must open at its local occurrence in both the book and standalone export.
    for page_index, bounds, ref in cases:
        _, destination = local_labs[ref]
        page = section[page_index]
        publication.jump(page, bounds, destination)
        # insert_pdf reads the cached link list while this page is still referenced.
        # Reload after adding the link so the book includes the last case as well.
        section.reload_page(page)


def play_prompts(source: Path, refs: list[str]) -> dict:
    """Reject missing activities and empty play prompts before printing or publishing online."""
    prompts = read(source)
    if not isinstance(prompts, dict) or set(prompts) != set(refs):
        raise ValueError(f"{source}: expected exactly one pair of prompts per chapter lab")
    for ref, pair in prompts.items():
        if (
            not isinstance(pair, dict)
            or set(pair) != {"family", "discovery"}
            or not all(isinstance(value, str) and value.strip() for value in pair.values())
        ):
            raise ValueError(f"{source}: missing family or discovery prompt for {ref}")
    return prompts


def _add_chapter(edition: _Edition, book: _Book, slug: str, chapter: dict) -> None:
    """Typeset one chapter, then merge it into the book, export it on its own or both."""
    refs = _chapter_labs(edition, book, slug, chapter)
    labels, project, parts = edition.labels, edition.project, edition.parts
    copy = read(CHAPTERS / slug / f"langs/{edition.language}.yaml")
    chapter_ages = [book.ages[r] for r in refs]
    if parts and edition.scope == "illustrated":
        # These sections carry all internal links, but no standalone folios or contents.
        with pymupdf.open(parts / f"{slug}-{edition.language}.pdf") as section:
            titles = [read(edition.labs[ref] / f"langs/{edition.language}.yaml")["title"] for ref in refs]
            toc = part_bookmarks(section, copy["title"], titles)
            book.append_section(section, toc, chapter, parts / f"{slug}.svg", chapter_ages)
        return
    with pymupdf.open() as section:
        front = section.new_page(width=publication.A4[0], height=publication.A4[1])
        publication.cover(front, project, labels, chapter_ages, (chapter["number"], copy))
        section.new_page(width=publication.A4[0], height=publication.A4[1])
        cases = publication.introduction(section, chapter, copy, labels, project, CHAPTERS / slug / "drawings")
        prompts = play_prompts(CHAPTERS / slug / f"langs/play.{edition.language}.yaml", refs)
        play_start = len(section) + 1
        places = publication.play_rows([prompts[ref] for ref in refs])
        for place in places:
            if place.row == 0:
                card = {"number": chapter["number"], "title": copy["title"]}
                publication.play_page(section, card, labels, project, place)
        toc, local_labs, last_pages = _insert_labs(edition, book, section, chapter, copy)
        for place, (ref, (title, destination)) in zip(places, local_labs.items(), strict=True):
            # A live Page retains its old links during insert_pdf, losing the final sheet's rows.
            sheet = play_start - 1 + place.sheet
            ages = book.ages[ref]
            age = f"{ages.start}–{ages.stop - 1}"
            source = edition.work / ref
            art = publication.map_art(source / read(source / "meta.yaml")["image"])
            bounds = publication.play_row(section[sheet], place, title, age, prompts[ref], labels, art)
            publication.jump(section[sheet], bounds, destination)
        cover_art(section[0], local_labs, edition.chapter_covers[slug], edition.illustrated, edition.work)
        tiles = _map_tiles(edition.work, section, local_labs, last_pages, cases)
        publication.chapter_map(section[1], copy["title"], tiles, labels, project, play_start)
        _link_cases(section, cases, local_labs)
        if edition.scope == "chapter":
            openings = {ref: page for ref, (_, page) in local_labs.items()}
            link_next(section, edition.labs, openings, labels["next_label"])
        if parts:
            # Save lossless book inputs before compressing the standalone chapter.
            # Both book downloads need the original renders to avoid a second JPEG pass.
            parts.mkdir(parents=True, exist_ok=True)
            section.set_toc(toc)
            section.save(parts / f"{slug}-{edition.language}.pdf", garbage=4, deflate=True)
            section.rewrite_images(quality=90)
            if os.environ.get("REUSE_RENDERS") != "1":
                shutil.copyfile(tiles[0][3], parts / f"{slug}.svg")
                for ref in set(edition.book_cover).intersection(refs):
                    shutil.copyfile(MODELS / ref / "preview.png", parts / f"{ref}.png")
        if edition.scope != "chapter":
            # Saving compares every pair of objects. Merge repeated icons and fonts here, while the chapter is small.
            with pymupdf.open(stream=section.tobytes(garbage=4, deflate=True)) as compact:
                book.append_section(compact, toc, chapter, tiles[0][3], chapter_ages)
        if edition.scope != "illustrated":
            publication.finish(section, toc, project, labels)
            chapter_pdf = edition.work / f"chapter-{slug}.pdf"
            section.save(chapter_pdf, garbage=4, deflate=True)
            validate_chapter(chapter_pdf, local_labs, play_start)


def _finish_book(edition: _Edition, book: _Book) -> None:
    """Fill the book cover and map, link related labs, append the contents and save the book."""
    pdf, labels, project, parts = book.pdf, edition.labels, edition.project, edition.parts
    publication.cover(pdf[0], project, labels, list(book.ages.values()))
    if parts:
        publication.collage(
            pdf[0], [(parts / f"{ref}.png", *book.destinations[ref]) for ref in edition.book_cover], book=True
        )
    else:
        cover_art(pdf[0], book.destinations, edition.book_cover, edition.illustrated, edition.work, book=True)
    publication.book_map(pdf[1], book.cards, labels, project)
    publication.opening(pdf, 2, labels["opening"], project)
    for page_index, target in book.related:
        if target in book.destinations:
            title, page_number = book.destinations[target]
            bounds = (44, 756, 550, 793)
            publication.text(
                pdf[page_index],
                bounds,
                labels["related"] + "   →   " + title,
                SIZES["prompt"],
                publication.TEAL,
            )
            publication.jump(pdf[page_index], bounds, page_number)
    link_next(pdf, edition.labs, {ref: page for ref, (_, page) in book.destinations.items()}, labels["next_label"])
    publication.finish(pdf, book.bookmarks, project, labels)
    pdf.save(edition.work / "book.pdf", garbage=4, deflate=True)


def build(scope: str, name: str | None, language: str, work: Path, illustrated: bool) -> None:
    """Follow explicit chapter order and reuse a lab PDF when several chapters reference it."""
    labs, chapters = catalogue()
    if scope in {"model", "render"}:
        if name not in labs:
            raise SystemExit(f"Unknown lab: {name}. Run make list.")
        build_model(labs[name], render=scope == "render")
        return
    project = read(CONTENT / "project.yaml")
    labels = read(CONTENT / f"langs/{language}.yaml")
    project["name"] = labels["book_name"]
    if scope == "lab":
        if name not in labs:
            raise SystemExit(f"Unknown lab: {name}. Run make list.")
        render_lab(labs[name], work, language, labels, project, illustrated)
        return
    if scope == "chapter" and name not in chapters:
        raise SystemExit(f"Unknown chapter: {name}. Run make list.")

    parts = Path(os.environ["BOOK_PARTS"]) if os.environ.get("BOOK_PARTS") else None
    if parts and (not illustrated or scope not in {"chapter", "illustrated"}):
        raise SystemExit("BOOK_PARTS requires an illustrated chapter or book-only build.")
    selected = ordered_chapters(chapters, name)
    chapter_covers = {slug: cover_labs(ch["labs"], ch.get("cover", [])) for slug, ch in selected}
    book_cover = []
    if scope != "chapter" or parts:
        # A book cover can feature a lab that is absent from the chapter collage.
        all_chapters = ordered_chapters(chapters) if scope == "chapter" else selected
        ordered = dict.fromkeys(ref for _, chapter in all_chapters for ref in chapter["labs"])
        book_cover = cover_labs(ordered, project.get("cover", []))
    # A lab may appear in several chapters, but its guide is assembled only on first use.
    previews = set(book_cover).union(*chapter_covers.values())
    edition = _Edition(
        scope=scope,
        language=language,
        work=work,
        illustrated=illustrated,
        labs=labs,
        project=project,
        labels=labels,
        parts=parts,
        chapter_covers=chapter_covers,
        book_cover=book_cover,
        previews=previews,
    )
    with pymupdf.open() as pdf:
        book = _Book(pdf)
        if scope != "chapter":
            # Reserve the cover, the map and the opening, so every chapter lands on its final page.
            for _ in range(2 + publication.OPENING_PAGES):
                pdf.new_page(width=publication.A4[0], height=publication.A4[1])
        for slug, chapter in selected:
            _add_chapter(edition, book, slug, chapter)
        if scope != "chapter":
            _finish_book(edition, book)


def _check_arguments(parser: argparse.ArgumentParser, args: argparse.Namespace) -> None:
    """Reject option combinations that Make cannot publish before reading any content."""
    if args.json and args.scope != "list":
        parser.error("--json requires list.")
    if args.vector and args.scope in {"render", "model", "illustrated"}:
        parser.error("Choose a book, chapter or lab for a vector edition.")
    if args.pages and (args.scope != "lab" or not re.fullmatch(r"[1-9][0-9]{0,3}(-[1-9][0-9]{0,3})?", args.pages)):
        parser.error("Use PAGES=2 or PAGES=2-4 with a lab.")
    if not LANGUAGE_CODE.fullmatch(args.language):
        parser.error("Expected a language code such as cs or en.")
    if (args.scope in {"chapter", "lab", "model", "render", "fingerprint"}) != bool(args.name):
        parser.error("Specify one name for chapter, lab, model, render or fingerprint.")


def _list_contents(as_json: bool) -> None:
    """Print chapters and labs for editors, or languages and ordered chapters for automation."""
    labs, chapters = catalogue()
    if as_json:
        contents = {slug: chapter["labs"] for slug, chapter in ordered_chapters(chapters)}
        print(json.dumps({"languages": languages(), "chapters": contents}))
    else:
        for slug, path in sorted(chapters.items()):
            print(f"{slug} -> {', '.join(read(path)['labs'])}")
        print("Labs:", ", ".join(sorted(labs)))


def _print_fingerprint(parser: argparse.ArgumentParser, name: str) -> None:
    """Hash a chapter manifest together with the render inputs of its labs in chapter order."""
    labs, chapters = catalogue()
    if name not in chapters:
        parser.error(f"Unknown chapter: {name}. Run make list.")
    manifest = chapters[name]
    digest = sha256(manifest.read_bytes())
    for slug in read(manifest)["labs"]:
        if slug not in labs:
            parser.error(f"Unknown lab in {name}: {slug}")
        digest.update(render_fingerprint(labs[slug]).encode())
    print(digest.hexdigest())


def _export_names(
    pdf: pymupdf.Document, path: Path, args: argparse.Namespace, labels: dict, project: dict, book_name: str
) -> list[str]:
    """Name an exported PDF after its book, chapter or lab and add headers to loose lab pages."""
    names = [book_name]
    if path.stem.startswith("chapter-"):
        names.append(pdf.get_toc()[0][1])
    elif path.stem != "book":
        # A loose PDF can belong to several chapters. Give it a neutral heading.
        ref = path.stem.removesuffix("-template")
        title = read(LABS / ref / f"langs/{args.language}.yaml")["title"]
        names.append(title)
        if path.stem.endswith("-template"):
            names.append(labels["sheet_link"])
        elif args.pages:
            names.append(f"{labels['pages_abbr']} {args.pages.replace('-', '–')}")
        version = lab_version(read(LABS / ref / "meta.yaml"), project["initial_lab_version"])
        for page in pdf:
            publication.lab_header(page, book_name, title, 1, version=version, in_chapter=False)
    return names


def _check_images(pdf: pymupdf.Document, path: Path, vector: bool) -> None:
    """Allow renders only on the opening pages of the illustrated edition."""
    openings: dict[int, int] = {}
    if not vector and not path.stem.endswith("-template"):
        if path.stem == "book" or path.stem.startswith("chapter-"):
            # The last bookmark opens the printed contents. Guide subsections stay vector-only.
            openings = {index - 1: level for level, _, index in pdf.get_toc()[:-1] if level <= 2}
            if path.stem == "book":
                openings[0] = 1
        else:
            openings = {0: 2}
    for page in pdf:
        images = page.get_image_info()
        if page.number in openings:
            expected = 1
            if openings[page.number] == 1:
                # Each card has one local link. Footer navigation sits below the collage.
                expected = sum(link["kind"] == pymupdf.LINK_GOTO and link["from"].y0 < 560 for link in page.get_links())
            if not 1 <= expected <= 8 or len(images) != expected:
                raise SystemExit(f"Unexpected image count on opening page {page.number + 1}.")
        elif images:
            raise SystemExit(f"Bitmap in {path.name}, page {page.number + 1}. Use vector artwork.")


def _label_export(
    path: Path, args: argparse.Namespace, labels: dict, project: dict, book_name: str, edition_name: str
) -> None:
    """Title and credit one exported PDF, then check its page size and bitmaps."""
    with pymupdf.open(path) as pdf:
        names = _export_names(pdf, path, args, labels, project, book_name)
        pdf.set_metadata(
            {
                **pdf.metadata,
                "title": " · ".join([*names, edition_name]),
                "author": project["credit"],
                "subject": f"{labels['slogan']} · {project['license']} · {project['license_url']}",
                "keywords": ", ".join([labels["workshop"], *names, edition_name]),
            }
        )
        pdf.saveIncr()
        if not len(pdf) or any(abs(p.rect.width - 595.276) > 0.5 or abs(p.rect.height - 841.89) > 0.5 for p in pdf):
            raise SystemExit(f"Expected A4 pages in {path.name}.")
        _check_images(pdf, path, args.vector)


def _extract_pages(parser: argparse.ArgumentParser, args: argparse.Namespace, work: Path) -> Path:
    """Save the requested lab pages as a separate PDF with the guide's metadata."""
    start, _, end = args.pages.partition("-")
    first, last = int(start), int(end or start)
    with pymupdf.open(work / f"{args.name}.pdf") as guide, pymupdf.open() as part:
        if not first <= last <= len(guide):
            parser.error(f"Choose pages between 1 and {len(guide)} in order.")
        part.insert_pdf(guide, from_page=first - 1, to_page=last - 1)
        part.set_metadata(guide.metadata)
        name = f"{args.name}-{args.pages}.pdf"
        part.save(work / name, garbage=4, deflate=True)
        return work / name


def _publish(files: list[Path], output: Path, edition: Path, args: argparse.Namespace) -> None:
    """Move each validated PDF to the book, chapter or lab folder of its edition."""
    for path in files:
        if path.name == "book.pdf":
            folder = output / edition
        elif args.scope == "illustrated":
            continue
        elif path.stem.startswith("chapter-"):
            folder = output / "chapters" / edition
        else:
            folder = output / "labs" / edition
            if args.pages:
                folder /= "parts"
        folder.mkdir(parents=True, exist_ok=True)
        published = path.replace(folder / path.name)
        print(published.relative_to(ROOT))


def _build_edition(parser: argparse.ArgumentParser, args: argparse.Namespace) -> None:
    """Build the selection in a scratch folder, check every PDF and publish the batch."""
    output = ROOT / "build"
    edition = Path(args.language)
    if args.vector:
        edition = "vector" / edition
    elif args.scope == "illustrated":
        edition = "illustrated" / edition
    output.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output) as temp:
        work = Path(temp)
        build(args.scope, args.name, args.language, work, not args.vector)
        files = sorted(work.glob("*.pdf"))
        if not files:
            return
        labels = read(CONTENT / f"langs/{args.language}.yaml")
        project = read(CONTENT / "project.yaml")
        book_name = labels["book_name"]
        edition_name = labels["vector_edition" if args.vector else "illustrated_edition"]
        for path in files:
            _label_export(path, args, labels, project, book_name, edition_name)
        if args.pages:
            files = [_extract_pages(parser, args, work)]
        # A book or chapter produces a mixed batch. Keep staging flat until every PDF passes validation.
        _publish(files, output, edition, args)


def main() -> None:
    """Validate a Make selection, then list, scaffold or build its content."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "scope",
        choices=("book", "chapter", "lab", "list", "model", "render", "illustrated", "fingerprint", "translation"),
    )
    parser.add_argument("name", nargs="?")
    parser.add_argument("--language", default="cs")
    parser.add_argument("--pages", help="Export one lab page or a range, e.g. 2-4.")
    parser.add_argument("--vector", action="store_true", help="Use SVG covers and skip Blender.")
    parser.add_argument("--json", action="store_true", help="List languages and ordered chapter contents as JSON.")
    args = parser.parse_args()
    _check_arguments(parser, args)
    if args.scope == "translation":
        if args.language == "cs":
            parser.error("Set LANG_CODE to a translation language, such as de.")
        _scaffold_translation(args.language)
        return
    if args.scope == "list":
        _list_contents(args.json)
        return
    if args.scope == "fingerprint":
        _print_fingerprint(parser, args.name)
        return
    _build_edition(parser, args)


if __name__ == "__main__":
    main()
