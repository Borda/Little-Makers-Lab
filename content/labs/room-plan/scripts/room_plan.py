"""Check how a sliding paper bed fits beside a desk on a scale drawing.

Purpose: Reproduce the child's three tests with a fixed room and desk and one paper cutout.
Scope: Dimensions supplied to the studio describe full-size furniture and centimetres on paper.
    Use world-space mesh bounds to check the scale, the cutout's contact with the room plan and
    its clearance or overlap with the inked desk. The coloured marks illustrate the footprints.
Usage: Run make model room-plan or make render room-plan at the repository root.
Outputs: Add the middle placement to the studio scene and print all three signed gaps.
Failure: Raise ValueError if any measured footprint, position or square count disagrees with the card.
Used by: tools/studio.py when building the geometry chapter or the standalone room plan.
"""

from math import isclose

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _bounds(obj):
    """Measure the evaluated mesh in centimetres, including the cutout's paper thickness."""
    mesh = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    corners = [mesh.matrix_world @ Vector(vertex) for vertex in mesh.bound_box]
    return [(min(axis), max(axis)) for axis in zip(*corners)]


def _check(label, measured, expected):
    """Allow for Blender's single-precision coordinates."""
    if not isclose(measured, expected, abs_tol=0.00001):
        raise ValueError(f"{label}: measured {measured:g} cm, expected {expected:g} cm")


def assemble() -> None:
    """Place the desk in the top right corner and measure the gap at each bed position."""
    d = dimensions()
    scale = d["scale"]
    square = d["square"]
    thickness = d["paper_thickness"]
    width, height = (value / scale for value in d["room"])
    desk_width, desk_height = (value / scale for value in d["desk"])
    bed_width, bed_height = (value / scale for value in d["bed"])
    left, top = -width / 2, height / 2
    desk_left = width / 2 - desk_width

    ivory = material("Sketch paper", (0.98, 0.94, 0.78), (43, 43, 43), 0.003)
    ink = material("Indigo pencil", (0.012, 0.03, 0.075), (33, 33, 33), 0.001)
    teal = material("Teal desk", (0.008, 0.42, 0.4), (7, 37, 7), 0.002)
    coral = material("Vermilion paper", (0.93, 0.12, 0.039), (32, 32, 32), 0.004)
    gold = material("Golden pencil", (1.0, 0.59, 0.045), (41, 12, 12), 0.001)
    blue = material("Blue tabletop", (0.055, 0.17, 0.32), (3, 25, 16), 0.009)
    box("Table", (0, 0, -0.5), (40, 40, 1), blue, 0)
    paper = box("Paper", (0, 0, thickness / 2), (10, 5, thickness), ivory, 0.004)

    # Keep drawn marks much thinner than the cutout, so its edge hides the covered squares.
    def mark(name, x, y, w, h, pigment, z=thickness):
        """Draw a pencil mark from its top left corner."""
        return box(name, (x + w / 2, y - h / 2, z + 0.0005), (w, h, 0.001), pigment, 0)

    room = mark("Room outline", left, top, width, height, ink)
    mark("Floor", left + 0.04, top - 0.04, width - 0.08, height - 0.08, ivory, thickness + 0.001)
    desk = mark("Desk", desk_left, top, desk_width, desk_height, teal, thickness + 0.002)
    mark("Notebook", desk_left + 0.42, top - 0.18, 0.68, 0.84, ivory, thickness + 0.003)
    for row in range(3):
        mark("Writing", desk_left + 0.52, top - 0.36 - row * 0.14, 0.43, 0.032, ink, thickness + 0.004)
    mark("Pencil", desk_left + 1.26, top - 0.32, 0.085, 0.68, gold, thickness + 0.003)
    mark("Counting strip", desk_left - 10 * square, top, 10 * square, square, ink, thickness + 0.002)
    for index in range(10):
        mark(
            "Square",
            desk_left - (index + 1) * square + 0.01,
            top - 0.01,
            square - 0.02,
            square - 0.02,
            gold,
            thickness + 0.003,
        )

    (west, east), (south, north), _ = _bounds(room)
    (start, end), (bottom, edge), _ = _bounds(desk)
    surface = _bounds(paper)[2][1]
    _check("Room width", east - west, 8)
    _check("Room depth", north - south, 4)
    _check("Desk width", end - start, 2.4)
    _check("Desk depth", edge - bottom, 1.2)
    _check("Right wall", end, east)
    _check("Top wall", edge, north)
    _check("Real square side", square * scale, 10)

    # Only the middle position stays in the scene. The last trial covers part of the drawing.
    first, middle, last = d["offsets"]
    for offset, expected_squares in [(first, 8), (last, -2), (middle, 3)]:
        bed = box(
            "Bed",
            (left + offset + bed_width / 2, top - bed_height / 2, 1.5 * thickness),
            (bed_width, bed_height, thickness),
            coral,
            0.004,
        )
        (x0, x1), (y0, y1), (base, face) = _bounds(bed)
        _check("Paper contact", base, surface)
        _check("Bed length", x1 - x0, 4)
        _check("Bed width", y1 - y0, 1.8)
        _check("Bed against wall", y1, north)
        _check("Bed offset", x0 - west, offset)
        if x0 < west or x1 > east or y0 < south or y0 >= edge:
            raise ValueError("Keep the bed inside the plan and in line with the desk")
        gap = start - x1
        _check("Gap to desk", gap, expected_squares * square)
        print(f"Offset {offset:g} cm, gap {gap:g} cm on paper, {gap * scale:g} cm at full size")
        if offset != middle:
            bpy.data.objects.remove(bed, do_unlink=True)

    mark("Pillow", x0 + 0.14, y1 - 0.29, 0.64, 1.22, ivory, face)
    mark("Folded blanket", x0 + 1, y1, 0.32, bed_height, gold, face)
    for stripe in range(5):
        mark("Quilt stripe", x0 + 1.52, y1 - 0.2 - stripe * 0.33, 2.32, 0.076, gold, face)
    light((-5, -4, 9), Vector((0, 0, 0)), 840, 5)
    light((5, 6, 8), Vector((0, 0, 0)), 430, 8)
