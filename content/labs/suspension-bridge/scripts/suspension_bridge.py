"""Check the carrying cords, deck and support geometry of the tabletop suspension bridge.

Purpose: Model how two equal cords can support the same small deck with three available lengths.
Scope: Dimensions are in centimetres. The open span is represented by straight cord segments
    between each pair of supports and hangers. The model describes geometry under an idealized
    symmetric load and leaves tape strength, cord stretch, cord grip and book movement to physical tests.
Usage: Run make model suspension-bridge or make render suspension-bridge from the repository root.
Outputs: Write the middle-length assembly via the shared studio and print fit data for all three variants.
Failure: Raise ValueError if the deck cannot hang clear of the books and table with enough cord under the top books.
Used by: The shared Blender studio for the preview and illustrated opening.
"""

from itertools import pairwise
from math import sqrt

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _cord(name, points, radius, finish):
    """Make the visible cord follow the measured contact and attachment points."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 4
    path = curve.splines.new("POLY")
    path.points.add(len(points) - 1)
    for point, position in zip(path.points, points, strict=True):
        point.co = (*position, 1)
    obj = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(obj)
    curve.materials.append(finish)


def assemble() -> None:
    """Check all cord lengths and build the middle trial with its load in place."""
    d = dimensions()
    book_x, book_y, height = d["book"]
    length, width, thickness = d["deck"]
    strip, flap = d["hanger_width"], d["hanger_flap"]
    gap, hanger, drop, load = d["gap"], d["hanger_x"], d["hanger_drop"], d["load"]
    if not 0 < hanger + strip / 2 < length / 2 < gap / 2 or width >= book_y:
        raise ValueError("Keep the hangers on the deck and the deck between the books")
    if not 0 < load / 2 < hanger - strip / 2 or load >= width:
        raise ValueError("Keep the load clear of the hangers")
    if (gap - length) / 2 <= d["ruler"][0]:
        raise ValueError("The ruler must fit between the end of the deck and the books")
    if not 0 < flap < drop:
        raise ValueError("The folded end must stop above the deck so that tape can hold it to the hanger")

    # Model the level middle section between symmetrical hangers and solve the two equal end slopes.
    levels = []
    for span in d["spans"]:
        held_tail = (d["cord_length"] - span) / 2
        if not span > gap or not 3 <= held_tail < book_x:
            raise ValueError("Leave slack between the books and at least 3 cm of string under each top book")
        sag = sqrt((span / 2 - hanger) ** 2 - (gap / 2 - hanger) ** 2)
        deck_top = height - sag - drop + thickness
        if not deck_top > thickness or deck_top + load >= height or deck_top >= d["ruler"][1]:
            raise ValueError("The hanging deck must clear the table and keep the load below the strings' ends")
        points = [(-gap / 2, 0, height), (-hanger, 0, height - sag), (hanger, 0, height - sag), (gap / 2, 0, height)]
        measured_span = sum((Vector(b) - Vector(a)).length for a, b in pairwise(points))
        if abs(measured_span - span) > 0.0001:
            raise ValueError("The assembled cable length differs from the trial length")
        levels.append(deck_top)
        print(f"{span:g} cm cord: deck top {deck_top:.2f} cm above the table; clearance {deck_top - thickness:.2f} cm.")

    top = levels[1]
    cord_z = top - thickness + drop
    board = material("Kraft deck", (0.73, 0.39, 0.14), (3, 10, 26), 0.013)
    cord = material("Crimson cotton", (0.58, 0.042, 0.025), (18, 18, 18), 0.008)
    tape = material("Cream masking tape", (0.89, 0.73, 0.43), (16, 16, 16), 0.003)
    paper = material("White thin card", (0.86, 0.86, 0.82), (16, 16, 16), 0.003)
    block = material("Coral painted wood", (0.88, 0.22, 0.07), (24, 24, 24), 0.01)
    ink = material("Dark marker ink", (0.02, 0.03, 0.05), (16, 16, 16), 0)
    top_cover = material("Ochre book cover", (0.62, 0.30, 0.04), (14, 14, 14), 0.012)
    pages = material("Book pages", (0.80, 0.75, 0.61), (4, 4, 105), 0.013)
    covers = [
        material("Cobalt book cover", (0.024, 0.15, 0.31), (14, 14, 14), 0.012),
        material("Green book cover", (0.037, 0.29, 0.23), (14, 14, 14), 0.012),
    ]
    for side in (-1, 1):
        book_centre = side * (gap + book_x) / 2
        for index, cover in enumerate(covers):
            bottom = index * height / 2
            box("Lower hard cover", (book_centre, 0, bottom + 0.09), (book_x, book_y, 0.18), cover, 0.07)
            box(
                "Page block",
                (book_centre + side * 0.12, 0.12, bottom + height / 4),
                (book_x - 0.24, book_y - 0.3, height / 2 - 0.36),
                pages,
                0.045,
            )
            box("Upper hard cover", (book_centre, 0, bottom + height / 2 - 0.09), (book_x, book_y, 0.18), cover, 0.07)
            box(
                "Book spine",
                (book_centre, -book_y / 2 + 0.15, bottom + height / 4),
                (book_x, 0.3, height / 2),
                cover,
                0.08,
            )
        weight = d["top_book"]
        box("Lower hard cover", (book_centre, 0, height + 0.19), (book_x, book_y, 0.18), top_cover, 0.07)
        box(
            "Page block",
            (book_centre + side * 0.12, 0.12, height + 0.1 + weight / 2),
            (book_x - 0.24, book_y - 0.3, weight - 0.36),
            pages,
            0.045,
        )
        box("Upper hard cover", (book_centre, 0, height + 0.01 + weight), (book_x, book_y, 0.18), top_cover, 0.07)
        box(
            "Book spine",
            (book_centre, -book_y / 2 + 0.15, height + 0.1 + weight / 2),
            (book_x, 0.3, weight),
            top_cover,
            0.08,
        )

    tail = (d["cord_length"] - d["spans"][1]) / 2
    for y in (-width / 2, width / 2):
        points = [
            (-gap / 2 - tail, y, height + 0.05),
            (-gap / 2, y, height + 0.05),
            (-hanger, y, cord_z + 0.05),
            (hanger, y, cord_z + 0.05),
            (gap / 2, y, height + 0.05),
            (gap / 2 + tail, y, height + 0.05),
        ]
        _cord("Carrying string", points, 0.07, cord)
        for x in (-hanger, hanger):
            arm = box("Paper hanger", (x, y, cord_z - drop / 2), (strip, 0.05, drop), paper, 0.01)
            if abs(arm.location.z - arm.dimensions.z / 2 - (top - thickness)) > 0.0001:
                raise ValueError("The hanger must reach the underside of the deck")
            outer = y + (0.09 if y > 0 else -0.09)
            box("Closing tape", (x, outer, cord_z - flap), (strip, 0.04, 0.7), tape, 0.01)
        slope = (height - cord_z) / (gap / 2 - hanger)
        for mark in d["spans"]:
            reach = (mark / 2 - hanger) / (d["spans"][1] / 2 - hanger) * (gap / 2 - hanger)
            if reach > gap / 2 - hanger + 0.001:
                continue
            for side in (-1, 1):
                bpy.ops.mesh.primitive_uv_sphere_add(
                    radius=0.13, location=(side * (hanger + reach), y, cord_z + 0.05 + slope * reach)
                )
                bpy.context.object.name = "String dot"
                bpy.context.object.data.materials.append(ink)

    for x in (-hanger, hanger):
        box("Hanger under the deck", (x, 0, top - thickness - 0.025), (strip, width, 0.05), paper, 0.01)
    box("Suspended deck", (0, 0, top - thickness / 2), (length, width, thickness), board, 0.035)
    box("Painted block", (0, 0, top + load / 2), (load, load, load), block, 0.12)
    table = material("Blue grey worktable", (0.39, 0.56, 0.64), (4, 10, 10), 0.008)
    box("Worktable", (0, 0, -0.5), (135, 105, 1), table, 0)
    light((-20, -23, 31), (0, 0, 4), 8400, 23)
    light((17, 8, 26), (0, 0, 4), 4900, 24)
