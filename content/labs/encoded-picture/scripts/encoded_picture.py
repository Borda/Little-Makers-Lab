"""Stage the picture card, the blank card, the key and the paper for the code.

Purpose: Model the cut parts before the first number is written and verify that
    a white-first run code restores each picture, including rows that begin with black.
Scope: Inspect paper contact, separation and the measured boundaries of the
    ink squares and grid lines. Paper dimensions are in centimetres.
Usage: Run make model encoded-picture or make render encoded-picture at the
    repository root to generate the checked model or its opening views.
Outputs: Add both cards, the key and the blank code paper to the shared studio
    and report sheet clearance and verified code lengths for the three pictures.
Failure: Raise ValueError if any marks fall outside their sheet, a square
    crosses a cell boundary, or the decoded strips differ from the originals.
Used by: The Blender studio for lab, chapter and book opening images.
"""

from itertools import combinations, groupby
from math import isclose

import bpy
from geometry import evaluated_box_bounds
from studio import box, dimensions, light, material

PICTURES = (
    ("111111", "100001", "111111"),
    ("001100", "011110", "110011"),
    ("010101", "101010", "010101"),
)
KEY_ROW = "110111"


def _code(row: str) -> list[int]:
    """Count alternating white and black runs, allowing leading zero white squares."""
    runs = [sum(1 for _ in run) for _, run in groupby(row)]
    if row.startswith("1"):
        runs.insert(0, 0)
    return runs


def _label(x, y, z, text, size, ink):
    """Centre one letter or numeral on a paper part."""
    font = bpy.data.curves.new("Printed sign", "FONT")
    font.body = text
    font.align_x = "CENTER"
    font.align_y = "CENTER"
    font.size = size
    mark = bpy.data.objects.new("Printed sign", font)
    bpy.context.collection.objects.link(mark)
    mark.location = (x, y, z)
    mark.data.materials.append(ink)
    return mark


def _grid(left, top, d, ink, picture):
    """Draw one grid with its filled squares and return the marks with their smallest clearance."""
    cell, line, z = d["cell"], d["line"], d["thickness"] + 0.001
    high = len(picture) * cell
    x, y = left + 3 * cell, top - high / 2
    columns = [box("Column", (left + i * cell, y, z), (line, high + line, 0.002), ink, 0) for i in range(7)]
    rows = [
        box("Row", (x, top - i * cell, z + 0.001), (6 * cell + line, line, 0.002), ink, 0)
        for i in range(len(picture) + 1)
    ]
    marks = columns + rows
    clearances = []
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
            (near, far), (bottom, upper), _ = evaluated_box_bounds(square)
            clearances.append(
                min(
                    near - evaluated_box_bounds(columns[col])[0][1],
                    evaluated_box_bounds(columns[col + 1])[0][0] - far,
                    bottom - evaluated_box_bounds(rows[row + 1])[1][1],
                    evaluated_box_bounds(rows[row])[1][0] - upper,
                )
            )
    if clearances and min(clearances) <= 0:
        raise ValueError("A black square touches a grid line")
    return marks, min(clearances, default=None)


def _card(x, d, ink, pictures):
    """Draw the lettered grids of one card."""
    marks = []
    left, top = x - d["card_width"] / 2, d["card_height"] / 2
    for n, picture in enumerate(pictures):
        upper = top - d["grid_top"] - n * d["grid_pitch"]
        found, clearance = _grid(left + d["grid_left"], upper, d, ink, picture)
        letter = _label(left + 0.7, upper - 1.5 * d["cell"], d["thickness"] + 0.002, "ABC"[n], 1.5, ink)
        marks.extend([*found, letter])
        if clearance is not None:
            print(f"Picture {'ABC'[n]}: {clearance:.3f} cm minimum clearance from grid ink")
    return marks


def _key(top, d, ink, white):
    """Draw the example row and its numbers on the key."""
    cell, z = d["cell"], d["thickness"]
    left = -d["key_width"] / 2 + 2.5
    marks, _ = _grid(left, top - 0.35, d, ink, (KEY_ROW,))
    marks.append(_label(left - 1.1, top - 0.35 - cell / 2, z + 0.002, "→", 1.5, ink))
    y, start = top - 2.5, 0
    for i, count in enumerate(_code(KEY_ROW)):
        x = left + (start + count / 2) * cell if count else left - 0.8
        back, front = (white, ink) if i % 2 == 0 else (ink, white)
        marks.append(box("Number tile", (x, y, z + 0.002), (1.35, 1.5, 0.004), back, 0))
        marks.append(_label(x, y, z + 0.006, str(count), 1.5, front))
        start += count
    return marks


def _check_codes():
    """Confirm that every code restores its picture and has the recorded length."""
    for name, picture, expected in zip("ABC", PICTURES, (8, 10, 19)):
        runs = [_code(row) for row in picture]
        restored = tuple("".join(str(i % 2) * count for i, count in enumerate(row)) for row in runs)
        total = sum(len(row) for row in runs)
        if restored != picture or total != expected:
            raise ValueError("The white-first code must rebuild the original")
        print(f"Picture {name}: {total} numbers restore {sum(map(len, picture))} squares")


def assemble() -> None:
    """Lay out the parts before coding and check their gaps, marks and codes."""
    d = dimensions()
    width, length, thick, gap = d["card_width"], d["card_height"], d["thickness"], d["paper_gap"]
    side = d["code_paper"]
    shift = (d["key_width"] + width) / 2 + gap
    table = material("Petrol table", (0.09, 0.31, 0.34), (0.13, 5, 6), 0.012)
    paper = material("White paper", (0.94, 0.93, 0.89), (17, 17, 17), 0.004)
    note = material("Ochre paper", (0.80, 0.50, 0.14), (17, 17, 17), 0.004)
    cream = material("Cream paper", (0.93, 0.74, 0.38), (17, 17, 17), 0.004)
    ink = material("Charcoal ink", (0.015, 0.017, 0.025), (9, 9, 9), 0.002)
    box("Table", (0, 0, -1), (160, 160, 2), table, 0.1)
    top = length / 2
    places = (
        ("Picture card", (-shift, 0), (width, length), paper),
        ("Key", (0, top - d["key_height"] / 2), (d["key_width"], d["key_height"]), cream),
        ("Code paper", (0, side / 2 - top), (side, side), note),
        ("Blank card", (shift, 0), (width, length), paper),
    )
    bounds = [
        evaluated_box_bounds(box(name, (*spot, thick / 2), (*size, thick), stock, thick / 4))
        for name, spot, size, stock in places
    ]
    gaps = [
        max(b[i][0] - a[i][1] if b[i][0] >= a[i][0] else a[i][0] - b[i][1] for i in (0, 1))
        for a, b in combinations(bounds, 2)
    ]
    if min(gaps) <= 0 or any(not isclose(part[2][0], 0, abs_tol=1e-5) for part in bounds):
        raise ValueError("All four paper parts must rest separately on the table")
    _check_codes()
    letters = [
        _label(0.9 - side / 2, side - top - 1.9 - 3.1 * n, thick + 0.002, letter, 1.5, ink)
        for n, letter in enumerate("ABC")
    ]
    drawn = (
        _card(-shift, d, ink, PICTURES),
        _key(top, d, ink, paper),
        letters,
        _card(shift, d, ink, (("000000",) * 3,) * 3),
    )
    for part, marks in zip(bounds, drawn):
        for mark in marks:
            area = evaluated_box_bounds(mark)
            if any(a[0] <= b[0] or a[1] >= b[1] for a, b in zip(area[:2], part[:2])):
                raise ValueError("A grid, letter or number falls off its paper")
    print(f"Paper parts: {min(gaps):.3f} cm minimum gap")
    light((-20, 15, 36), (0, 0, 0), 18000, 25)
    light((25, -19, 31), (0, 0, 0), 9000, 25)
