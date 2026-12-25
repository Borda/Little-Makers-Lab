"""Draw the full-size cutting sheet from the model's tooth profile and fish.

Purpose: Give the child three matching gears to glue on cardboard and a paper strip that spaces their pins.
Scope: Read nominal centimetres from the isolated lab's out/geometry.json and draw in millimetres. Take every
    tooth and fish from the model. The pictures of the steps are editable SVG files in drawings/ and use the
    same outlines and colours.
Usage: The shared builder runs this script in a prepared copy of gear-direction.
Outputs: Write template.svg to drawings/generated in the working copy only.
Failure: Missing dimensions, a malformed tooth profile or write errors stop the build.
Used by: Both languages and both editions of the gear-direction guide.
"""

import json
from pathlib import Path

from gear_direction import fish_outline, tooth_outline

INK = "#153449"
BLUE = "#1C62A4"
CUT = "#BC3B25"
# Each gear has its own paper, fish and fish outline colour.
COLOURS = (("#CDE9FB", "#3F8FD0", "#1F4E86"), ("#FFD9B0", "#F0803C", "#9C2F22"), ("#BFE8CF", "#2C935C", "#1F6B45"))
CENTRES = ((57, 80), (153, 80), (57, 176))
# The middle dot of the strip.
STRIP = (105, 246)


def _points(outline: list[tuple[float, float]]) -> str:
    """Turn centimetres with y up into print millimetres with y down."""
    return " ".join(f"{10 * x:.3f},{-10 * y:.3f}" for x, y in outline)


def _centre(d: dict) -> str:
    """Mark the hole and the point where the adult starts it."""
    return f'<circle r="{10 * d["bore_radius"]:g}" fill="white"/><circle r="0.9" fill="{INK}" stroke="none"/>'


def _gear(d: dict, place: tuple[float, float], colours: tuple[str, str, str]) -> str:
    """Draw one gear with its fish swimming clockwise."""
    paper, body, edge = colours
    rise = 10 * d["fish_radius"]
    return (
        f'<g transform="translate({place[0]} {place[1]})"><polygon points="{_points(tooth_outline(d))}" fill="{paper}"/>'
        f'<g stroke="{edge}" stroke-width="0.6"><polygon points="{_points(fish_outline(d))}" fill="{body}"/>'
        f'<path d="M3.5 {-rise - 0.5:g}L-2.5 {-rise - 3:g}L-2 {-rise + 3:g}Z" fill="{paper}" stroke="none"/>'
        f'<circle cx="9.6" cy="{-rise - 1.4:g}" r="2.1" fill="white"/></g>'
        f'<circle cx="10" cy="{-rise - 1.4:g}" r="0.9" fill="{INK}" stroke="none"/>{_centre(d)}</g>'
    )


def _sheet(d: dict) -> str:
    """Place the gears, the spacing strip and the calibration square with cutting gaps between them."""
    art = "".join(_gear(d, place, colours) for place, colours in zip(CENTRES, COLOURS, strict=True))
    long, high = (10 * size for size in d["strip"])
    x, y = STRIP
    dots = "".join(
        f'<circle cx="{x + 10 * step * d["centre_spacing"]:g}" cy="{y}" r="1.5" fill="{INK}" stroke="none"/>'
        for step in (-1, 0, 1)
    )
    art += (
        f'<rect x="{x - long / 2:g}" y="{y - high / 2:g}" width="{long:g}" height="{high:g}"/>'
        f'<path d="M{x - long / 2 + 1:g} {y}H{x + long / 2 - 1:g}" stroke="{INK}"/>{dots}'
    )
    return art + (
        f'<rect x="128" y="172" width="50" height="50" stroke="{INK}"/>'
        f'<text x="153" y="199" text-anchor="middle" fill="{BLUE}" stroke="none" '
        'font-family="Noto Sans, sans-serif" font-weight="bold" font-size="5">5 × 5 cm</text>'
    )


def main() -> None:
    """Write the A4 sheet at print scale."""
    d = json.loads(Path("out/geometry.json").read_text(encoding="utf-8"))
    folder = Path("drawings/generated")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "template.svg").write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" width="210mm" height="297mm" viewBox="0 0 210 297" fill="none" '
        f'stroke="{CUT}" stroke-width="0.45" stroke-linejoin="round" stroke-linecap="round">{_sheet(d)}</svg>\n',
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
