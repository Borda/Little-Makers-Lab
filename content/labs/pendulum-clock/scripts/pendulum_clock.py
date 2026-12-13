"""Build a clay pendulum suspended from a projecting board.

Purpose: Check the release distances and show the middle trial on the printed card.
Scope: Work in centimetres from dimensions.yaml as prepared by the shared studio. Check static positions
    at rest and at the two ends of each small arc. The string bends at the taped edge. Treat its lower
    knot as a point in the clay and reserve string for tying it. No forces or elapsed times are simulated.
Usage: Run make model pendulum-clock or make render pendulum-clock from the repository root.
Outputs: Print fit measurements and leave the middle pendulum hanging vertically in the Blender scene.
Failure: Reject a short string, a changed release angle or contact with the furniture before publication.
Used by: The shared Blender studio for the activity and chapter artwork.
"""

from math import asin, isclose, pi, sqrt

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _bounds(part):
    """Measure world extents of the evaluated mesh, including any bevel."""
    mesh = part.evaluated_get(bpy.context.evaluated_depsgraph_get())
    points = [mesh.matrix_world @ vertex.co for vertex in mesh.data.vertices]
    return [(min(axis), max(axis)) for axis in zip(*points)]


def _check(label, measured, expected):
    """Allow for Blender's single-precision coordinates."""
    if not isclose(measured, expected, abs_tol=0.00001):
        raise ValueError(f"{label}: measured {measured:g} cm, expected {expected:g} cm")


def assemble() -> None:
    """Check all three pendulums on one support before framing the middle trial."""
    d = dimensions()
    long, middle, short = d["lengths"]
    if not 0 < short < middle < long or not 0 < d["overhang"] < d["board_depth"] / 2:
        raise ValueError("Shorten the pendulum each time and keep most of the board on the table")

    # The origin sits just above and in front of the upper lip, on the cord axis.
    r, depth, width, thickness = d["string_radius"], d["board_depth"], d["board_width"], d["board_thickness"]
    wood = material("Beech", (0.92, 0.48, 0.16), (4.0, 0.25, 4), 0.02)
    board = box("Board", (0, r + depth / 2, -r - thickness / 2), (width, depth, thickness), wood, 0.12)
    blue = material("Teal laminate", (0.012, 0.29, 0.33), (9, 9, 9), 0.007)
    table = box("Table", (0, r + d["overhang"] + 40, -r - thickness - 1.5), (140, 80, 3), blue, 0.19)
    wall = material("Sky blue wall", (0.45, 0.73, 0.94), (8, 8, 8), 0.013)
    box("Backdrop", (0, 88, 0), (260, 2, 200), wall, 0)
    gold = material("Yellow tape", (1.0, 0.71, 0.016), (18, 18, 18), 0.004)
    # Bend a strip across the cord, leaving both tabs on the board.
    half = d["tape_length"] / 2
    profile = [(-half, -r), (-4 * r, -r), (-r, r), (r, r), (4 * r, -r), (half, -r)]
    mesh = bpy.data.meshes.new("Tape")
    vertices = [(x, y, z) for x, z in profile for y in (r, r + d["tape_width"])]
    mesh.from_pydata(vertices, [], [(i, i + 2, i + 3, i + 1) for i in range(0, len(vertices) - 2, 2)])
    mesh.update()
    tape = bpy.data.objects.new("Tape", mesh)
    bpy.context.collection.objects.link(tape)
    mesh.materials.append(gold)
    strip = tape.modifiers.new("Tape thickness", "SOLIDIFY")
    strip.thickness = 0.02
    strip.offset = 1

    cotton = material("Navy cord", (0.012, 0.018, 0.06), (17, 17, 17), 0.015)
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=1, rotation=(pi / 2, 0, 0))
    tail = bpy.context.object
    tail.name = "Cord on board"
    tail.data.materials.append(cotton)
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=1)
    cord = bpy.context.object
    cord.name = "Hanging cord"
    cord.data.materials.append(cotton)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=d["clay_diameter"] / 2)
    ball = bpy.context.object
    ball.name = "Clay around knot"
    ball.data.materials.append(material("Vermilion clay", (0.93, 0.038, 0.009), (6, 6, 6), 0.037))
    bpy.ops.object.shade_smooth()
    bpy.context.view_layer.update()
    _, (front, back), (base, top) = _bounds(board)
    _, (edge, _), (_, surface) = _bounds(table)
    _, (start, end), (adhesive, _) = _bounds(tape)
    _check("Board contact", base, surface)
    _check("Overhang", edge - front, d["overhang"])
    _check("Tape contact", adhesive, top)
    _check("Tape start", start, front)
    trials = list(zip(d["lengths"], d["offsets"], strict=True))
    for length, offset in (trials[0], trials[2], trials[1]):
        _check("Release at one tenth of the length", offset, length / 10)
        tail.scale.z = d["string_length"] - d["knot_allowance"] - length
        tail.location.y = tail.scale.z / 2
        cord.scale.z = length
        for x in (-offset, offset, 0):
            ball.location = (x, 0, -sqrt(length**2 - x**2))
            cord.location = ball.location / 2
            cord.rotation_euler.y = -asin(x / length)
            bpy.context.view_layer.update()
            clay = _bounds(ball)
            centre = Vector([(low + high) / 2 for low, high in clay])
            pivot = cord.matrix_world @ Vector((0, 0, 0.5))
            knot = cord.matrix_world @ Vector((0, 0, -0.5))
            _check("Pivot at lip", (pivot - Vector((0, front - r, top + r))).length, 0)
            _check("Knot at centre", (centre - knot).length, 0)
            _check("Length", (pivot - centre).length, length)
            _check("Offset", centre.x - pivot.x, x)
            if clay[2][1] >= base or clay[1][1] >= edge:
                raise ValueError("The clay must clear both board and table")
        _, (tip, tail_end), (low, _) = _bounds(tail)
        _check("Cord contact", low, top)
        _check("Bend", tip, pivot.y)
        if not end < tail_end <= back:
            raise ValueError("Leave enough cord beyond the tape and keep its end on the board")
        print(f"Length {length:g} cm, offset ±{offset:g} cm, table gap {edge - clay[1][1]:.2f} cm")
    for pos, power, size in [((-32, -34, 20), 21000, 25), ((28, -10, 28), 12500, 32)]:
        light(pos, (0, 0, -7), power, size)
