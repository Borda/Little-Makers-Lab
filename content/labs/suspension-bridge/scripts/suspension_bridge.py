"""Check the carrying cords, deck and support geometry of the tabletop suspension bridge.

Purpose: Model how two equal cords can support the same small deck with three available lengths.
Scope: Dimensions are in centimetres. The open span is represented by straight cord segments
    between each pair of supports and hangers. The model describes geometry under an idealized
    symmetric load and leaves tape strength, cord stretch and book movement to physical tests.
Usage: Run make model suspension-bridge or make render suspension-bridge from the repository root.
Outputs: Write the middle-length assembly via the shared studio and print fit data for all three variants.
Failure: Raise ValueError if the deck cannot hang clear of the books and table with enough cord to tape.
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
    gap, hanger, drop, load = d["gap"], d["hanger_x"], d["hanger_drop"], d["load"]
    if not 0 < hanger < length / 2 < gap / 2 or not 0 < load < min(width, length) or width >= book_y:
        raise ValueError("Keep the hangers on the deck, the load clear of the slings and the deck between the books")

    # Model the level middle section between symmetrical hangers and solve the two equal end slopes.
    levels = []
    for span in d["spans"]:
        taped_tail = (d["cord_length"] - span) / 2
        if not span > gap or not 3 <= taped_tail < book_x:
            raise ValueError("Leave slack between the books and at least 3 cm of grip at each end")
        sag = sqrt((span / 2 - hanger) ** 2 - (gap / 2 - hanger) ** 2)
        deck_top = height - sag - drop
        if not deck_top > thickness or deck_top + load >= height:
            raise ValueError("The hanging deck must clear the table and keep the load below the book tops")
        points = [(-gap / 2, 0, height), (-hanger, 0, height - sag), (hanger, 0, height - sag), (gap / 2, 0, height)]
        measured_span = sum((Vector(b) - Vector(a)).length for a, b in pairwise(points))
        if abs(measured_span - span) > 0.0001:
            raise ValueError("The assembled cable length differs from the trial length")
        levels.append(deck_top)
        print(f"{span:g} cm cord: ideal drop {height - deck_top:.2f} cm; deck clearance {deck_top - thickness:.2f} cm.")

    top = levels[1]
    cord_z = top + drop
    board = material("Kraft deck", (0.73, 0.39, 0.14), (3, 10, 26), 0.013)
    cord = material("Crimson cotton", (0.58, 0.042, 0.025), (18, 18, 18), 0.008)
    tape = material("Cream masking tape", (0.89, 0.73, 0.43), (16, 16, 16), 0.003)
    foam = material("Coral foam block", (0.88, 0.22, 0.07), (24, 24, 24), 0.025)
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
        for y in (-width / 2, width / 2):
            box("Anchor tape", (side * (gap / 2 + 2.5), y, height + 0.07), (4.4, 0.75, 0.15), tape, 0.035)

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
            sling = box(
                "Tape sling", (x, y, (cord_z + top - thickness) / 2), (0.8, 0.12, drop + thickness), tape, 0.025
            )
            if abs(sling.location.z - sling.dimensions.z / 2 - (top - thickness)) > 0.0001:
                raise ValueError("The sling must reach the underside of the deck")
            box("Sling tab", (x, y * 0.86, top - thickness - 0.03), (0.8, 1, 0.06), tape, 0.02)

    box("Suspended deck", (0, 0, top - thickness / 2), (length, width, thickness), board, 0.035)
    box("Foam load", (0, 0, top + load / 2), (load, load, load), foam, 0.16)
    table = material("Blue grey worktable", (0.39, 0.56, 0.64), (4, 10, 10), 0.008)
    box("Worktable", (0, 0, -0.5), (135, 105, 1), table, 0)
    light((-20, -23, 31), (0, 0, 4), 8400, 23)
    light((17, 8, 26), (0, 0, 4), 4900, 24)
