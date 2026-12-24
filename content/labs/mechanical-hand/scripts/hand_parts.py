"""Draw the full-size hand pattern and the opening picture.

Purpose: Align the five pull paths, folds and exit holes of the finished hand
    with the full-size cutting sheet.
Scope: Work in millimetres from the same centimetre data as the local Blender scene.
    The drawings of the building steps are fixed files beside the generated ones.
Usage: The shared builder runs this script in an isolated copy of the lab.
Outputs: Write the cutting sheet and the opening to drawings/generated.
Failure: Missing dimensions and file errors propagate to the calling build.
Used by: The mechanical hand guide in both illustrated and vector editions.
"""

import json
from pathlib import Path

D = json.loads(Path("out/geometry.json").read_text(encoding="utf-8"))
INK = "#153449"
BLUE = "#1C62A4"
RED = "#BC3B25"
TEAL = "#00736D"
VIOLET = "#6D3495"
PAPER = "#FFFAEF"
HALF = 5 * D["palm"]
W = 5 * D["width"]
L = 10 * D["segment"]
F = 5 * D["finger"]
T = 5 * D["thumb"]
PITCH = 10 * D["pitch"]
TIP = HALF + 2 * L
ROWS = [(i - 1.5) * PITCH for i in range(4)]


def _save(name, art, w=220, h=134):
    """Preserve the print scale and allow the shared layout to resize the step figures."""
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}mm" height="{h}mm" '
        f'viewBox="0 0 {w} {h}" stroke="{INK}" stroke-width="1" stroke-linejoin="round" '
        f'stroke-linecap="round" fill="none">{art}</svg>'
    )
    Path(f"drawings/generated/{name}.svg").write_text(svg, encoding="utf-8")


def _text(x, y, label, size=14, colour=BLUE):
    """Keep dimension text centred in both the SVG and its PDF conversion."""
    return (
        f'<text x="{x}" y="{y}" text-anchor="middle" fill="{colour}" stroke="none" '
        f'font-family="Noto Sans, sans-serif" font-weight="bold" font-size="{size}">{label}</text>'
    )


def _path(commands, colour=INK, weight=1, fill="none"):
    """Keep line weight independent of the enclosing group."""
    return f'<path d="{commands}" stroke="{colour}" stroke-width="{weight}" fill="{fill}"/>'


def _hand(stage):
    """Draw the printed side of the hand centred at zero with the broad thumb pointing left."""
    sheet = stage == "sheet"
    # One uninterrupted cutting path leaves all five digits attached.
    commands = f"M{-HALF} {-W}"
    for y in ROWS:
        commands += f"H{TIP} V{y + F} H{HALF}"
        if y != ROWS[-1]:
            commands += f"V{y + PITCH - F}"
    commands += f"H{-HALF} V{T} H{-TIP} V{-T} H{-HALF} Z"
    result = _path(commands, RED, 0.5 if sheet else 1.1, PAPER)
    for sign, rows in [(-1, [0]), (1, ROWS)]:
        half_width = T if sign < 0 else F
        for y in rows:
            result += f'<g transform="translate(0 {y}) scale({sign} 1)">'
            for x in (HALF, HALF + L):
                # Explicit dashes survive conversion to PDF as distinct fold marks.
                dashes = round(half_width / 2)
                for k in range(dashes):
                    top = -half_width + (2 * k + 0.5) * half_width / dashes
                    result += _path(f"M{x} {top}v{half_width / dashes}", INK, 0.5 if sheet else 1)
            exit_x = HALF - D["exit"] * 10
            if sheet:
                result += _path(f"M{exit_x - 3} 0h6M{exit_x} -3v6", INK, 0.45)
            else:
                result += f'<circle cx="{exit_x}" cy="0" r="{5 * D["hole"]}" fill="#153449"/>'
            if not sheet:
                result += _path(f"M{TIP - 4} 0 H{exit_x}", RED, 2)
                result += f'<circle cx="{TIP - 4}" cy="0" r="1.8" fill="{RED}"/>'
            for n in (-1, 0, 1):
                x = HALF + L * (n + 0.5)
                g = 5 * D["guide"]
                r = 5 * D["diameter"]
                result += _path(
                    f"M{x - g} {-r}h{2 * g}v{2 * r}h{-2 * g}Z",
                    TEAL,
                    0.35 if sheet else 0.9,
                    "#82DFCF" if sheet else "#29BCB1",
                )
                if not sheet:
                    result += _path(f"M{x - g + 1} -1h{2 * g - 2}", "#B9F5EF", 0.9)
                    result += _path(f"M{x - 2.4} -7h4.8v14h-4.8Z", "#9B630A", 0.6, "#FFCE40")
            if not sheet:
                result += _path(
                    f"M{TIP - 7} {-half_width + 1}h5.5v{2 * half_width - 2}h-5.5Z", "#9B630A", 0.6, "#FFCE40"
                )
            result += "</g>"
    return result


def _sheet():
    """Lay the card shape beside the calibration square and three real-size samples."""
    art = f'<g transform="translate(80 146) rotate(-90)">{_hand("sheet")}</g>'
    art += _path("M139 57h50v50h-50Z", INK, 0.45) + _text(164, 84, "5 × 5 cm", 5.2)
    art += _path("M28 56v180", RED, D["cord"] * 10) + _text(28, 48, "18 cm", 5.1)
    art += _path("M151 129v60", VIOLET, 1.9) + _text(171, 160, "6 cm", 5.1)
    art += _path("M148.5 215h5v10h-5Z", TEAL, 0.45, "#82DFCF") + _text(171, 222, "1 cm", 5.1)
    art += _text(80, 44, "75 mm", 5.1) + _text(80, 252, "19 cm", 5.1)
    art += _path("M42.5 47v-6m0 4h75m0 2v-6M37 51h-4m2 0v190m2 0h-4M35 241v9h34", BLUE, 0.45)
    _save("template", art, 210, 297)


def _ball(x, y):
    """Draw the irregular silhouette and creases of the crumpled test sheet."""
    return (
        f'<g transform="translate({x} {y}) scale({D["ball"] / 6})">'
        + _path("M-28 -8L-19 -22 -8 -27 8 -29 18 -22 27 -12 29 5 24 16 11 26 -6 29 -21 20 -29 10Z", INK, 1.2, "#FFFAEF")
        + _path(
            "M-25 -9L-8 -4 1 -18 13 -9 24 -13M-8 -4L-12 9 2 17 10 5 25 12M-12 9L-23 13M8 -27L1 -18M2 17L-5 27M13 -9L10 5",
            "#7992AB",
            1.3,
        )
        + "</g>"
    )


def main() -> None:
    """Prepare the opening and the sheet together using the local measurements."""
    Path("drawings/generated").mkdir(exist_ok=True)
    _sheet()
    cover = '<path data-map="hide" d="M0 0H250V175H0Z" stroke="#C8E4F2" stroke-width="0" fill="#C8E4F2"/>'
    half = 5 * D["grip_width"]
    top = W - 10 * D["grip_overlap"]
    length = 10 * D["grip_length"]
    # The stick lies behind the card, so the hand hides its taped end.
    art = f'<rect x="{125 - half}" y="{94 + top}" width="{2 * half}" height="{length}" rx="{half}" fill="#C98F55"/>'
    art += _path(
        "M115 94Q104 145 52 159M135 64Q141 23 203 15M135 84Q157 28 218 29M135 104Q155 157 199 160M135 124Q145 148 161 162",
        RED,
        2,
    )
    art += f'<g transform="translate(125 94)">{_hand("cover")}</g>' + _ball(54, 39)
    cover += f'<g transform="translate(16 -3) scale(.87)">{art}</g>'
    _save("cover", cover, 250, 175)


if __name__ == "__main__":
    main()
