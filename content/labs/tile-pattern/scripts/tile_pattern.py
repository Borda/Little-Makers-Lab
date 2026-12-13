"""Arrange paper tiles with three gaps and check the missing pieces.

Purpose: Show a child the incomplete pattern and the three tiles available to finish it.
Scope: Read the tile dimensions in centimetres from out/geometry.json. The two ink marks
    distinguish tiles without colour. The model tests the flat paper footprints and treats
    each mark as part of the printed surface.
Usage: Run make model tile-pattern or make render tile-pattern from the project root.
Outputs: Add the marked cards, tabletop and lighting to the studio. Print measured gaps
    and the spare tile widths, leaving the unsolved pattern in the saved scene.
Failure: Raise ValueError before export if the tiles overlap or a spare cannot fill its gap.
Used by: The shared Blender studio for the tile pattern card and chapter opening.
"""

from math import isclose

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _check_fit(tiles, side, thickness, spacing):
    """Measure gaps in the row and compare them with the matching loose squares."""
    graph = bpy.context.evaluated_depsgraph_get()
    bounds = {}
    for place, tile in tiles.items():
        part = tile.evaluated_get(graph)
        corners = [part.matrix_world @ Vector(v) for v in part.bound_box]
        limits = [(min(axis), max(axis)) for axis in zip(*corners)]
        for (start, end), expected in zip(limits, (side, side, thickness), strict=True):
            if not isclose(end - start, expected, abs_tol=1e-5):
                raise ValueError(f"Tile {place} has the wrong dimensions")
        if not isclose(limits[2][0], 0, abs_tol=1e-5):
            raise ValueError(f"Tile {place} must lie flat on the table")
        bounds[place] = limits

    # Check each missing tile against its two fixed neighbours before the child moves any.
    for place in (9, 7, 11):
        left = bounds[place - 1][0][1]
        right = bounds[place + 1][0][0]
        start, end = bounds[place][0]
        margin = (right - left - (end - start)) / 2
        if not isclose(margin, spacing, abs_tol=1e-5):
            raise ValueError(f"Tile {place} does not restore even spacing")
        print(f"Place {place}: {right - left:.2f} cm gap, {end - start:.2f} cm tile, {margin:.2f} cm on each side")
    for place, (x, y, _) in bounds.items():
        for other, (u, v, _) in bounds.items():
            if other > place and min(x[1], u[1]) > max(x[0], u[0]) and min(y[1], v[1]) > max(y[0], v[0]):
                raise ValueError(f"Tiles {place} and {other} overlap")


def assemble() -> None:
    """Set out four repeats with three tiles moved into a shuffled group below the row."""
    d = dimensions()
    side, thickness, spacing = d["side"], d["thickness"], d["spacing"]
    if min(side, thickness, spacing) <= 0 or 4 * side > 20:
        raise ValueError("The paper must fit four tiles along 20 cm and leave visible spacing on the table")
    orange = material("Orange paper", (0.99, 0.26, 0.018), (18, 18, 18), 0.005)
    teal = material("Teal paper", (0.018, 0.53, 0.48), (18, 18, 18), 0.005)
    ink = material("Black marker", (0.009, 0.013, 0.024), (7, 7, 7), 0.002)
    tiles = {}
    loose = {11: -1.35, 9: 0, 7: 1.35}
    for place in range(1, 13):
        x, y = (place - 6.5) * (side + spacing), 0.0
        if place in loose:
            x, y = loose[place] * side, -1.7 * side
        dot = place % 3 == 1
        tiles[place] = box(
            f"Tile {place}", (x, y, thickness / 2), (side, side, thickness), orange if dot else teal, thickness / 4
        )
        if dot:
            bpy.ops.mesh.primitive_circle_add(
                vertices=64, radius=side * 0.26, fill_type="NGON", location=(x, y, thickness + 0.001)
            )
            mark = bpy.context.object
            mark.name = "Dot"
            mark.data.materials.append(ink)
        else:
            for width, depth in ((0.15, 0.66), (0.66, 0.15)):
                box("Cross", (x, y, thickness + 0.001), (width * side, depth * side, 0.002), ink, 0)

    _check_fit(tiles, side, thickness, spacing)
    wood = material("Pale maple", (0.78, 0.65, 0.49), (0.12, 4, 4), 0.014)
    box("Table", (0, 0, -1), (160, 160, 2), wood, 0.1)
    light((-30, 8, 36), (0, 0, 0), 18000, 25)
    light((26, -20, 33), (0, 0, 0), 10000, 28)
