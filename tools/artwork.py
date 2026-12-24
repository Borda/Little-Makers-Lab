"""Keep hands, tools, number labels and age claims consistent across every activity.

Purpose: Let editors place one shared drawing of each hand and tool, and catch pictures or claims that break the rules.
Scope: Refresh shared symbols inside lab drawings and count rule violations in the Czech sources and drawings.
    The checks compare files with the written rules. They cannot judge whether a drawing looks right to a child.
    A hand in a wood or brown tone passes, and so does small print outside the card pictures. Look at every page.
Usage: Run python tools/artwork.py sync [lab ...] after editing a shared symbol or placing one in a drawing.
    Run python tools/artwork.py check [lab ...] to list each violation.
Outputs: Update tagged groups in drawings or print violations.
Failure: Reject unknown symbols and edited or stretched copies. Exit with an error when a lab has a fault.
Used by: Editors, and tools/_tests/test_artwork.py during make test.
"""

import argparse
import colorsys
import math
import re
import sys
import xml.etree.ElementTree as ET
from collections.abc import Callable, Iterator
from functools import cache
from pathlib import Path

import pymupdf
import yaml

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content"
LABS = CONTENT / "labs"
GUIDE = CONTENT / "guide"
SVG = "{http://www.w3.org/2000/svg}"

# The first tone belongs to the shared hands. The others come from older improvised hands.
SKIN_TONES = frozenset(
    [
        "F2C09A",
        "F4C9A6",
        "F3BE98",
        "F5CBAE",
        "F1BC94",
        "F3BB89",
        "F3C3A6",
        "F1B794",
        "F0C3A4",
        "F3B99A",
        "F3BF9E",
        "F3BD9E",
        "EFA976",
        "F2B98C",
        "D79976",
        "E9A68A",
    ]
)
BADGE_RADIUS = 19
# Each tool with the Czech words that need it and the words that name it, or a stand-in, among the supplies.
TOOL_WORDS = {
    "a pencil": (r"\b(?:tužkou|nakresli|obkresli|obtáhni|zapiš|zakresli|napiš)", r"tuž|pastel|fix|vosk|kříd|štět|pero"),
    "scissors": (r"\b(?:nůžkami|vystřihni|nastřihni|ustřihni|odstřihni|rozstřihni|stříhej)", r"nůž"),
}
SYMBOL = re.compile(r'(<g data-symbol="([a-z0-9/-]+)"[^>]*>).*?(<!-- end \2 -->)(?=\s*</g>)', re.DOTALL)
UNIT = r"(?:[mcdk]?m[²³]?|km/h|m/s|ml|dl|l|g|kg|N|V|A|W|k?Hz|dB|lx|s|min|h|°C|°|h?Pa|%)"
NUMBER = r"[−+±≈≤≥<>~]?\s?\d+(?:[\u00a0\u202f ]\d{3})*(?:[,.]\d+)?"
QUANTITY = rf"{NUMBER}(?:\s?[×–/]\s?{NUMBER})*\s?{UNIT}"
MEASURE = re.compile(rf"(?:Ø\s?)?{QUANTITY}(?:\s?×?\s?{QUANTITY})*(?:\s?\?)?")
# “2 lžíce škrobu” shows starch, so skip the measure before looking for the item.
PORTION = re.compile(
    r"^\s*[\d½¼¾][\d½¼¾,.\s]*(?:lžíc|lžic|lžič|hrnk\w* led|kap|špet|zrn|kous|kus)\w*(?=\s\w{3})", re.IGNORECASE
)
# A duration or temperature has no edge to point at. A length does.
LENGTH = re.compile(r"\d\s?[mcdk]?m(?:\s?\?)?$")
COUNT = re.compile(r"\d+(?:–\d+)?\s?×|×\s?\d+")
DASHES = re.compile(r"stroke-dasharray\s*[=:]\s*(?!\s*[\"']?none)")
# The family allows an adult to do a tenth to a fifth of the work.
ADULT_SHARE = 0.2
SHEET_SHARE = 0.85
LABEL_ROLES = ("measure", "count", "reading", "part")
# Printed width in points of each picture slot on the 178 mm wide card, from templates/card.tex and construction.tex.
LINE_WIDTH = 178 * 72 / 25.4
SLOTS = (("walkthrough", 0.428), ("build-", 0.49))
MIN_LABEL_PT = 13

GRIP = re.compile(
    r'<g data-symbol="hands/grip" transform="([^"]*)">.*?<!-- end hands/grip -->\s*</g>(.*?)'
    r'<g data-symbol="hands/grip-fingers" transform="\1">',
    re.DOTALL,
)
# These hands have a layer behind the held thing and a layer in front of it, both at one place.
LAYERED = {"hands/grab": "hands/grab-front", "hands/write": "hands/write-front", "hands/edge": "hands/edge-front"}
# The tip of each writing tool, from the point that its symbol is placed by.
TIPS = {
    "supplies/pencil": (0, 0),
    "scene/pencil-red": (0, 0),
    "scene/pencil-blue": (0, 0),
    "scene/paintbrush": (0, 0),
    "supplies/pen": (-27, 26),
    "supplies/crayon": (-26, 25),
    "supplies/paintbrush": (-28, 27),
}
# A pinch this near to the tip holds the tool, in units of the hand drawing.
PEN_REACH = 45
# The closed fingers reach round a handle or a thin tube of this width, in units of the hand drawing.
FIST_WIDTH = 31


def read(path: Path) -> dict:
    """Read one content file."""
    data: dict = yaml.safe_load(path.read_text(encoding="utf-8"))
    return data


def _step(number: str) -> str:
    """Draw the one step mark used in every picture sequence."""
    return (
        '<circle r="19" fill="#153449"/>'
        '<text y="10" text-anchor="middle" fill="#FFFFFF" font-family="Noto Sans, sans-serif" font-weight="bold" '
        f'font-size="29">{number}</text>'
    )


@cache
def symbol(name: str) -> str:
    """Return a shared drawing with its contact point moved to the origin."""
    kind, _, key = name.partition("/")
    if kind == "step" and re.fullmatch(r"[1-9]", key):
        return _step(key)
    path = GUIDE / f"{name}.svg"
    if not path.resolve().is_relative_to(GUIDE) or not path.is_file():
        raise ValueError(f"Unknown shared symbol: {name}")
    source = path.read_text(encoding="utf-8")
    opening, body = re.search(r"<svg\b([^>]*)>(.*)</svg>", source, re.DOTALL).groups()  # type: ignore[union-attr]
    body = re.sub(r"\s*<title>.*?</title>", "", body, flags=re.DOTALL)
    anchor = re.search(r'data-anchor="([\d.]+) ([\d.]+)"', opening)
    x, y = map(float, anchor.groups()) if anchor else (32, 32)
    style = "".join(re.findall(r"\s(?:fill|stroke|stroke-[a-z]+)=\"[^\"]*\"", opening))
    lines = "\n".join(line.strip() for line in body.strip().splitlines())
    return f'<g transform="translate({-x:g} {-y:g})"{style}>\n{lines}\n</g>'


def synced(source: str) -> str:
    """Replace the content of every tagged group with the current shared drawing."""
    placed = [element for element in ET.fromstring(source).iter() if "data-symbol" in element.attrib]
    if len(placed) != len(SYMBOL.findall(source)):
        raise ValueError('Open each shared symbol with <g data-symbol="…" and end the group with its end comment.')
    for element in placed:
        scale = re.search(r"scale\(\s*([-.\d]+)[\s,]+([-.\d]+)\s*\)", element.get("transform", ""))
        if "matrix" in element.get("transform", "") or scale and abs(float(scale[1])) != abs(float(scale[2])):
            raise ValueError(f"Keep the proportions of {element.get('data-symbol')}.")
    return SYMBOL.sub(lambda match: f"{match[1]}\n{symbol(match[2])}\n{match[3]}", source)


def drawings(slug: str) -> list[Path]:
    """List the editable drawings of one lab, leaving out generated files."""
    return sorted((LABS / slug / "drawings").glob("*.svg"))


def _elements(root: ET.Element) -> Iterator[tuple[ET.Element, list[ET.Element]]]:
    """Walk a drawing with the chain of parents, skipping the content of shared symbols."""
    stack: list[tuple[ET.Element, list[ET.Element]]] = [(root, [])]
    while stack:
        element, parents = stack.pop()
        yield element, parents
        if "data-symbol" not in element.attrib:
            stack.extend((child, [*parents, element]) for child in reversed(element))


def _looks_like_hand(element: ET.Element) -> bool:
    """Spot a reserved tone in any paint, or a skin-coloured outline with enough curves to be fingers."""
    paints = f"{element.get('fill')} {element.get('stroke')} {element.get('style')}"
    if SKIN_TONES & {tone.upper() for tone in re.findall(r"#([0-9A-Fa-f]{6})\b", paints)}:
        return True
    value = element.get("fill", "")
    if not re.fullmatch(r"#[0-9A-Fa-f]{6}", value):
        return False
    red, green, blue = (channel / 255 for channel in bytes.fromhex(value[1:]))
    hue, light, saturation = colorsys.rgb_to_hls(red, green, blue)
    curves = len(re.findall("[QqCcAaSsTt]", element.get("d", "")))
    return 15 <= hue * 360 <= 32 and 0.7 <= light <= 0.88 and saturation > 0.55 and curves >= 5


def _measure_fault(text: str, parents: list[ET.Element]) -> str | None:
    """Ask for a unit, and for a line beside each length."""
    if not MEASURE.fullmatch(text):
        return f"“{text}” needs a unit."
    if not LENGTH.search(text):
        return None
    group = next((parent for parent in reversed(parents) if parent.get("data-role") == "dimension"), None)
    if group is None or not any(child.tag in (f"{SVG}path", f"{SVG}line") for child in group):
        return f"“{text}” needs a dimension line in the same dimension group."
    return None


def _label_fault(element: ET.Element, parents: list[ET.Element]) -> str | None:
    """Explain why a number in a drawing could mean several things."""
    text = "".join(element.itertext()).strip()
    if not re.search(r"\d", text):
        return None
    role = element.get("data-role")
    if role not in LABEL_ROLES:
        return f"“{text}” has no role. Use a shared step mark or data-role {', '.join(LABEL_ROLES)}."
    if role == "count":
        return None if COUNT.fullmatch(text) else f"“{text}” should read as a count, such as 4×."
    if role == "measure":
        return _measure_fault(text, parents)
    if LENGTH.search(text):
        return f"“{text}” is a length. Give it data-role measure."
    unnamed = role == "part" and (COUNT.fullmatch(text) or re.fullmatch(r"\d{2,}", text))
    return f"“{text}” does not name a part." if unnamed else None


def label_faults(slug: str) -> list[str]:
    """Find numbers without a clear meaning and gaps in the step order."""
    faults = []
    for path in drawings(slug):
        root = ET.fromstring(path.read_text(encoding="utf-8"))
        steps = []
        for element, parents in _elements(root):
            name = element.get("data-symbol", "")
            if name.startswith("step/"):
                steps.append(int(name[5:]))
            if element.tag == f"{SVG}text" and (fault := _label_fault(element, parents)):
                faults.append(f"{path.name}: {fault}")
        if steps != list(range(1, len(steps) + 1)):
            faults.append(f"{path.name}: step marks run {steps}")
    return faults


def hand_faults(slug: str) -> list[str]:
    """Find hands drawn from scratch and hands that lack one of their two layers.

    People and faces declare data-role person.
    """
    faults = []
    for path in drawings(slug):
        root = ET.fromstring(path.read_text(encoding="utf-8"))
        for back, front in LAYERED.items():
            first, second = (
                [element.get("transform", "") for element in root.iter() if element.get("data-symbol") == name]
                for name in (back, front)
            )
            if sorted(first) != sorted(second):
                faults.append(f"{path.name}: draw {back}, the held thing and {front} with one transform")
        for element, parents in _elements(root):
            person = any(node.get("data-role") == "person" for node in [element, *parents])
            if not person and _looks_like_hand(element):
                shape = element.get("d", element.tag.removeprefix(SVG))[:24]
                faults.append(f"{path.name}: improvised hand or reserved skin tone in {shape}")
    return faults


def _place(transform: str) -> tuple[float, float, float, float]:
    """Read the contact point, turn in degrees and size of a placed symbol."""
    x, y = map(float, re.findall(r"[-\d.]+", transform.split(")")[0])[:2])
    turn = re.search(r"rotate\(([-\d.]+)", transform)
    size = re.search(r"scale\(([-\d.]+)", transform)
    return x, y, float(turn[1]) if turn else 0, abs(float(size[1])) if size else 1


def _held_width(head: str, thing: str, transform: str) -> float:
    """Measure the thing between two layers of a hand, along the arm, in units of the hand drawing."""
    x, y, turn, size = _place(transform)
    left, top, width, _ = map(float, ET.fromstring(f"{head}</svg>").attrib["viewBox"].split())
    fine = min(6, max(2, 1 / size))  # a small hand needs more pixels for the same answer
    with pymupdf.open("svg", f"{head}{thing}</svg>".encode()) as drawing:
        zoom = fine * width / drawing[0].rect.width
        picture = drawing[0].get_pixmap(matrix=pymupdf.Matrix(zoom, zoom), alpha=True)

    def solid(distance: float) -> bool:
        px = round(fine * (x + distance * math.cos(math.radians(turn)) - left))
        py = round(fine * (y + distance * math.sin(math.radians(turn)) - top))
        return 0 <= px < picture.width and 0 <= py < picture.height and picture.pixel(px, py)[-1] > 40

    reach = range(-int(12 * size), int(12 * size) + 1)
    start = next((step for step in sorted(reach, key=abs) if solid(step)), None)
    if start is None:
        return 0
    ends = []
    for way in (-1, 1):
        step = start
        while solid(step + way):
            step += way
        ends.append(step)
    return (ends[1] - ends[0]) / size


def grip_faults(slug: str) -> list[str]:
    """Find a closed fist that lies on a thing without holding it, or that is too small for the thing."""
    faults = []
    for path in drawings(slug):
        source = path.read_text(encoding="utf-8")
        head = source[: source.index(">", source.index("<svg")) + 1]
        if source.count('data-symbol="hands/grip"') != source.count('data-symbol="hands/grip-fingers"'):
            faults.append(f"{path.name}: draw hands/grip, the held thing and then hands/grip-fingers")
        for place, thing in GRIP.findall(source):
            if thing.count("<g") == thing.count("</g>") and _held_width(head, thing, place) > FIST_WIDTH:
                faults.append(f"{path.name}: a closed fist on a wide thing, use hands/grab and hands/grab-front")
    return faults


def _matrix(transform: str) -> pymupdf.Matrix:
    """Turn the moves, turns and sizes of one placement into a matrix."""
    out = pymupdf.Matrix(1, 0, 0, 1, 0, 0)
    for name, values in re.findall(r"(\w+)\(([^)]*)\)", transform):
        v = [float(value) for value in re.findall(r"-?[\d.]+", values)]
        if name == "rotate":
            c, s = math.cos(math.radians(v[0])), math.sin(math.radians(v[0]))
            x, y = v[1:] if len(v) == 3 else (0, 0)
            out = pymupdf.Matrix(c, s, -s, c, x - c * x + s * y, y - s * x - c * y) * out
        elif name in ("translate", "scale"):
            pair = (v[0], v[1] if len(v) > 1 else v[0] * (name == "scale"))
            out = pymupdf.Matrix(1, 0, 0, 1, *pair) * out if name == "translate" else pymupdf.Matrix(*pair) * out
    return out


def pen_faults(slug: str) -> list[str]:
    """Find a pencil, pen, crayon or brush that hangs from a pinch, because nobody writes like that."""
    faults = []
    for path in drawings(slug):
        source = path.read_text(encoding="utf-8")
        if "hands/pinch" not in source or not any(name in source for name in TIPS):
            continue
        hands, tips = [], []
        for element, parents in _elements(ET.fromstring(source)):
            name = element.get("data-symbol", "")
            if name != "hands/pinch" and name not in TIPS:
                continue
            place = _matrix(" ".join(node.get("transform", "") for node in [*parents, element]))
            if name in TIPS:
                tips.append(pymupdf.Point(TIPS[name]) * place)
            else:
                hands.append((pymupdf.Point(0, 0) * place, PEN_REACH * math.hypot(place.a, place.b)))
        if any(abs(hand - tip) < reach for hand, reach in hands for tip in tips):
            faults.append(f"{path.name}: a pinch on a writing tool, use hands/write, the tool and hands/write-front")
    return faults


def _slot_width(slug: str, name: str) -> float | None:
    """Return the printed width of a card picture, or nothing for other pages."""
    meta = read(LABS / slug / "meta.yaml")
    if meta["layout"] != "card":
        return None
    if f"drawings/{name}" == meta.get("comparison"):
        return 0.45 * LINE_WIDTH
    if f"drawings/{name}" == meta["image"]:
        return 0.545 * LINE_WIDTH
    return next((share * LINE_WIDTH for prefix, share in SLOTS if name.startswith(prefix)), None)


def font_faults(slug: str) -> list[str]:
    """Measure each label in the converted drawing, including every nested scale."""
    faults = []
    for path in drawings(slug):
        source = path.read_text(encoding="utf-8")
        if "<text" not in source:
            continue
        for attributes in re.findall(r"<text\b([^>]*)>", source):
            if "Noto Sans" not in attributes:
                faults.append(f"{path.name}: a label does not set Noto Sans")
        width = _slot_width(slug, path.name)
        if width is None:
            continue
        with (
            pymupdf.open("svg", source.encode()) as drawing,
            pymupdf.open("pdf", drawing.convert_to_pdf()) as proof,
        ):
            scale = width / proof[0].rect.width
            for block in proof[0].get_text("dict")["blocks"]:
                for line in block.get("lines", []):
                    for span in line["spans"]:
                        size = span["size"] * scale
                        if span["text"].strip() and size < MIN_LABEL_PT - 0.05:
                            faults.append(f"{path.name}: “{span['text'].strip()}” prints at {size:.1f} pt")
    return faults


def age_faults(slug: str) -> list[str]:
    """Match the age range and the printed challenges to whole age groups."""
    groups = read(CONTENT / "project.yaml")["age_groups"]
    low, high = map(int, re.split("[–-]", read(LABS / slug / "meta.yaml")["age"]))
    faults = []
    if low not in {group["min"] for group in groups} or high not in {group["max"] for group in groups}:
        faults.append(f"{low}–{high} cuts through an age group")
    covered = [group["icon"] for group in groups if group["min"] <= high and group["max"] >= low]
    for path in sorted((LABS / slug / "langs").glob("*.yaml")):
        challenges = read(path)["challenges"]
        named = challenges if isinstance(challenges, dict) else dict.fromkeys((group["icon"] for group in groups), "x")
        printed = [name for name, prompt in named.items() if str(prompt or "").strip()]
        if printed != covered:
            faults.append(f"{path.name}: challenges for {', '.join(printed)}, range covers {', '.join(covered)}")
    return faults


def help_faults(slug: str) -> list[str]:
    """Limit the adult to one sentence in five, because the age range names children who can do the lab themselves."""
    steps = read(LABS / slug / "langs/cs.yaml").get("steps", [])
    text = " ".join(" ".join(map(str, step)) if isinstance(step, list) else str(step) for step in steps)
    sentences = [part for part in re.split(r"(?<=[.?!])\s+", text) if re.search(r"\w", part)]
    adult = [part for part in sentences if "🧑" in part or re.search(r"\b[Dd]ospěl", part)]
    if len(adult) <= ADULT_SHARE * len(sentences):
        return []
    return [f"an adult acts in {len(adult)} of {len(sentences)} sentences, more than one in five"]


def trail_faults(slug: str) -> list[str]:
    """Ask for an easier start and for the related lab that continues this one."""
    meta = read(LABS / slug / "meta.yaml")
    follow, reused = meta.get("next"), meta.get("reuse")
    faults = [] if follow in slugs() and follow != slug else ["meta.yaml: next does not name another lab"]
    for path in sorted((LABS / slug / "langs").glob("*.yaml")):
        text = read(path)
        faults += [f"{path.name}: {key} is missing" for key in ("easier", "next") if not text.get(key)]
        # The chapter links the title of the earlier build, so the last page before a cut-out sheet must print it.
        title = read(LABS / reused / "langs" / path.name)["title"] if reused else ""
        last = text.get("construction") or text.get("steps")
        if title not in str(last if "extension" not in meta else text):
            faults.append(f"{path.name}: the last page does not name {title}")
    return faults


@cache
def _supplies() -> tuple[tuple[re.Pattern[str], str], ...]:
    """Read the word stems that decide which picture stands beside an item."""
    from typeset import MARKS

    entries = read(GUIDE / "supplies.yaml")
    return tuple((re.compile(rf"(?<!\w)(?:{stems})", re.IGNORECASE), MARKS[name]) for name, stems in entries.items())


def supply_faults(slug: str) -> list[str]:
    """Check the picture before each item in the Czech lists, then the same pictures in every translation."""
    from typeset import MARKS

    pattern = "|".join(sorted(map(re.escape, set(MARKS.values()) - {MARKS["actions/adult"]}), key=len, reverse=True))
    faults = []
    text = read(LABS / slug / "langs/cs.yaml")
    for entry in text["materials"] + text["tools"]:
        item = str(entry["item"])
        parts = re.split(f"({pattern})", item)
        if re.search(r"\w{3}", parts[0]):
            faults.append(f"“{parts[0].strip()}” has no picture")
        for icon, words in zip(parts[1::2], parts[2::2], strict=True):
            words = PORTION.sub("", words)
            matches = [(found.start(), wanted) for stem, wanted in _supplies() if (found := stem.search(words))]
            if not matches:
                faults.append(f"“{icon}{words}” is missing from content/guide/supplies.yaml")
            elif icon not in {wanted for start, wanted in matches if start == min(matches)[0]}:
                faults.append(f"“{icon}{words}” should use {min(matches)[1]}")
    icons = _icons(text, pattern)
    for path in sorted((LABS / slug / "langs").glob("*.yaml")):
        faults += [
            f"{path.name}: item {i} shows {''.join(shown)}, the Czech list {''.join(wanted)}"
            for i, (shown, wanted) in enumerate(zip(_icons(read(path), pattern), icons, strict=True), 1)
            if shown != wanted
        ]
    return faults


def _icons(text: dict, pattern: str) -> list[list[str]]:
    """List the pictures of each supply in reading order."""
    return [re.findall(pattern, str(entry["item"])) for entry in text["materials"] + text["tools"]]


def precision_faults(slug: str) -> list[str]:
    """Reject hand measurements finer than a school ruler or a syringe scale."""
    pattern = r"\d+[,.]\d\d(?:–\d+(?:[,.]\d+)?)?\s?cm|\d+[,.]\d\s?mm|\d+[,.]\d\s?ml"
    return [
        f"{path.name}: “{found}” is finer than the scale a child reads"
        for path in sorted((LABS / slug / "langs").glob("*.yaml"))
        for found in re.findall(pattern, path.read_text(encoding="utf-8"))
    ]


def sheet_faults(slug: str) -> list[str]:
    """Ask a sheet to cut out to fill the page, because small hands cut and fold large parts more easily."""
    faults = []
    for path in drawings(slug):
        if path.name != "craft.svg":
            continue
        with pymupdf.open("svg", path.read_bytes()) as drawing, pymupdf.open("pdf", drawing.convert_to_pdf()) as sheet:
            page = sheet[0]
            # The calibration square keeps its size, so leave it out of the measured parts.
            square = 50 / 170 * page.rect.width
            parts = [
                item["rect"]
                for item in page.get_drawings()
                if max(abs(item["rect"].width - square), abs(item["rect"].height - square)) > 1
            ]
            if not parts:
                continue
            width = (max(part.x1 for part in parts) - min(part.x0 for part in parts)) / page.rect.width
            height = (max(part.y1 for part in parts) - min(part.y0 for part in parts)) / page.rect.height
            if max(width, height) < SHEET_SHARE:
                faults.append(f"{path.name}: the parts use {width:.0%} of the width and {height:.0%} of the height")
    return faults


def dash_faults(slug: str) -> list[str]:
    """Report dashed strokes, which the PDF converter prints as solid lines that look like cuts."""
    return [
        f"{path.name}: stroke-dasharray prints solid, so draw each dash as a segment"
        for path in [*drawings(slug), *sorted((LABS / slug / "scripts").glob("*.py"))]
        if DASHES.search(path.read_text(encoding="utf-8"))
    ]


def badge_faults(slug: str) -> list[str]:
    """Find step marks that the edge of the drawing cuts off."""
    faults = []
    for path in drawings(slug):
        root = ET.fromstring(path.read_text(encoding="utf-8"))
        left, top, width, height = map(float, root.attrib["viewBox"].split())
        for element, parents in _elements(root):
            name = element.get("data-symbol", "")
            if not name.startswith("step/") or any("transform" in parent.attrib for parent in parents):
                continue
            x, y, _, size = _place(element.get("transform", "translate(0 0)"))
            room = min(x - left, y - top, left + width - x, top + height - y)
            if room < BADGE_RADIUS * size:
                faults.append(
                    f"{path.name}: step mark {name[5:]} is cut off, keep it {BADGE_RADIUS * size:.0f} units inside"
                )
    return faults


def _texts(value: object) -> Iterator[str]:
    """Walk every sentence of a nested text entry."""
    if isinstance(value, dict):
        value = list(value.values())
    if isinstance(value, list):
        for item in value:
            yield from _texts(item)
    elif isinstance(value, str):
        yield value


def tool_faults(slug: str) -> list[str]:
    """Find steps that need a pencil or scissors which no supply names."""
    text = read(LABS / slug / "langs/cs.yaml")
    supplies = " ".join(str(entry["item"]) for entry in text["materials"] + text["tools"])
    steps = " ".join(_texts([text.get(key) for key in ("steps", "help", "construction")]))
    return [
        f"“{found[0]}” needs {tool}, but no supply names it"
        for tool, (use, listed) in TOOL_WORDS.items()
        if (found := re.search(use, steps, re.IGNORECASE)) and not re.search(listed, supplies, re.IGNORECASE)
    ]


RULES: dict[str, Callable[[str], list[str]]] = {
    "ages": age_faults,
    "help": help_faults,
    "trail": trail_faults,
    "labels": label_faults,
    "hands": hand_faults,
    "grips": grip_faults,
    "pens": pen_faults,
    "supplies": supply_faults,
    "fonts": font_faults,
    "precision": precision_faults,
    "dashes": dash_faults,
    "sheets": sheet_faults,
    "badges": badge_faults,
    "tools": tool_faults,
}


def slugs() -> list[str]:
    """List every lab in a stable order."""
    return sorted(path.parent.name for path in LABS.glob("*/meta.yaml"))


def main() -> None:
    """Refresh shared symbols or list violations."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])  # type: ignore[union-attr]
    parser.add_argument("command", choices=("sync", "check"))
    parser.add_argument("labs", nargs="*")
    args = parser.parse_args()
    if unknown := set(args.labs) - set(slugs()):
        parser.error(f"Unknown labs: {', '.join(sorted(unknown))}")
    selected = args.labs or slugs()
    if args.command == "sync":
        for slug in selected:
            for path in drawings(slug):
                source = path.read_text(encoding="utf-8")
                if (result := synced(source)) != source:
                    path.write_text(result, encoding="utf-8")
                    print(path.relative_to(ROOT))
    else:
        faults = [(slug, rule, fault) for slug in selected for rule, find in RULES.items() for fault in find(slug)]
        for slug, rule, fault in faults:
            print(f"{slug} · {rule} · {fault}")
        sys.exit(bool(faults))


if __name__ == "__main__":
    main()
