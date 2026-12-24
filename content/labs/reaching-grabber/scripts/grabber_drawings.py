"""Draw the cutting sheet for the grabber parts at print scale.

Purpose: Give the child coloured part outlines whose holes and marks match the checked model.
Scope: Read centimetres from out/geometry.json and work in millimetres. The pictures of the steps are
    editable SVG files in drawings/ and use the same part sizes and colours.
Usage: The builder runs this script in a temporary working copy before model and PDF creation.
Outputs: Write template.svg to drawings/generated in the working copy only.
Failure: Let missing measurements and file failures reach the builder.
Used by: Both languages and both editions of the reaching grabber construction guide.
"""

import json
from math import hypot
from pathlib import Path

from grabber import Dimensions

INK = "#153449"
CUT = "#BC3B25"
FOLD = "#1C62A4"
BOARD, BLUE, GOLD, TEAL, PURPLE = "#F1D9B4", "#A9D3F7", "#FAC151", "#8FD6CE", "#D8C9F8"


def _rect(x: float, y: float, w: float, h: float, fill: str) -> str:
    """Outline one part by its upper left corner."""
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" fill="{fill}"/>\n'


def _hole(x: float, y: float) -> str:
    """Mark a hole that an adult pierces."""
    return f'<circle cx="{x:g}" cy="{y:g}" r="1.6" fill="{INK}" stroke="none"/>\n'


def _label(x: float, y: float, text: str, size: float = 6) -> str:
    """Name a hole or part."""
    return (
        f'<text x="{x:g}" y="{y:g}" text-anchor="middle" fill="{INK}" stroke="none" '
        f'font-family="Noto Sans, sans-serif" font-weight="bold" font-size="{size:g}">{text}</text>\n'
    )


def _deck(d: Dimensions, x: float, y: float) -> str:
    """Draw the base with its rear edge on top, the tube line and the places for the bridge feet."""
    width, half = 10 * d["deck_width"], 5 * d["deck_width"]
    art = _rect(x, y, width, 10 * (d["deck_front"] - d["deck_rear"]), BOARD)
    line = y + 10 * (d["tube_end"] - d["deck_rear"])
    art += f'<path d="M{x:g} {line:g}h{width:g}" stroke="{FOLD}" stroke-width="0.8"/>\n'
    wall = 10 * (d["slider_width"] / 2 + d["guide_clearance"])
    for guide in d["guide_x"]:
        top = y + 10 * (guide - d["bridge_length"] / 2 - d["deck_rear"])
        for side in (-1, 1):
            start = x + half + side * wall
            art += (
                f'<path d="M{start + side * 12:g} {top:g}H{start:g}v{10 * d["bridge_length"]:g}h{side * 12}" '
                f'stroke="{FOLD}"/>\n'
            )
    for side in (-1, 1):
        across, along = x + half + side * 10 * d["pivot_offset"], y - 10 * d["deck_rear"]
        art += _hole(across, along) + _label(across, along - 4, "1")
    return art


def _jaw(d: Dimensions, x: float, y: float) -> str:
    """Draw a jaw with a matched pair of notches for the elastic band."""
    rear, half = 10 * d["jaw_rear"], 10 * d["jaw_half_width"]
    length = 10 * (d["jaw_front"] - d["jaw_rear"])
    art = (
        f'<path d="M{x:g} {y:g}h2.5v2h3v-2H{x + length - 3:g}l3 3v{2 * half - 6:g}l-3 3'
        f'H{x + 5.5:g}v-2h-3v2H{x:g}Z" fill="{BLUE}"/>\n'
    )
    for name, place in (("1", 0), ("2", 10 * d["coupler_x"])):
        art += _hole(x - rear + place, y + half) + _label(x - rear + place + 6, y + half + 2, name)
    return art


def _bridge(d: Dimensions, x: float, y: float) -> str:
    """Draw a thin card bridge with two feet, two short walls and a top."""
    wall = 10 * (d["board"] + d["guide_clearance"])
    top = 20 * (d["slider_width"] / 2 + d["guide_clearance"])
    width = 10 * d["bridge_length"]
    art = _rect(x, y, width, 24 + 2 * wall + top, PURPLE)
    for fold in (12, 12 + wall, 12 + wall + top, 12 + 2 * wall + top):
        for start in (0.6, 3.2, 5.8):
            art += f'<path d="M{x + start:g} {y + fold:g}h1.6" stroke="{FOLD}"/>\n'
    return art + _label(x + width / 2, y + 12 + wall + top / 2 + 2, "B", 5)


def template(d: Dimensions) -> str:
    """Arrange every part with a cutting gap on one A4 sheet."""
    art = _deck(d, 16, 42)
    art += "".join(_jaw(d, 16, y) for y in (126, 154))
    length, width = 10 * d["slider_length"], 10 * d["slider_width"]
    art += _rect(16, 184, length, width, TEAL) + _hole(16 + 10 * d["string_inset"], 184 + width / 2)
    pin = 16 + length - 10 * d["slider_front"]
    art += _hole(pin, 184 + width / 2) + _label(pin - 6, 186 + width / 2, "3")
    reach, half = 10 * hypot(d["pivot_offset"], d["coupler_x"] - d["slider_open"]), 10 * d["link_half_width"]
    for y in (213, 236):
        art += _rect(16, y, round(reach + 2 * half, 1), 2 * half, GOLD)
        art += _hole(16 + half, y + half) + _hole(16 + half + reach, y + half)
        art += _label(16 + half + 6, y + half + 2, "2") + _label(10 + half + reach, y + half + 2, "3")
    art += "".join(_bridge(d, x, 126) for x in (168, 182))
    art += _rect(160, 42, 20, 30, GOLD) + _label(170, 60, "P", 8)
    art += "".join(_rect(x, 84, 10 * d["tab_length"], width, GOLD) for x in (160, 172))
    square = f'<rect x="110" y="196" width="50" height="50" fill="none" stroke="{INK}"/>\n'
    return art + square + _label(135, 223, "5 × 5 cm")


def main() -> None:
    """Write the sheet with its 50 × 50 mm calibration square."""
    d = json.loads(Path("out/geometry.json").read_text(encoding="utf-8"))
    folder = Path("drawings/generated")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "template.svg").write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" width="210mm" height="297mm" viewBox="0 0 210 297" fill="none" '
        f'stroke="{CUT}" stroke-width="0.45" stroke-linejoin="round" stroke-linecap="round">\n{template(d)}</svg>\n',
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
