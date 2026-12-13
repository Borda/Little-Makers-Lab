"""Arrange two halves of one apple slice for a side-by-side colour comparison.

Purpose: Check the paired samples and show where to place the lemon juice before spreading it.
Scope: Read centimetres from the isolated lab's geometry file. The cut is a diameter of a round slice.
    Glossy beads indicate the three drops. The scene does not model liquid flow or chemical changes.
Usage: Run make model apple-browning or make render apple-browning from the repository root.
Outputs: Add the work surface, board, apple halves, pips, juice and lights to the shared studio.
Failure: Raise ValueError before export on mismatched halves, missing support or misplaced juice.
Used by: The shared Blender studio for model checks and both illustrated views of this lab.
"""

from math import cos, hypot, isclose, pi, sin

import bpy
from studio import box, dimensions, light, material


def _half(d, side, flesh, skin):
    """Sweep the red peel round the curved edge only, leaving the straight cut pale."""
    radius, height = d["radius"], d["thickness"]
    arc = [(cos(i * pi / 96), sin(i * pi / 96)) for i in range(-48, 49)]
    rings = [(radius, 0), (radius, height), (radius - d["peel"], height)]
    vertices = [(side * r * x, side * r * y, z) for r, z in rings for x, y in arc]
    count = len(arc)
    faces = [(i, i + 1, i + count + 1, i + count) for start in (0, count) for i in range(start, start + count - 1)]
    faces.extend(
        [
            tuple(reversed(range(count))),
            tuple(range(2 * count, 3 * count)),
            (count - 1, 0, count, 2 * count, 3 * count - 1, 2 * count - 1),
        ]
    )
    mesh = bpy.data.meshes.new("Apple cross-section")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(flesh)
    mesh.materials.append(skin)
    for face in mesh.polygons:
        face.material_index = int(face.index < len(faces) - 3)
        face.use_smooth = face.index < count - 1
    obj = bpy.data.objects.new("Plain" if side < 0 else "Lemon", mesh)
    bpy.context.collection.objects.link(obj)
    obj.location = (side * d["gap"] / 2, 0, d["board"][2])
    return obj


def _check_fit(d, board, halves, drops):
    """Check support and equal exposed faces, then locate the juice on the right half."""
    graph = bpy.context.evaluated_depsgraph_get()

    def bounds(obj):
        """Measure world extents of the finished mesh, including the board bevel."""
        obj = obj.evaluated_get(graph)
        points = [obj.matrix_world @ v.co for v in obj.data.vertices]
        return [(min(axis), max(axis)) for axis in zip(*points)]

    def check(label, actual, expected):
        """Allow for Blender's single-precision coordinates."""
        if not isclose(actual, expected, abs_tol=0.00001):
            raise ValueError(f"{label} measured {actual:g} cm, expected {expected:g} cm")

    board_x, board_y, (_, top) = bounds(board)
    left, right = map(bounds, halves)
    gap = right[0][0] - left[0][1]
    check("Gap", gap, d["gap"])
    for (x0, x1), (y0, y1), (bottom, cut) in (left, right):
        check("Width", x1 - x0, d["radius"])
        check("Diameter", y1 - y0, 2 * d["radius"])
        check("Thickness", cut - bottom, d["thickness"])
        check("Board contact", bottom, top)
        if min(x0 - board_x[0], board_x[1] - x1, y0 - board_y[0], board_y[1] - y1) < 0.3:
            raise ValueError("Both halves must sit inside the rounded board edges")
    if len(drops) != 3 or gap <= 0:
        raise ValueError("Keep the halves separate and put three drops on the right")
    # The entire bounding rectangle of each bead must fit on the cut flesh.
    edge = right[0][0]
    for bead in drops:
        (x0, x1), (y0, y1), (base, _) = bounds(bead)
        check("Drop contact", base, right[2][1])
        if x0 <= edge or hypot(x1 - edge, max(abs(y0), abs(y1))) >= d["radius"] - d["peel"]:
            raise ValueError("Keep the juice on the right half, clear of the peel")
    print(
        f"Apple halves each {left[0][1] - left[0][0]:g} x {left[1][1] - left[1][0]:g} x {left[2][1] - left[2][0]:g} cm, gap {gap:g} cm, three drops on right"
    )


def assemble() -> None:
    """Place two matching apple halves on a clean board and check the initial treatment."""
    d = dimensions()
    width, depth, h = d["board"]
    wood = material("Beech", (0.53, 0.28, 0.12), (0.45, 12, 8), 0.018)
    board = box("Board", (0, 0, h / 2), (width, depth, h), wood, 0.28)
    flesh = material("Fresh flesh", (0.96, 0.85, 0.53), (12, 12, 12), 0.023, 0.42)
    skin = material("Red peel", (0.58, 0.011, 0.008), (6, 6, 1), 0.009, 0.3)
    pip = material("Apple pip", (0.08, 0.025, 0.008), (4, 4, 4), 0.007, 0.36)
    halves = [_half(d, side, flesh, skin) for side in (-1, 1)]
    z = h + d["thickness"]
    for half in halves:
        for y in (-0.56, 0.56):
            x = half.location.x
            bpy.ops.mesh.primitive_uv_sphere_add(location=(x + 0.36 * (1 if x > 0 else -1), y, z))
            seed = bpy.context.object
            seed.name = "Pip"
            seed.scale = (0.12, 0.29, 0.05)
            seed.rotation_euler.z = -x * y * 0.84
            seed.data.materials.append(pip)

    juice = material("Lemon juice", (1, 0.61, 0.025), (1, 1, 1), 0, 0.1)
    drops = []
    r = d["drop_radius"]
    for x, y in d["drops"]:
        bpy.ops.mesh.primitive_uv_sphere_add(location=(halves[1].location.x + x, y, z + r / 3))
        drop = bpy.context.object
        drop.name = "Lemon drop"
        drop.scale = (r, r, r / 3)
        drop.data.materials.append(juice)
        bpy.ops.object.shade_smooth()
        drops.append(drop)
    _check_fit(d, board, halves, drops)
    table = material("Blue counter", (0.026, 0.14, 0.23), (8, 8, 8), 0.008)
    box("Counter", (0, 0, -1), (100, 100, 2), table, 0)
    light((-12, 10, 16), (0, 0, 1), 3400, 10)
    light((10, -12, 16), (0, 0, 1), 1800, 12)
