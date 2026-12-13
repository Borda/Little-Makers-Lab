"""Model the strips of a hook-and-loop fastener on the work table.

Purpose: Show the two textures and leave a free end to lift on the upper strip.
Scope: Read centimetres from the prepared lab dimensions. Measure the overlap of the backings and the heights
    of the opposing piles. The fibres are illustrative profiles. The model tests placement before compression
    and cannot determine which pair will stay together.
Usage: Run make model hook-and-loop or make render hook-and-loop from the repository root.
Outputs: Add four pieces of tape, a tabletop and lights to the shared Blender scene.
Failure: Raise ValueError on an invalid overlap, an uneven cut or misaligned surfaces before the studio saves.
Used by: The local Blender studio when building the materials experiment and its opening illustrations.
"""

from math import cos, isclose, pi, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _pile(kind, length, width, height, yarn):
    """Draw rows of open crooks or closed arches as one curve per texture."""
    hooks = kind == "hooks"
    curve = bpy.data.curves.new(kind, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_resolution = 0
    curve.bevel_depth = 0.012 if hooks else 0.008
    radius = 0.045 if hooks else 0.033
    # Subtract the bevel so the crown of the yarn meets the contact plane.
    shoulder = height - radius - curve.bevel_depth
    columns, rows = (40, 11) if hooks else (60, 17)
    for row in range(rows):
        y = (row + 0.5 - rows / 2) * (width - 0.18) / rows
        for column in range(columns):
            x = (column + 0.5 - columns / 2) * length / columns
            xs = radius if row % 2 else -radius
            points = [(x - xs, y, 0)]
            for i in range(9):
                angle = pi * i / 8
                points.append((x - xs * cos(angle), y, shoulder + radius * sin(angle)))
            points.append((x + xs, y, shoulder * 0.65 if hooks else 0))
            spline = curve.splines.new("POLY")
            spline.points.add(len(points) - 1)
            for point, position in zip(spline.points, points):
                point.co = (*position, 1)
    curve.materials.append(yarn)
    return curve


def _bounds(part):
    """Measure the finished object including the thickness of its yarn or bevel."""
    obj = part.evaluated_get(bpy.context.evaluated_depsgraph_get())
    corners = [obj.matrix_world @ Vector(vertex) for vertex in obj.bound_box]
    return [(min(axis), max(axis)) for axis in zip(*corners)]


def _check_fit(d, lower, upper, overlap):
    """Check that the pile faces meet over equal, aligned ends of two half strips."""
    bottom, top = _bounds(lower[0]), _bounds(upper[0])
    low_pile, high_pile = _bounds(lower[1]), _bounds(upper[1])

    def check(label, actual, expected):
        """Allow for Blender's single-precision coordinates."""
        if not isclose(actual, expected, abs_tol=0.00001):
            raise ValueError(f"{label}: measured {actual:g} cm, expected {expected:g} cm")

    for strip in (bottom, top):
        check("Cut length", strip[0][1] - strip[0][0], d["tape_length"] / 2)
        check("Width", strip[1][1] - strip[1][0], d["width"])
        check("Backing", strip[2][1] - strip[2][0], d["backing"])
    check("Side alignment", top[1][0], bottom[1][0])
    check("Table contact", bottom[2][0], 0)
    check("Overlap", bottom[0][1] - top[0][0], overlap)
    check("Lower roots", low_pile[2][0], bottom[2][1])
    check("Upper roots", high_pile[2][1], top[2][0])
    check("Pile tips", low_pile[2][1], high_pile[2][0])
    print(f"{lower[1].name} + {upper[1].name}: overlap {overlap:g} × {d['width']:g} cm, tips at {low_pile[2][1]:g} cm")


def assemble() -> None:
    """Check every pairing, then show the mixed pair and its two spare strips."""
    d = dimensions()
    length, width = d["tape_length"] / 2, d["width"]
    base, pile = d["backing"], d["pile"]
    if not 0 < d["challenge_overlap"] < d["overlap"] < length:
        raise ValueError("Both overlaps must leave free ends to lift")
    strips = []
    for kind, colour in [("hooks", (0.92, 0.18, 0.055)), ("loops", (0.015, 0.39, 0.40))]:
        cloth = material(kind, colour, (5, 65, 24), 0.025)
        fibres = _pile(kind, length, width, pile, cloth)
        for _ in range(2):
            backing = box("Woven tape", (0, 0, 0), (length, width, base), cloth, 0.014)
            surface = bpy.data.objects.new(kind, fibres)
            bpy.context.collection.objects.link(surface)
            strips.append((backing, surface))

    def place(strip, x, y, *, inverted=False):
        """Keep the pile rooted at the backing when turning the top strip over."""
        backing, surface = strip
        z = base + 2 * pile if inverted else base
        backing.location = (x, y, z + base / 2 if inverted else base / 2)
        surface.location = (x, y, z)
        surface.rotation_euler.x = pi if inverted else 0

    hook, spare_hook, loop, spare_loop = strips
    row = width * 0.7
    for lower, upper, overlap in [
        (spare_hook, hook, d["overlap"]),
        (loop, spare_loop, d["overlap"]),
        (loop, hook, d["challenge_overlap"]),
        (loop, hook, d["overlap"]),
    ]:
        offset = (length - overlap) / 2
        place(lower, -offset, -row)
        place(upper, offset, -row, inverted=True)
        _check_fit(d, lower, upper, overlap)
    place(spare_hook, -length * 0.56, row)
    place(spare_loop, length * 0.56, row)
    stone = material("Warm porcelain", (0.79, 0.74, 0.63), (4, 4, 4), 0.008)
    box("Table", (0, 0, -0.5), (80, 80, 1), stone, 0.05)
    light((-8, 5, 9), Vector((0, 0, 0)), 840, 6)
    light((6, -7, 11), Vector((0, 0, 0)), 510, 9)
