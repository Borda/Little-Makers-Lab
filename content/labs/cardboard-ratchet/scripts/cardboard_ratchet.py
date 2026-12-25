"""Build the castle with a ratchet wheel and check how its standing strip meets the teeth.

Purpose: Check the toothed wheel on its pencil, both bearings, the strip on the wall and the lift of the drawbridge.
Scope: Read nominal centimetre dimensions. The strip is a thin beam held at its foot and free at the other end.
    The bridge check is static, with an assumed friction and board weight. Holding force, spring back and wear
    depend on the card and are outside the model.
Usage: Run make model cardboard-ratchet from the repository root.
Outputs: Add the geometry, material and lights to the opening scene and print tooth, strip, axle and bridge measurements.
Failure: Raise ValueError if the dimensions leave no contact, turning clearance, room on the box or weight on the string.
Used by: tools/studio.py during geometry verification and illustrated lab builds.
"""

from math import cos, hypot, isclose, pi, sin, sqrt

import bpy
from geometry import insulated_lead, mesh_object
from studio import box, dimensions, light, material

# Smallest gap in centimetres between parts that must pass each other.
MARGIN = 0.15
# Largest bend of the card surface, as a share of its length, that this check accepts.
MAX_STRAIN = 0.01
# Assumed friction of a pencil in card, weight of thick cardboard in grams per square centimetre
# and weight of the pencil with its wheel and squares.
FRICTION, BOARD_WEIGHT, AXLE_WEIGHT = 0.35, 0.05, 13
# String kept for the tape on the pencil and under the bridge.
STRING_SPARE = 8


def _rim(d: dict) -> list[tuple[float, float]]:
    """Return tooth tips and roots from the tooth beside the strip, relative to the pencil.

    The first number points away from the front of the box and the second up. Each tip drops straight towards the
    pencil to its root. A sloping edge then climbs to the next tip.
    """
    outer, inner = d["wheel_diameter"] / 2, d["root_diameter"] / 2
    angles = [pi + tooth * 2 * pi / d["teeth"] for tooth in range(d["teeth"])]
    return [(r * cos(angle), r * sin(angle)) for angle in angles for r in (outer, inner)]


def _bend(d: dict) -> tuple[float, float]:
    """Return how far a passing tooth pushes the strip's free end and the largest surface strain."""
    outer, radius, free = d["wheel_diameter"] / 2, d["contact_radius"], d["strip_free"]
    reach = sqrt(outer**2 - radius**2)
    push = strain = 0.0
    for step in range(101):
        across = reach * step / 100
        arm = free - across
        aside = sqrt(outer**2 - across**2) - radius
        push = max(push, aside * (3 * free - arm) / (2 * arm))
        strain = max(strain, 1.5 * d["strip"][2] * aside / arm**2)
    return push, strain


def _check_ratchet(d: dict) -> None:
    """Check the contact, the bend, the clearances and the room for both strip positions on the box."""
    outer, inner, radius = d["wheel_diameter"] / 2, d["root_diameter"] / 2, d["contact_radius"]
    (_, depth, height), (length, reach, _) = d["box"], d["strip"]
    (foot_length, foot_width), front, up = d["tab"], d["axle_from_front"], d["axle_height"]
    push, strain = _bend(d)
    foot_gap = hypot(radius - foot_width, d["strip_free"]) - outer
    # The wheel may slide out by the whole play of the axle.
    cover = reach - d["axle_play"] - d["square"][2] - d["wheel_thickness"]
    edge_gap = front - radius - push
    # Above the tooth the strip's end rests on the slope, where the slope crosses the strip's line.
    pitch = 2 * pi / d["teeth"]
    slope_end = inner * sin(pitch) * (outer - radius) / (outer - inner * cos(pitch))
    if not isclose(d["strip_free"], length - foot_length, abs_tol=1e-6):
        raise ValueError("The foot must start where the free part of the strip ends")
    if not inner + MARGIN < radius < outer - MARGIN or radius <= inner * cos(pitch / 2):
        raise ValueError("The strip's end must meet the straight edge between its root and its tip")
    if foot_gap < MARGIN or cover < MARGIN or edge_gap < MARGIN:
        raise ValueError(
            "Leave room for the turning teeth, and keep the strip on the box and wider than the wheel's play"
        )
    if strain > MAX_STRAIN:
        raise ValueError("A passing tooth bends the strip too sharply")
    if front <= outer or depth - front <= outer or up - length <= 0 or up + slope_end + length >= height:
        raise ValueError("The wheel and the strip must fit on the box with the strip below or above the tooth")
    print(
        f"{d['teeth']} teeth; straight edge {outer - inner:.2f} cm; the strip's end meets it {outer - radius:.2f} cm "
        f"from the tip; the strip reaches {cover:.2f} cm past the wheel at full play"
    )
    print(
        f"Passing tooth: the strip's end moves up to {push:.2f} cm aside, surface strain {strain:.2%}, and stays "
        f"{edge_gap:.2f} cm from the edge of the box; the foot starts {foot_gap:.2f} cm outside the teeth"
    )
    print(f"Strip above the tooth ends {height - up - slope_end - length:.2f} cm below the top of the box")


def _check_bridge(d: dict) -> None:
    """Check the axle, the string and whether the weighted bridge can turn the free wheel."""
    (width, _, _), square, flats = d["box"], d["square"][2], d["pencil_flats"]
    corner = flats / cos(pi / 6)
    used = d["pencil_knob"] + d["wheel_thickness"] + 2 * square + d["axle_play"] + width
    tip = d["pencil_length"] - used
    if d["side_hole"] <= corner or tip < 1:
        raise ValueError("The pencil must turn in the box and reach through the second square")
    arm, up = d["bridge"][1] - d["bridge_hole"], d["axle_height"]
    if d["bridge"][1] >= up:
        raise ValueError("The raised bridge must end below the string hole")
    lift = hypot(arm, up) - (up - arm)
    turn = 6 * flats / sqrt(3) + pi * d["string_diameter"]
    spare = d["string_length"] - d["axle_from_front"] - hypot(arm, up)
    if spare < STRING_SPARE:
        raise ValueError("The string is too short to tape at both ends")
    # Half raised, the bridge pulls the string and the string turns the pencil.
    board = d["bridge"][0] * d["bridge"][1] * BOARD_WEIGHT
    load = d["coins"] * d["coin_mass"]
    slope = pi / 4
    moment = (board * d["bridge"][1] / 2 + load * (d["bridge"][1] - d["coin_from_tip"])) * cos(slope)
    y, z = arm * cos(slope), arm * sin(slope)
    pull = moment / (up * y / hypot(y, up - z))
    drive = pull * (flats + d["string_diameter"]) / 2
    drag = FRICTION * (AXLE_WEIGHT + pull) * corner / 2
    if drive < 1.4 * drag:
        raise ValueError("The bridge is too light to come down when the strip is pulled away")
    print(
        f"Axle: {d['side_hole'] - corner:.2f} cm of play in each side hole, pencil tip {tip:.2f} cm past the second square"
    )
    print(
        f"Bridge: {lift:.1f} cm of string or {lift / turn:.1f} turns to close, {spare:.1f} cm of string to spare; "
        f"half raised it pulls {pull:.1f} g and turns the free pencil with {drive / drag:.1f} times the assumed friction"
    )


def _side_plate(name: str, outline: list, sides: tuple, finish: bpy.types.Material) -> None:
    """Raise a flat outline of depth and height between two distances to the right of the middle."""
    count = len(outline)
    vertices = [(x, y, z) for x in sides for y, z in outline]
    middle = [(x, sum(p[0] for p in outline) / count, sum(p[1] for p in outline) / count) for x in sides]
    faces: list[tuple[int, ...]] = [(i, (i + 1) % count, (i + 1) % count + count, i + count) for i in range(count)]
    faces += [(2 * count + k, k * count + i, k * count + (i + 1) % count) for k in (0, 1) for i in range(count)]
    mesh_object(name, vertices + middle, faces, finish)


def _pencil(d: dict, right: float, y: float, z: float, wood: bpy.types.Material, paint: bpy.types.Material) -> None:
    """Lay the hexagonal pencil through the box with its flat end on the right and its sharpened tip on the left."""
    corner = d["pencil_flats"] / sqrt(3)
    ring = [(y + corner * cos(i * pi / 3), z + corner * sin(i * pi / 3)) for i in range(6)]
    left = right - d["pencil_length"]
    _side_plate("Hexagonal pencil", ring, (left + 1.4, right), paint)
    faces = [(i, (i + 1) % 6, 6) for i in range(6)]
    mesh_object("Sharpened tip", [(left + 1.4, *p) for p in ring] + [(left, y, z)], faces, wood)
    dot = [(y + 0.12 * cos(i * pi / 4), z + 0.12 * sin(i * pi / 4)) for i in range(8)]
    _side_plate("Pencil lead", dot, (right, right + 0.01), material("Dark lead", (0.05, 0.05, 0.06), (9, 9, 9), 0))


def assemble() -> None:
    """Stand the box as a castle, turn one straight edge to the front and rest the strip under it."""
    d = dimensions()
    _check_ratchet(d)
    _check_bridge(d)
    (width, depth, height), up = d["box"], d["axle_height"]
    side, front = width / 2, -depth / 2
    axle = front + d["axle_from_front"]
    square = d["square"]
    board = material("Kraft cardboard", (0.50, 0.30, 0.15), (22, 23, 24), 0.005)
    wall = material("Pale cardboard box", (0.66, 0.50, 0.32), (12, 12, 13), 0.003)
    gear = material("Blue card", (0.07, 0.36, 0.62), (22, 22, 24), 0.004)
    coral = material("Coral card", (0.78, 0.13, 0.06), (20, 20, 26), 0.004)
    tape = material("Yellow tape", (0.92, 0.55, 0.08), (18, 19, 22), 0.002)
    crayon = material("Dark crayon on card", (0.14, 0.07, 0.04), (20, 20, 20), 0.002)
    string = material("White string", (0.86, 0.84, 0.78), (30, 30, 30), 0.004)
    paint = material("Green painted pencil", (0.05, 0.32, 0.20), (8, 8, 9), 0.001)
    wood = material("Pencil wood", (0.72, 0.48, 0.26), (12, 12, 12), 0.002)
    floor = material("Pale worktop", (0.62, 0.71, 0.65), (10, 10, 10), 0.007)
    box("Shoe box", (0, 0, height / 2), (width, depth, height), wall, 0.12)
    rim, thick = d["lid_rim"], d["wall"]
    lid = (rim + thick, depth + 2 * thick, height + thick)
    box("Shoe box lid", (-side - thick + lid[0] / 2, 0, lid[2] / 2), lid, wall, 0.1)

    # The wheel sits on its pencil and keeps half of the play from the box.
    near = side + d["axle_play"] / 2
    plane = near + square[2]
    outline = [(axle + y, up + z) for y, z in _rim(d)]
    box("Square behind the wheel", (near + square[2] / 2, axle, up), (square[2], *square[:2]), board, 0.03)
    _side_plate("Card wheel", outline, (plane, plane + d["wheel_thickness"]), gear)
    tip, root, back = outline[0], outline[1], outline[-1]
    slope = tuple((a + 1.2 * b) / 2.2 for a, b in zip(back, tip, strict=True))
    _side_plate("Coloured tooth", [tip, root, slope], (plane, plane + d["wheel_thickness"] + 0.006), coral)
    _pencil(d, plane + d["wheel_thickness"] + d["pencil_knob"], axle, up, wood, paint)
    stop = -side - thick - d["axle_play"] / 2 - square[2] / 2
    box("Square outside the lid", (stop, axle, up), (square[2], *square[:2]), board, 0.03)

    length, reach, thin = d["strip"]
    foot_length, foot_width = d["tab"]
    line = axle - d["contact_radius"]
    box("Standing strip", (side + reach / 2, line - thin / 2, up - length / 2), (reach, thin, length), coral, 0)
    foot = up - length + foot_length / 2
    box("Folded foot", (side + thin / 2, line + foot_width / 2, foot), (thin, foot_width, foot_length), coral, 0)
    box("Tape on foot", (side + thin, line + foot_width / 2 + 0.6, foot - 0.4), (0.04, 3, 2), tape, 0.012)

    across, long, deep = d["bridge"]
    box("Coloured gate", (0, front - thick - 0.01, long / 2), (across, 0.02, long), crayon, 0)
    box("Drawbridge", (0, front - thick - long / 2, deep / 2 + 0.05), (across, long, deep), board, 0.05)
    box("Hinge tape on the bridge", (0, front - thick - 0.8, deep + 0.07), (across, 1.6, 0.04), tape, 0)
    box("Hinge tape on the box", (0, front - thick - 0.04, deep + 0.8), (across, 0.05, 1.6), tape, 0)
    wide, tall = d["merlon"]
    for place in (-1, 0, 1):
        high = height + d["merlon_above"] - tall / 2
        box("Battlement", (place * (width - wide) / 2, front - thick - 0.05, high), (wide, 0.06, tall), gear, 0)
    hole = (0, front - thick, up)
    end = (0, front - thick - long + d["bridge_hole"], deep + 0.05)
    middle = tuple((a + b) / 2 for a, b in zip(hole, end, strict=True))
    insulated_lead("String", [hole, (0, middle[1], middle[2] - 0.7), end], string)
    box("String hole", (0, front - thick - 0.01, up), (0.4, 0.02, 0.4), crayon, 0)

    for edge, away in ((side, 1), (-side - thick, -1)):
        box("Tape on the side", (edge + away * 0.03, 4.5, 1), (0.05, 3, 2), tape, 0)
        box("Tape on the table", (edge + away * 1.1, 4.5, 0.02), (2.2, 3, 0.04), tape, 0.012)
    box("Worktop", (0, 0, -0.5), (90, 90, 1), floor, 0)
    light((26, -34, 40), (0, 0, 12), 9000, 14)
    light((-24, -26, 30), (0, 0, 12), 3200, 14)
