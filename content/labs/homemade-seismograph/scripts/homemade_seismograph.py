"""Assemble the tabletop seismograph and check the paper path, the pen contact and the stops.

Purpose: Model a cardboard frame on a board between two books, a felt-tip pen on a clamped loop and a paper strip in a tray.
Scope: Read centimetres from the isolated lab geometry file. Check fit at three shake offsets and both ends of a paper pull.
Usage: Run make model homemade-seismograph for fit or make render homemade-seismograph to see the loaded recorder.
Outputs: Add the box, board, tray, pen, loop, clothespin, paper and books to the shared studio and report the clearances.
Failure: Raise ValueError when the frame overhangs its board, the tip misses the paper or a limiting position jams the path.
Used by: The project model check and illustrated opening generation.
"""

from math import atan2, hypot, isclose

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _cylinder(name, location, depth, radius, finish, *, pointed=False):
    """Make a vertical round pen part, with a downward nib when pointed."""
    if pointed:
        bpy.ops.mesh.primitive_cone_add(vertices=40, radius1=0, radius2=radius, depth=depth, location=location)
    else:
        bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=radius, depth=depth, location=location)
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(finish)
    return obj


def _strand(name, start, end, radius, finish):
    """Stretch a piece of string between two points."""
    a, b = Vector(start), Vector(end)
    obj = _cylinder(name, (a + b) / 2, (b - a).length, radius, finish)
    obj.rotation_mode = "QUATERNION"
    obj.rotation_quaternion = (b - a).to_track_quat("Z", "Y")
    return obj


def _materials() -> dict:
    """Name the finishes of the recorder."""
    return {
        "board": material("Teal wooden board", (0.055, 0.33, 0.31), (0.8, 8, 9), 0.017),
        "kraft": material("Kraft cardboard", (0.61, 0.31, 0.115), (12, 12, 14), 0.045),
        "card": material("Pale thin card", (0.74, 0.50, 0.25), (12, 12, 14), 0.012),
        "paper": material("Paper strip", (0.87, 0.90, 0.83), (10, 10, 10), 0.008),
        "barrel": material("Orange felt-tip pen", (0.88, 0.29, 0.057), (7, 7, 7), 0.006, 0.36),
        "ink": material("Blue ink and nib", (0.024, 0.12, 0.31), (8, 8, 8), 0.01),
        "clay": material("Purple modelling clay", (0.27, 0.13, 0.40), (7, 7, 7), 0.035),
        "string": material("Cream cotton string", (0.91, 0.78, 0.58), (17, 17, 17), 0.018),
        "tape": material("Paper tape", (0.83, 0.66, 0.32), (9, 9, 9), 0.012),
        "wood": material("Pale wooden clothespin", (0.72, 0.50, 0.26), (5, 5, 16), 0.006),
        "steel": material("Steel spring", (0.55, 0.57, 0.60), (7, 7, 7), 0.004, 0.3),
        "slit": material("Dark slit", (0.10, 0.045, 0.02), (8, 8, 8), 0),
        "pencil": material("Grey pencil line", (0.10, 0.14, 0.18), (8, 8, 8), 0),
        "cover": material("Blue book cover", (0.05, 0.16, 0.36), (8, 8, 8), 0.01, 0.5),
        "red": material("Red book cover", (0.42, 0.06, 0.05), (8, 8, 8), 0.01, 0.5),
        "pages": material("Book pages", (0.86, 0.82, 0.70), (2, 2, 40), 0.01),
    }


def _frame(d, mats, near, far) -> None:
    """Tape the open box to the board along both sides."""
    width, length, height = d["box"]
    centre, wall, deck = d["box_center_y"], d["wall"], d["board"][2]
    box("Board", (0, 0, deck / 2), d["board"], mats["board"], 0.22)
    for sign in (-1, 1):
        side = (sign * (width - wall) / 2, centre, deck + height / 2)
        box("Cardboard side", side, (wall, length, height), mats["kraft"], 0.06)
        level = (0, centre, deck + height / 2 + sign * (height - wall) / 2)
        box("Cardboard floor or roof", level, (width, length, wall), mats["kraft"], 0.06)
        edge = sign * width / 2
        box("Tape on the box side", (edge + sign * 0.03, centre, deck + 0.6), (0.05, length - 1, 1.2), mats["tape"], 0)
        box("Tape on the board", (edge + sign * 0.6, centre, deck + 0.03), (1.2, length - 1, 0.05), mats["tape"], 0)
    box("Cardboard back", (0, far - wall / 2, deck + height / 2), (width, wall, height), mats["kraft"], 0.06)
    slit = (0, near + d["slit"] / 2, deck + height - wall / 2)
    box("Slit in the roof", slit, (0.16, d["slit"] + 0.04, wall + 0.02), mats["slit"], 0)


def _tray(d, mats, near, floor) -> float:
    """Lay the folded tray on the box floor and return half of its opening."""
    piece, length, card = d["tray"]
    rim = d["tray_rim"]
    half = piece / 2 - rim
    centre = near + length / 2
    box("Tray floor", (0, centre, floor + card / 2), (2 * half, length, card), mats["card"], 0)
    for sign in (-1, 1):
        box("Tray rim", (sign * (half + card / 2), centre, floor + rim / 2), (card, length, rim), mats["card"], 0)
        outer = sign * (half + card)
        box("Tape on the rim", (outer + sign * 0.02, centre, floor + 0.35), (0.04, length - 1, 0.6), mats["tape"], 0)
        box("Tape on the floor", (outer + sign * 0.7, centre, floor + 0.03), (1.4, length - 1, 0.04), mats["tape"], 0)
    return half


def _pen(d, mats, top) -> float:
    """Stand the weighted pen with its nib on the paper and return the height of its upper end."""
    y, nib, body, radius = d["marker_y"], d["nib_length"], d["marker_length"], d["marker_radius"]
    _cylinder("Felt tip", (0, y, top + nib / 2), nib, d["nib_radius"], mats["ink"], pointed=True)
    _cylinder("Felt-tip pen", (0, y, top + nib + body / 2), body, radius, mats["barrel"])
    _cylinder("Clay collar", (0, y, top + nib + body / 2), 1.9, d["weight_radius"], mats["clay"])
    end = top + nib + body
    taped = d["string_on_pen"]
    _cylinder("Tape round the pen", (0, y, end - taped / 2), taped - 0.3, radius + 0.08, mats["tape"])
    return end


def _loop(d, mats, near, roof, pen_end) -> None:
    """Lead both strands up through the slit and clamp the loop on the roof with a clothespin."""
    y, side = d["marker_y"], d["marker_radius"] + 0.05
    free = hypot(roof - pen_end, side)
    spare = d["string"] / 2 - d["string_on_pen"] - free
    if spare < d["slit"] + 0.5:
        raise ValueError("The loop must reach over the front edge of the roof")
    for sign in (-1, 1):
        _strand("Loop strand", (sign * side, y, pen_end - 0.1), (sign * 0.07, y, roof + 0.06), 0.07, mats["string"])
        edge = (sign * 0.12, near - 0.06, roof + 0.07)
        _strand("Loop on the roof", (sign * 0.07, y, roof + 0.07), edge, 0.07, mats["string"])
        hang = roof + 0.07 - (spare - d["slit"])
        _strand("Loop over the edge", edge, (sign * 0.05, near - 0.12, hang), 0.07, mats["string"])
    wide, long, thick = d["peg"]
    tip = near + d["peg_grip"]
    for sign, face in ((1, roof + 0.14), (-1, roof - d["wall"])):
        # The jaws close at the tip and the handles stand apart.
        tilt = atan2(0.75, long)
        centre = (0, tip - long / 2, face + sign * (thick / 2 + 0.375))
        half = box("Clothespin half", centre, (wide, long, thick), mats["wood"], 0.08)
        half.rotation_euler.x = -sign * tilt
    spring = _cylinder("Clothespin spring", (0, tip - 2.6, roof - 0.05), wide + 0.3, 0.42, mats["steel"])
    spring.rotation_euler.y = 1.5708
    print(f"Free string {free:.2f} cm to the roof; {spare:.2f} cm of loop left to clamp.")


def _books(d, mats, gap) -> None:
    """Lay a book against the left edge of the board and one a gap away from the right edge."""
    wide, long, thick = d["book"]
    edge = d["board"][0] / 2
    if thick <= d["board"][2] + 1:
        raise ValueError("A stop must stand clearly higher than the board")
    for x, finish in ((-edge - wide / 2, "cover"), (edge + gap + wide / 2, "red")):
        box("Book pages", (x, 0, thick / 2), (wide - 0.3, long - 0.6, thick - 0.5), mats["pages"], 0.03)
        for level in (0.125, thick - 0.125):
            box("Book cover", (x, 0, level), (wide, long, 0.25), mats[finish], 0.06)
        spine = x + (wide / 2 - 0.12) * (1 if x < 0 else -1)
        box("Book spine", (spine, 0, thick / 2), (0.24, long, thick), mats[finish], 0.06)


def assemble() -> None:
    """Check that the marker can write throughout each shake and pull setting."""
    d = dimensions()
    board_x, board_y, deck = d["board"]
    width, length, height = d["box"]
    centre, wall = d["box_center_y"], d["wall"]
    near, far = centre - length / 2, centre + length / 2
    pen_y = d["marker_y"]
    floor, roof = deck + wall, deck + height
    if not (-board_y / 2 < near < far < board_y / 2 and width < board_x):
        raise ValueError("The cardboard frame must remain on the board")

    mats = _materials()
    _frame(d, mats, near, far)
    half_gap = _tray(d, mats, near, floor)
    sheet = floor + d["tray"][2]
    strip = box("Paper strip", (0, d["strip_center_y"], sheet + d["strip"][2] / 2), d["strip"], mats["paper"], 0)
    if half_gap <= strip.dimensions.x / 2 or not (near < pen_y < near + d["tray"][1] < far - wall):
        raise ValueError("The strip must slide in a tray that reaches past the nib")
    top = strip.location.z + strip.dimensions.z / 2
    pen_end = _pen(d, mats, top)
    if not isclose(near + d["slit"], pen_y, abs_tol=0.001):
        raise ValueError("The slit must end above the pen")
    if roof - wall - pen_end <= 1:
        raise ValueError("Hang the pen below the ceiling with its nib touching the strip")
    _loop(d, mats, near, roof, pen_end)

    for offset in (0, d["pull"]):
        start = d["strip_center_y"] - offset - d["strip"][1] / 2
        end = d["strip_center_y"] - offset + d["strip"][1] / 2
        if not (start < near < pen_y < end < far - wall):
            raise ValueError("Leave a pull tab outside the box and keep paper under the nib")
        print(f"Paper pull {offset:g} cm; {end - pen_y:.2f} cm of paper behind the nib.")
    for amplitude in d["shake_amplitudes"]:
        margin = d["strip"][0] / 2 - amplitude
        if margin <= d["nib_radius"] or amplitude + d["marker_radius"] >= half_gap:
            raise ValueError("At the shake limit the nib must still clear the rims and contact the paper")
        print(f"Shake offset {amplitude:g} cm; nib centre {margin:.2f} cm inside the paper edge.")
    # The shell alone, standing on its own narrow side base, tips when the push exceeds this share of its weight.
    print(f"Box taped on {width:g} cm; half base over half height {width / height:.2f} of its weight before it tips.")
    print(f"Tray opening {2 * half_gap:.2f} cm for {strip.dimensions.x:g} cm paper.")

    for line_y in (near, near + d["pull"]):
        box("Pencil line on the strip", (0, line_y, top + 0.006), (d["strip"][0], 0.11, 0.012), mats["pencil"], 0)
    _books(d, mats, max(d["shake_amplitudes"]))
    desk = material("Warm amber table", (0.49, 0.29, 0.14), (0.9, 10, 10), 0.02)
    box("Desk", (0, 0, -0.5), (250, 250, 1), desk, 0)
    light((-16, -24, 30), (0, 0, 8), 11600, 25)
    light((17, -9, 35), (0, 0, 5), 7500, 20)
