"""Check how a sliding paper bed fits beside a desk on a scale drawing.

Purpose: Reproduce the child's three tests with a fixed room and desk and one paper cutout.
Scope: Dimensions supplied to the studio describe full-size furniture and centimetres on paper.
    Use world-space mesh bounds to check the scale, the cutout's contact with the room plan and
    its clearance or overlap with the inked desk. The coloured marks illustrate the footprints.
Usage: Run make model room-plan or make render room-plan at the repository root.
Outputs: Add the bed waiting in the middle of the room to the scene and print all three signed gaps.
Failure: Raise ValueError if any measured footprint, position or square count disagrees with the card.
Used by: tools/studio.py when building the geometry chapter or the standalone room plan.
"""

import math

import bpy
from geometry import check_length, evaluated_box_bounds
from mathutils import Vector
from studio import box, dimensions, light, material


def assemble() -> None:
    """Place the desk in the top right corner and measure the gap at each bed position."""
    d = dimensions()
    scale = d["scale"]
    square = d["square"]
    thickness = d["paper_thickness"]
    width, height = (value / scale for value in d["room"])
    desk_width, desk_height = (value / scale for value in d["desk"])
    bed_width, bed_height = (value / scale for value in d["bed"])
    sheet_width, sheet_height = d["paper"]
    left, top = d["room_corner"][0] - sheet_width / 2, sheet_height / 2 - d["room_corner"][1]
    bottom_edge = -sheet_height / 2
    desk_left = left + width - desk_width

    ivory = material("Squared paper", (0.95, 0.95, 0.92), (43, 43, 43), 0.002)
    line = material("Printed lines", (0.25, 0.5, 0.7), (43, 43, 43), 0.001)
    ink = material("Indigo pencil", (0.012, 0.03, 0.075), (33, 33, 33), 0.001)
    teal = material("Teal desk", (0.008, 0.42, 0.4), (7, 37, 7), 0.002)
    coral = material("Orange pencil", (0.95, 0.22, 0.03), (32, 32, 32), 0.004)
    wood = material("Light wooden table", (0.55, 0.36, 0.2), (3, 25, 16), 0.009)
    box("Table", (0, 0, -0.5), (120, 120, 1), wood, 0)
    # The bed came out of the bottom right corner, so the sheet keeps a notch there.
    upper = sheet_height - bed_height
    paper = box("Paper", (0, sheet_height / 2 - upper / 2, thickness / 2), (sheet_width, upper, thickness), ivory, 0)
    rest = sheet_width - bed_width
    box("Paper", (-bed_width / 2, bottom_edge + bed_height / 2, thickness / 2), (rest, bed_height, thickness), ivory, 0)

    # Keep drawn marks much thinner than the cutout, so its edge hides the covered squares.
    def mark(name, x, y, w, h, pigment, z=thickness):
        """Draw a pencil mark from its top left corner."""
        return box(name, (x + w / 2, y - h / 2, z + 0.0005), (w, h, 0.001), pigment, 0)

    room = mark("Room outline", left, top, width, height, ink)
    mark("Floor", left + 0.07, top - 0.07, width - 0.14, height - 0.14, ivory, thickness + 0.001)
    for index in range(1, round(sheet_width / square)):
        x = index * square - sheet_width / 2
        shown = sheet_height if x < rest - sheet_width / 2 else upper
        mark("Printed line", x - 0.01, sheet_height / 2, 0.02, shown, line, thickness + 0.0012)
    for index in range(1, round(sheet_height / square)):
        y = sheet_height / 2 - index * square
        shown = sheet_width if y > bottom_edge + bed_height else rest
        mark("Printed line", -sheet_width / 2, y + 0.01, shown, 0.02, line, thickness + 0.0012)
    desk = mark("Desk", desk_left, top, desk_width, desk_height, teal, thickness + 0.002)
    # Draw the walls again above the printed lines.
    for x, y, w, h in [
        (left, top, width, 0.07),
        (left, top - height + 0.07, width, 0.07),
        (left, top, 0.07, height),
        (left + width - 0.07, top, 0.07, height),
    ]:
        mark("Wall", x, y, w, h, ink, thickness + 0.003)

    (west, east), (south, north), _ = evaluated_box_bounds(room)
    (start, end), (bottom, edge), _ = evaluated_box_bounds(desk)
    surface = evaluated_box_bounds(paper)[2][1]
    check_length("Room width", east - west, 20)
    check_length("Room depth", north - south, 10)
    check_length("Desk width", end - start, 6)
    check_length("Desk depth", edge - bottom, 3)
    check_length("Right wall", end, east)
    check_length("Top wall", edge, north)
    check_length("Real square side", square * scale, 10)

    for offset, expected_squares in zip(d["offsets"], (8, 3, -2), strict=True):
        bed = box(
            "Bed",
            (left + offset + bed_width / 2, top - bed_height / 2, 1.5 * thickness),
            (bed_width, bed_height, thickness),
            coral,
            0.004,
        )
        (x0, x1), (y0, y1), (base, _) = evaluated_box_bounds(bed)
        check_length("Paper contact", base, surface)
        check_length("Bed length", x1 - x0, 10)
        check_length("Bed width", y1 - y0, 4)
        check_length("Bed against wall", y1, north)
        check_length("Bed offset", x0 - west, offset)
        if x0 < west or x1 > east or y0 < south or y0 >= edge:
            raise ValueError("Keep the bed inside the plan and in line with the desk")
        gap = start - x1
        check_length("Gap to desk", gap, expected_squares * square)
        print(f"Offset {offset:g} cm, gap {gap:g} cm on paper, {gap * scale:g} cm at full size")
        bpy.data.objects.remove(bed, do_unlink=True)

    # The opening shows the bed before the test, so it waits at a slant away from the top wall.
    centre = Vector((left + 0.42 * width, top - 0.62 * height, 1.5 * thickness))
    turn = math.radians(7)
    parts = [(0, 0, 0, bed_width, bed_height, thickness, coral)]
    parts.append((0.18 * bed_width - bed_width / 2, 0, 0.51 * thickness, 1.7, bed_height - 1.2, 0.001, ivory))
    for x, y, z, w, h, t, pigment in parts:
        spot = centre + Vector((x * math.cos(turn) - y * math.sin(turn), x * math.sin(turn) + y * math.cos(turn), z))
        box("Waiting bed", tuple(spot), (w, h, t), pigment, 0).rotation_euler.z = turn
    light((-13, -10, 23), Vector((0, 0, 0)), 8200, 13)
    light((13, 15, 20), Vector((0, 0, 0)), 4200, 20)
