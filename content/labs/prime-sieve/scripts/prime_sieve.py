"""Lay out a hundred square on a sheet with the first crossings of its sieve.

Purpose: Show a measured paper grid that starts at the corner of the sheet, with the pass
    for two just begun, one chosen number in a circle and the pencil that made the marks.
Scope: Read A4 landscape measurements in centimetres from out/geometry.json. The 100
    numbers are mesh glyphs whose ink boundaries are checked inside the cells. Crossings
    represent pencil marks placed flat over the printed strokes. They end in the first
    row, so the picture gives away none of the counts the child predicts.
Usage: Run make model prime-sieve or make render prime-sieve from the project root.
Outputs: Add the model sheet, grid, pencil marks, pencil, tabletop and light. Log the
    measured cell spacing, minimum glyph margin and spare paper before export.
Failure: Raise ValueError when the sheet, grid, markings or pencil do not fit their space.
Used by: The shared Blender studio for the model and realistic opening image.
"""

from math import isclose, pi, sqrt

import bpy
from geometry import mesh_bounds
from studio import box, dimensions, light, material


def _digit(value, x, y, z, size, ink):
    """Centre the visible glyph strokes within their cell."""
    bpy.ops.object.text_add()
    mark = bpy.context.object
    mark.name = f"Number {value}"
    mark.data.body = str(value)
    mark.data.size = size
    mark.data.materials.append(ink)
    bpy.ops.object.convert(target="MESH")
    bpy.ops.object.origin_set(type="ORIGIN_GEOMETRY", center="BOUNDS")
    mark.location = (x, y, z)
    return mark


def _pencil(d, x, y, z):
    """Lay the sharpened pencil along the sheet with its point towards the reader."""
    paint = material("Yellow lacquer pencil", (0.95, 0.52, 0.05), (16, 16, 9), 0.004)
    timber = material("Bare pencil wood", (0.78, 0.55, 0.32), (16, 16, 9), 0.004)
    lead = material("Graphite", (0.06, 0.07, 0.08), (16, 16, 16), 0.002)
    rubber = material("Red eraser", (0.72, 0.16, 0.12), (16, 16, 16), 0.002)
    radius, length = d["pencil_radius"], d["pencil_length"]
    parts = []
    start = y - length / 2
    for size, near, far, finish in (
        (0.4, 0.03, 0.12, lead),
        (1.3, 0.12, radius, timber),
        (length - 2.5, radius, radius, paint),
        (0.8, radius, radius, rubber),
    ):
        bpy.ops.mesh.primitive_cone_add(
            vertices=48,
            radius1=far,
            radius2=near,
            depth=size,
            location=(x, start + size / 2, z + radius),
            rotation=(pi / 2, 0, 0),
        )
        part = bpy.context.object
        part.name = "Pencil"
        part.data.materials.append(finish)
        bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)
        parts.append(part)
        start += size
    return parts


def assemble() -> None:
    """Check all 100 labels, the first crossings and the pencil on the landscape sheet."""
    d = dimensions()
    width, height, thickness, cell = d["width"], d["height"], d["thickness"], d["cell"]
    if min(width, height, thickness, cell, d["glyph_size"]) <= 0:
        raise ValueError("Use positive paper, cell and glyph dimensions")
    length = 10 * cell
    left, top = -width / 2, height / 2
    right = left + length
    line_width = 0.065
    paper = material("Warm white paper", (0.96, 0.89, 0.68), (25, 25, 25), 0.006)
    line = material("Soft graphite grid", (0.075, 0.10, 0.13), (27, 27, 27), 0.002)
    ink = material("Dark graphite", (0.017, 0.024, 0.03), (28, 28, 28), 0.002)
    sheet = box("A4 paper", (0, 0, thickness / 2), (width, height, thickness), paper, 0)
    (x0, x1), (y0, y1), (bottom, surface) = mesh_bounds(sheet)
    # The grid shares the upper left corner of the sheet and leaves spare paper on the other sides.
    spare = min(x1 - right, top - length - y0) - line_width / 2
    for actual, expected in ((bottom, 0), (surface, thickness), (x1 - x0, width), (y1 - y0, height)):
        if not isclose(actual, expected, abs_tol=1e-5):
            raise ValueError("The sheet must fit its stated dimensions and rest on the table")
    if spare <= 0:
        raise ValueError("The grid must fit completely on the sheet")
    for i in range(1, 11):
        box("Column line", (left + i * cell, 0, surface + 0.001), (line_width, height, 0.001), line, 0)
        box("Row line", ((left + right) / 2, top - i * cell, surface + 0.001), (length, line_width, 0.001), line, 0)

    margins = []
    for value in range(1, 101):
        row, col = divmod(value - 1, 10)
        x, y = left + (col + 0.5) * cell, top - (row + 0.5) * cell
        mark = _digit(value, x, y, surface + 0.002, d["glyph_size"], ink)
        marks = [mark]
        if value in (1, 4, 6, 8, 10):
            stroke = box("Crossed out", (x, y, surface + 0.004), (cell * sqrt(2) * 0.69, 0.085, 0.001), ink, 0)
            stroke.rotation_euler.z = pi / 4
            marks.append(stroke)
        if value == 39:
            bpy.ops.mesh.primitive_torus_add(
                location=(x, y, surface + 0.004), major_radius=cell * 0.43, minor_radius=0.035, major_segments=64
            )
            ring = bpy.context.object
            ring.name = "Chosen number"
            ring.scale.z = 0.05
            bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
            ring.data.materials.append(ink)
            marks.append(ring)
        for obj in marks:
            (a, b), (c, e), (z, _) = mesh_bounds(obj)
            margin = cell / 2 - max(x - a, b - x, y - c, e - y) - line_width / 2
            if margin <= 0 or z <= surface:
                raise ValueError(f"{obj.name} must fit inside cell {value} above the sheet")
            margins.append(margin)

    # Rest the pencil on the spare paper to the right of the square.
    for part in _pencil(d, right + 5, 0, surface):
        (a, b), (c, e), (z, _) = mesh_bounds(part)
        if min(a - right, x1 - b, c - y0, y1 - e) <= 0 or z < surface - 1e-5:
            raise ValueError("The pencil must rest on the spare paper beside the square")

    print(f"100 cells: {cell:.2f} cm pitch, {min(margins):.2f} cm minimum ink clearance, {spare:.2f} cm spare paper")
    desk = material("Teal painted desk", (0.035, 0.19, 0.22), (0.15, 8, 8), 0.01)
    box("Desk", (0, 0, -1), (100, 100, 2), desk, 0.1)
    light((-20, 17, 33), (0, 0, 0), 11600, 21)
    light((24, -23, 36), (0, 0, 0), 9800, 26)
