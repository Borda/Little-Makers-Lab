"""Lay out a hundred square on a sheet with its first sieve pass marked.

Purpose: Show a measured paper grid with a visible first pass and the other pass numbers.
Scope: Read A4 landscape measurements in centimetres from out/geometry.json. The 100
    numbers are mesh glyphs whose ink boundaries are checked inside the cells. Crossings
    represent pencil marks placed flat over the printed strokes. The rectangle at the
    right lists the passes in order, and the first pass removes only 1 and even composites.
Usage: Run make model prime-sieve or make render prime-sieve from the project root.
Outputs: Add the model sheet, grid, pencil marks, tabletop and light. Log the measured
    cell spacing, minimum glyph margin and grid-to-paper clearance before export.
Failure: Raise ValueError when the sheet, grid or markings do not fit their assigned space.
Used by: The shared Blender studio for the model and realistic opening image.
"""

from math import isclose, pi, sqrt

import bpy
from studio import box, dimensions, light, material


def _bounds(obj):
    """Read the mesh extrema in tabletop coordinates."""
    part = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    corners = [part.matrix_world @ vertex.co for vertex in part.data.vertices]
    return [(min(axis), max(axis)) for axis in zip(*corners)]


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


def assemble() -> None:
    """Check all 100 labels and strokes on the marked landscape sheet."""
    d = dimensions()
    width, height, thickness, cell = d["width"], d["height"], d["thickness"], d["cell"]
    if min(width, height, thickness, cell, d["glyph_size"]) <= 0:
        raise ValueError("Use positive paper, cell and glyph dimensions")
    length = 10 * cell
    left, top = -width / 2 + 1.5, length / 2
    right = left + length
    line_width = 0.065
    paper = material("Warm white paper", (0.96, 0.89, 0.68), (25, 25, 25), 0.006)
    line = material("Soft graphite grid", (0.075, 0.10, 0.13), (27, 27, 27), 0.002)
    ink = material("Dark graphite", (0.017, 0.024, 0.03), (28, 28, 28), 0.002)
    crossing = material("Brick pencil", (0.55, 0.08, 0.037), (30, 30, 30), 0.002)
    sheet = box("A4 paper", (0, 0, thickness / 2), (width, height, thickness), paper, 0)
    (x0, x1), (y0, y1), (bottom, surface) = _bounds(sheet)
    # Include the outer grid strokes when measuring the clearance on the sheet.
    edge = min(left - x0, x1 - right, -top - y0, y1 - top) - line_width / 2
    for actual, expected in ((bottom, 0), (surface, thickness), (x1 - x0, width), (y1 - y0, height)):
        if not isclose(actual, expected, abs_tol=1e-5):
            raise ValueError("The sheet must fit its stated dimensions and rest on the table")
    if edge <= 0:
        raise ValueError("The grid must fit completely on the sheet")
    for i in range(11):
        box("Column line", (left + i * cell, 0, surface + 0.001), (line_width, length, 0.001), line, 0)
        box("Row line", ((left + right) / 2, top - i * cell, surface + 0.001), (length, line_width, 0.001), line, 0)

    margins = []
    for value in range(1, 101):
        row, col = divmod(value - 1, 10)
        x, y = left + (col + 0.5) * cell, top - (row + 0.5) * cell
        mark = _digit(value, x, y, surface + 0.002, d["glyph_size"], ink)
        marks = [mark]
        if value == 1 or (value > 2 and value % 2 == 0):
            stroke = box("Crossed out", (x, y, surface + 0.004), (cell * sqrt(2) * 0.69, 0.065, 0.001), crossing, 0)
            stroke.rotation_euler.z = pi / 4
            marks.append(stroke)
        for obj in marks:
            (a, b), (c, e), (z, _) = _bounds(obj)
            margin = cell / 2 - max(x - a, b - x, y - c, e - y) - line_width / 2
            if margin <= 0 or z <= surface:
                raise ValueError(f"{obj.name} must fit inside cell {value} above the sheet")
            margins.append(margin)

    # Keep the procedure reminder in the spare paper to the right of the square.
    for i, value in enumerate((2, 3, 5, 7)):
        mark = _digit(value, right + 3.6, 6 - 4 * i, surface + 0.002, 2.45, ink if i else crossing)
        (a, b), (c, e), _ = _bounds(mark)
        if min(a - right, x1 - b, c - y0, y1 - e) <= 0:
            raise ValueError(f"Pass label {value} must fit beside the square")

    print(f"100 cells: {cell:.2f} cm pitch, {min(margins):.2f} cm minimum ink clearance, {edge:.2f} cm to paper edge")
    desk = material("Teal painted desk", (0.035, 0.19, 0.22), (0.15, 8, 8), 0.01)
    box("Desk", (0, 0, -1), (100, 100, 2), desk, 0.1)
    light((-20, 17, 33), (0, 0, 0), 11600, 21)
    light((24, -23, 36), (0, 0, 0), 9800, 26)
