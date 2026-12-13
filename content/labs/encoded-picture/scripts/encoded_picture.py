"""Stage pictured rows, numerical runs and a reconstructed paper image.

Purpose: Model three gridded samples and verify that a white-first run code
    can reproduce each image exactly, including rows that begin with black.
Scope: Inspect paper contact, separation and the measured boundaries of the
    ink squares and grid lines. Paper dimensions are in centimetres.
Usage: Run make model encoded-picture or make render encoded-picture at the
    repository root to generate the checked model or its opening views.
Outputs: Add the original, code and reconstruction sheets to the shared studio
    and report sheet clearance and verified code lengths for three examples.
Failure: Raise ValueError if any marks fall outside their sheet, a square
    crosses a cell boundary, or the decoded strips differ from the originals.
Used by: The Blender studio for lab, chapter and book opening images.
"""

from itertools import groupby, pairwise
from math import isclose

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material

PICTURES = (
    ("111111", "100001", "111111"),
    ("001100", "011110", "110011"),
    ("010101", "101010", "010101"),
)


def _code(row: str) -> list[int]:
    """Count alternating white and black runs, allowing leading zero white squares."""
    runs = [sum(1 for _ in run) for _, run in groupby(row)]
    if row.startswith("1"):
        runs.insert(0, 0)
    return runs


def _label(x, y, z, text, size, ink):
    """Place the ink numerals of a code row around its centre."""
    font = bpy.data.curves.new("Written code", "FONT")
    font.body = text
    font.align_x = "CENTER"
    font.align_y = "CENTER"
    font.size = size
    mark = bpy.data.objects.new("Written code", font)
    bpy.context.collection.objects.link(mark)
    mark.location = (x, y, z)
    mark.data.materials.append(ink)
    return mark


def _bounds(obj):
    """Measure an evaluated part in world coordinates."""
    part = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    corners = [part.matrix_world @ Vector(vertex) for vertex in part.bound_box]
    return [(min(axis), max(axis)) for axis in zip(*corners)]


def _grids(x, d, ink, pictures):
    """Draw three grids and any visible filled squares on one sheet."""
    cell, line, z = d["cell"], d["line"], d["thickness"] + 0.001
    pitch = 3 * cell + d["grid_gap"]
    marks = []
    clearances = []
    for pattern, picture in enumerate(pictures):
        y = (1 - pattern) * pitch
        left = x - 3 * cell
        top = y + 1.5 * cell
        columns = [box("Column", (left + i * cell, y, z), (line, 3 * cell + line, 0.002), ink, 0) for i in range(7)]
        rows = [box("Row", (x, top - i * cell, z + 0.001), (6 * cell + line, line, 0.002), ink, 0) for i in range(4)]
        marks.extend(columns + rows)
        for row, pixels in enumerate(picture):
            for col, value in enumerate(pixels):
                if value == "0":
                    continue
                square = box(
                    "Black square",
                    (left + (col + 0.5) * cell, top - (row + 0.5) * cell, z + 0.003),
                    (cell - 3 * line, cell - 3 * line, 0.002),
                    ink,
                    0,
                )
                marks.append(square)
                (near, far), (bottom, upper), _ = _bounds(square)
                clearances.append(
                    min(
                        near - _bounds(columns[col])[0][1],
                        _bounds(columns[col + 1])[0][0] - far,
                        bottom - _bounds(rows[row + 1])[1][1],
                        _bounds(rows[row])[1][0] - upper,
                    )
                )
    if clearances and min(clearances) <= 0:
        raise ValueError("A black square touches a grid line")
    if clearances:
        print(f"Filled squares: {min(clearances):.3f} cm minimum clearance from grid ink")
    return marks


def assemble() -> None:
    """Set three paper sheets side by side and check their grid and code."""
    d = dimensions()
    width, length, thick = d["paper_width"], d["paper_height"], d["thickness"]
    pitch = width + d["paper_gap"]
    table = material("Dark petrol wood", (0.034, 0.19, 0.22), (0.13, 5, 6), 0.012)
    paper = material("Cream paper", (0.94, 0.89, 0.76), (17, 17, 17), 0.004)
    note = material("Ochre paper", (0.89, 0.67, 0.31), (17, 17, 17), 0.004)
    ink = material("Charcoal ink", (0.015, 0.017, 0.025), (9, 9, 9), 0.002)
    box("Table", (0, 0, -1), (160, 160, 2), table, 0.1)
    original, record, copy = [
        box(name, (x, 0, thick / 2), (width, length, thick), stock, thick / 4)
        for name, x, stock in (("Original", -pitch, paper), ("Code", 0, note), ("Reconstruction", pitch, paper))
    ]
    sheet_bounds = [_bounds(sheet) for sheet in (original, record, copy)]
    minimum_gap = min(b[0][0] - a[0][1] for a, b in pairwise(sheet_bounds))
    if minimum_gap <= 0 or any(not isclose(sheet[2][0], 0, abs_tol=1e-5) for sheet in sheet_bounds):
        raise ValueError("All three sheets must rest separately on the table")

    encoded = []
    decoded = []
    for picture, expected_count in zip(PICTURES, (8, 10, 19)):
        runs = [_code(row) for row in picture]
        restored = tuple("".join(str(i % 2) * count for i, count in enumerate(row)) for row in runs)
        total = sum(len(row) for row in runs)
        if restored != picture or total != expected_count:
            raise ValueError("The white-first code must rebuild the original")
        encoded.append(runs)
        decoded.append(restored)
        print(f"Trial {len(encoded)}: {total} numbers restore {sum(map(len, picture))} squares")

    source_marks = _grids(-pitch, d, ink, PICTURES)
    copy_marks = _grids(pitch, d, ink, (decoded[0], ("000000",) * 3, ("000000",) * 3))
    code_marks = [
        _label(0, (1 - i) * d["cell"] * 1.30, thick + 0.002, "  ".join(map(str, row)), 1.7, ink)
        for i, row in enumerate(encoded[0])
    ]
    for sheet, marks in zip(sheet_bounds, (source_marks, code_marks, copy_marks)):
        for mark in marks:
            area = _bounds(mark)
            if any(a[0] <= b[0] or a[1] >= b[1] for a, b in zip(area[:2], sheet[:2])):
                raise ValueError("Grid or code falls off the sheet")
    print(f"Paper sheets: {minimum_gap:.3f} cm minimum gap")
    light((-20, 15, 36), (0, 0, 0), 18000, 25)
    light((25, -19, 31), (0, 0, 0), 9000, 25)
