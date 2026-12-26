"""Typeset an illustrated activity in the layout selected by its metadata.

Purpose: Let editors reuse a one-page card or a construction guide with a cutting sheet.
Scope: Fill shared TeX templates from localized YAML, replace workshop emoji with vector art and run XeLaTeX.
    Activity-specific geometry is prepared separately.
Usage: Call typeset with the isolated lab folder, selected metadata, language and credit dictionaries after
    preparing any generated SVGs. No system emoji font is needed.
Outputs: Write the printable guide and optional printable sheets inside the working copy.
Failure: Reject invalid SVG paths, mismatched lists, overflow, missing glyphs, unexpected page counts and incorrect
    cutting dimensions before returning to the publisher.
Used by: tools/build.py for standalone activities, chapters and complete editions.
"""

import html
import math
import os
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import pymupdf
import yaml

ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = ROOT / "templates"

STYLE = yaml.safe_load((TEMPLATES / "style.yaml").read_text(encoding="utf-8"))
COLORS = STYLE["colors"]
SIZES = STYLE["sizes"]
VERIFICATION_CHECKS = ("geometry", "digital", "prototype", "children")

# The opening picture is a photo taped into the book. Lengths are points, close to the printed size.
PHOTO_WIDTH = 280
PHOTO_INSET = 2.5
PHOTO_BORDER = 3.5
PHOTO_TAPE = (30, 8)
# Distance from the side edge of the card to the middle of a strip.
PHOTO_TAPE_GRIP = 5

# Stable input swatches keep SVGs usable in ordinary editors. Only these fill and
# stroke attributes follow the print palette. Material colours and status dots stay intact.
SVG_ROLES = {
    b"153449": "ink",
    b"066E69": "teal",
    b"FAC151": "gold",
    b"FFF1D8": "peach",
    b"FFFAEF": "paper",
    b"1C62A4": "blue",
    b"BC3B25": "red",
}


def rgb(role: str) -> tuple[float, ...]:
    """Convert a named print colour to the channel range used by PyMuPDF."""
    return tuple(value / 255 for value in bytes.fromhex(COLORS[role]))


def styled_svg(data: bytes) -> bytes:
    """Apply the print palette once to the original drawing, including generated diagrams."""

    def colour(match: re.Match[bytes]) -> bytes:
        role = SVG_ROLES.get(match[2].upper())
        return match[1] + COLORS[role].encode("ascii") if role else match[0]

    return re.sub(rb"""(\s(?:fill|stroke)\s*=\s*["']#)([a-fA-F0-9]{6})(?=["'])""", colour, data)


# One shared set of editable illustrations supplies the web keys and both printed guides.
MARKS = {
    "phases/predict": "🔮",
    "phases/build": "🛠️",
    "phases/test": "🧪",
    "phases/understand": "💡",
    "phases/improve": "🚀",
    "actions/cut": "✂️",
    "actions/measure": "📏",
    "actions/fold": "↪️",
    "actions/glue": "🟩",
    "actions/tape": "🟨",
    "actions/insert": "⬇️",
    "actions/turn": "🔄",
    "actions/wait": "⏳",
    "actions/adult": "🧑",
    "actions/check": "✅",
    "sections/challenge": "📋",
    "sections/kit": "🧰",
    "sections/surprise": "💥",
    "sections/observe": "👀",
    "sections/record": "📝",
    "sections/age-groups": "📊",
    "sections/clock": "🕒",
    "ages/young": "👶",
    "ages/child": "🧒",
    "ages/teen": "🤓",
    "supplies/cardboard": "📦",
    "supplies/skewer": "🪵",
    "supplies/straw": "🥤",
    "supplies/elastic": "➰",
    "supplies/books": "📚",
    "supplies/paper": "📄",
    "supplies/blocks": "🧱",
    "supplies/raisin": "🍇",
    "supplies/clear-sheet": "🔳",
    "supplies/herbs": "🪴",
    "supplies/rice": "🍚",
    "supplies/cling-film": "🎞️",
    "supplies/napkin": "🧾",
    "supplies/paint": "🎨",
    "supplies/paintbrush": "🖌️",
    "supplies/comb": "🪮",
    "supplies/sweets": "🍬",
    "supplies/plate": "🥏",
    "supplies/tree-stump": "🌳",
    "supplies/chocolate": "🍫",
    "supplies/bowl": "🥣",
    "supplies/crayon": "🖍️",
    "supplies/coloured-pencils": "🌈",
    "supplies/coin": "🪙",
    "supplies/egg": "🐣",
    "supplies/toy-car": "🚗",
    "supplies/funnel": "🔽",
    "supplies/plastic-lid": "⬜",
    "supplies/battery": "🔋",
    "supplies/bulb-holder": "🔆",
    "supplies/ball": "⚽",
    "supplies/desk-lamp": "🪔",
    "supplies/magnet": "🧲",
    "supplies/lidded-box": "🗃️",
    "supplies/split-pin": "🔩",
    "supplies/paper-bag": "🛍️",
    "supplies/wooden-board": "🟫",
    "supplies/compass": "🧭",
    "supplies/drawing-compass": "📐",
    "supplies/clip-lead": "🔌",
    "supplies/zip-bag": "👝",
    "supplies/oven-mitt": "🧤",
    "supplies/towel": "🛀",
    "supplies/scarf": "🧣",
    "supplies/bottle": "🍼",
    "supplies/pen": "🖊️",
    "supplies/thermometer": "🌡️",
    "supplies/cutting-board": "🔪",
    "supplies/magnifier": "🔍",
    "supplies/hook-and-loop": "🪝",
    "supplies/apple": "🍎",
    "supplies/lemon": "🍋",
    "supplies/spoon": "🥄",
    "supplies/cube": "🧊",
    "supplies/pan-lid": "🍲",
    "supplies/goggles": "🥽",
    "supplies/table": "🪑",
    "supplies/tube": "🌀",
    "supplies/torch": "🔦",
    "supplies/mirror": "🪞",
    "supplies/paper-clip": "📎",
    "supplies/sock": "🧦",
    "supplies/egg-carton": "🥚",
    "supplies/tin-can": "🥫",
    "supplies/toothpick": "🥢",
    "supplies/cotton-wool": "☁️",
    "supplies/cotton-bud": "🍡",
    "supplies/clothespin": "🧷",
    "supplies/water": "💧",
    "supplies/string": "🧶",
    "supplies/bean": "🫘",
    "supplies/fizzy-tablet": "💊",
    "supplies/clay": "🟤",
    "supplies/spaghetti": "🍝",
    "supplies/foil": "🩶",
    "supplies/dropper": "🧴",
    "supplies/foam": "🧽",
    "supplies/sand": "🏖️",
    "supplies/tray": "🍽️",
    "supplies/bottle-cap": "🧢",
    "supplies/teddy": "🧸",
    "supplies/trolley": "🛒",
    "supplies/cloth-strip": "🧵",
    "supplies/cushion": "🛏️",
    "supplies/pencil": "✏️",
    "supplies/cup": "🥛",
    "supplies/cardboard-tube": "🧻",
    "supplies/spool": "🪡",
    "supplies/awl": "🪛",
    "supplies/coat-hanger": "👕",
    "supplies/drying-rack": "🧺",
    "supplies/eraser": "🩹",
    "supplies/bolt-and-nut": "⚙️",
    "supplies/cooking-spoon": "🥘",
    "supplies/dowel": "🥖",
    "supplies/cutters": "🗜️",
    "supplies/phone": "📱",
    "supplies/washer": "🔘",
    "supplies/craft-sticks": "🍢",
    "supplies/pom-pom": "🧿",
    "supplies/carpet": "🟥",
    "supplies/sandpaper": "🟧",
    "supplies/helmet": "🪖",
    "supplies/shoes": "👟",
    "supplies/balance-bike": "🚲",
    "supplies/brush": "🪥",
    "supplies/milk-carton": "🧃",
    "supplies/cork": "🍾",
    "supplies/hair-dryer": "💨",
    "supplies/balloon": "🎈",
    "supplies/chair": "💺",
    "supplies/suction-cup": "🪠",
    "supplies/garlic-press": "🧄",
    "supplies/orange": "🍊",
    "supplies/sprayer": "🚿",
    "supplies/cd": "💿",
    "supplies/feather": "🪶",
    "supplies/salt": "🧂",
    "supplies/soap": "🧼",
    "supplies/chalk": "🤍",
    "supplies/candle": "🕯️",
    "supplies/hole-punch": "🕳️",
    "supplies/spring": "🪗",
    "supplies/guitar": "🎸",
    "supplies/potato": "🥔",
    "supplies/grater": "🧀",
    "supplies/sieve": "🥅",
    "supplies/powder": "🥡",
    "supplies/detergent": "🫙",
    "supplies/honey": "🍯",
    "supplies/leaves": "🍂",
    "supplies/stones": "🪨",
    "supplies/zip": "🤐",
    "supplies/hand-warmer": "♨️",
    "supplies/led": "🔴",
    "supplies/multimeter": "📟",
    "supplies/wire": "〰️",
    "supplies/whistle": "📣",
    "supplies/sunglasses": "🕶️",
    "supplies/calculator": "🔢",
    "supplies/screen": "💻",
    "supplies/rucksack": "🎒",
    "supplies/sticker": "⭐",
    "supplies/map": "🗺️",
    "supplies/whisk": "🍴",
    "supplies/door": "🚪",
    "supplies/bubbles": "🫧",
    "supplies/scales": "⚖️",
    "supplies/push-pin": "📌",
    "supplies/measuring-jug": "🫗",
    "markers/concept": "⚪",
    "markers/geometry": "🔵",
    "markers/digital": "🟣",
    "markers/prototype": "🟡",
    "markers/children": "🟢",
    "verification/geometry": "📐",
    "verification/digital": "🖥️",
    "verification/prototype": "🔨",
}


def age_range(value: str | None) -> range:
    """Read the inclusive ages of the main activity for the cover and the lab opening."""
    if not isinstance(value, str) or not re.fullmatch(r"[0-9]+[–-][0-9]+", value):
        raise ValueError("Expected an age range such as 7–12.")
    low, high = map(int, value.replace("–", "-").split("-"))
    if low > high:
        raise ValueError(f"Reversed age range: {value}")
    return range(low, high + 1)


def _difficulty_scale(folder: Path, level: str) -> None:
    """Keep the original purple fills through the selected segment and outline the rest."""
    ET.register_namespace("", "http://www.w3.org/2000/svg")
    scale = ET.parse(ROOT / "content/guide/difficulty.svg").getroot()
    segments = scale.findall("{http://www.w3.org/2000/svg}rect")
    levels = [segment.attrib["id"] for segment in segments]
    if level not in levels:
        raise ValueError(f"Unknown difficulty: {level}")
    for segment in segments[levels.index(level) + 1 :]:
        segment.set("fill", "white")
    with pymupdf.open("svg", ET.tostring(scale)) as drawing:
        (folder / "out/difficulty.pdf").write_bytes(drawing.convert_to_pdf())


def footer(page: pymupdf.Page, project: dict) -> None:
    """Give every page one small, searchable credit and a clickable license."""
    line = f"{project['credit']} / {project['license']}"
    size = SIZES["footer"]
    x = page.rect.width - 44 - pymupdf.get_text_length(line, fontsize=size)
    y = page.rect.height - 28
    spare, _ = page.insert_htmlbox(
        (44, y - size, 132, y + 6),
        html.escape(project["name"]),
        css=f"body{{margin:0;color:#{COLORS['credit']};font:{size}pt sans-serif}}",
        scale_low=1,
    )
    if spare < 0:
        raise ValueError("Book title does not fit the footer.")
    page.insert_text((x, y), line, fontsize=size, color=rgb("credit"))
    start = page.rect.width - 44 - pymupdf.get_text_length(project["license"], fontsize=size)
    page.insert_link(
        {
            "kind": pymupdf.LINK_URI,
            "from": pymupdf.Rect(start, y - size - 1, page.rect.width - 44, y + 2),
            "uri": project["license_url"],
        }
    )


# Opening width, result row height, panel inset in mm, supply row height and building picture width, tried in order until the lab fits.
PAGE_FITS = (
    ("1", "1.6", "2", "1.15", "1"),
    (".94", "1.5", "1.8", "1.1", ".97"),
    (".88", "1.4", "1.6", "1.05", ".94"),
    (".82", "1.3", "1.4", "1", ".9"),
)


def _fit_pages(folder: Path, layout: str, body: str, fields: dict[str, str], expected: int) -> None:
    """Shrink the opening a little when a longer translation or another font version needs one more line."""
    # The larger photo comes first. A full page falls back to the compact one before anything else shrinks.
    attempts = [(fields["roomypath"], PAGE_FITS[0]), *((fields["imagepath"], fit) for fit in PAGE_FITS)]
    for photo, (width, stretch, inset, supply, stage) in attempts:
        fields.update(
            imagepath=photo,
            opening_width=width,
            result_stretch=stretch,
            panel_inset=inset,
            supply_stretch=supply,
            stage_width=stage,
        )
        _compile(folder, _fill_template(layout, body, fields))
        with pymupdf.open(folder / "out/lab.pdf") as pdf:
            if len(pdf) <= expected:
                return


def _compile(folder: Path, tex: str) -> None:
    """Resolve named TeX icons and translated emoji to the same local vector artwork."""
    for name, mark in MARKS.items():
        command = rf"\labicon{{{name}}}"
        if mark not in tex and command not in tex:
            continue
        svg = ROOT / "content/guide" / f"{name}.svg"
        icon = Path("out") / f"{name.replace('/', '-')}.pdf"
        with pymupdf.open("svg", styled_svg(svg.read_bytes())) as drawing:
            (folder / icon).write_bytes(drawing.convert_to_pdf())
        height = "1em" if name.startswith("markers/") else "1.35em"
        image = rf"\raisebox{{-.26em}}{{\includegraphics[height={height}]{{{icon.as_posix()}}}}}"
        tex = tex.replace(mark, image).replace(command, image)
    (folder / "out/lab.tex").write_text(tex, encoding="utf-8")
    # BasicTeX may miss a newly installed font family until macOS refreshes its index.
    env = os.environ.copy()
    if sys.platform == "darwin":
        env["OSFONTDIR"] = str(Path.home() / "Library/Fonts") + os.pathsep + env.get("OSFONTDIR", "")
    result = subprocess.run(
        ["xelatex", "-halt-on-error", "-interaction=nonstopmode", "-output-directory=out", "out/lab.tex"],
        cwd=folder,
        env=env,
        check=False,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
    )
    log = result.stdout.decode("utf-8", errors="replace")
    if result.returncode or "Missing character:" in log or "Overfull " in log:
        raise SystemExit(f"{folder.name} failed layout checks:\n{log}")


def _escape(value: object) -> str:
    """Quote ordinary text for use in a TeX paragraph."""
    # Ubuntu 24.04's Noto Sans lacks U+2212. Use the math font for the actual minus sign.
    special = {"\\": r"\textbackslash{}", "^": r"\textasciicircum{}", "~": r"\textasciitilde{}", "−": r"\ensuremath{-}"}
    return "".join(special.get(c, "\\" + c if c in "#%&_${}" else c) for c in str(value))


def _illustration(folder: Path, name: str, output: str) -> str:
    """Convert a lab-local SVG to a vector PDF under a generated, TeX-safe name."""
    source = (folder / name).resolve()
    if not source.is_relative_to(folder / "drawings") or source.suffix != ".svg" or not source.is_file():
        raise ValueError(f"Invalid illustration: {name}")
    path = f"out/{output}.pdf"
    with pymupdf.open("svg", styled_svg(source.read_bytes())) as drawing:
        (folder / path).write_bytes(drawing.convert_to_pdf())
    return path


def _taped_photo(folder: Path, picture: str, roomy: bool = False) -> str:
    """Mount the opening picture on a white card and tape its four corners to the page.

    A render keeps its original pixels and a drawing stays vector, so both editions share one frame. The compact photo
    is as high as the plain picture at full width, so its frame never pushes a full page over its end. The roomy photo
    adds the frame around the picture instead, which prints the picture larger and the photo a few points higher.

    Args:
        folder: Working copy of the lab with its ``out`` directory.
        picture: Rendered PNG or converted vector PDF, relative to the working copy.
        roomy: Let the photo grow higher than the plain picture.

    Returns:
        Path of the composed PDF, relative to the working copy.
    """
    path = "out/opening-roomy.pdf" if roomy else "out/opening.pdf"
    edge = PHOTO_INSET + PHOTO_BORDER
    with pymupdf.open(folder / picture) as art, pymupdf.open() as pdf:
        size = art[0].rect
        ratio = size.height / size.width
        height = (PHOTO_WIDTH - 2 * edge) * ratio + 2 * edge if roomy else PHOTO_WIDTH * ratio
        page = pdf.new_page(width=PHOTO_WIDTH, height=height)
        # Shrink the compact picture evenly until its card clears the shorter side of the page.
        shrink = edge / min(page.rect.width, page.rect.height)
        side, top = (edge, edge) if roomy else (page.rect.width * shrink, page.rect.height * shrink)
        frame = page.rect + (side, top, -side, -top)
        card = frame + (-PHOTO_BORDER, -PHOTO_BORDER, PHOTO_BORDER, PHOTO_BORDER)
        # Stacked flat layers soften the shadow without a bitmap.
        for spread in (1.5, 1, 0.5):
            page.draw_rect(card + (0, 0, spread, spread), color=None, fill=rgb("ink"), fill_opacity=0.08)
        page.draw_rect(card, color=rgb("frame"), fill=(1, 1, 1), width=0.5)
        if art.is_pdf:
            page.show_pdf_page(frame, art)
        else:
            page.insert_image(frame, filename=str(folder / picture))
        length, breadth = PHOTO_TAPE
        # The guide clips the photo at its page box, so each strip sits as far out as its square ends allow.
        reach = (length + breadth) / math.sqrt(8)
        across = max(reach, card.x0 + PHOTO_TAPE_GRIP)
        inner = page.rect + (across, reach, -across, -reach)
        for corner, angle in ((inner.tl, 45), (inner.tr, -45), (inner.br, 45), (inner.bl, -45)):
            strip = pymupdf.Rect(corner, corner) + (-length / 2, -breadth / 2, length / 2, breadth / 2)
            turn = (corner, pymupdf.Matrix(angle))
            page.draw_rect(strip, color=None, fill=rgb("gold"), fill_opacity=0.82, morph=turn)
        pdf.save(folder / path, garbage=4, deflate=True)
    return path


def _check_fault_drawings(page: pymupdf.Page, expected: int) -> None:
    """Reject troubleshooting panels that lost their vector artwork during typesetting."""
    drawings = page.get_drawings()
    symptom = rgb("symptom")
    # XeLaTeX rounds the shared panel colour to three decimal places. Only the
    # problem half of each card uses that background on the explanation page.
    panels = [
        item["rect"]
        for item in drawings
        if item["rect"].width > page.rect.width / 4
        and item["fill"]
        and len(item["fill"]) == len(symptom)
        and all(abs(a - b) < 0.002 for a, b in zip(item["fill"], symptom, strict=True))
    ]
    if len(panels) != expected:
        raise ValueError(f"Expected {expected} troubleshooting panels, found {len(panels)}.")
    for number, panel in enumerate(panels, 1):
        if not any(panel.contains(item["rect"]) and panel != item["rect"] for item in drawings):
            raise ValueError(f"Missing vector drawing in troubleshooting panel {number}.")


def _guide_steps(folder: Path, meta: dict, text: dict) -> list[str]:
    """Set each construction and trial step beside its artwork and optional checkpoint."""
    steps = []
    instructions = text["steps"] + text["trial_steps"]
    checkpoints = [*text["checkpoints"], "", ""]
    if len(instructions) != len(meta["illustrations"]):
        raise ValueError("Provide one illustration per construction and trial step.")
    rows = zip(instructions, meta["illustrations"], checkpoints, strict=True)
    for i, ((title, body), image, cue) in enumerate(rows, 1):
        path = _illustration(folder, image, f"step-{i}")
        step = rf"\step{{{i:02}}}{{{path}}}{{{_escape(title)}}}{{{_escape(body)}}}"
        if cue:
            step += rf"\checkpoint{{{_escape(cue)}}}"
        steps.append(step + r"\vfill")
    return steps


def _troubleshooting(folder: Path, meta: dict, text: dict, step_count: int) -> list[str]:
    """Pair each fault drawing with its remedy and set the cards two to a row."""
    # Give longer remedies more room, keeping the narrower card readable on A4.
    checks = []
    cards = []
    hints = meta["troubleshooting"]
    if not hints or len({hint["image"] for hint in hints}) != len(hints):
        raise ValueError("Provide a distinct fault drawing for each troubleshooting panel.")
    for i, ((problem, remedy), hint) in enumerate(zip(text["checks"], hints, strict=True)):
        title, action = _escape(problem), _escape(remedy)
        path = _illustration(folder, hint["image"], f"symptom-{i}")
        title = rf"\symptom{{{path}}}" + title
        if "step" in hint:
            step = hint["step"]
            if type(step) is not int or not 1 <= step <= step_count:
                raise ValueError(f"Unknown troubleshooting step: {step}")
            action += rf"\repairlink{{{step:02}}}"
        cards.append((len(problem) + len(remedy), rf"{{{title}}}{{{action}}}"))
    pairs = iter(cards)
    for count, left in pairs:
        right = next(pairs, None)
        if right is None:
            checks.append(r"\diagnosis" + left)
            break
        other_count, other = right
        share = max(0.39, min(0.61, count / (count + other_count)))
        checks.append(rf"\diagnosispair{{{share:.3f}}}{left}{other}")
    return checks


def _guide_fields(folder: Path, meta: dict, text: dict) -> dict[str, str]:
    """Pair each instruction with its artwork and group three steps per construction page."""
    pages = text["pages"]
    if not pages or len(text["steps"]) != 3 * len(pages) or len(text["tips"]) != len(pages):
        raise ValueError("Each construction page needs three steps and one tip.")
    if len(text["trial_steps"]) != 2 or len(text["columns"]) != 4:
        raise ValueError("The trial page needs two steps and four column labels.")

    if len(meta["trial_values"]) != 2:
        raise ValueError("The measurement table needs two trial values.")
    if len(text["checkpoints"]) != len(text["steps"]):
        raise ValueError("Provide one checkpoint per construction step, or an empty string for a dense step.")
    steps = _guide_steps(folder, meta, text)

    blocks = []
    for i, ((title, subtitle), tip) in enumerate(zip(pages, text["tips"], strict=True)):
        group = "\n".join(steps[3 * i : 3 * i + 3])
        blocks.append(rf"\buildpage{{{_escape(title)}}}{{{_escape(subtitle)}}}{{{group}}}{{{_escape(tip)}}}")
    checks = _troubleshooting(folder, meta, text, len(steps))

    principle = ""
    if text.get("principle_hint"):
        drawing = _illustration(folder, "drawings/principle.svg", "principle")
        principle = rf"\principle{{{drawing}}}{{{_escape(text['principle_hint'])}}}"
    return {
        "everyday_image": _illustration(folder, "drawings/everyday.svg", "everyday"),
        "principle": principle,
        **{f"page{i}": block for i, block in enumerate(blocks, 1)},
        "trial_steps": "\n".join(steps[-2:]),
        "first_trial": _escape(meta["trial_values"][0]),
        "second_trial": _escape(meta["trial_values"][1]),
        "columns": "&".join(map(_escape, text["columns"])),
        "checks": "\n".join(checks),
    }


def _attach_sheet(folder: Path, doc: pymupdf.Document, sheet: dict) -> None:
    """Place the full-scale drawing behind the last page and check its printed dimensions."""
    path = _illustration(folder, sheet["image"], "drawing")
    page = doc[-1]
    with pymupdf.open(folder / path) as drawing:
        page.show_pdf_page(page.rect, drawing, 0, overlay=False)
    mm = 25.4 / 72
    shapes = [item["rect"] for item in page.get_drawings()]
    dimensions = [(round(r.width * mm, 1), round(r.height * mm, 1)) for r in shapes]
    for width, height, count in sheet["outlines_mm"]:
        if dimensions.count((width, height)) < count:
            raise ValueError(f"Expected at least {count} outlines measuring {width} × {height} mm.")


def _footer_link(page: pymupdf.Page, left: int, right: int, label: str, target: int) -> None:
    """Keep adjacent optional print links separate from the page navigation."""
    rect = pymupdf.Rect(left, 803, right, 825)
    css = f"body{{margin:0;color:#{COLORS['teal']};font:bold {SIZES['navigation']}pt sans-serif}}"
    spare, _ = page.insert_htmlbox(rect, html.escape(label), css=css, scale_low=SIZES["footer"] / SIZES["navigation"])
    if spare < 0:
        raise ValueError(f"Footer link does not fit: {label}")
    page.insert_link({"kind": pymupdf.LINK_GOTO, "from": rect, "page": target})


def _craft_sheet(folder: Path, doc: pymupdf.Document, meta: dict, text: dict, labels: dict, project: dict) -> None:
    """Append a printable net without scaling its parts to the available space."""
    path = _illustration(folder, meta["craft"], "cutout")
    mm = 72 / 25.4
    page = doc.new_page(width=210 * mm, height=297 * mm)
    footer(page, project)
    for bounds, label, size, colour in (
        ((44, 43, 551, 79), text["craft_title"], "lab_title", "teal"),
        ((44, 81, 551, 103), labels["guide"]["scale"], "caption", "ink"),
        ((44, 106, 551, 165), text["craft_hint"], "prompt", "ink"),
    ):
        css = f"body{{margin:0;color:#{COLORS[colour]};font:{SIZES[size]}pt sans-serif}}"
        spare, _ = page.insert_htmlbox(bounds, html.escape(label), css=css, scale_low=1)
        if spare < 0:
            raise ValueError(f"Cutout text does not fit: {label}")
    with pymupdf.open(folder / path) as drawing:
        page.show_pdf_page(pymupdf.Rect(20, 60, 190, 275) * mm, drawing, 0)
    if not any(
        abs(r.width / mm - 50) < 0.05 and abs(r.height / mm - 50) < 0.05
        for r in (item["rect"] for item in page.get_drawings())
    ):
        raise ValueError("The cutout needs a 50 × 50 mm calibration square at print size.")
    entries = doc.get_toc() or [[1, text["title"], 1]]
    doc.set_toc([*entries, [2, text["craft_title"], len(doc)]])


def verification_stamp(key: str, *, active: bool) -> bytes:
    """Frame the same verification pictogram for the cover key and the lab status row."""
    source = "ages/child" if key == "children" else f"verification/{key}"
    icon = ET.parse(ROOT / "content/guide" / f"{source}.svg").getroot()
    # Frame the same 64-unit pictogram in either state. White fills hide occluded edges.
    icon.set("viewBox", "-14 -14 92 92")
    stroke = "#" + COLORS["teal" if active else "pending"]
    if not active:
        icon.set("fill", "none")
        for shape in icon.iter():
            if "stroke" in shape.attrib:
                shape.set("stroke", stroke)
            if shape.get("fill", "none") != "none":
                shape.set("fill", "white")
    ring = ET.Element("{http://www.w3.org/2000/svg}circle", cx="32", cy="32", r="43", stroke=stroke)
    ring.set("stroke-width", "5" if active else "2.5")
    ring.set("fill", "#" + COLORS["mint"] if active else "white")
    icon.insert(0, ring)
    return ET.tostring(icon)


def _verification_row(folder: Path, value: str | list[str]) -> str:
    """Require a geometry record for publication and mark the remaining checks independently."""
    checks = [value] if isinstance(value, str) else value
    if not isinstance(checks, list) or "geometry" not in checks:
        raise ValueError(
            f"Check the assembled 3D model with make model {folder.name} and record geometry before publication."
        )
    if any(key not in VERIFICATION_CHECKS for key in checks):
        raise ValueError(f"Unknown verification checks: {value}")
    items = []
    for key in VERIFICATION_CHECKS:
        path = f"out/stamp-{key}.pdf"
        stamp = verification_stamp(key, active=key in checks)
        with pymupdf.open("svg", styled_svg(stamp)) as drawing:
            (folder / path).write_bytes(drawing.convert_to_pdf())
        items.append(rf"\verificationitem{{{path}}}")
    return r"\hfill".join(items)


def _supply_list(text: dict, group: str) -> str:
    """List the materials or tools with an optional alternative after each item."""
    supplies = []
    if not isinstance(text[group], list) or not text[group]:
        raise ValueError(f"Provide a nonempty {group} list.")
    for entry in text[group]:
        if not isinstance(entry, dict) or not entry.get("item"):
            raise ValueError(f"Each entry in {group} needs an item name.")
        detail = _escape(entry.get("detail", ""))
        if entry.get("alternative"):
            detail += rf" \alternative{{{_escape(entry['alternative'])}}}"
        supplies.append(rf"\supply{{{_escape(entry['item'])}}}{{{detail.strip()}}}")
    return "\n".join(supplies)


def _common_fields(folder: Path, meta: dict, text: dict, labels: dict, project: dict) -> dict[str, str]:
    """Collect the quoted text, palette, sizes, status row and supplies shared by both layouts."""
    data = labels | text | labels.get(meta["layout"], {}) | meta | project
    fields = {k: _escape(v) for k, v in data.items() if isinstance(v, (str, int, float))}
    fields["palette"] = "\n".join(rf"\definecolor{{lab{name}}}{{HTML}}{{{value}}}" for name, value in COLORS.items())
    fields.update({f"size_{name}": str(size) for name, size in SIZES.items()})
    _difficulty_scale(folder, meta["difficulty"])
    fields["verification_row"] = _verification_row(folder, meta["verification"])
    fields["difficulty_label"] = _escape(labels["difficulty_names"][meta["difficulty"]])
    for group in ("materials", "tools"):
        fields[group] = _supply_list(text, group)
    return fields


def _age_fields(meta: dict, text: dict, project: dict) -> tuple[dict[str, str], range]:
    """Mark the age groups of the main activity and pair each group with its challenge."""
    fields: dict[str, str] = {}
    groups = {group["icon"]: group for group in project["age_groups"]}
    challenges = text["challenges"]
    if isinstance(challenges, list):
        # Labs that still fail the ages rule in tools/artwork.py print one prompt for every group.
        challenges = dict(zip(groups, challenges, strict=True))
    if not challenges or not set(challenges) <= set(groups):
        raise ValueError(f"Name each challenge after an age group: {', '.join(groups)}.")
    ages = age_range(meta.get("age"))
    fields["age_icons"] = "".join(
        MARKS["ages/" + group["icon"]]
        for group in project["age_groups"]
        if group["min"] < ages.stop and group["max"] >= ages.start
    )
    if not fields["age_icons"]:
        raise ValueError("The suggested ages fall outside every age group in the book.")
    fields["age_columns"] = str(len(challenges))
    fields["age_prompts"] = "&\n    ".join(
        rf"\ageprompt{{{groups[icon]['color']}}}{{{MARKS['ages/' + icon]}}}{{{_escape(prompt)}}}"
        for icon, prompt in challenges.items()
    )
    # A family without the next lab still has a complete activity, so both lines stay optional here.
    # The rule named trail in tools/artwork.py asks for them.
    fields["easier_line"] = (
        rf"\levelline{{{_escape(text['easier_label'])}}}{{{_escape(text['easier'])}}}\vspace{{1mm}}"
        if text.get("easier")
        else ""
    )
    # The level lines need the room that a guide otherwise gives to its last drawing.
    levels = bool(text.get("easier") or text.get("next_title"))
    fields["principle_height"] = "30mm" if levels else "39mm"
    fields["next_open"] = r"\withnext{" if text.get("next_title") else ""
    fields["next_line"] = (
        rf"}}{{\levelline{{{_escape(text['next_label'])} {_escape(text['next_title'])}}}"
        rf"{{\par {_escape(text['next'])}}}}}"
        if text.get("next_title")
        else ""
    )
    return fields, ages


def _card_fields(folder: Path, text: dict, ages: range, project: dict) -> dict[str, str]:
    """Check the fixed card lists and add the picture sequence for the youngest readers."""
    fields: dict[str, str] = {}
    for key, count in (("steps", 4), ("rows", 3), ("variants", 3)):
        if not isinstance(text[key], list) or len(text[key]) != count:
            raise ValueError(f"A card needs {count} items in {key}.")
        for i, item in enumerate(text[key]):
            fields[f"{key}{i}"] = _escape(item)
    walkthrough = "drawings/walkthrough.svg"
    if (folder / walkthrough).exists() or ages.start <= project["age_groups"][0]["max"]:
        fields["walkthrough"] = _illustration(folder, walkthrough, "walkthrough")
    else:
        fields["walkthrough"] = ""
    return fields


def _construction_pages(text: dict) -> int:
    """Count the pages that hold up to four construction stages each."""
    return math.ceil(len(text.get("construction", [])) / 4)


def _add_construction(folder: Path, meta: dict, text: dict, fields: dict[str, str], body: str) -> str:
    """Group illustrated stages in fours before any optional extension."""
    stages = text.get("construction")
    if meta["layout"] != "card" or not isinstance(stages, list) or not stages:
        raise ValueError("Provide a list of construction stages on a card.")
    # Troubleshooting fills the space that a shorter last page leaves.
    if len(stages) % 4 and not (len(stages) % 4 > 1 and "checks" in text):
        raise ValueError("Fill the last construction page with four stages, or with two or three and troubleshooting.")
    for i, stage in enumerate(stages, 1):
        if not isinstance(stage, list) or len(stage) != 2 or not all(isinstance(v, str) and v.strip() for v in stage):
            raise ValueError(f"Construction stage {i} needs a heading and instruction.")
        fields[f"build_title{i}"], fields[f"build_text{i}"] = map(_escape, stage)
        for symbol, role in (("💡", "tip"), ("💥", "surprise")):
            instruction, mark, note = fields[f"build_text{i}"].partition(symbol)
            if mark:
                if not instruction.strip() or not note.strip() or "💡" in note or "💥" in note:
                    raise ValueError(f"Construction stage {i} needs one instruction and one optional note.")
                label = fields[f"{role}_label"]
                fields[f"build_text{i}"] = (
                    instruction.rstrip()
                    + rf"\par\vspace{{1mm}}\stripe{{lab{role}}}{{{mark} \textbf{{{label}}} {note.strip()}}}"
                )
                break
        fields[f"build_image{i}"] = _illustration(folder, f"drawings/build-{i}.svg", f"build-{i}")
    fields["how"] = r"🛠️ \underline{" + fields["construction_link"] + "}"
    template = (TEMPLATES / "construction.tex").read_text(encoding="utf-8")
    pages = []
    fixes = ""
    if "checks" in text:
        if any("step" in hint for hint in meta["troubleshooting"]):
            raise ValueError("Leave out step in the troubleshooting of a card.")
        panels = "\n".join(_troubleshooting(folder, meta, text, 0))
        fixes = r"\vfill\head{" + fields["fix_heading"] + "}" + panels
    count = _construction_pages(text)
    for number in range(1, count + 1):
        steps = "\n".join(
            rf"\buildstage{{{i}}}{{@@build_image{i}@@}}{{@@build_title{i}@@}}{{@@build_text{i}@@}}"
            for i in range(4 * number - 3, min(4 * number, len(stages)) + 1)
        )
        links = ["construction_return"]
        if number > 1:
            links.insert(0, "construction_previous")
        if number < count:
            links.append("construction_next")
        navigation = r"\hfill".join(rf"\underline{{@@{key}@@}}" for key in links)
        heading = "@@construction_title@@" + (f" {number}/{count}" if count > 1 else "")
        pages.append(
            template.replace("@@build_stages@@", steps)
            .replace("@@build_heading@@", heading)
            .replace("@@build_navigation@@", navigation)
            .replace("@@build_fixes@@", fixes if number == count else "")
        )
    construction = "\n".join(pages)
    if "extension" in meta:
        return body.replace(r"\extensionpage", construction + "\n" + r"\extensionpage")
    return body + "\n" + construction


def _add_extension(folder: Path, meta: dict, fields: dict[str, str], body: str) -> str:
    """Replace the closing placeholder of a card with its illustrated extension page."""
    if (
        meta["layout"] != "card"
        or body.splitlines().count(r"\extensionpage") != 1
        or not body.rstrip().endswith(r"\extensionpage")
    ):
        raise ValueError("End the card with a single extension page.")
    fields["extension_image"] = _illustration(folder, meta["extension"], "extension")
    return body.replace(r"\extensionpage", (TEMPLATES / "extension.tex").read_text(encoding="utf-8"))


def _check_guide_layout(body: str, text: dict) -> None:
    """Require every construction page in order and the cutting sheet last in layout.tex."""
    pages = re.findall(r"@@page(\d+)@@", body)
    if pages != [str(i + 1) for i in range(len(text["pages"]))]:
        raise ValueError("List every construction page once in order in layout.tex.")
    if not body.rstrip().endswith(r"\cuttingsheet"):
        raise ValueError("The cutting sheet must be the last page of the guide.")


def _fill_template(layout: str, body: str, fields: dict[str, str]) -> str:
    """Insert the shared panels, the lab arrangement and every field into the layout template."""
    common = (TEMPLATES / "common.tex").read_text(encoding="utf-8")
    template = (TEMPLATES / f"{layout}.tex").read_text(encoding="utf-8").replace("@@common@@", common)
    template = template.replace("@@layout@@", body)
    return re.sub(r"@@(\w+)@@", lambda match: fields[match[1]], template)


def _link_construction(doc: pymupdf.Document, labels: dict, count: int) -> None:
    """Connect successive picture pages and give each one a route back to the trial."""
    for index in range(count + 1):
        page = doc[index]
        links = {"construction_link": 1} if index == 0 else {"construction_return": 0}
        if index > 1:
            links["construction_previous"] = index - 1
        if 0 < index < count:
            links["construction_next"] = index + 1
        for key, target in links.items():
            (rect,) = page.search_for(labels[key])
            page.insert_link({"kind": pymupdf.LINK_GOTO, "from": rect, "page": target})


def _card_bookmarks(doc: pymupdf.Document, meta: dict, text: dict, labels: dict, expected: int) -> None:
    """Bookmark the card with its optional construction and extension pages."""
    entries = [[1, text["title"], 1]]
    if "construction" in text:
        count = _construction_pages(text)
        for number in range(1, count + 1):
            title = labels["construction_title"] + (f" {number}/{count}" if count > 1 else "")
            entries.append([2, title, number + 1])
    if "extension" in meta:
        entries.append([2, text["extension_title"], expected])
    doc.set_toc(entries)


def _guide_bookmarks(doc: pymupdf.Document, body: str, meta: dict, text: dict, labels: dict) -> None:
    """Link troubleshooting remedies to their steps and bookmark the guide sections in layout order."""
    headings = {f"@@page{i}@@": name for i, (name, _) in enumerate(text["pages"], 1)}
    headings.update(
        {
            r"\trialpage": text["run"],
            r"\sciencepage": text["science"],
            r"\cuttingsheet": labels["guide"]["print"],
        }
    )
    # Follow the layout order, including translations and changes to the number of steps.
    tokens = [line.strip() for line in body.splitlines() if line.strip() in headings]
    if len(tokens) != len(doc) - 1 or set(tokens) != headings.keys():
        raise ValueError("List each guide section once on its own line in layout.tex.")
    names = [headings[key] for key in tokens]
    science = doc[tokens.index(r"\sciencepage") + 1]
    for step in {hint["step"] for hint in meta.get("troubleshooting", []) if "step" in hint}:
        key = f"@@page{(step - 1) // 3 + 1}@@" if step <= len(text["steps"]) else r"\trialpage"
        matches = science.search_for(f"{labels['step_link']} {step:02}")
        if not matches:
            raise ValueError(f"Missing troubleshooting link for step {step}.")
        for rect in matches:
            science.insert_link({"kind": pymupdf.LINK_GOTO, "from": rect, "page": tokens.index(key) + 1})
    doc.set_toc(
        [[1, text["title"], 1]]
        + [[2, name.lstrip("".join(MARKS.values()) + " "), i] for i, name in enumerate(names, 2)]
    )


def _link_sheet_terms(page: pymupdf.Page, labels: dict, target: int) -> None:
    """Link whole template words, including inflected forms, to the printable page."""
    for x0, y0, x1, y1, word, *_ in page.get_text("words"):
        if word.strip(".,:;!?()").casefold() not in labels["sheet_terms"]:
            continue
        page.draw_line((x0, y1 - 1), (x1, y1 - 1), color=rgb("teal"), width=0.9)
        bounds = pymupdf.Rect(x0, y0, x1, y1)
        page.insert_link({"kind": pymupdf.LINK_GOTO, "from": bounds, "page": target})


def _link_forward(doc: pymupdf.Document, meta: dict, text: dict, labels: dict, last_instruction: int) -> None:
    """Link the instruction pages to the printable sheet or extension and the last one back to the opening."""
    layout = meta["layout"]
    forward = "sheet_link" if layout == "guide" else "extension_link"
    for page in doc:
        if page.number > last_instruction:
            break
        last = page.number == last_instruction
        target = 0 if last else last_instruction
        label = labels["back_to_lab" if last else forward]
        if layout == "guide" and not last:
            _link_sheet_terms(page, labels, target)
        shared_slot = "craft" in meta and not last
        if shared_slot:
            label = label.removesuffix(" →")
        _footer_link(page, 201, 246 if shared_slot else 281, label, target)
        if shared_slot:
            _footer_link(page, 252, 294, text["craft_link"], len(doc) - 1)


def _assemble_pdf(folder: Path, body: str, expected: int, meta: dict, text: dict, labels: dict, project: dict) -> None:
    """Add footers, links, bookmarks and printable sheets to the compiled lab, then save the guide."""
    layout = meta["layout"]
    with pymupdf.open(folder / "out/lab.pdf") as doc:
        if len(doc) != expected:
            raise ValueError(f"Expected {expected} pages, got {len(doc)}.")
        for page in doc:
            footer(page, project)
        if "construction" in text:
            _link_construction(doc, labels, _construction_pages(text))
            if "checks" in text:
                _check_fault_drawings(doc[_construction_pages(text)], len(meta["troubleshooting"]))
        if layout == "card" and expected > 1:
            _card_bookmarks(doc, meta, text, labels, expected)
        if layout == "guide":
            _check_fault_drawings(doc[-2], len(meta["troubleshooting"]))
            # Refresh the final page's annotations before copying it into the standalone sheet.
            doc.reload_page(page)
            _attach_sheet(folder, doc, meta["sheet"])
            _guide_bookmarks(doc, body, meta, text, labels)
        last_instruction = len(doc) - 1
        if "craft" in meta:
            _craft_sheet(folder, doc, meta, text, labels, project)
        if layout == "guide" or "craft" in meta:
            # Export only the printable pages, before adding links back to the full guide.
            with pymupdf.open() as template:
                template.insert_pdf(doc, from_page=last_instruction if layout == "guide" else len(doc) - 1)
                template.save(folder / "out/template.pdf", garbage=4, deflate=True)
        # Scan the body before adding a footer that may itself say “Template”.
        if "craft" in meta and layout == "card":
            for index in range(len(doc) - 1):
                _link_sheet_terms(doc[index], labels, len(doc) - 1)
        if layout == "guide" or "extension" in meta:
            _link_forward(doc, meta, text, labels, last_instruction)
        if "craft" in meta:
            if layout == "card" and "extension" not in meta:
                _footer_link(doc[0], 201, 288, text["craft_link"], len(doc) - 1)
            _footer_link(doc[-1], 201, 281, labels["back_to_lab"], 0)

        doc.save(folder / "guide.pdf", garbage=4, deflate=True)


def typeset(folder: Path, meta: dict, text: dict, labels: dict, project: dict, illustrated: bool) -> None:
    """Render a card or illustrated guide from the lab data and shared editorial settings."""
    layout = meta["layout"]
    if layout not in ("card", "guide"):
        raise ValueError(f"Unknown layout: {layout}")
    (folder / "out").mkdir(exist_ok=True)
    fields = _common_fields(folder, meta, text, labels, project)
    picture = "out/lab.png" if illustrated else _illustration(folder, meta["image"], "cover")
    fields["imagepath"] = _taped_photo(folder, picture)
    fields["roomypath"] = _taped_photo(folder, picture, roomy=True)
    if "comparison" in meta:
        fields["comparison"] = _illustration(folder, meta["comparison"], "comparison")
    age_fields, ages = _age_fields(meta, labels | text, project)
    fields.update(age_fields)
    if layout == "card":
        fields.update(_card_fields(folder, text, ages, project))
        expected = 1
    else:
        fields.update(_guide_fields(folder, meta, text))
        # TeX produces the core guide. The optional print page is appended after compilation.
        expected = len(text["pages"]) + 4
        fields["total"] = f"{expected + int('craft' in meta):02}"

    body = (folder / "layout.tex").read_text(encoding="utf-8")
    if "construction" in text or any((folder / "drawings").glob("build-*.svg")):
        body = _add_construction(folder, meta, text, fields, body)
        expected += _construction_pages(text)
    if "extension" in meta:
        body = _add_extension(folder, meta, fields, body)
        expected += 1
    elif r"\extensionpage" in body:
        raise ValueError("An extension needs its own illustration.")
    if layout == "guide":
        _check_guide_layout(body, text)
    _fit_pages(folder, layout, body, fields, expected)
    _assemble_pdf(folder, body, expected, meta, text, labels, project)
