"""Build a block chart of fruit votes and check its column geometry.

Purpose: Verify that the chart uses equal units, a common base and a separate position for each fruit.
Scope: Read centimetres and illustrative counts from out/geometry.json in the isolated lab copy. Check mounting
    surfaces and alignment, including a zero-count column and a tied result, then keep the final example visible.
Usage: Run make model block-chart or make lab block-chart from the repository root.
Outputs: Supply the checked chart, paper labels, table and lighting to the shared studio for saving and rendering.
Failure: Raise an error before publication if the labels, blocks or illustrative totals fail the geometry checks.
Used by: tools/studio.py during model preparation and illustrated publication builds for the block chart lab.
"""

from itertools import pairwise
from math import isclose

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _bounds(obj):
    """Measure all three coordinates of the evaluated mesh in centimetres."""
    graph = bpy.context.evaluated_depsgraph_get()
    mesh = obj.evaluated_get(graph)
    vertices = [mesh.matrix_world @ vertex.co for vertex in mesh.data.vertices]
    return [(min(axis), max(axis)) for axis in zip(*vertices)]


def _check(label: str, actual: float, expected: float) -> None:
    """Allow for Blender's single-precision coordinates."""
    if not isclose(actual, expected, abs_tol=0.00002):
        raise ValueError(f"{label}: measured {actual:g} but expected {expected:g}")


def _drawing(name, x, y, top, width, depth, colour):
    """Lay one flat oval of the child's drawing on a paper slip."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=0.5, depth=0.006, location=(x, y, top + 0.003))
    oval = bpy.context.object
    oval.name = name
    oval.scale = (width, depth, 1)
    oval.data.materials.append(colour)


def _label(fruit, x, d, paper, colours):
    """Align a paper slip and its drawn fruit with a column centre."""
    y = d["label_y"]
    depth = d["label_depth"]
    thickness = d["label_thickness"]
    label = box(f"Paper label {fruit}", (x, y, thickness / 2), (d["label_width"], depth, thickness), paper, 0.012)
    if fruit == "lemon":
        for side in (-1, 1):
            _drawing("Lemon tip", x + side * 1.15, y, thickness, 0.65, 0.65, colours[fruit])
    else:
        box("Drawn stalk", (x + 0.1, y + 1.3, thickness + 0.003), (0.18, 0.8, 0.006), colours["stalk"], 0)
    width, height = {"apple": (2.1, 2.1), "lemon": (2.4, 1.7), "plum": (1.6, 2.2)}[fruit]
    _drawing(f"Drawn {fruit}", x, y, thickness + 0.002, width, height, colours[fruit])
    (left, right), (_, back), (base, _) = _bounds(label)
    _check("Label centre", (left + right) / 2, x)
    _check("Label rests on table", base, 0)
    if back >= -d["cube"] / 2:
        raise ValueError(f"Paper label {fruit} overlaps its cube column")
    return left, right


def _stack(count, x, size, wood):
    """Build a column of equal cubes and verify its successive mesh contacts."""
    cubes = []
    top = 0.0
    for level in range(count):
        cube = box("Vote cube", (x, 0, (level + 0.5) * size), (size, size, size), wood, 0.11)
        (left, right), (front, back), (base, rim) = _bounds(cube)
        _check("Horizontal position", (left + right) / 2, x)
        _check("Front-to-back centre", (front + back) / 2, 0)
        _check("Contact with base or preceding cube", base, top)
        for width in (right - left, back - front, rim - base):
            _check("Cube edge", width, size)
        top = rim
        cubes.append(cube)
    _check("Column height", top, count * size)
    return cubes, top


def assemble() -> None:
    """Measure three checkpoints before lighting the final chart and saving it."""
    d = dimensions()
    size = d["cube"]
    pitch = d["column_pitch"]
    centers = (-pitch, 0, pitch)
    if pitch <= size:
        raise ValueError("Two adjacent columns must have a positive gap")
    wood = material("Sealed golden beech", (0.76, 0.42, 0.16), (0.65, 5, 7), 0.022)
    paper = material("White scrap paper", (0.9, 0.9, 0.86), (35, 35, 35), 0.005)
    colours = {
        "apple": material("Red pencil on paper", (0.75, 0.05, 0.035), (35, 35, 35), 0.002),
        "lemon": material("Yellow pencil on paper", (0.95, 0.58, 0.04), (35, 35, 35), 0.002),
        "plum": material("Blue pencil on paper", (0.07, 0.2, 0.62), (35, 35, 35), 0.002),
        "stalk": material("Brown pencil on paper", (0.22, 0.08, 0.03), (35, 35, 35), 0.002),
    }
    labels = [_label(fruit, x, d, paper, colours) for fruit, x in zip(("apple", "lemon", "plum"), centers, strict=True)]
    if any(right >= next_left for (_, right), (next_left, _) in pairwise(labels)):
        raise ValueError("Adjacent labels must have a positive gap")

    snapshots = d["snapshots"]
    for votes, counts in zip((3, 6, 9), snapshots, strict=True):
        if sum(counts) != votes or any(count < 0 for count in counts):
            raise ValueError(f"Expected {votes} votes across the three columns, got {counts}")
        stacks = [_stack(count, x, size, wood) for count, x in zip(counts, centers, strict=True)]
        heights = ", ".join(f"{height:g}" for _, height in stacks)
        print(f"Block chart fit verified: {votes} votes, heights {heights} cm, column gap {pitch - size:g} cm")
        if votes != 9:
            for cubes, _ in stacks:
                for cube in cubes:
                    bpy.data.objects.remove(cube, do_unlink=True)

    table = material("Matte blue-grey worktop", (0.19, 0.35, 0.42), (10, 10, 10), 0.005, 0.83)
    box("Table", (0, 0, -1), (165, 165, 2), table, 0.2)
    target = Vector((0, -1, 4))
    light((-20, -14, 28), target, 7200, 18)
    light((17, -8, 24), target, 3900, 14)
