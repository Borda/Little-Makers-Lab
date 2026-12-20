"""Assemble the folded jib and check the geometry of the twist measurement.

Purpose: Model a single cardboard strip, taped seam, book clamp and off-centre straw load.
Scope: Input measurements are in centimetres. The open top is a nominal unstressed fold
    and the closed top is flat. Clearance and a fixed crossbar allow a repeatable comparison.
    The model does not predict actual rotation, sag, clamping force or tape adhesion.
Usage: Run make model box-section-jib or make render box-section-jib from the repository root.
Outputs: Save a Blender scene of the taped configuration and report the open and closed fits.
Failure: Raise ValueError if the clamp, arm or attachment cannot be assembled as specified.
Used by: The shared Blender studio and the lab's illustrated opening.
"""

from math import cos, hypot, radians, sin

from geometry import check_length, smooth_cylinder
from studio import box, dimensions, light, material


def assemble() -> None:
    """Check the unclasped seam and suspended load before drawing the closed arm."""
    d = dimensions()
    length, width, height, thickness = d["length"], d["width"], d["height"], d["card_thickness"]
    clamp, crossbar, offset = d["clamp"], d["crossbar"], d["load_offset"]
    flap = width / 2
    open_angle = radians(d["open_flap_angle"])
    gap = hypot(flap - flap * cos(open_angle), flap * sin(open_angle))
    check_length("Top flaps fill width", 2 * flap, width)
    if not 0 < clamp < length or not width / 2 < offset < crossbar / 2 or gap <= thickness:
        raise ValueError("Check clamp engagement, open flap clearance and the offset of the clothes peg")
    print(f"Projection {length - clamp:g} cm; unloaded open seam gap {gap:.2f} cm; closed seam gap 0 cm")
    print(f"Load offset {offset:g} cm; {offset - width / 2:g} cm outside the box wall")

    card = material("Thin cereal card", (0.66, 0.39, 0.17), (8, 24, 21), 0.007)
    tape = material("Masking tape", (0.95, 0.65, 0.14), (22, 23, 23), 0.004)
    teal = material("Teal book covers", (0.05, 0.22, 0.28), (32, 32, 32), 0.01)
    blue = material("Blue straw", (0.02, 0.2, 0.65), (32, 32, 32), 0.01)
    pages = material("Book pages", (0.86, 0.84, 0.74), (20, 20, 20), 0.004)
    surface = material("Table", (0.55, 0.62, 0.63), (0.5, 14, 14), 0.006)
    box("Table", (0, 0, -0.5), (80, 80, 1), surface, 0)
    z = 5
    book_x = -length / 2 + clamp - 8
    for level, book_height in ((z / 2, z), (z + height + 1, 2)):
        box("Pages", (book_x, 0, level), (15.8, 13.8, book_height - 0.24), pages, 0.04)
        for cover in (level - book_height / 2 + 0.06, level + book_height / 2 - 0.06):
            box("Book cover", (book_x, 0, cover), (16, 14, 0.12), teal, 0.05)
    box("Jib bottom", (0, 0, z + thickness / 2), (length, width, thickness), card, 0.015)
    for sign in (-1, 1):
        box("Jib side", (0, sign * (width - thickness) / 2, z + height / 2), (length, thickness, height), card, 0.015)
        box("Top flap", (0, sign * flap / 2, z + height - thickness / 2), (length, flap, thickness), card, 0.015)
    span = length - clamp
    box("Tape over the full seam", (length / 2 - span / 2, 0, z + height + 0.015), (span, 0.8, 0.03), tape, 0.01)
    box(
        "Card roll inside clamp",
        ((clamp - length) / 2, 0, z + height / 2),
        (clamp, width - 0.2, height - 0.2),
        card,
        0.05,
    )
    straw_x, straw_z = length / 2 - 0.3, z - 0.18
    straw = smooth_cylinder("Transverse straw", (straw_x, 0, straw_z), 0.18, crossbar, blue, sides=32)
    straw.rotation_euler[0] = radians(90)
    box("Tape under tip", (straw_x, 0, straw_z - 0.03), (0.7, 2, 0.35), tape, 0.03)
    for x in (straw_x - 0.17, straw_x + 0.17):
        box("Light clothes peg", (x, offset, straw_z - 1.5), (0.3, 0.65, 3.2), card, 0.08)
    light((-12, -16, 25), (0, 0, 4), 2400, 14)
    light((15, 15, 20), (0, 0, 4), 1100, 12)
