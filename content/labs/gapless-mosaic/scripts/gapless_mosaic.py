"""Build the postcard mosaic and verify the areas covered by circles, squares and triangles.

Purpose: Give the illustrator a centimetre-scale representation of the six-cell mosaic.
Scope: Read the cell and paper dimensions from the lab geometry input and check circles, squares and triangles.
Usage: Run make model gapless-mosaic or make lab gapless-mosaic at the repository root.
Outputs: Add the ruled postcard, loose circles, squares and triangles, table and lights to the shared scene and report covered areas.
Failure: Raise an error when the triangle mesh changes size, moves off its cell or fails to match the intended seam.
Used by: The local Blender preparation and opening-image render for the gapless mosaic card.
"""

from math import cos, isclose, pi, sin

import bpy
from studio import box, dimensions, light, material


def _tile(name, corners, z, thickness, paper):
    """Make a thin paper prism whose first vertices define the footprint."""
    count = len(corners)
    mesh = bpy.data.meshes.new(name)
    vertices = [(x, y, height) for height in (z, z + thickness) for x, y in corners]
    sides = [(i, (i + 1) % count, (i + 1) % count + count, i + count) for i in range(count)]
    faces = [tuple(reversed(range(count))), tuple(range(count, 2 * count)), *sides]
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    tile = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(tile)
    mesh.materials.append(paper)
    return tile


def _set_out(side, offset, card_height, thickness, papers) -> None:
    """Rule the six cells on the card and lay two loose pieces of each shape beside it."""
    ink = material("Pencil line", (0.10, 0.14, 0.18), (11, 11, 17), 0.0)
    for x in (-side / 2, side / 2):
        box("Ruled line", (x + offset, 0, card_height), (0.07, 2 * side, 0.01), ink, 0)
    box("Ruled line", (offset, 0, card_height), (3 * side, 0.07, 0.01), ink, 0)
    half = side / 2
    circle = [(half * cos(pi * i / 48), half * sin(pi * i / 48)) for i in range(96)]
    square = [(-half, -half), (half, -half), (half, half), (-half, half)]
    shapes = (circle, circle), (square, square), (square[:3], [square[0], square[2], square[3]])
    for column, pair in enumerate(shapes):
        for row, outline in enumerate(pair):
            x, y, turn = 3.2 + column * 6.5, 3.2 - row * 6.4, 0.09 - row * 0.2
            corners = [(x + a * cos(turn) - b * sin(turn), y + a * sin(turn) + b * cos(turn)) for a, b in outline]
            _tile("Loose piece", corners, 0, thickness, papers[(column + row) % 2])


def assemble() -> None:
    """Check the coverage of all three shapes, then set out the ruled card and loose pieces before the test."""
    d = dimensions()
    side, columns, rows = d["cell"], d["columns"], d["rows"]
    width, depth = columns * side, rows * side
    card_height, thickness = d["card_thickness"], d["tile_thickness"]
    gold = material("Saffron paper", (0.93, 0.50, 0.085), (11, 11, 17), 0.005)
    teal = material("Turquoise paper", (0.035, 0.44, 0.49), (11, 11, 17), 0.005)
    backing = material("Ivory card", (0.97, 0.90, 0.72), (15, 15, 16), 0.005)
    card = box("Postcard", (0, 0, card_height / 2), (width, depth, card_height), backing, 0)
    if not all(
        isclose(actual, expected, abs_tol=1e-5)
        for actual, expected in zip(card.dimensions, (width, depth, card_height))
    ):
        raise ValueError("The postcard dimensions must match the six-cell grid")

    cell_area, total = side * side, width * depth
    circles = columns * rows * pi * (side / 2) ** 2
    if not 0 < circles < total or not isclose(circles / total, pi / 4, abs_tol=1e-9):
        raise ValueError("Circles in a square grid must cover pi/4 of the card and leave gaps")
    print(f"Circles: {columns * rows} circles, {circles:.1f} of {total:g} cm² covered, {total - circles:.1f} cm² gaps")
    print(f"Squares: {columns * rows} squares, {columns * rows * cell_area:g} of {total:g} cm² covered")

    for row in range(rows):
        for column in range(columns):
            x, y = column * side - width / 2, row * side - depth / 2
            corners = [(x, y), (x + side, y), (x + side, y + side), (x, y + side)]
            if (column + row) % 2:
                corners = corners[1:] + corners[:1]
            first = _tile("Gold triangle", corners[:3], card_height, thickness, gold)
            second = _tile("Turquoise triangle", [corners[i] for i in (0, 2, 3)], card_height, thickness, teal)

            areas = [obj.data.polygons[1].area for obj in (first, second)]
            footprints = [{tuple(v.co.xy) for v in obj.data.vertices[:3]} for obj in (first, second)]
            if not all(isclose(area, side * side / 2, abs_tol=1e-5) for area in areas):
                raise ValueError("Each triangle must occupy half a grid square")
            if not set.union(*footprints) <= set(corners):
                raise ValueError("A triangle leaves its grid square")
            if len(set.intersection(*footprints)) != 2:
                raise ValueError("The diagonal seam is misplaced")
            for tile in (first, second):
                bpy.data.objects.remove(tile)
    print(f"Triangles: {columns * rows * 2} triangles, {total:g} of {total:g} cm² covered")

    offset = -9.0
    card.location.x += offset
    _set_out(side, offset, card_height, thickness, (gold, teal))
    matte = material("Light periwinkle worktop", (0.45, 0.52, 0.72), (9, 9, 9), 0.007)
    box("Table", (0, 0, -0.5), (140, 120, 1), matte, 0.08)
    light((-13, -10, 20), (0, 0, 0), 4500, 14)
    light((17, 7, 16), (0, 0, 0), 1650, 20)
