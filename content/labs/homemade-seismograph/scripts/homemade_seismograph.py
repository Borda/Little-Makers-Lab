"""Assemble the tabletop seismograph and check the paper path and pen contact.

Purpose: Model a cardboard frame on a movable board, a suspended felt-tip pen weighted with clay and an advancing strip of paper.
Scope: Read centimetres from the isolated lab geometry file. Check fit at three representative shake offsets and both ends of a paper pull.
Usage: Run make model homemade-seismograph for fit or make render homemade-seismograph to see the loaded recorder.
Outputs: Add the box, board, guides, pen and paper to the shared studio and report the writing and guide clearances.
Failure: Raise ValueError when the frame overhangs its board, the tip misses the paper or a limiting position jams the path.
Used by: The project model check and illustrated opening generation.
"""

from math import isclose

import bpy
from studio import box, dimensions, light, material


def _cylinder(name, location, depth, radius, finish, *, pointed=False):
    """Make a vertical round pen part or string, with a downward nib when pointed."""
    if pointed:
        bpy.ops.mesh.primitive_cone_add(vertices=40, radius1=0, radius2=radius, depth=depth, location=location)
    else:
        bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=radius, depth=depth, location=location)
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(finish)
    return obj


def assemble() -> None:
    """Check that the marker can write throughout each shake and pull setting."""
    d = dimensions()
    board_x, board_y, deck = d["board"]
    width, length, height = d["box"]
    centre, wall = d["box_center_y"], d["wall"]
    near, far = centre - length / 2, centre + length / 2
    strip_h = d["strip"][2]
    strip_y = d["strip_center_y"]
    pen_y = d["marker_y"]
    floor = deck + wall
    ceiling = deck + height - wall
    if not (-board_y / 2 < near < far < board_y / 2 and width < board_x):
        raise ValueError("The cardboard frame must remain on the board")

    wood = material("Teal wooden board", (0.055, 0.33, 0.31), (0.8, 8, 9), 0.017)
    kraft = material("Kraft cardboard", (0.61, 0.31, 0.115), (12, 12, 14), 0.045)
    paper = material("Paper strip", (0.87, 0.90, 0.83), (10, 10, 10), 0.008)
    barrel = material("Orange felt-tip pen", (0.88, 0.29, 0.057), (7, 7, 7), 0.006, 0.36)
    ink = material("Blue ink and nib", (0.024, 0.12, 0.31), (8, 8, 8), 0.01)
    clay = material("Purple modelling clay", (0.27, 0.13, 0.40), (7, 7, 7), 0.035)
    string = material("Cream cotton string", (0.91, 0.78, 0.58), (17, 17, 17), 0.018)
    tape = material("Paper tape", (0.83, 0.66, 0.32), (9, 9, 9), 0.012)

    box("Board", (0, 0, deck / 2), d["board"], wood, 0.22)
    for sign in (-1, 1):
        box(
            "Cardboard side",
            (sign * (width - wall) / 2, centre, deck + height / 2),
            (wall, length, height),
            kraft,
            0.06,
        )
        box(
            "Cardboard floor or roof",
            (0, centre, deck + height / 2 + sign * (height - wall) / 2),
            (width, length, wall),
            kraft,
            0.06,
        )
        box("Tape on the board", (sign * 7.8, near - 1, deck + 0.035), (2.4, 2.1, 0.07), tape, 0.025)
        box("Tape on the box floor", (sign * 7.8, near + 0.8, floor + 0.035), (2.4, 1.8, 0.07), tape, 0.025)
    box("Cardboard back", (0, far - wall / 2, deck + height / 2), (width, wall, height), kraft, 0.06)

    strip = box("Paper strip", (0, strip_y, floor + strip_h / 2), d["strip"], paper, 0)
    guide_length = d["guide_length"]
    guide_y = near + 0.35 + guide_length / 2
    guide_width = d["guide_width"]
    guides = [
        box(
            "Paper guide",
            (sign * (d["guide_gap"] + guide_width) / 2, guide_y, floor + 0.14),
            (guide_width, guide_length, 0.28),
            kraft,
            0.06,
        )
        for sign in (-1, 1)
    ]
    for guide in guides:
        side = 1 if guide.location.x > 0 else -1
        for back in (1.7, 6.7):
            box("Guide tape", (guide.location.x + side * 0.9, near + back, floor + 0.3), (2, 1.4, 0.05), tape, 0.02)
    half_gap = guides[1].location.x - guides[1].dimensions.x / 2
    if half_gap <= strip.dimensions.x / 2 or not (
        near < guide_y - guide_length / 2 < pen_y < guide_y + guide_length / 2 < far - wall
    ):
        raise ValueError("The strip must slide between guides that reach past the nib")

    top = strip.location.z + strip.dimensions.z / 2
    nib_h, nib_r = d["nib_length"], d["nib_radius"]
    pen_h, pen_r = d["marker_length"], d["marker_radius"]
    nib = _cylinder("Felt tip", (0, pen_y, top + nib_h / 2), nib_h, nib_r, ink, pointed=True)
    pen = _cylinder("Felt-tip pen", (0, pen_y, top + nib_h + pen_h / 2), pen_h, pen_r, barrel)
    pen_top = pen.location.z + pen.dimensions.z / 2
    if not isclose(near + d["slit"], pen_y, abs_tol=0.001):
        raise ValueError("The slit must end above the pen")
    if ceiling - pen_top <= 1 or not isclose(nib.location.z - nib.dimensions.z / 2, top, abs_tol=0.0001):
        raise ValueError("Hang the pen below the ceiling with its nib touching the strip")
    _cylinder("Clay collar", (0, pen_y, pen.location.z), 1.9, d["weight_radius"], clay)
    roof = deck + height
    slit = material("Dark slit", (0.10, 0.045, 0.02), (8, 8, 8), 0)
    box("Slit in the roof", (0, near + d["slit"] / 2, roof - wall / 2), (0.16, d["slit"] + 0.04, wall + 0.02), slit, 0)
    _cylinder("Suspension string", (0, pen_y, (roof + pen_top) / 2 + 0.05), roof - pen_top + 0.1, 0.07, string)
    box("String over the roof", (0, pen_y + 1.6, roof + 0.07), (0.14, 3.2, 0.14), string, 0.03)
    box("Tape on the roof", (0, pen_y + 1.8, roof + 0.16), (2.6, 1.9, 0.06), tape, 0.02)
    _cylinder("Tape round the pen", (0, pen_y, pen_top - 1.4), 2.8, pen_r + 0.04, tape)

    for offset in (0, d["pull"]):
        strip.location.y = strip_y - offset
        start = strip.location.y - strip.dimensions.y / 2
        end = strip.location.y + strip.dimensions.y / 2
        if not (start < near < pen_y < end < far - wall):
            raise ValueError("Leave a pull tab outside the box and keep paper under the nib")
        print(f"Paper pull {offset:g} cm; {end - pen_y:.2f} cm of paper behind the nib.")
    strip.location.y = strip_y
    for amplitude in d["shake_amplitudes"]:
        margin = strip.dimensions.x / 2 - amplitude
        if margin <= nib_r or amplitude + pen_r >= half_gap:
            raise ValueError("At the shake limit the nib must still clear the guides and contact the paper")
        print(f"Shake offset {amplitude:g} cm; nib centre {margin:.2f} cm inside the paper edge.")
    print(
        f"Guide opening {2 * half_gap:.2f} cm for {strip.dimensions.x:g} cm paper; free string {deck + height - pen_top:.2f} cm."
    )

    pencil = material("Grey pencil line", (0.10, 0.14, 0.18), (8, 8, 8), 0)
    for line_y in (near, near + d["pull"]):
        box("Pencil line on the strip", (0, line_y, top + 0.006), (d["strip"][0], 0.11, 0.012), pencil, 0)
    desk = material("Warm amber table", (0.49, 0.29, 0.14), (0.9, 10, 10), 0.02)
    box("Desk", (0, 0, -0.5), (250, 250, 1), desk, 0)
    light((-16, -24, 30), (0, 0, 8), 11600, 25)
    light((17, -9, 35), (0, 0, 5), 7500, 20)
