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


def _label(number, x, d, paper, ink):
    """Align a paper label and its printed number with a column centre."""
    y = d["label_y"]
    depth = d["label_depth"]
    thickness = d["label_thickness"]
    label = box(f"Paper label {number}", (x, y, thickness / 2), (d["label_width"], depth, thickness), paper, 0.012)
    bpy.ops.object.text_add(location=(x, y, thickness + 0.002))
    text = bpy.context.object
    text.name = f"Ink {number}"
    text.data.body = str(number)
    text.data.align_x = "CENTER"
    text.data.align_y = "CENTER"
    text.data.size = 2.15
    text.data.materials.append(ink)
    (left, right), (_, back), (base, _) = _bounds(label)
    _check("Label centre", (left + right) / 2, x)
    _check("Label rests on table", base, 0)
    if back >= -d["cube"] / 2:
        raise ValueError(f"Paper label {number} overlaps its cube column")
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
    paper = material("Ivory scrap paper", (0.96, 0.88, 0.65), (35, 35, 35), 0.005)
    ink = material("Graphite", (0.018, 0.033, 0.05), (20, 20, 20), 0.002)
    labels = [_label(number, x, d, paper, ink) for number, x in enumerate(centers, 1)]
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
