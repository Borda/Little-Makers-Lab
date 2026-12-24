"""Draw the cutting sheet for the crank parts at print scale.

Purpose: Give the child a matching set of coloured part outlines with the hole centres in place.
Scope: Read centimetres from out/geometry.json and work in millimetres. The pictures of the steps are
    editable SVG files in drawings/ and use the same part sizes and colours.
Usage: The builder runs this script in a temporary working copy before model and PDF creation.
Outputs: Write template.svg to drawings/generated in the working copy only.
Failure: Let missing measurements and file failures reach the builder.
Used by: Both languages and both editions of the piston and crank construction guide.
"""

import json
from pathlib import Path

INK = "#153449"
BLUE = "#1C62A4"
CUT = "#BC3B25"
HOLE_COLOURS = {"O": "#1C62A4", "A": "#066E69", "B": "#94335F"}


def _text(x: float, y: float, label: str, colour: str = BLUE) -> str:
    """Set each label in the print family of the guide."""
    return (
        f'<text x="{x:g}" y="{y:g}" text-anchor="middle" fill="{colour}" stroke="none" '
        f'font-family="Noto Sans, sans-serif" font-weight="bold" font-size="5">{label}</text>'
    )


def _part(x: float, y: float, size: list[float], fill: str, holes: tuple[float, ...] = (), edge: str = CUT) -> str:
    """Place a part by its left edge and centre line and mark each hole centre."""
    w, h = size
    dots = "".join(f'<circle cx="{x + i:g}" cy="{y:g}" r="1.6" fill="{INK}" stroke="none"/>' for i in holes)
    return f'<rect x="{x:g}" y="{y - h / 2:g}" width="{w:g}" height="{h:g}" fill="{fill}" stroke="{edge}"/>{dots}'


def _sheet(d: dict) -> str:
    """Arrange the seven parts with every size outside its outline, so the glued faces stay clean."""
    crank, rod, piston, rail = ([10 * side for side in d[key]] for key in ("crank", "rod", "piston", "rail"))
    square = [10 * d["spacer"]] * 2
    centre, inset = crank[0] / 2, 10 * d["rod_inset"]
    offsets = dict(zip("OAB", (0, *(10 * i for i in d["offsets"])), strict=True))
    art = _part(0, 0, crank, "#F4704E", tuple(centre + i for i in offsets.values()))
    for mark, offset in offsets.items():
        art += _text(centre + offset, -4, mark, INK)
    for i, mark in enumerate("AB"):
        art += _text(122, 8 * i - 2, f"O{mark} = {offsets[mark] / 10:g} cm".replace(".", ","), HOLE_COLOURS[mark])
    art += _part(0, 36, rod, "#FAC151", (inset, rod[0] - inset))
    art += _part(0, 79, piston, "#A9D3F7", (10 * d["piston_inset"],))
    for x in (85, 113):
        art += _part(x, 79, square, "#FFFAEF", (square[0] / 2,))
    for y in (121, 151):
        art += _part(0, y, rail, "#41B6AC")
    # The fish waits at this tick on the lower rail.
    tick = rail[0] - 10 * d["fish_from_right"]
    art += f'<path d="M{tick:g} {151 - rail[1] / 2:g}V{151 + rail[1] / 2:g}" stroke="{INK}" stroke-width="0.8"/>'
    for x, y, shape in ((centre, 0, crank), (60, 36, rod), (35, 79, piston), (75, 121, rail), (75, 151, rail)):
        art += _text(x, y - shape[1] / 2 - 2, f"{shape[0] / 10:g} × {shape[1] / 10:g} cm")
    return art + _text(106.5, 95, "1,5 × 1,5 cm")


def main() -> None:
    """Write the sheet with its 50 × 50 mm calibration square."""
    d = json.loads(Path("out/geometry.json").read_text(encoding="utf-8"))
    folder = Path("drawings/generated")
    folder.mkdir(parents=True, exist_ok=True)
    parts = f'<g transform="translate(30 53)">{_sheet(d)}</g>'
    square = _part(80, 245, [50, 50], "none", edge=INK) + _text(105, 247, "5 × 5 cm")
    (folder / "template.svg").write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" width="210mm" height="297mm" viewBox="0 0 210 297" fill="none" '
        f'stroke="{INK}" stroke-width="0.45" stroke-linejoin="round" stroke-linecap="round">{parts}{square}</svg>\n',
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
