"""Draw the grabber template and each move from parts to reach test.

Purpose: Transfer the checked pin positions to the actual-size sheet and assembly diagrams.
Scope: Source dimensions in centimetres, displayed in millimetres.
Usage: Run make lab reaching-grabber.
Outputs: Full-size tracing sheet and numbered guide illustrations.
Failure: Missing dimensions or invalid source geometry prevents drawing.
Used by: Standalone, chapter and book typesetting.
"""

import json
from pathlib import Path

from grabber import Dimensions, pose

INK = "#26374A"
CUT = "#A8312B"
BOARD = "#DEC3A2"
GOLD = "#E8B748"
BLUE = "#1F66A2"
WHITE = "#FFF9EC"


def svg(name: str, width: int, height: int, body: str) -> None:
    """Save an editable SVG with dimensions expressed in millimetres."""
    Path(f"drawings/generated/{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}mm" height="{height}mm" '
        f'viewBox="0 0 {width} {height}" stroke="{INK}" stroke-width="1" stroke-linejoin="round">\n'
        f"{body}\n</svg>\n",
        encoding="utf-8",
    )


def rect(x: float, y: float, w: float, h: float, fill: str) -> str:
    """Draw board at a measured position."""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"/>\n'


def dot(x: float, y: float, r: float = 1.5, fill: str = WHITE) -> str:
    """Draw a hole or fastener head."""
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"/>\n'


def label(x: float, y: float, text: str, size: float = 8) -> str:
    """Draw a centred part index or measurement."""
    return (
        f'<text x="{x}" y="{y}" text-anchor="middle" fill="{INK}" stroke="none" '
        f'font-family="Noto Sans, sans-serif" font-weight="bold" font-size="{size}">{text}</text>\n'
    )


def arrow(path: str, tip: str) -> str:
    """Draw the movement direction."""
    return (
        f'<path d="{path}" fill="none" stroke="{BLUE}" stroke-width="2.4"/>\n'
        f'<path d="{tip}Z" fill="{BLUE}" stroke="none"/>\n'
    )


def jaw(d: Dimensions, pivot_y: float, *, fill: str = BLUE, angle: float = 0, marks: bool = False) -> str:
    """Draw a jaw with a matched pair of shallow return-band notches."""
    rear, front = d["jaw_rear"] * 10, d["jaw_front"] * 10
    half = d["jaw_half_width"] * 10
    a, b = rear + 2.5, rear + 5.5
    body = (
        f'<path d="M{rear} {-half}H{a}v2H{b}v-2H{front - 2}'
        f"Q{front} {-half} {front} {-half + 2}V{half - 2}Q{front} {half} {front - 2} {half}"
        f'H{b}v-2H{a}v2H{rear}Z" fill="{fill}"/>\n'
    )
    body += dot(0, 0, d["bore_radius"] * 10) + dot(d["coupler_x"] * 10, 0, d["bore_radius"] * 10)
    if marks:
        body += label(8, 2, "1", 5) + label(d["coupler_x"] * 10 + 7, 2, "2", 5)
    return f'<g transform="translate(0 {pivot_y}) rotate({angle})">\n{body}</g>\n'


def deck(d: Dimensions, fill: str = BOARD) -> str:
    """Draw the board, mounting horns and reference line at the tube mouth."""
    rear, front, half = d["deck_rear"] * 10, d["deck_front"] * 10, d["deck_width"] * 5
    body = rect(rear, -half, front - rear, half * 2, fill)
    body += f'<path d="M{d["tube_end"] * 10} {-half}v{half * 2}" stroke="{BLUE}" stroke-width=".6"/>\n'
    for side in (-1, 1):
        y = side * d["pivot_offset"] * 10
        body += dot(0, y, d["bore_radius"] * 10)
        if fill == "none":
            body += label(-7, y + 1.5, "1", 5)
    for x in d["guide_x"]:
        body += f'<path d="M{x * 10} -14v2m0 24v2" stroke="{BLUE}" stroke-width="1.2"/>\n'
    return body


def links(d: Dimensions, *, fill: str = GOLD, angle: float = 0) -> str:
    """Draw the mirrored links from the common pin to each jaw pin."""
    slider, x, y = pose(d, angle)
    spans = " ".join(f"M{slider * 10:.3f} 0L{x * 10:.3f} {side * y * 10:.3f}" for side in (-1, 1))
    body = f'<path d="{spans}" fill="none" stroke="{fill}" stroke-width="12" stroke-linecap="round"/>\n'
    body += "".join(dot(x * 10, side * y * 10) for side in (-1, 1))
    return body + dot(slider * 10, 0)


def slider(d: Dimensions, slider_x: float, fill: str = BLUE, *, marks: bool = False) -> str:
    """Draw the axial slider and two separate holes."""
    end = slider_x * 10
    body = rect(
        end - d["slider_length"] * 10 + 4.5,
        -d["slider_width"] * 5,
        d["slider_length"] * 10,
        d["slider_width"] * 10,
        fill,
    )
    body += dot(end - 59, 0) + dot(end, 0, d["bore_radius"] * 10)
    if marks:
        body += label(end - 7, 1.5, "3", 5)
    return body


def bridge(d: Dimensions, x: float, fill: str = GOLD) -> str:
    """Draw a guide bridge crossing the drawbar."""
    w = d["bridge_length"] * 10
    return rect(x - w / 2, -12, w, 24, fill)


def head(d: Dimensions, stage: int) -> str:
    """Assemble views as parts are added in reading order."""
    y = d["pivot_offset"] * 10
    tube = rect(-170, -20, 130, 40, "#BD8E57")
    tube += '<path d="M-170 -20q4 5 0 10t0 10t0 10t0 10" stroke="#FFF9EC" fill="none"/>'
    body = tube + deck(d)
    if stage >= 2:
        body += jaw(d, -y, marks=stage == 2) + jaw(d, y, marks=stage == 2)
    if stage >= 3:
        body += slider(d, d["slider_open"], marks=stage == 3) + links(d)
    if stage >= 4:
        body += "".join(bridge(d, x * 10) for x in d["guide_x"])
        body += '<path d="M-18.5 -45V45m-2 -90V45" fill="none" stroke="#A8312B" stroke-width="1.5"/>'
    if stage >= 5:
        body += '<path d="M-163 0H-37" stroke="#FFF9EC" stroke-width="2"/>'
    return body


def template(d: Dimensions) -> None:
    """Place two jaws, board, links and small parts on an A4 sheet."""
    body = '<g stroke="#A8312B" stroke-width=".35">\n'
    body += f'<g transform="translate(101 98) rotate(90)">{deck(d, "none")}</g>\n'
    for y in (133, 154):
        body += f'<g transform="translate(38 0)">{jaw(d, y, fill="none", marks=True)}</g>\n'
    body += f'<g transform="translate(89 178)">{slider(d, 0, "none", marks=True)}</g>\n'
    length = (d["pivot_offset"] ** 2 + (d["coupler_x"] - d["slider_open"]) ** 2) ** 0.5 * 10
    for y in (201, 219):
        body += rect(25, y, length + 12, 12, "none") + dot(31, y + 6) + dot(31 + length, y + 6)
    for x in (91, 105, 119):
        body += rect(x, 200, 5.5, 30.5, "none")
        body += f'<path d="M{x} 203.5h5.5m-5.5 3h5.5m-5.5 17.5h5.5m-5.5 3h5.5" stroke="{BLUE}" stroke-width=".35"/>\n'
        body += label(x + 2.75, 219, "B", 4)
    body += rect(85, 247, 20, 15, "none") + label(95, 257, "P", 5)
    body += rect(115, 247, 3.5, 12, "none") + rect(123, 247, 3.5, 12, "none")
    body += rect(134, 185, 50, 50, "none") + label(159, 213, "5 × 5 cm", 6)
    svg("template", 210, 297, body + "</g>")


def _framed(name: str, body: str) -> None:
    """Use a consistent orientation with the tube cropped at the left."""
    svg(name, 247, 129, f'<g transform="translate(112 64)">{body}</g>')


def draw(d: Dimensions) -> None:
    """Write construction, mechanism and trial views in guide order."""
    template(d)
    slot = '<ellipse cx="46" cy="50" rx="33" ry="33" fill="#946940"/>'
    slot += '<ellipse cx="46" cy="50" rx="28" ry="28" fill="#FFF9EC"/>'
    slot += '<path d="M12 50h10m48 0h10m-33 0h9" fill="none" stroke="#1F66A2" stroke-width="3"/>'
    slot += '<path d="M95 25h75v51H95z" fill="#BD8E57"/><ellipse cx="170" cy="50" rx="8" ry="25" fill="#946940"/>'
    slot += '<path d="M143 50h28" stroke="#FFF9EC" stroke-width="2.5"/>'
    slot += '<path d="M189 42 218 32 239 70 210 82Z" fill="#DEC3A2"/>'
    slot += arrow("M205 50h-19", "M181 50l10-4v8")
    slot += label(150, 97, "25 mm", 15)
    svg("slot", 247, 113, slot)
    jaws = head(d, 2)
    jaws += dot(0, -d["pivot_offset"] * 10, 7, "none") + dot(0, d["pivot_offset"] * 10, 7, "none")
    _framed("jaws", jaws)
    _framed("links", head(d, 3))
    guides = head(d, 4)
    guide_inset = rect(172, 65, 73, 8, BOARD) + rect(193, 57, 32, 8, BLUE)
    guide_inset += '<path d="M175 65h13V47h42v18h13v-5h-8V42h-52v18h-8Z" fill="#E8B748"/>'
    guide_inset += '<path d="M178 68h8m46 0h8M174 35h62" stroke="#A8312B" stroke-width="2.5"/>'
    guides += '<circle cx="-19" cy="0" r="13" fill="none" stroke="white" stroke-width="4"/>'
    guides += '<circle cx="-19" cy="0" r="13" fill="none" stroke="#1F66A2" stroke-width="2"/>'
    svg(
        "guide",
        247,
        129,
        f'<g transform="translate(82 64) scale(.72)">{guides}</g>'
        f'<path d="M70 56 171 38m-101 33 101 4" stroke="#1F66A2" fill="none" stroke-width="1"/>{guide_inset}',
    )

    full = rect(-420, -20, 380, 40, "#BD8E57") + head(d, 5)
    pulled = full + '<path d="M-439 0H-37" stroke="#FFF9EC" stroke-width="3"/>'
    pulled += rect(-440, -11, 20, 22, GOLD)
    pulled += arrow("M-407 -33h-38", "M-455 -33l15-7v14")
    svg("pull", 580, 150, f'<g transform="translate(463 74)">{pulled}</g>')
    stops = head(d, 5)
    bridge_x = max(d["guide_x"]) * 10
    stop_x = bridge_x + d["bridge_length"] * 5
    stops += rect(stop_x + d["stroke"] * 10, -6, 3.5, 12, GOLD)
    stops += rect(bridge_x - d["bridge_length"] * 5 - 3.5, -6, 3.5, 12, GOLD)
    stops += f'<path d="M{stop_x} -16v-6h{d["stroke"] * 10}v6" fill="none" stroke="{BLUE}"/>'
    stops += label(stop_x + 3.5, -26, "7 mm", 15)
    _framed("stops", stops)

    for index, name in [(1, "near"), (2, "far")]:
        distance = d["measurements"][index]
        x = (distance + d["grip_x"]) * 10
        scale = f'<path d="M-420 65H{x}m0 -5v10m{-x - 420} -10v10" fill="none"/>'
        scale += label((x - 420) / 2, 101, f"{distance} cm", 38)
        cup = dot(x, 0, d["cup_diameter"] * 5, WHITE) + dot(x, 0, d["cup_diameter"] * 5 - 4, "none")
        svg(name, 647, 180, f'<g transform="translate(440 68)">{full}{cup}{scale}</g>')
    svg("cover", 565, 298, f'<g transform="translate(434 183)">{full}{dot(90, -90, d["cup_diameter"] * 5, WHITE)}</g>')
    svg(
        "skew",
        130,
        58,
        rect(38, 6, 12, 46, BOARD)
        + rect(75, 6, 12, 46, BOARD)
        + '<path d="M14 38 116 11l3 13L18 51Z" fill="#1F66A2"/>'
        + '<path d="M77 10l13 22m0-22L77 32" stroke="#A8312B" stroke-width="3"/>',
    )
    svg(
        "squash",
        130,
        58,
        '<path d="M49 10q29-11 38 14-9 5 0 12-9 25-38 13l-9-13 12-11z" fill="#FFF9EC"/>'
        + rect(15, 12, 37, 8, BLUE)
        + rect(76, 38, 38, 8, BLUE),
    )


if __name__ == "__main__":
    Path("drawings/generated").mkdir(parents=True, exist_ok=True)
    draw(json.loads(Path("out/geometry.json").read_text(encoding="utf-8")))
