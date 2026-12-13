"""Draw the car parts that depend on the workshop measurements.

Purpose: Keep the tracing sheet, chassis diagram and paired wheel illustration aligned.
Scope: Use centimetres from the prepared geometry and draw in millimetres. The sheet arranges eight wheel discs
    beside a fixed calibration square. Separate hand-edited SVG files supply the illustrations that do not vary
    with the geometry.
Usage: The shared builder runs scripts/car_parts.py in an isolated lab copy.
Outputs: Write vector patterns and assembly views in drawings/generated/ and a local print texture in out/.
Failure: Missing geometry, invalid measurements or an unwritable directory stop preparation.
Used by: The shared builder for the shared illustrated guide and full-size cutting sheet.
"""

import json
from itertools import pairwise
from math import atan2, degrees, dist, hypot, sqrt
from pathlib import Path
from xml.etree import ElementTree as ET

import pymupdf

INK = "#153449"
RED = "#BC3B25"
BLUE = "#1C62A4"
TEAL = "#00736D"
KRAFT = "#EBC38D"
EDGE = "#B97842"
WOOD = "#FFC971"


def label(x: float, y: float, text: str, size: float, color: str = INK) -> str:
    """Set a dimension or part label at its centre in millimetres."""
    if text.endswith("cm"):
        color = BLUE
    return (
        f'<text x="{x}" y="{y}" text-anchor="middle" fill="{color}" stroke="none" '
        f'font-family="Noto Sans, sans-serif" font-weight="bold" font-size="{size}">{text}</text>'
    )


def _save(name: str, width: float, height: float, drawing: str) -> None:
    """Keep the SVG view box and physical dimensions in the same units for printing."""
    stroke = 0.38 if name == "template" else 1.1
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}mm" height="{height}mm" '
        f'viewBox="0 0 {width} {height}" stroke="{INK}" stroke-width="{stroke}" fill="none" '
        f'stroke-linejoin="round">{drawing}</svg>'
    )
    Path(f"drawings/generated/{name}.svg").write_text(svg, encoding="utf-8")


def _cross(x: float, y: float) -> str:
    """Mark a hole centre with two six-millimetre strokes."""
    return f'<path d="M{x - 3},{y} L{x + 3},{y}"/><path d="M{x},{y - 3} L{x},{y + 3}"/>'


def _parts(cm: dict) -> None:
    """Reuse the same measured outlines in the full-size sheet and step illustrations."""
    mm = {key: value * 10 for key, value in cm.items()}
    labels = {key: f"{value:g}".replace(".", ",") for key, value in cm.items()}
    length, width, inset = mm["length"], mm["width"], mm["inset"]
    center, depth = width / 2, mm["notch_depth"]
    top, bottom = center - mm["notch_width"] / 2, center + mm["notch_width"] / 2
    straw, anchor = mm["straw_outer"], mm["anchor_x"]
    body = f'<path d="M0 0 H{length} V{width} H0 V{bottom} H{depth} V{top} H0 Z" stroke="{RED}" stroke-width=".48"/>'
    for x, start, end in [(inset, 0, top), (inset, bottom, width), (length - inset, 0, width)]:
        body += (
            f'<rect x="{x - straw / 2}" y="{start}" width="{straw}" height="{end - start}" fill="#E1F1EC" stroke="{TEAL}"/>'
            f'<path d="M{x},{start} L{x},{end}" stroke="{TEAL}" stroke-dasharray="2 1"/>'
        )
    body += f'<circle cx="{anchor}" cy="{center}" r="{mm["anchor_diameter"] / 2}" stroke="{RED}" fill="none"/>'
    body += _cross(anchor, center)
    # A reduced illustration needs its own lettering. The full cutting sheet retains every dimension.
    size = f"{labels['length']} × {labels['width']} cm"
    preview = body.replace('stroke-width=".48"', 'stroke-width="1.25"')
    preview += label(length / 2 - 4, center - 5, "A", 13)
    preview += label(length / 2 - 4, center + 11, size, 10.5)
    _save("cut", length + 14, width + 16, f'<g transform="translate(7,9)">{preview}</g>')

    body += label(length / 2 - 4, center - 4, "A", 7)
    body += label(length / 2 - 4, center + 4, size, 5)
    body += f'<path d="M0,{center} L{depth - 1},{center}" stroke="{BLUE}"/>'
    body += label(depth / 2, center - 3, f"{labels['notch_depth']} cm", 5)
    body += label(depth / 2, center + 8, f"× {labels['notch_width']} cm", 5)
    body += label(anchor, center - 8, f"Ø {labels['anchor_diameter']} cm", 5)
    for x in (inset + 13, length - inset - 13):
        body += label(x, 11, f"{labels['inset']} cm", 5)

    radius = mm["wheel_diameter"] / 2

    def disc(x: float, y: float, label_size: float = 5) -> str:
        """Show the outside cut, axle centre and optional part label on a wheel layer."""
        wheel = f'<circle cx="{x}" cy="{y}" r="{radius}" stroke="{RED}" fill="none"/>'
        wheel += _cross(x, y)
        wheel += f'<circle cx="{x}" cy="{y}" r="{mm["axle_diameter"] / 2}" stroke="{RED}" fill="none"/>'
        if label_size:
            wheel += label(x, y - 7, "B", label_size + 1)
            wheel += label(x, y + 14, f"Ø {labels['wheel_diameter']} cm", label_size)
        return wheel

    # The A4 arrangement is sized for this car. Recheck clearances when resizing the parts.
    sheet = f'<g transform="translate(25,27)">{body}</g>'
    sheet += "".join(disc(47 + i % 3 * 58, 139 + i // 3 * 56) for i in range(8))
    sheet += f'<rect x="138" y="226" width="50" height="50" fill="none" stroke="{INK}"/>'
    sheet += label(163, 252, "5 × 5 cm", 5)
    _save("template", 210, 297, sheet)

    # Hatch only the face receiving glue, leaving the full-size sheet clean.
    pair = ""
    limit = int((radius - 1) // 5) * 5
    for offset in range(-limit, limit + 1, 5):
        half = sqrt((radius - 1) ** 2 - offset**2) / sqrt(2)
        mid = offset / sqrt(2)
        pair += (
            f'<path d="M{32 + mid - half},{40 + mid + half} L{32 + mid + half},{40 + mid - half}" '
            'stroke="#54AE67" stroke-width="1"/>'
        )
    pair += disc(32, 40, label_size=0) + disc(127, 40, label_size=10)
    pair += label(80, 44, "+", 14) + label(80, 76, "4 ×", 10, BLUE)
    _save("pair", 160, 84, pair)


def _rod(x, y, length, diameter, color):
    """Show a vertical skewer or straw with a glint along the left edge."""
    left = x - diameter / 2
    return (
        f'<rect x="{left}" y="{y}" width="{diameter}" height="{length}" rx=".65" fill="{color}"/>'
        f'<path d="M{left + diameter * 0.32} {y + 0.7} v{length - 1.4}" stroke="white" '
        f'stroke-opacity=".65" stroke-width="{diameter * 0.17}"/>'
    )


def _tape(x, y, width, height):
    """Leave the covered part visible under the central ridge of the tape."""
    return f"""
    <g transform="translate({x} {y}) scale({width / 30} {height / 10})">
      <rect x="-15" y="-5" width="30" height="10" fill="#FFE052" fill-opacity=".85" stroke="#9C6B0E"/>
      <path d="M-6 -5 H5 V5 H-6Z" fill="#F1AF18" fill-opacity=".65" stroke="none"/>
      <path d="M-2 -4 V4" stroke="#FFFFC2" stroke-width="1.5"/>
    </g>"""


def _band(path, outline=2, centre=1.3):
    """Outline the orange elastic so it stays visible over kraft paper."""
    return (
        f'<path d="{path}" fill="none" stroke="#A63A16" stroke-width="{outline}"/>'
        f'<path d="{path}" fill="none" stroke="#FF7937" stroke-width="{centre}"/>'
    )


def _band_end(x, y, number):
    """Keep hole 1 and rear axle 2 identifiable from either side of the chassis."""
    return f'<circle cx="{x}" cy="{y}" r="3.3" fill="white" stroke="#A63A16" stroke-width=".75"/>' + label(
        x, y + 1.8, str(number), 5, "#A63A16"
    )


def _wheel_layers(radius, thickness, bore):
    """Show the centre mark on one glued wheel with both layers still touching."""
    rx = radius * 0.7
    wheel = ""
    for x in (-thickness, 0):
        wheel += f"""
        <ellipse cx="{x - thickness}" cy="0" rx="{rx}" ry="{radius}" fill="{EDGE}"/>
        <path d="M{x - thickness} {-radius} h{thickness} V{radius} h{-thickness}" fill="{EDGE}"/>
        <ellipse cx="{x}" cy="0" rx="{rx}" ry="{radius}" fill="{KRAFT}"/>"""
    wheel += f"""
    <path d="M-11 0 H11 M0 -13 V13" stroke="#A2572D" stroke-dasharray="2 1"/>
    <ellipse cx="0" cy="0" rx="{bore * 0.7}" ry="{bore}" fill="white"/>
    <path d="M2 0 L23 -10 H48" stroke="{BLUE}"/>"""
    return wheel + label(36, -13, f"Ø {bore / 5:g} cm".replace(".", ","), 6.5)


def _views(dimensions: dict) -> None:
    """Build successive plan views, then frame the two attachment details."""
    d = {key: value * 10 for key, value in dimensions.items()}
    length, side = d["length"], d["width"] / 2
    depth, notch = d["notch_depth"], d["notch_width"] / 2
    rear, front = d["inset"], length - d["inset"]
    anchor, hole = d["anchor_x"], d["anchor_diameter"] / 2
    axle, diameter = d["axle_length"], d["axle_diameter"]
    radius, board = d["wheel_diameter"] / 2, d["board"]

    def save(name, drawing, frame=(-10, -58, length + 20, 116), stroke=1.15):
        """Set a common outline and a tight page boundary for each SVG."""
        x, y, w, h = frame
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}mm" height="{h}mm" '
            f'viewBox="{x} {y} {w} {h}" stroke="{INK}" stroke-width="{stroke}" '
            f'stroke-linejoin="round" stroke-linecap="round" fill="none">\n{drawing}\n</svg>\n'
        )
        Path(f"drawings/generated/{name}.svg").write_text(svg, encoding="utf-8")

    # All plan views share the same centre line, with the rear notch on the left.
    outline = f"M0 {-side} H{length} V{side} H0 V{notch} H{depth} V{-notch} H0Z"
    face = f"""
    <path d="{outline}" fill="{KRAFT}"/>
    <path d="M2 {-side + 2} H{length - 2} M2 {notch + 2} H{depth}" stroke="#FFE4BC"/>
    <circle cx="{anchor}" cy="0" r="{hole}" fill="white"/>"""
    for x in (rear, front):
        face += f'<path d="M{x} {-side} v3 M{x} {side} v-3" stroke="#00736D" stroke-width="1.6"/>'
    body = f'<path d="{outline}" transform="translate(0 {board})" fill="{EDGE}"/>' + face
    # Split the dimensions across steps 1 and 2, keeping the complete set on the cutting sheet.
    notch_size = f"{dimensions['notch_depth']:g} × {dimensions['notch_width']:g} cm".replace(".", ",")
    bore = f"Ø {dimensions['anchor_diameter']:g} cm".replace(".", ",")
    detail = f'<path d="M{depth / 2},0 V{-side - 4}" stroke="#1C62A4"/>'
    detail += f'<circle cx="{depth / 2}" cy="0" r="2" fill="#1C62A4" stroke="none"/>'
    detail += label(depth / 2 + 2, -side - 8, notch_size, 11)
    detail += label(anchor, -10, bore, 11)
    save("base", body + detail, (-10, -63, length + 20, 116))

    sleeves = _rod(front, -side, 2 * side, d["straw_outer"], TEAL)
    for y in (-side, notch):
        sleeves += _rod(rear, y, side - notch, d["straw_outer"], TEAL)
    bare_sleeves = sleeves
    axles = ""
    wheels = ""
    for x in (rear, front):
        axles += _rod(x, -axle / 2, axle, diameter, WOOD)
        for sign in (-1, 1):
            sleeves += _tape(x, sign * (side + notch) / 2, 30, 10)
            y = sign * (axle / 2 - board)
            wheels += (
                f'<rect x="{x - radius}" y="{y - board}" width="{2 * radius}" '
                f'height="{2 * board}" rx=".8" fill="{KRAFT}"/>'
                f'<path d="M{x - radius} {y} h{2 * radius}" stroke="{EDGE}"/>'
            )
    inset = label(rear, -47, f"{dimensions['inset']:g} cm".replace(".", ","), 11)
    inset += f'<path d="M0 -43 V-39 M0 -42 H{rear} M{rear} -43 V-39" stroke="{BLUE}"/>'
    save("straw", body + sleeves + inset, (-10, -60, length + 20, 112))
    arrows = ""
    for x in (rear, front):
        arrows += f'<path d="M{x + 10} -54 v12 m-4 -5 l4 5 4 -5" stroke="{TEAL}" stroke-width="2.4"/>'
    overhang = label(rear + 35, side + 12, f"{(axle / 2 - side) / 10:g} cm".replace(".", ","), 11)
    overhang += f'<path d="M{rear + 4} {side} h12 m-6 0 V{axle / 2} m-6 0 h12" stroke="{BLUE}"/>'
    save("axle", body + axles + sleeves + arrows + overhang)
    save("parts", _wheel_layers(radius, board, diameter / 2), (-42, -31, 96, 62), 0.8)
    chassis = face + axles + sleeves + wheels

    def upright_wheels(y, direction):
        """Draw the exposed edges first so the near wheel face hides the axle."""
        result = ""
        for x in (rear, front):
            for layer in (2, 1, 0):
                offset = y + direction * layer * board
                centre = f"translate({0.9 * x - 0.5 * offset} {0.3 * x + 0.35 * offset})"
                result += (
                    f'<g transform="{centre} matrix(.9 .3 0 1 0 0)">'
                    f'<circle r="{radius}" fill="{EDGE if layer else KRAFT}"/>'
                    f'<circle r="{diameter / 2}" fill="{WOOD}"/></g>'
                )
        return result

    # Project the same plan onto the deck and stand the paired discs vertically.
    tilt = "matrix(.9 .3 -.5 .35 0 0)"
    rolling = f"""
    <g transform="translate(-34 -29) scale(.24)" stroke-width="2.6">{chassis}</g>
    <path d="M-19 -13 C-31 -13 -36 -5 -31 2 L-37 1 M-31 2 L-30 -5" stroke="{TEAL}" stroke-width="2.4"/>"""
    rolling += upright_wheels(-axle / 2, 1)
    rolling += f'<g transform="{tilt}">{axles}{bare_sleeves}</g>'
    rolling += f'<g transform="translate(0 {-board - d["straw_outer"] / 2}) {tilt}">{body}</g>'
    rolling += upright_wheels(axle / 2, -1)
    wheelbase = (front - rear) * hypot(0.9, 0.3)
    rolling += f"""
    <path d="M89 -23 l45 15 -7 -12 M134 -8 l-13 5" stroke="{TEAL}" stroke-width="3.5"/>
    <g transform="translate({0.9 * rear - axle / 4} {0.3 * rear + axle * 0.175 + radius + 7}) rotate({degrees(atan2(0.3, 0.9))})">
      <path d="M0 -4 v8 M0 0 H{wheelbase} m0 -4 v8" stroke="{BLUE}" stroke-width="1.7"/>
      {label(wheelbase / 2, 14, f"{(front - rear) / 10:g} cm".replace(".", ","), 13)}
    </g>"""
    save("roll", rolling, (-39, -45, 219, 154))

    def detail_view(name, overview, closeup, x, previous=""):
        """Locate the joint on the same chassis and trace the elastic across the underside."""
        # The PDF converter ignores SVG clip paths. Extend the crop left and mask that strip.
        panel = f'<rect x="{x - 61}" y="-26" width="37" height="52" fill="white" stroke="none"/>'
        # A thin freehand break marks continuing material. Keep the actual rear notch intact.
        wave = "M-22 -22 c5 2 6 -2 10 0 s6 -2 11 0 s9 -2.5 13 0 q4 1.8 10 0"
        for angle in (0, 90, 180) if previous else (0, 90, 180, 270):
            panel += f"""
            <g transform="translate({x} 0) rotate({angle})">
              <path d="{wave} L27 -22 V-28 H-27 V-22Z" fill="white" stroke="none"/>
              <path d="{wave}" stroke-width=".34"/>
            </g>"""
        y = 13 if previous else 0
        top_anchor = x - 58 + anchor * 0.18
        if previous:
            panel += f"""
            <g transform="translate({x - 58} -13) scale(.18)" stroke-width="2.5">{previous}</g>
            <path d="M{x - 46} -3 q-7 3 -2 6 l-3 -1 m3 1 l1 -3" stroke="{TEAL}" stroke-width="1.2"/>"""
            panel += _band_end(top_anchor + 3.5, -17.5, 1)
        panel += f'<g transform="translate({x - 58} {y}) scale(.18)" stroke-width="2.5">{overview}</g>'
        focus = x - 58 + x * 0.18
        upper = f"H{x - 27} L{x - 25} -10 L0 {-notch}" if previous else f"L{x - 22} -15"
        lower = f"L0 {notch}" if previous else f"L{x - 22} 18"
        # Leave the selected joint in full colour through a circular opening in the white veil.
        panel += f"""
        <path d="M{x - 61} {y - 10} h36 v20 h-36 Z
                 M{focus - 5} {y} a5 5 0 1 0 10 0 a5 5 0 1 0 -10 0Z"
              fill="white" fill-opacity=".55" fill-rule="evenodd" stroke="none"/>
        <circle cx="{focus}" cy="{y}" r="5" stroke="white" stroke-width="2.1"/>
        <path d="M{focus + 3.55} {y - 3.55} {upper} M{focus + 3.55} {y + 3.55} {lower}"
              stroke="{BLUE}" stroke-width=".58"/>
        <circle cx="{focus}" cy="{y}" r="5" stroke="{BLUE}" stroke-width="1.1"/>"""
        if previous:
            # Repeat the span as a full-colour trace, leaving the locator's single rear ring readable.
            panel += _band(f"M{focus + 5.2} {y}H{top_anchor}", 1.3, 0.72)
            panel += f'<circle cx="{top_anchor}" cy="{y}" r="1.5" fill="white" stroke="#A63A16" stroke-width=".8"/>'
            panel += _band_end(top_anchor + 3.5, y - 4.5, 1) + _band_end(focus + 2.6, y + 7.3, 2)
        else:
            panel += _band_end(focus + 2.6, y - 7.9, 1)
        save(name, closeup + panel, (x - 60, -25, 84, 50), 0.55)

    pin = body + _rod(anchor, -d["pin_length"] / 2, d["pin_length"], diameter, WOOD)
    pin += _band(f"M{anchor - 2.4} 0 q2.4 -1.5 4.8 0")
    for sign in (-1, 1):
        pin += _tape(anchor, sign * d["pin_length"] * 0.3, 20, 6)
    top = axles + pin + wheels
    detail_view("pin", top, pin, anchor)

    elastic = _band(f"M{anchor} -1.6 H{rear} q-3 1.6 0 3.2 H{anchor}")
    wrap = _tape(rear, 0, diameter + 3, 8)
    drive = chassis + elastic + wrap
    detail_view("rear", drive, face + axles + bare_sleeves + elastic + wrap, rear, top)
    save("drive", drive)


def _body_art(profile, width, foot):
    """Reuse the actual cut lines and the final illustration in the assembly views."""
    lengths = [round(10 * dist(a, c), 4) for a, c in pairwise(profile)]
    if lengths != [15, 24, 29, 50, 29, 36, 15] or width != 6 or foot != 0.4:
        raise ValueError("Update the printed body folds and UVs to match the side profile.")
    ET.register_namespace("", "http://www.w3.org/2000/svg")
    ET.register_namespace("xlink", "http://www.w3.org/1999/xlink")
    sheet = ET.parse("drawings/craft.svg").getroot()
    cover = ET.parse("drawings/cover.svg").getroot()
    # The renderer uses the same flat print as the child. Keep only the SVG in the repository.
    with pymupdf.open("svg", ET.tostring(sheet)) as doc:
        doc[0].get_pixmap(matrix=pymupdf.Matrix(4, 4)).save("out/body.png")
    inset = ET.SubElement(sheet, "g", transform="translate(124 175) scale(.061)")
    inset.extend(cover)
    Path("drawings/generated/body.svg").write_bytes(ET.tostring(sheet))

    pieces = ET.Element("svg", viewBox="0 0 215 174", width="645", height="522")
    flat = ET.SubElement(pieces, "g", transform="translate(0 174) rotate(-90)")
    flat.append(sheet.find("{*}defs"))
    flat.append(sheet.find(".//*[@id='parts']"))
    Path("drawings/generated/body-parts.svg").write_bytes(ET.tostring(pieces))

    # Separate the panels along the viewing direction so the inner glue tabs remain visible.
    assembly = ET.Element("svg", viewBox="0 -140 800 740", width="800", height="740")
    assembly.append(cover.find("{*}defs"))
    for offset, part in [("238 -230", "door"), ("74 103", "wrap"), ("74 103", "nose"), ("-60 230", "door")]:
        layer = ET.SubElement(assembly, "g", transform=f"translate({offset})")
        layer.append(cover.find(f".//*[@id='{part}']"))
    assembly.append(cover.find(".//*[@id='assembly-marks']"))
    Path("drawings/generated/body-assembly.svg").write_bytes(ET.tostring(assembly))


def main() -> None:
    """Check that the measured parts fit before using them in diagrams or the model."""
    d = json.loads(Path("out/geometry.json").read_text(encoding="utf-8"))
    gap = (d["axle_length"] - d["width"]) / 2 - 2 * d["board"]
    if not gap > 0.15:
        raise ValueError("Wheel clearance on each side must exceed 0.15 cm.")
    if not d["axle_diameter"] < d["straw_inner"] < d["straw_outer"]:
        raise ValueError("The straw bore must be wider than the axle and narrower than the straw.")
    if not d["inset"] < d["notch_depth"]:
        raise ValueError("The notch must extend beyond the rear axle.")
    if not d["anchor_x"] < d["length"] - d["inset"] - 1:
        raise ValueError("The anchor must sit more than 1 cm behind the front axle.")
    if not d["wheel_diameter"] < d["length"] - 2 * d["inset"]:
        raise ValueError("Wheel diameter must be smaller than the distance between axles.")
    print("Side clearance", round(gap, 3), "cm")

    Path("drawings/generated").mkdir(parents=True, exist_ok=True)
    _body_art(d.pop("body_profile"), d["body_width"], d["body_foot"])
    _parts(d)
    _views(d)


if __name__ == "__main__":
    main()
