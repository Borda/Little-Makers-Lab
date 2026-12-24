"""Lay out two newspaper squares whose starting cuts lie on neighbouring edges of the print.

Purpose: Check that both squares offer the same snakes and differ only in the direction of the paper.
Scope: Work in centimetres from the prepared geometry. The squares lie flat on a table before the first tear.
    The paper is a plain sheet, so its fibres and the path of a tear are not simulated.
Usage: Run make model newspaper-tear-direction or make render newspaper-tear-direction from the project root.
Outputs: Print measurements and leave both squares, a toy car and the table in the shared studio.
Failure: Raise ValueError for unequal snakes, a missing body to press, overlapping squares or parts off the table.
Used by: The studio for the opening of the card and the chapter preview.
"""

from math import pi

import bpy
from geometry import check_length, mesh_bounds, mesh_object, smooth_cylinder
from mathutils import Matrix
from playroom import kitchen_table
from studio import box, dimensions, light, material


def _sheet(d: dict, x: float, surface: bpy.types.Material) -> bpy.types.Object:
    """Cut the outline of one square, with a narrow open slit beside each snake head at the far edge."""
    half, slit = d["page"] / 2, d["slit"] / 2
    outline = [(-half, -half), (half, -half), (half, half)]
    for i in range(1, d["snakes"] + 1):
        edge = half - i * d["snake_width"]
        outline += [(edge + slit, half), (edge, half - d["cut"]), (edge - slit, half)]
    outline.append((-half, half))
    n, top = len(outline), d["paper_thickness"]
    points = [(x + a, b, z) for z in (0, top) for a, b in outline]
    sides = [(i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)]
    faces = [tuple(reversed(range(n))), tuple(range(n, 2 * n)), *sides]
    return mesh_object("Newspaper square", points, faces, surface)


def _print(d: dict, x: float, turned: bool) -> None:
    """Print a headline, a picture and columns, turned a quarter on the second square."""
    ink = material("Dark print on paper", (0.09, 0.12, 0.15), (6, 6, 6), 0)
    grey = material("Grey print on paper", (0.42, 0.45, 0.47), (6, 6, 6), 0)
    pale = material("Pale print on paper", (0.55, 0.6, 0.63), (6, 6, 6), 0)
    z = d["paper_thickness"] + 0.02
    areas: list[tuple[float, float, float, float, bpy.types.Material]] = [(-12, 12, 5, 7, ink), (-12, -1, -4, 3, pale)]
    areas += [(1, 12, 2.4 - 1.6 * i, 3 - 1.6 * i, grey) for i in range(10)]
    areas += [(-12, -1, -5.6 - 1.6 * i, -5 - 1.6 * i, grey) for i in range(5)]
    for left, right, low, high, surface in areas:
        # A quarter turn moves the headline to the side, so the cuts start from another edge of the page.
        a, b, c, e = (-high, -low, left - 1.5, right - 5.5) if turned else (left, right, low, high)
        box("Printed area", (x + (a + b) / 2, (c + e) / 2, z), (b - a, e - c, 0.03), surface, 0)


def _marks(d: dict, x: float, crossed: bool) -> list[float]:
    """Mark the middle of each snake head and return the places."""
    ink = material("Black marker ink", (0.01, 0.015, 0.025), (6, 6, 6), 0)
    z = d["paper_thickness"] + 0.03
    places = []
    for i in range(d["snakes"]):
        px, py = x + d["page"] / 2 - (i + 0.5) * d["snake_width"], d["page"] / 2 - 2.5
        places.append(px)
        if not crossed:
            smooth_cylinder("Dot", (px, py, z), 0.95, 0.04, ink, sides=48)
            continue
        for lean in (-1, 1):
            stroke = box("Cross stroke", (0, 0, 0), (2.6, 0.6, 0.04), ink, 0)
            stroke.matrix_world = Matrix.Translation((px, py, z)) @ Matrix.Rotation(lean * pi / 4, 4, "Z")
    return places


def _car(d: dict) -> bpy.types.Object:
    """Build a small painted car on four wheels."""
    paint = material("Red painted toy car", (0.75, 0.07, 0.04), (5, 5, 5), 0.003)
    glass = material("Blue painted window", (0.25, 0.5, 0.7), (5, 5, 5), 0)
    tyre = material("Black rubber wheel", (0.02, 0.02, 0.025), (5, 5, 5), 0.003)
    (long, wide, high), (x, y) = d["car"], d["car_place"]
    body = box("Car body", (x, y, 0.45 + 0.5), (wide, long, 1.0), paint, 0.35)
    box("Car cabin", (x, y - 0.3, 1.4 + (high - 1.4) / 2), (wide - 0.6, long * 0.5, high - 1.4), glass, 0.3)
    box("Car roof", (x, y - 0.3, high), (wide - 0.8, long * 0.42, 0.12), paint, 0.05)
    for a in (-1, 1):
        for b in (-1, 1):
            wheel = smooth_cylinder("Car wheel", (0, 0, 0), 0.65, 0.5, tyre, sides=48)
            wheel.matrix_world = Matrix.Translation((x + a * (wide / 2 - 0.2), y + b * 2.1, 0.65)) @ Matrix.Rotation(
                pi / 2, 4, "Y"
            )
    return body


def _check(d: dict, sheets: list, marks: list, car: bpy.types.Object) -> None:
    """Compare both squares with each other, the hands and the table."""
    page, width = d["page"], d["snake_width"]
    if d["snakes"] * width > page - 8:
        raise ValueError("Leave at least 8 cm of the square for the hand that presses")
    if not width > d["car"][1] + 2:
        raise ValueError("The toy car must fit on a snake with room at both sides")
    if not 2 <= d["cut"] <= page / 6:
        raise ValueError("The cut must give fingers a hold and leave most of the way to the tear")
    for sheet in sheets:
        across, along, _ = mesh_bounds(sheet)
        check_length("Square width", across[1] - across[0], page)
        check_length("Square length", along[1] - along[0], page)
    offsets = [[place - x for place in places] for x, places in zip(d["centres"], marks)]
    if any(abs(a - b) > 0.001 for a, b in zip(*offsets)):
        raise ValueError("Both squares must have their snakes in the same places")
    first, second = (mesh_bounds(sheet)[0] for sheet in sheets)
    if second[0] - first[1] < 3:
        raise ValueError("The squares must lie apart")
    if mesh_bounds(car)[0][0] - second[1] < 2:
        raise ValueError("The car must stand beside the squares")
    wide, deep = d["table"]
    if max(-first[0], mesh_bounds(car)[0][1]) > wide / 2 or page > deep - 10:
        raise ValueError("Everything must lie on the table")
    print(f"Squares {page} × {page} cm, {d['snakes']} snakes {width} cm wide, cuts {d['cut']} cm deep on both")
    print(
        f"Body to press {page - d['snakes'] * width} cm, tear {page - d['cut']} cm long, squares {second[0] - first[1]} cm apart"
    )


def assemble() -> None:
    """Lay both squares and the car on the table and check them."""
    d = dimensions()
    newsprint = material("Newsprint paper", (0.96, 0.94, 0.87), (6, 6, 6), 0.004)
    sheets, marks = [], []
    for x, crossed in zip(d["centres"], (False, True)):
        sheets.append(_sheet(d, x, newsprint))
        _print(d, x, crossed)
        marks.append(_marks(d, x, crossed))
    car = _car(d)
    bpy.context.view_layer.update()
    _check(d, sheets, marks, car)
    wide, deep = d["table"]
    kitchen_table(wide, deep, material("Warm wooden table", (0.55, 0.33, 0.16), (2, 14, 14), 0.01))
    light((-70, 60, 110), (0, 0, 0), 260_000, 60)
