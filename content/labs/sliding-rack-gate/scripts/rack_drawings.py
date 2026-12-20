"""Draw the rack gate, assembly views and full-size cutting sheet.

Purpose: Reuse the checked tooth geometry at printable scale and in the child's diagrams.
Scope: Source dimensions are in centimetres and converted to millimetres for SVG output.
Usage: Run make lab sliding-rack-gate.
Outputs: Write the guide's illustrations and A4 tracing sheet in drawings/generated.
Failure: Missing dimensions or invalid model geometry stops artwork generation.
Used by: Standalone, chapter and book typesetting.
"""

import json
from math import pi
from pathlib import Path

from rack_gate import Dimensions, Point, pinion, rack

INK = "#26374A"
CUT = "#A8312B"
BOARD = "#DEC3A2"
RAIL = "#906B4F"
GOLD = "#E8B748"
BLUE = "#1F66A2"
GREEN = "#3C805F"
WHITE = "#FFF9EC"


def svg(name: str, width: int, height: int, body: str) -> None:
    """Save an editable SVG with one view unit per millimetre."""
    Path(f"drawings/generated/{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}mm" height="{height}mm" '
        f'viewBox="0 0 {width} {height}" stroke="{INK}" stroke-width="1.2" stroke-linejoin="round">\n'
        f"{body}\n</svg>\n",
        encoding="utf-8",
    )


def polygon(points: list[Point], fill: str) -> str:
    """Draw a closed tooth profile."""
    vertices = " ".join(f"{10 * x:.3f},{-10 * y:.3f}" for x, y in points)
    return f'<polygon points="{vertices}" fill="{fill}"/>\n'


def label(x: float, y: float, mark: str, size: float = 9) -> str:
    """Write a part mark or measurement centred at its anchor."""
    return (
        f'<text x="{x}" y="{y}" text-anchor="middle" fill="{INK}" stroke="none" '
        f'font-family="Noto Sans, sans-serif" font-weight="bold" font-size="{size}">{mark}</text>\n'
    )


def rect(x: float, y: float, width: float, height: float, fill: str) -> str:
    """Draw a rectangular board or spacer."""
    return f'<rect x="{x}" y="{y}" width="{width}" height="{height}" fill="{fill}"/>\n'


def arrow(path: str, tip: str) -> str:
    """Draw one visible motion arrow."""
    return (
        f'<path d="{path}" fill="none" stroke="{BLUE}" stroke-width="3"/>\n'
        f'<path d="{tip}Z" fill="{BLUE}" stroke="none"/>\n'
    )


def gear(d: Dimensions, teeth: int, x: float, y: float, fill: str) -> str:
    """Draw a pinion, concentric bore, identification and starting mark."""
    radius = teeth * d["pitch"] / (2 * pi)
    inside = (radius - 0.8) * 10
    return (
        f'<g transform="translate({x} {y})">\n'
        f"{polygon(pinion(d, teeth), fill)}"
        f'<circle r="{10 * d["bore_radius"]}" fill="{WHITE}"/>\n'
        f'<path d="M0 {inside - 4}V{inside + 2}" stroke="{BLUE if fill == "none" else WHITE}" '
        f'stroke-width="1.8"/>\n'
        f"{label(0, -8, str(teeth), 7)}</g>\n"
    )


def strip(d: Dimensions, x: float, y: float, fill: str) -> str:
    """Draw the rack with the alignment line near its right end."""
    index = d["start_tooth_gap"] * d["pitch"] * 10
    back = -10 * d["rack_back"]
    return (
        f'<g transform="translate({x} {y})">\n{polygon(rack(d), fill)}'
        f'<path d="M{index} {back - 8}v8" stroke="{BLUE}" stroke-width="1.8"/>\n</g>\n'
    )


def gauge(d: Dimensions) -> str:
    """Draw the paper gauge that transfers both axle holes and the shared index."""
    back = -10 * d["rack_back"]
    return (
        rect(-10, -38, 20, back + 6 + 38, "none")
        + "".join(
            f'<circle cx="0" cy="{-teeth * d["pitch"] * 10 / (2 * pi):.3f}" r="0.8" fill="{CUT}"/>\n'
            for teeth in d["wheels"]
        )
        + f'<path d="M-10 {back}H10 M0 {back}v6" stroke="{BLUE}" stroke-width="0.7"/>\n'
        + label(0, -8, "G", 8)
    )


def sheet(d: Dimensions) -> None:
    """Lay out uninterrupted rack, matching gears and calibration square on one A4 sheet."""
    body = '<g stroke="#A8312B" stroke-width="0.3">\n'
    body += gear(d, 12, 49, 67, "none") + gear(d, 16, 50, 145, "none")
    body += f'<g transform="translate(126 96)">\n{gauge(d)}</g>\n'
    body += f'<g transform="translate(190 11) rotate(90)">\n{strip(d, 0, 0, "none")}</g>\n'
    body += rect(25, 205, 50, 50, "none") + label(50, 233, "5 × 5 cm", 6)
    svg("template", 210, 297, body + "</g>")


def _track(d: Dimensions, x: float, *, gauge_only: bool = False) -> str:
    """Draw the local guide and wheel pad with aligned top-view heights."""
    back = -d["rack_back"] * 10
    inner = back - 10 * (d["spine_width"] + d["guide_slack"])
    return (
        rect(x, -70, 500, 120, BOARD)
        + rect(x, -70, 500, 63, "#CEAE88")
        + rect(x, inner - 8, 500, 8, RAIL)
        + rect(x, back, 500, 8, RAIL)
        + f'<path d="M0 {back}v8" stroke="{WHITE}" stroke-width="1.8"/>\n'
        + "".join(
            f'<circle cy="{-teeth * d["pitch"] * 10 / (2 * pi):.3f}" r="1.5" fill="{WHITE if gauge_only else RAIL}"/>\n'
            for teeth in d["wheels"]
        )
    )


def _ruler() -> str:
    """Draw the fixed centimetre scale beside the moving mark."""
    body = rect(0, 45, 245, 12, WHITE)
    for cm in range(25):
        body += f'<path d="M{cm * 10} 45v{5 if cm % 5 == 0 else 3}"/>\n'
    return body + "".join(label(cm * 10, 55, str(cm), 5) for cm in (5, 10, 15, 20))


def _trial(d: Dimensions, teeth: int, *, small: bool = False) -> str:
    """Show the marked tooth, motion arrow and reference ruler before the measured turn."""
    start = -10 * d["start_tooth_gap"] * d["pitch"]
    body = _track(d, -250) + strip(d, start, 0, GOLD)
    body += gear(d, teeth, 0, -teeth * d["pitch"] * 10 / (2 * pi), BLUE if small else GREEN)
    body += _ruler()
    return body + arrow("M17 -8 C36 -11 46 -32 40 -52", "M38 -59L47 -50L36 -47")


def draw(d: Dimensions) -> None:
    """Write each view in reading order with fixed board colours and geometric landmarks."""
    sheet(d)
    cut = strip(d, 3, 83, "none") + gear(d, 12, 53, 38, "none") + gear(d, 16, 155, 40, "none")
    svg("cut", 267, 124, cut)
    # The upper row shows the underside: the cut profile is mirrored about the long axis.
    underside = '<g transform="translate(7 42) scale(1 -1)">' + strip(d, 0, 0, GOLD) + "</g>"
    underside += rect(7, 6, 260, 20, "#B5833A")
    underside += rect(7, 79, 260, 20, RAIL) + label(137, 94, "26 × 2 cm", 11)
    underside += arrow("M137 75V32", "M137 27l-5 9h10")
    svg("spine", 274, 107, underside)
    pad_edge = d["base_size"][1] / 2 + d["base_centre_y"]
    pad_depth = (pad_edge - d["platform_front"]) * 10
    smooth_edge = 8 + (pad_edge - d["rack_back"]) * 10
    rail_width = d["rail_width"] * 10
    spacer_edge = smooth_edge - (d["spine_width"] + d["guide_slack"]) * 10
    rails = rect(4, 8, 273, d["base_size"][1] * 10, BOARD)
    rails += rect(4, 8, 273, pad_depth, "#CEAE88") + label(141, 45, f"{pad_depth / 10:g} cm", 21)
    rails += rect(4, spacer_edge - rail_width, 273, rail_width, RAIL)
    rails += rect(4, smooth_edge, 273, rail_width, RAIL)
    rack_axis = smooth_edge + d["rack_back"] * 10
    rails += '<g opacity="0.62">' + strip(d, 8, rack_axis, GOLD) + "</g>\n"
    rails += rect(99, spacer_edge - 2, 20, 3, WHITE) + rect(99, spacer_edge + 1, 18, 2, WHITE)
    rails += arrow("M107 53V78", "M107 86l-4 -8h8")
    rails += f'<path d="M277 8H290V{smooth_edge:g}H268" fill="none" stroke="{BLUE}" stroke-width="2"/>\n' + label(
        330, 66, f"{(smooth_edge - 8) / 10:g} cm", 20
    )
    svg("rails", 367, 136, rails)
    track = _track(d, -250, gauge_only=True)
    start = -10 * d["start_tooth_gap"] * d["pitch"]
    gate = strip(d, start, 0, GOLD)
    svg(
        "gauge",
        150,
        121,
        f'<g transform="translate(75 70)">{track}{gate}'
        f'<g fill="{WHITE}" opacity="0.93">{rect(-10, -38, 20, 80, WHITE)}{gauge(d)}</g></g>',
    )
    svg("mark", 236, 111, f'<g transform="translate(93 63)">{_track(d, -250)}{gate}{_ruler()}</g>')
    wheel = gear(d, 12, 0, -12 * d["pitch"] * 10 / (2 * pi), BLUE)
    focus = '<circle cx="0" cy="-25" r="13" fill="none" stroke="white" stroke-width="4"/>'
    focus += '<circle cx="0" cy="-25" r="13" fill="none" stroke="#1F66A2" stroke-width="2"/>'
    svg(
        "mount",
        235,
        115,
        f'<g transform="translate(85 66)">{_track(d, -250)}{gate}{wheel}{focus}'
        f"{arrow('M46 -59L19 -40', 'M17 -37l4 -8l5 8')}</g>",
    )
    for teeth, name in [(12, "small"), (16, "large")]:
        svg(name, 247, 132, f'<g transform="translate(91 72)">{_trial(d, teeth, small=teeth == 12)}</g>')
    svg(
        "cover",
        535,
        183,
        f'<g transform="translate(268 144)">{_track(d, -250)}{gate}{wheel}{gear(d, 16, 122, -34, GREEN)}</g>',
    )
    svg(
        "binding",
        160,
        63,
        rect(7, 11, 146, 40, BOARD)
        + rect(10, 18, 140, 10, RAIL)
        + rect(10, 43, 140, 9, RAIL)
        + rect(17, 26, 122, 18, GOLD)
        + '<path d="M61 15l15 33m0-33L61 48" stroke="#A8312B" stroke-width="3"/>',
    )
    left = '<path d="M12 44h40l10-17h11l10 17h59v15H12Z" fill="#E8B748"/>'
    right = '<path d="M24 7h110v8H83L73 29H62L52 15H24Z" fill="#1F66A2"/>'
    svg("tips", 160, 63, left + right + '<circle cx="67" cy="28" r="9" stroke="#A8312B" fill="none"/>')


if __name__ == "__main__":
    Path("drawings/generated").mkdir(parents=True, exist_ok=True)
    draw(json.loads(Path("out/geometry.json").read_text(encoding="utf-8")))
