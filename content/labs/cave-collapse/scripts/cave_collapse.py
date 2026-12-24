"""Build the supported and collapsed positions of the tabletop cave.

Purpose: Make the two roof flaps, their hinges and the sliding support visible in an editable studio model.
Scope: Read centimetre dimensions from prepared geometry. Model both positions of the stiff-card flaps and two
    wooden cubes, with only the supported state visible in the opening. The second pose shows the open cavity.
Usage: Run make model cave-collapse or make render cave-collapse from the repository root.
Outputs: Populate the shared Blender scene with the books, tape, card and support. Retain the open flaps as hidden meshes.
Failure: Reject flaps that miss the middle, supports that jam or fail to touch the roof, and open flaps below the table.
Used by: The standalone worksheet and shared local Blender studio.
"""

from math import cos, isclose, radians, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def assemble() -> None:
    """Model the intact roof, then check the open position against the same gap."""
    d = dimensions()
    book_width, book_depth, height = d["books"]
    gap = d["gap"]
    length, depth, thickness = d["card"]
    overlap = d["overlap"]
    support_width, support_depth, support_height = d["support"]

    cloth = material("Blue linen covers", (0.041, 0.25, 0.36), (14, 14, 14), 0.04)
    pages = material("Cream page edges", (0.86, 0.79, 0.64), (0.2, 0.2, 18), 0.03)
    card = material("Terracotta cardstock", (0.67, 0.30, 0.13), (13, 9, 12), 0.014)
    tape = material("Yellow masking tape", (0.95, 0.66, 0.12), (12, 16, 16), 0.008)
    kraft = material("Kraft pull box", (0.56, 0.38, 0.21), (11, 11, 8), 0.034)
    blocks = material("Wooden counters", (0.24, 0.60, 0.54), (0.9, 18, 12), 0.03)
    support_y = (depth - support_depth) / 2
    ink = material("Pencil", (0.03, 0.05, 0.08), (1, 1, 1), 0.0)
    travel = depth + 1
    support = box(
        "Pull box under the roof",
        (0, support_y, support_height / 2),
        (support_width, support_depth, support_height),
        kraft,
        0.045,
    )
    box(
        "Pencil line at the roof edge",
        (0, -depth / 2 - 0.06, support_height + 0.01),
        (support_width - 0.2, 0.12, 0.03),
        ink,
        0.005,
    )
    for side in (-1, 1):
        x = side * (gap + book_width) / 2
        for z in (0.12, height - 0.12):
            box("Book cover", (x, 0, z), (book_width, book_depth, 0.24), cloth, 0.08)
        box("Pages", (x, 0, height / 2), (book_width - 0.35, book_depth - 0.32, height - 0.48), pages, 0.06)
        box("Book spine", (x + side * (book_width / 2 - 0.2), 0, height / 2), (0.4, book_depth, height), cloth, 0.10)
        closed_x = side * (gap / 2 + overlap - length / 2)
        closed = box(
            "Roof flap on support", (closed_x, 0, height + thickness / 2), (length, depth, thickness), card, 0.02
        )
        fixed_x = side * (gap / 2 + overlap / 2)
        half = overlap / 2
        box("Tape on card", (fixed_x + side * half / 2, 0, height + thickness + 0.02), (half, depth, 0.04), tape, 0.02)
        box("Tape on book", (fixed_x + side * half * 1.5, 0, height + 0.05), (half, depth, 0.1), tape, 0.02)
        cube_size = d["cube"]
        box(
            "Surface load",
            (side * (cube_size / 2 + 0.24), 0, height + thickness + cube_size / 2),
            (cube_size,) * 3,
            blocks,
            0.10,
        )

        # The taped part stays on the book as the unsupported part turns into the cavity.
        span = length - overlap
        angle = radians(65)
        hinge = Vector((side * gap / 2, 0, height + thickness / 2))
        centre = hinge + Vector((-side * span * cos(angle) / 2, 0, -span * sin(angle) / 2))
        opened = box("Roof flap with support removed", centre, (span, depth, thickness), card, 0.02)
        opened.rotation_euler.y = -side * angle
        bpy.context.view_layer.update()
        corners = [opened.matrix_world @ Vector(vertex) for vertex in opened.bound_box]
        tip = min(vertex.z for vertex in corners)
        if tip <= 0 or not isclose(abs(closed.location.x) - closed.dimensions.x / 2, 0, abs_tol=0.0001):
            raise ValueError("The open flap must clear the table and the closed flaps must meet at the seam")
        opened.hide_render = True
        opened.hide_set(True)

    clearance = (gap - support.dimensions.x) / 2
    if clearance <= 0 or not isclose(support.dimensions.z, height, abs_tol=0.0001):
        raise ValueError("The support must slide between the books and reach the closed roof")
    if support.location.y + support.dimensions.y / 2 - travel >= -depth / 2 or support.dimensions.y / 2 - 2 <= 0:
        raise ValueError("The box must reach under the seam and clear the whole roof when pulled")
    print(f"Roof fit verified: {gap:g} cm gap, {clearance:g} cm side clearance, {tip:.2f} cm under open flap")
    print(f"Support checked at {height:g} cm height and {travel:g} cm pull distance")
    table = material("Dusty blue worktop", (0.54, 0.66, 0.74), (8, 8, 8), 0.01)
    box("Table", (0, 0, -0.6), (150, 150, 1.2), table, 0.12)
    light((-25, -13, 27), Vector((0, 0, 2)), 12500, 23)
    light((17, 16, 28), Vector((0, 0, 2)), 6000, 20)
