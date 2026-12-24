"""Model a temperature-profile reading sheet and verify the three supplied examples.

Purpose: Show a tabletop worksheet with four heights and three comparable air temperature profiles.
Scope: Read centimetre dimensions and fictional temperature data from out/geometry.json. Values represent
    idealised profiles at one time and use metre labels for altitude. The printed samples are reproducible data.
Usage: Run make model temperature-inversion or make render temperature-inversion from the project root.
Outputs: Add a paper profile grid, legible values, a pencil and a table to the shared scene. Report warming intervals.
Failure: Raise ValueError if the worksheet entries do not fit or the profile examples fail to demonstrate
    no inversion, ground-based inversion and elevated inversion as intended.
Used by: tools/studio.py for the standalone lab, chapter and book.
"""

from itertools import pairwise
from math import pi

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _ink(text, x, y, z, ink):
    """Place a centred, editable label directly on the paper."""
    curve = bpy.data.curves.new(f"Printed {text}", "FONT")
    curve.body = str(text)
    curve.align_x = "CENTER"
    curve.align_y = "CENTER"
    curve.size = 1.1
    curve.offset = 0.022  # A bold stroke keeps the readings legible in the printed opening.
    obj = bpy.data.objects.new(curve.name, curve)
    bpy.context.collection.objects.link(obj)
    obj.location = (x, y, z)
    curve.materials.append(ink)
    return obj


def _warming_layers(heights, degrees):
    """Join adjacent increases and retain their net temperature rise."""
    layers = []
    readings = zip(heights, degrees, strict=True)
    for (low, cool), (high, warm) in pairwise(readings):
        if warm <= cool:
            continue
        if layers and layers[-1][1] == low:
            layers[-1][1] = high
            layers[-1][2] += warm - cool
        else:
            layers.append([low, high, warm - cool])
    return layers


def _worksheet(d):
    """Print the synthetic profiles on a common evenly spaced height grid."""
    width, depth = d["page_width"], d["page_depth"]
    col, row = d["column_pitch"], d["row_pitch"]
    cols, rows = d["profiles"], d["heights"]
    if tuple(cols) != ("A", "B", "C") or len(rows) != 4 or rows[0] != 0:
        raise ValueError("The reading activity uses three profiles and four heights starting at ground level")
    if len({hi - lo for lo, hi in pairwise(rows)}) != 1 or rows[-1] <= rows[0]:
        raise ValueError("Height readings must use a shared, increasing interval")
    for profile, degrees in cols.items():
        layers = _warming_layers(rows, degrees)
        if layers != d["intervals"][profile]:
            raise ValueError(f"{profile} gives {layers} instead of the expected warming layers")
        print(f"Profile {profile}: {list(zip(rows, degrees, strict=True))}; warming layers {layers}")

    white = material("Warm paper", (0.93, 0.86, 0.67), (29, 29, 29), 0.012)
    ink = material("Dark blue ink", (0.004, 0.012, 0.025), (28, 28, 28), 0.0)
    line = material("Muted blue grid lines", (0.16, 0.34, 0.41), (18, 19, 19), 0.004)
    paper = box("Air temperatures worksheet", (-0.8, 0, 0.043), (width, depth, 0.086), white, 0.018)
    z = 0.092
    x_positions = [paper.location.x + (index - 1.5) * col for index in range(4)]
    y_positions = [(2 - index) * row for index in range(5)]
    values = [["m", *cols]]
    values.extend([rows[i], *(f"{readings[i]} °C" for readings in cols.values())] for i in range(len(rows) - 1, -1, -1))
    for y, print_row in zip(y_positions, values, strict=True):
        for x, text in zip(x_positions, print_row, strict=True):
            obj = _ink(text, x, y, z, ink)
            bpy.context.view_layer.update()
            corners = [obj.matrix_world @ Vector(v) for v in obj.bound_box]
            if any(abs(point.x - x) >= col / 2 or abs(point.y - y) >= row / 2 for point in corners):
                raise ValueError(f"Printed value {text} does not fit its table cell")
    if not (4 * col < width and 5 * row < depth):
        raise ValueError("The grid must fit on the paper")
    for x in range(5):
        cx = paper.location.x + (x - 2) * col
        box("Column rule", (cx, 0, z), (0.028, 5 * row, 0.005), line, 0)
    for index in range(6):
        cy = (2.5 - index) * row
        box("Height band rule", (paper.location.x, cy, z), (4 * col, 0.028, 0.005), line, 0)
    print(f"Grid: {4 * col:g} x {5 * row:g} cm on {width:g} x {depth:g} cm paper; 20 labels fit their cells")


def assemble() -> None:
    """Lay the checked paper next to a sharpened pencil on the tabletop."""
    _worksheet(dimensions())
    gold = material("Golden pencil lacquer", (0.86, 0.38, 0.054), (17, 17, 13), 0.012)
    wood = material("Cedar pencil tip", (0.77, 0.46, 0.23), (17, 17, 9), 0.012)
    lead = material("Graphite point", (0.082, 0.088, 0.11), (12, 12, 12), 0.008)
    eraser = material("Salmon eraser", (0.54, 0.17, 0.16), (18, 18, 18), 0.009)
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=6, radius=0.36, depth=6.9, location=(8.55, 0.50, 0.33), rotation=(pi / 2, 0, 0)
    )
    bpy.context.object.name = "Short hexagonal pencil"
    bpy.context.object.data.materials.append(gold)
    bpy.ops.mesh.primitive_cone_add(
        vertices=32, radius1=0.35, radius2=0.11, depth=0.93, location=(8.55, -3.415, 0.33), rotation=(pi / 2, 0, 0)
    )
    bpy.context.object.data.materials.append(wood)
    bpy.ops.mesh.primitive_cone_add(
        vertices=24, radius1=0.11, radius2=0.025, depth=0.28, location=(8.55, -4.02, 0.33), rotation=(pi / 2, 0, 0)
    )
    bpy.context.object.data.materials.append(lead)
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=40, radius=0.35, depth=0.60, location=(8.55, 4.25, 0.33), rotation=(pi / 2, 0, 0)
    )
    bpy.context.object.data.materials.append(eraser)
    table = material("Indigo laminate table", (0.23, 0.39, 0.55), (13, 13, 13), 0.016)
    box("Table", (0, 0, -0.5), (72, 68, 1), table, 0.3)
    light((-11, -9, 21), (0, 0, 0), 6700, 17)
    light((13, 8, 18), (0, 0, 0), 3200, 18)
