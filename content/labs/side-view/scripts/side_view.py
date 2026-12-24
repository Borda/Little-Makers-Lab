"""Build the cube staircase and verify its three projection drawings.

Purpose: Give the illustrator an editable model for the reconstruction game.
Scope: Make an eight-cube structure and check one competing eight-cube arrangement.
Usage: Run make model side-view or make render side-view from the repository root.
Outputs: Blender artwork and the measured top, front and right footprints.
Failure: Misaligned cube meshes or inconsistent projection sets raise an error.
Used by: The side view lab's local model and cover renderer.
"""

from itertools import product
from math import isclose

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _arrow(name, tip, direction, ink):
    """Mark a viewing direction on the paper with a filled arrow."""
    forward = Vector((*direction, 0))
    left = Vector((-forward.y, forward.x, 0))
    point = Vector(tip)
    vertices = [point, point - 0.95 * forward + 0.48 * left, point - 0.95 * forward - 0.48 * left]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], [(0, 1, 2)])
    mesh.update()
    arrow = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(arrow)
    arrow.data.materials.append(ink)


def _projections(cells):
    """Drop the perpendicular coordinate to obtain each occupied view cell."""
    return (
        {(x, y) for x, y, _ in cells},
        {(x, z) for x, _, z in cells},
        {(y, z) for _, y, z in cells},
    )


def _matching_builds(*views):
    """Count the eight-cube builds that agree with the first given views."""
    count = 0
    for heights in product(range(5), repeat=6):
        if sum(heights) == 8:
            cells = {(i % 3, i // 3, z) for i, height in enumerate(heights) for z in range(height)}
            count += all(seen == given for seen, given in zip(_projections(cells), views))
    return count


def assemble() -> None:
    """Check cube contacts and show which drawing distinguishes two arrangements."""
    d = dimensions()
    side, paper_top = d["cube"], d["paper_thickness"]
    blue = material("Turquoise wooden cubes", (0.03, 0.41, 0.47), (4, 4, 1), 0.035)
    ivory = material("Ivory drawing paper", (0.93, 0.88, 0.74), (13, 13, 13), 0.006)
    line = material("Indigo pencil lines", (0.07, 0.20, 0.32), (1, 1, 1), 0)
    table = material("Pale warm wood", (0.57, 0.44, 0.27), (0.5, 6, 8), 0.02)
    box("Table", (0, 0, -0.5), (110, 110, 1), table, 0.06)
    box("Drawing paper", (0, 0, paper_top / 2), (15.4, 9.4, paper_top), ivory, 0)
    for x in range(-1, 3):
        box("Grid line", ((x - 0.5) * side, 0, paper_top + 0.002), (0.025, 2 * side, 0.004), line, 0)
    for y in range(-1, 2):
        box("Grid line", (0, y * side, paper_top + 0.002), (3 * side, 0.025, 0.004), line, 0)
    _arrow("Front view pointer", (0, -3.4, paper_top + 0.005), (0, 1), line)
    _arrow("Right view pointer", (5.7, -2.9, paper_top + 0.005), (-1, 0), line)
    blocks = [
        (
            (x, y, z),
            box(
                f"Cube {x + 1},{y + 1},{z + 1}",
                ((x - 1) * side, (y - 0.5) * side, paper_top + (z + 0.5) * side),
                (side, side, side),
                blue,
                0.12,
            ),
        )
        for y, row in enumerate(d["heights"])
        for x, height in enumerate(row)
        for z in range(height)
    ]

    bpy.context.view_layer.update()
    measured = set()
    for expected, block in blocks:
        bounds = [block.matrix_world @ Vector(vertex) for vertex in block.bound_box]
        limits = [(min(axis), max(axis)) for axis in zip(*bounds)]
        if not all(isclose(hi - lo, side, abs_tol=0.0001) for lo, hi in limits):
            raise ValueError(f"{block.name}: wrong cube size")
        # A shared integer lattice keeps neighbouring cube faces flush and avoids overlaps.
        offsets = 1.5 * side, side, -paper_top
        coordinates = [(limits[i][0] + offset) / side for i, offset in enumerate(offsets)]
        cell = tuple(round(value) for value in coordinates)
        if cell in measured or cell != expected or any(abs(v - round(v)) > 0.0001 for v in coordinates):
            raise ValueError(f"{block.name}: cube is off the lattice or overlaps another cube")
        measured.add(cell)

    top, front, right = _projections(measured)
    expected_views = (
        {(0, 0), (1, 0), (2, 0), (1, 1), (2, 1)},
        {(0, 0), (1, 0), (1, 1), (2, 0), (2, 1), (2, 2)},
        {(0, 0), (0, 1), (0, 2), (1, 0)},
    )
    if len(measured) != 8 or (top, front, right) != expected_views:
        raise ValueError("The staircase geometry differs from the eight cubes in the three drawings")

    # Swap the tall and short stacks in the last column. Only the right view changes.
    alternative = {(x, 1 - y if x == 2 else y, z) for x, y, z in measured}
    alternate_top, alternate_front, alternate_right = _projections(alternative)
    if len(alternative) != 8 or top != alternate_top or front != alternate_front or right == alternate_right:
        raise ValueError("The comparison must keep the first two drawings and differ in the third")
    remaining = [_matching_builds(*(top, front, right)[:n]) for n in (1, 2, 3)]
    if remaining != [35, 4, 1]:
        raise ValueError(f"Each drawing must rule out more builds and the third must leave one: {remaining}")
    print(f"Builds that agree with one, two and three views: {remaining}")
    print(f"Staircase verified: eight {side:g} cm cubes, three views with {len(top)}/{len(front)}/{len(right)} cells")
    print("A second eight-cube arrangement matches the top and front views and fails the right view")

    light((-20, -14, 33), (0, 0, 3), 9800, 22)
    light((17, 7, 24), (0, 0, 3), 4800, 18)
