"""Measure square coverage on a single hand tracing.

Purpose: Model how an irregular outline crosses a centimetre grid and present the marked worksheet.
Scope: Use the example polygon and paper dimensions from out/geometry.json. The outlined area is a flat
    projection including the fingers and bounded at the wrist. It describes the pictured hand only.
Usage: Run make model palm-area or make lab palm-area from the repository root.
Outputs: Add a paper, grid, trace, ruler, pencil and lights to the local Blender scene and report
    the exact polygon area with lower and upper cell counts.
Failure: Raise ValueError if the example outline leaves its grid or if grid coverage disagrees with
    the source polygon area.
Used by: tools/studio.py to check the model and render the illustrated card and cover image.
"""

from math import isclose, pi

import bpy
from studio import box, dimensions, light, material


def _area(polygon: list[tuple[float, float]]) -> float:
    """Measure polygon area from the signed cross products around its boundary."""
    return abs(sum(x * polygon[i - 1][1] - y * polygon[i - 1][0] for i, (x, y) in enumerate(polygon))) / 2


def _clip(polygon: list[tuple[float, float]], axis: int, limit: float, side: int) -> list[tuple[float, float]]:
    """Keep the part of the trace on the indicated side of a grid line."""
    result: list[tuple[float, float]] = []
    for index, end in enumerate(polygon):
        start = polygon[index - 1]
        a, b = side * (start[axis] - limit), side * (end[axis] - limit)
        # A change of side adds the boundary intersection before any retained endpoint.
        if (a < 0) != (b < 0):
            fraction = a / (a - b)
            result.append((start[0] + fraction * (end[0] - start[0]), start[1] + fraction * (end[1] - start[1])))
        if b >= 0:
            result.append(end)
    return result


def _mark_trace(outline: list[tuple[float, float]], surface: float, ink: bpy.types.Material) -> None:
    """Draw a closed pencil line that shares the measured polygon vertices."""
    curve = bpy.data.curves.new("Closed hand tracing", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = 0.045
    curve.bevel_resolution = 2
    spline = curve.splines.new("POLY")
    spline.points.add(len(outline) - 1)
    for point, (x, y) in zip(spline.points, outline, strict=True):
        point.co = (x, y, surface + 0.01, 1)
    spline.use_cyclic_u = True
    mark = bpy.data.objects.new("Closed hand tracing", curve)
    bpy.context.collection.objects.link(mark)
    mark.data.materials.append(ink)


def assemble() -> None:
    """Check the hand's area against the grid and stage the marked outline."""
    data = dimensions()
    width, length, thickness = data["paper"]
    columns, rows = data["grid"]
    cell = data["cell"]
    outline = [tuple(point) for point in data["outline"]]
    grid_width, grid_length = columns * cell, rows * cell
    if not (0 < grid_width < width and 0 < grid_length < length):
        raise ValueError("The square grid must leave a paper margin")
    if any(abs(x) >= grid_width / 2 or abs(y) >= grid_length / 2 for x, y in outline):
        raise ValueError("The complete tracing must fit inside the grid")

    paper = material("Warm paper", (0.9, 0.85, 0.71), (38, 38, 38), 0.002)
    grid = material("Blue pencil grid", (0.21, 0.34, 0.32), (40, 40, 40), 0.001)
    ink = material("Graphite outline", (0.025, 0.065, 0.072), (40, 40, 40), 0.001)
    shade = material("Sage colour pencil", (0.38, 0.59, 0.32), (48, 48, 48), 0.002)
    table = material("Dark teal worktop", (0.04, 0.19, 0.2), (1.3, 14, 14), 0.012)
    box("Worktop", (0, 0, -1), (100, 100, 2), table, 0)
    box("Grid paper", (0, 0, thickness / 2), (width, length, thickness), paper, 0.005)

    # Count only positive coverage. A corner or line touching the outline encloses no area.
    coverage = []
    for column in range(columns):
        left = (column - columns / 2) * cell
        strip = _clip(_clip(outline, 0, left, 1), 0, left + cell, -1)
        for row in range(rows):
            bottom = (row - rows / 2) * cell
            area = _area(_clip(_clip(strip, 1, bottom, 1), 1, bottom + cell, -1))
            coverage.append(area)
            if isclose(area, cell**2, abs_tol=1e-8):
                box(
                    "Whole square",
                    (left + cell / 2, bottom + cell / 2, thickness + 0.002),
                    (cell * 0.95, cell * 0.95, 0.003),
                    shade,
                    0,
                )
    for column in range(columns + 1):
        x = (column - columns / 2) * cell
        box("Grid column", (x, 0, thickness + 0.007), (0.018, grid_length, 0.004), grid, 0)
    for row in range(rows + 1):
        y = (row - rows / 2) * cell
        box("Grid row", (0, y, thickness + 0.007), (grid_width, 0.018, 0.004), grid, 0)
    _mark_trace(outline, thickness, ink)
    total = _area(outline)
    lower = sum(isclose(value, cell**2, abs_tol=1e-8) for value in coverage)
    upper = sum(value > 1e-8 for value in coverage)
    if not (lower * cell**2 < total < upper * cell**2 and isclose(total, sum(coverage), abs_tol=1e-7)):
        raise ValueError("Whole and touched cells must bracket the area and their coverage must recover it")
    print(f"Hand trace: {lower} whole squares; {upper - lower} partial squares; {upper} touched; {total:.2f} cm²")

    ruler = material("Beech ruler", (0.76, 0.49, 0.17), (8, 0.6, 8), 0.007)
    box("20 cm ruler", (9, 0, thickness + 0.13), (2, 20, 0.26), ruler, 0.075)
    for mark in range(1, 20):
        box("Centimetre mark", (8.35, mark - 10, thickness + 0.262), (0.6, 0.034, 0.005), ink, 0)

    lacquer = material("Ochre pencil lacquer", (0.95, 0.37, 0.044), (30, 30, 30), 0.005)
    bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.36, depth=14, location=(-8.8, 0, thickness + 0.36))
    pencil = bpy.context.object
    pencil.name = "Hexagonal pencil"
    pencil.rotation_euler.x = pi / 2
    pencil.data.materials.append(lacquer)
    bpy.ops.mesh.primitive_cone_add(
        vertices=6, radius1=0.36, radius2=0.055, depth=1.6, location=(-8.8, -7.8, thickness + 0.36)
    )
    tip = bpy.context.object
    tip.name = "Sharpened pencil wood"
    tip.rotation_euler.x = pi / 2
    tip.data.materials.append(ruler)
    box("Graphite tip", (-8.8, -8.67, thickness + 0.36), (0.1, 0.16, 0.1), ink, 0.03)
    light((-13, -12, 31), (0, 0, 0), 7500, 16)
    light((13, 9, 25), (0, 0, 0), 3400, 15)
