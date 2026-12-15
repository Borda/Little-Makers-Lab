"""Build the postcard mosaic and verify the areas covered by circles, squares and triangles.

Purpose: Give the illustrator a centimetre-scale representation of the six-cell mosaic.
Scope: Read the cell and paper dimensions from the lab geometry input and check circles, squares and triangles.
Usage: Run make model gapless-mosaic or make lab gapless-mosaic at the repository root.
Outputs: Add the postcard, paper triangles, table and lights to the shared Blender scene and report covered areas.
Failure: Raise an error when the triangle mesh changes size, moves off its cell or fails to match the intended seam.
Used by: The local Blender preparation and opening-image render for the gapless mosaic card.
"""

from math import isclose, pi

import bpy
from studio import box, dimensions, light, material


def _tile(name, corners, z, thickness, paper):
    """Make a thin paper prism whose first three vertices define the footprint."""
    mesh = bpy.data.meshes.new(name)
    vertices = [(x, y, height) for height in (z, z + thickness) for x, y in corners]
    mesh.from_pydata(vertices, [], [(2, 1, 0), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)])
    mesh.update()
    tile = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(tile)
    mesh.materials.append(paper)
    return tile


def assemble() -> None:
    """Check the circle and square coverage, then build and retain the alternating triangle mosaic."""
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
    print(f"Triangles: {columns * rows * 2} triangles, {total:g} of {total:g} cm² covered")

    matte = material("Light periwinkle worktop", (0.45, 0.52, 0.72), (9, 9, 9), 0.007)
    box("Table", (0, 0, -0.5), (140, 120, 1), matte, 0.08)
    light((-13, -10, 20), (0, 0, 0), 4500, 14)
    light((17, 7, 16), (0, 0, 0), 1650, 20)
