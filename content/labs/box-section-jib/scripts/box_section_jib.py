"""Assemble the folded jib on its books and check the geometry of the twist measurement.

Purpose: Model one folded card box with a raised top edge, a tongue between books, a straw and a clothes peg.
Scope: Input measurements are in centimetres. The open seam is a nominal unstressed fold and the taped seam is
    flat. The model checks fits, clearances and the balance of the box on the books. It does not predict the
    actual rotation, sag, book friction or tape adhesion.
Usage: Run make model box-section-jib or make render box-section-jib from the repository root.
Outputs: Save a Blender scene of the open jib with the peg beside it and report the open and taped fits.
Failure: Raise ValueError if the sheet, seat, seam, load or peg clearance cannot work as specified.
Used by: The shared Blender studio and the lab's illustrated opening.
"""

from math import cos, hypot, radians, sin

import bpy
from geometry import check_length, smooth_cylinder
from studio import box, dimensions, light, material

GAP = 0.2


def _check(d: dict) -> None:
    """Reject a build that cannot be cut, held or loaded as the pictures show."""
    length, width, height = d["length"], d["width"], d["height"]
    flap = width / 2
    angle = radians(d["open_flap_angle"])
    seam = hypot(flap - flap * cos(angle), flap * sin(angle))
    net_width = width + 2 * height + 2 * flap
    check_length("Top flaps fill width", 2 * flap, width)
    if net_width > d["sheet_width"] or length + d["tongue"] > d["sheet_height"]:
        raise ValueError("The net does not fit the template sheet")
    if seam < 10 * d["card_thickness"]:
        raise ValueError("The raised edge must stay clear of the other edge")
    if not width / 2 + 1 < d["second_peg_offset"] < d["load_offset"] <= d["straw"] / 2 - 1:
        raise ValueError("Both pegs must clip on the free part of the straw")
    # A drop of 2.5 cm at the end of the straw must still leave the hanging peg clear of the table.
    clearance = d["stack"] - 0.5 - d["peg"]
    if clearance < 3:
        raise ValueError("The hanging peg would come too close to the table")
    projection = length - d["seat"]
    print(f"Net {length + d['tongue']:g} x {net_width:g} cm; projection {projection:g} cm")
    print(f"Open seam gap {seam:.2f} cm; taped seam gap 0 cm; peg clearance {clearance:g} cm")
    print(f"Load offset {d['load_offset']:g} cm; {d['load_offset'] - width / 2:g} cm outside the box wall")


def _jib(d: dict, z: float, rear: float, card: bpy.types.Material) -> None:
    """Fold the open box and leave its tongue flat on the books."""
    length, width, height, t = d["length"], d["width"], d["height"], d["card_thickness"]
    centre, flap, angle = rear + length / 2, width / 2, radians(d["open_flap_angle"])
    box("Jib bottom", (centre, 0, z + t / 2), (length, width, t), card, 0.015)
    box("Tongue", (rear - d["tongue"] / 2, 0, z + t / 2), (d["tongue"], width, t), card, 0.015)
    for sign in (-1, 1):
        box("Jib side", (centre, sign * (width - t) / 2, z + height / 2), (length, t, height), card, 0.015)
    top = z + height - t / 2
    box("Flat top flap", (centre, flap / 2, top), (length, flap, t), card, 0.015)
    lifted = (centre, -width / 2 + flap / 2 * cos(angle), top + flap / 2 * sin(angle))
    raised = box("Raised top flap", lifted, (length, flap, t), card, 0.015)
    raised.rotation_euler[0] = angle


def _books(d: dict, rear: float) -> None:
    """Stack the books under the jib and lay the heavy one behind the hollow part."""
    pages = material("Book pages", (0.86, 0.84, 0.74), (20, 20, 20), 0.004)
    colours = ((0.05, 0.42, 0.4), (0.75, 0.2, 0.14), (0.35, 0.24, 0.6), (0.75, 0.2, 0.14))
    front = rear + d["seat"]
    layers = [(0, 4, front), (4, 5, front), (9, d["stack"] - 9, front)]
    layers.append((d["stack"] + d["card_thickness"], 3, rear - GAP))
    for (bottom, thick, face), colour in zip(layers, colours, strict=True):
        cover = material("Book cover", colour, (32, 32, 32), 0.01)
        x = face - 8
        box("Pages", (x - 0.1, 0, bottom + thick / 2), (15.7, 13.6, thick - 0.3), pages, 0.04)
        for z in (bottom + 0.1, bottom + thick - 0.1):
            box("Book cover", (x, 0, z), (16, 14, 0.2), cover, 0.05)


def _peg(d: dict, x: float, y: float) -> None:
    """Lay a wooden peg with its steel spring flat on the table."""
    wood = material("Beech wood", (0.78, 0.56, 0.33), (4, 20, 20), 0.005)
    steel = material("Steel spring", (0.6, 0.62, 0.64), (20, 20, 20), 0.002)
    for sign in (-1, 1):
        leg = box("Peg half", (x, y + sign * 0.42, 0.5), (d["peg"], 0.55, 1), wood, 0.1)
        leg.rotation_euler[2] = sign * radians(4)
    smooth_cylinder("Peg spring", (x + 0.7, y, 0.55), 0.42, 1.2, steel, sides=32)


def assemble() -> None:
    """Check the build before drawing the open jib on its books."""
    d = dimensions()
    _check(d)
    card = material("Thin cereal card", (0.66, 0.39, 0.17), (8, 24, 21), 0.007)
    tape = material("Masking tape", (0.95, 0.72, 0.2), (22, 23, 23), 0.004)
    blue = material("Blue straw", (0.05, 0.3, 0.75), (32, 32, 32), 0.01)
    red = material("Red ink", (0.75, 0.06, 0.04), (32, 32, 32), 0.002)
    surface = material("Table", (0.55, 0.62, 0.63), (0.5, 14, 14), 0.006)
    box("Table", (0, 0, -0.5), (80, 80, 1), surface, 0)
    rear, z = -4, d["stack"]
    _books(d, rear)
    _jib(d, z, rear, card)
    x, straw_z = rear + d["length"] - 1, z - 0.25
    straw = smooth_cylinder("Transverse straw", (x, 0, straw_z), 0.25, d["straw"], blue, sides=32)
    mark = smooth_cylinder("Peg mark", (x, -d["load_offset"], straw_z), 0.26, 0.4, red, sides=32)
    for part in (straw, mark):
        part.rotation_euler[0] = radians(90)
    box("Tape over straw", (x, 0, straw_z - 0.05), (0.6, 2.2, 0.48), tape, 0.02)
    for side in (-1, 1):
        box("Tape on the card", (x + side * 0.6, 0, z - 0.02), (0.7, 2.2, 0.03), tape, 0.01)
    _peg(d, 15, 1)
    light((-12, -16, 32), (0, 0, 8), 2600, 14)
    light((18, 15, 26), (0, 0, 8), 1200, 12)
