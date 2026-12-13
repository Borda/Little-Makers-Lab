"""Draw the steering jig, axle assembly and the two orientations of the model.

Purpose: Reuse the marks from the full-size chassis on the illustrated underside. Keep the steering
    direction consistent when the child turns the car upright and the underside is hidden.
Scope: Read the car dimensions from out/geometry.json. Work in millimetres, with the nose to the right.
    The start diagram measures from the front edge to the cup base. The arrows on the steering diagram
    show a hand adjustment, not an observed trajectory.
Usage: The lab builder invokes this script after preparing a temporary copy of the lab.
Outputs: Write the cutting sheet and assembly diagrams in drawings/generated/.
Failure: Propagate missing measurements and file errors before typesetting.
Used by: The guide in both illustrated and vector editions.
"""

import json
from math import atan2, degrees
from pathlib import Path

INK = "#153449"
BLUE = "#1C62A4"
TEAL = "#066E69"
KRAFT = "#EBC38D"
mm = {key: value * 10 for key, value in json.loads(Path("out/geometry.json").read_text(encoding="utf-8")).items()}
length, half, inset = mm["length"], mm["width"] / 2, mm["inset"]
front = length - inset
offset = mm["offset"]
angle = degrees(atan2(offset, half))
tube, shaft, radius = mm["sleeve"], mm["axle"], mm["wheel"] / 2
gap = mm["gap"]
out = Path("drawings/generated")
out.mkdir(exist_ok=True)


def _save(name, width, height, art):
    """Match the view box to the print page, including its margins for the tracing sheet."""
    weight = 0.45 if name == "template" else 1.15
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}mm" height="{height}mm" '
        f'viewBox="0 0 {width} {height}" fill="none" stroke="{INK}" stroke-width="{weight}" '
        f'stroke-linejoin="round" stroke-linecap="round">{art}</svg>'
    )
    (out / f"{name}.svg").write_text(svg, encoding="utf-8")


def _label(x, y, text, size, colour=BLUE):
    """Set each printed dimension or part identifier in bold."""
    return (
        f'<text x="{x}" y="{y}" text-anchor="middle" fill="{colour}" stroke="none" '
        f'font-family="Noto Sans, sans-serif" font-weight="bold" font-size="{size}">{text}</text>'
    )


def _midpoint(x, y, radius=5):
    """Match the point to mark on the straw to the target drawn on the cardboard."""
    return (
        f'<circle cx="{x}" cy="{y}" r="{radius}" stroke="{INK}" fill="#FFFAEF"/>'
        f'<circle cx="{x}" cy="{y}" r="{radius * 0.36}" stroke="none" fill="{INK}"/>'
    )


def _variant(x, y, mark, size):
    """Repeat the line style and colour of each position in its label."""
    colour = TEAL if mark == "A" else BLUE
    # Explicit gaps survive SVG-to-PDF conversion.
    baseline = y + size * 0.2
    underline = (
        f"M{x - size * 0.4} {baseline}h{size * 0.8}"
        if mark == "A"
        else f"M{x - size * 0.44} {baseline}h{size * 0.32} M{x + size * 0.12} {baseline}h{size * 0.32}"
    )
    return _label(x, y, mark, size, colour) + f'<path d="{underline}" stroke="{colour}" stroke-width="{size * 0.12}"/>'


def _order(x, y, number, size=6):
    """Place a small numbered cue beside the corresponding action arrow."""
    return f'<circle cx="{x}" cy="{y}" r="{size}" fill="white" stroke="{BLUE}" stroke-width="1.2"/>' + _label(
        x, y + size * 0.52, str(number), size * 1.48
    )


def _guides(weight):
    """Keep A solid, B dashed and their shared midpoint visible in greyscale."""
    dx, dy = 2 * offset / 15, 2 * half / 15
    diagonal = " ".join(
        f"M{front + offset - i * dx:.4f} {-half + i * dy:.4f}l{-dx:.4f} {dy:.4f}" for i in range(0, 15, 2)
    )
    return (
        f'<path d="M{inset} {-half}v{2 * half} M{front} {-half}v{2 * half}" stroke="{TEAL}" stroke-width="{weight}"/>'
        f'<path d="{diagonal}" stroke="{BLUE}" stroke-width="{weight}"/>' + _midpoint(front, 0)
    )


def _lengths(size):
    """Lay the straw and shaft against one common measuring origin."""
    art = ""
    for y, extent, width, colour in [(0, tube, mm["outside"], "#56C7BF"), (45, shaft, mm["shaft"], "#F7BE6C")]:
        art += (
            f'<path d="M0 {y - 6}v-13 M0 {y - 14}h{extent} M{extent} {y - 6}v-13" stroke="{BLUE}"/>'
            f'<rect x="0" y="{y - width / 2}" width="{extent}" height="{width}" fill="{colour}"/>'
            f'<path d="M1 {y - width / 5}h{extent - 2}" stroke="#FFFAEF" stroke-width=".7"/>'
            + _label(extent / 2, y - 17, f"{extent / 10:g} cm", size)
            + _label(extent + 19, y + size / 3, "2 ×", size, INK)
        )
    return art + _midpoint(tube / 2, 0, 3.8)


def _template():
    """Put the marked rectangle, rod gauges and test square on one full A4 sheet."""
    rectangle = (
        f'<rect x="0" y="{-half}" width="{length}" height="{2 * half}" stroke="#BC3B25"/>'
        + _guides(0.7)
        + _variant(front - 6, -half + 7, "A", 5)
        + _variant(front + 10, -half + 7, "B", 5)
    )
    size = f"{length / 10:g} × {half / 5:g} cm"
    sheet = (
        f'<g transform="translate(35 70)">{rectangle}{_label(length / 2, 2, size, 5)}</g>'
        f'<g transform="translate(35 135)">{_lengths(5)}</g>'
        '<rect x="80" y="207" width="50" height="50"/>' + _label(105, 234, "5 × 5 cm", 5)
    )
    _save("template", 210, 297, sheet)
    trace = (
        f'<rect x="0" y="{-half}" width="{length}" height="{2 * half}" fill="{KRAFT}" stroke="#BC3B25"/>'
        + _guides(1.7)
        + _variant(front - 6, -half - 7, "A", 11)
        + _variant(front + 9, -half - 7, "B", 11)
        + _label(length / 2 - 2, 4, size, 10.5)
    )
    _save("trace", 154, 68, f'<g transform="translate(7 39)">{trace}</g>')
    length_marks = (
        f'<path d="M-5 -14h8l-3 -3m3 3l-3 3 M{tube / 2 + 27} 10l-23 -6m3 4l-3 -4 5 -1" stroke="{BLUE}"/>'
        + _order(-12, -14, 1)
        + _order(tube / 2 + 33, 11, 2)
    )
    _save("lengths", 159, 88, f'<g transform="translate(20 32)">{_lengths(10)}{length_marks}</g>')


def _axle(taped):
    """Show the retaining gap and the two strips holding each straw clear of its ends."""
    art = (
        f'<rect x="{-mm["shaft"] / 2}" y="{-shaft / 2}" width="{mm["shaft"]}" height="{shaft}" fill="#F7BE6C"/>'
        f'<rect x="{-mm["outside"] / 2}" y="{-tube / 2}" width="{mm["outside"]}" height="{tube}" fill="#59CBC6"/>'
        f'<path d="M-1.4 {1 - tube / 2}v{tube - 2}" stroke="#D7FFF8"/>' + _midpoint(0, 0, 2.8)
    )
    for side in (-1, 1):
        art += (
            f'<g transform="scale(1 {side}) translate(0 {tube / 2 + gap})">'
            f'<rect x="{-radius}" y="0" width="{2 * radius}" height="{mm["depth"]}" rx="1.3" fill="#F16B41"/>'
            '<path d="M-10 1.2v9.5 M-7 1.2v9.5 M-4 1.2v9.5 M-1 1.2v9.5 M2 1.2v9.5 M5 1.2v9.5 M8 1.2v9.5 M11 1.2v9.5" '
            'stroke="#AF4225" stroke-width=".8"/></g>'
        )
        if taped:
            art += (
                f'<g transform="translate(0 {side * 9})"><rect x="-11" y="-4" width="22" height="8" fill="#FAC151"/>'
                '<path d="M-2 -3v6" stroke="#FFFAEF" stroke-width="2"/></g>'
            )
    return art


def _car(under, turned=False):
    """Flip the sign of the steering angle when looking down from above."""
    blank = f'<rect x="0" y="{-half}" width="{length}" height="{half * 2}" fill="{KRAFT}"/>'
    rotation = angle if turned else 0
    wheels = (
        f'<g transform="translate({inset} 0)">{_axle(under)}</g>'
        f'<g transform="translate({front} 0) rotate({rotation if under else -rotation})">{_axle(under)}</g>'
    )
    arrow = '<path d="M40 0h54 M82 -10l12 10 -12 10" stroke-width="2.4"/>'
    return blank + _guides(1.6) + wheels if under else wheels + blank + arrow


def _assembly():
    """Draw both complete faces of the car before the trial and the turn around its midpoint."""
    gap_text = f"{gap / 10:g} cm".replace(".", ",")
    # Offset the loose caps from the shaft so both the flat base and the open end are visible.
    loose = (
        '<g transform="translate(0 23)">'
        f'<rect x="{-shaft / 2}" y="-1.5" width="{shaft}" height="3" fill="#F7BE6C"/>'
        f'<rect x="{-tube / 2}" y="-3" width="{tube}" height="6" fill="#59CBC6"/>'
        + _midpoint(0, 0, 2.8)
        + (
            '<path d="M-83 -15h12a5 15 0 0 1 0 30h-12a5 15 0 0 1 0 -30Z" fill="#F16B41"/>'
            '<ellipse cx="-71" rx="5" ry="15" fill="#FF956B"/>'
            '<ellipse cx="-71" rx="1" ry="1.6" fill="#FFFAEF"/>'
            '<path d="M71 -15h12a5 15 0 0 1 0 30H71a5 15 0 0 1 0 -30Z" fill="#F16B41"/>'
            '<ellipse cx="83" rx="5" ry="15" fill="#9A3925"/>'
            '<path d="M-72 -19h14l-5 -4m5 4l-5 4 M72 -19H58l5 -4m-5 4l5 4 M-52 10h12l-4 -3m4 3l-4 3" '
            'stroke="#1C62A4" stroke-width="2"/>'
            "</g>"
        )
    )
    dimension = f'<path d="M{tube / 2} 70V57m{gap} 8V57m{-gap} 2h{gap}l-10 -8" stroke="{BLUE}"/>' + _label(
        28, 48, gap_text, 12
    )
    _save(
        "assemble",
        192,
        106,
        f'<g transform="translate(96 9)">{loose}<g transform="translate(0 81) rotate(-90)">{_axle(False)}</g>'
        + _order(-53, 33, 1)
        + _order(-79, 2, 2)
        + dimension
        + _label(-71, 84, "2 ×", 12, INK)
        + "</g>",
    )
    straight = _car(True)
    alignment = (
        f'<g transform="translate(16 64)">{straight}</g>'
        '<path d="M176 64h-34l5 -4m-5 4l5 4" stroke="#1C62A4" stroke-width="1.7"/>'
        '<path d="M169 93l-23 -16m3 6l-3 -6 6 1" stroke="#1C62A4" stroke-width="1.7"/>'
        + _order(185, 64, 1)
        + _order(175, 96, 2)
        + _variant(149, 33, "A", 15)
        + _variant(125, 97, "B", 12)
        + f'<path d="M125 86l{front + 16 - offset - 125} -3" stroke="{BLUE}" stroke-dasharray="3 2"/>'
    )
    _save("alignment", 196, 128, alignment)
    # Both diagrams retain the same front edge. The curved arrow follows the long-edge flip.
    flip = (
        f'<g transform="translate(8 65)">{straight}</g>'
        '<path d="M155 51c18 -27 25 41 2 28l7 -1m-7 1l2 7" stroke="#1C62A4" stroke-width="3"/>'
        f'<g transform="translate(182 65)">{_car(False)}</g>'
        + _variant(145, 105, "A", 16)
        + _variant(319, 105, "A", 16)
    )
    _save("flip", 330, 130, flip)


def _trial():
    """Reuse the same measured start, cup and push direction for positions A and B."""
    rim = mm["cup_diameter"] / 2
    centre = length + 200 + rim - 8
    cup = (
        f'<circle r="{rim}" fill="#FFF1D8"/><circle r="{rim - 3}" fill="#DFBD93"/>'
        f'<circle r="{rim - 8}" fill="#FFFAEF" stroke-dasharray="4 3"/>'
    )

    def start(turned, cues):
        """Put the car's front corners on the same pair of tape marks before either launch."""
        art = (
            _car(False, turned) + f'<g transform="translate({length} 0)">'
            f'<path d="M0 {-half - 2}v-13 M0 {half + 2}v13" stroke="#FAC151" stroke-width="9"/>'
            f'<path d="M0 {half + 17}v35 M0 65h200 M200 0v72" stroke="{BLUE}" stroke-width="2"/>'
            + _label(100, 101, "20 cm", 30)
            + _variant(-22, -72, "B" if turned else "A", 26)
            + '</g><path d="M-42 0h34l-12 -12m12 12l-12 12" stroke="#066E69" stroke-width="5"/>'
            + f'<g transform="translate({centre} 0)">{cup}</g>'
        )
        if cues:
            art += (
                f'<path d="M{length + 33} -44l-25 16m6 -1l-6 1 3 -6" stroke="{BLUE}" stroke-width="2.5"/>'
                + _order(length + 44, -50, 1, 10)
                + _order(length + 100, 52, 2, 10)
                + _order(-26, -20, 3, 10)
            )
        return art

    sweep = (
        f'<g transform="translate(13 64) scale(.8)">{_car(True)}</g>'
        f'<g transform="translate(228 64) scale(.8)">{_car(True, True)}</g>'
        '<path d="M145 64h62l-10 -10m10 10l-10 10" stroke="#1C62A4" stroke-width="4"/>'
        '<path d="M318 46q13 -9 26 -6l-5 -7m5 7l-8 3 M331 84q-13 9 -26 6l5 7m-5 -7l8 -3" '
        'stroke="#1C62A4" stroke-width="3"/>'
        + _variant(56, 121, "A", 23)
        + _variant(266, 121, "B", 23)
        + _order(174, 45, 1, 10)
        + '<path d="M174 109v26l-8 -8m8 8l8 -8" stroke="#1C62A4" stroke-width="3"/>'
        + _order(194, 123, 2, 10)
        + f'<g transform="translate(50 195) scale(.75)">{start(True, False)}</g>'
    )
    _save("turn", 358, 274, sweep)
    drift = (
        f'<g transform="translate(7 80)">{_car(False, True)}</g>'
        '<path d="M159 80q89 0 142 -64l-20 1m20 -1l-1 20" stroke="#BC3B25" stroke-width="6"/>'
    )
    _save("drift", 316, 150, drift)
    short = (
        f'<g transform="translate(6 70)">{_car(False)}</g>'
        '<path d="M156 70h56" stroke="#1C62A4" stroke-width="5" stroke-dasharray="9 8"/>'
        '<path d="M212 55v30" stroke="#BC3B25" stroke-width="7"/>'
        f'<g transform="translate(304 70)">{cup}</g>'
    )
    _save("short", 348, 140, short)
    _save("course", 468, 210, f'<g transform="translate(50 99)">{start(False, True)}</g>')
    _save(
        "cover",
        246,
        162,
        '<rect data-map="hide" x="0" y="0" width="246" height="162" rx="8" fill="#DBF0F7" stroke="none"/>'
        f'<g transform="translate(16 93) rotate(-7)">{_car(False, True)}</g>'
        f'<g transform="translate(199 52)">{cup}</g>',
    )


_template()
_assembly()
_trial()
