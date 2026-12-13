"""Lay out a treasure map and check three routes made from four paper arrows.

Purpose: Let a pair of children compare different orders of the same four moves.
Scope: Read the dimensions in centimetres from out/geometry.json. Treat the grid,
    cross and arrows as flat ink. Check the footprint of the block at each stop
    using the measured edges of the grid lines. No motion is simulated.
Usage: Run make model grid-algorithm or make render grid-algorithm at the repository root.
Outputs: Add the map, wooden block, loose cards and lights to the shared studio.
    Print route lengths, turns and the minimum clearance from a grid line.
Failure: Raise ValueError before export on bad spacing, a missed goal or a wrong turn count.
Used by: The Blender studio for the standalone lab, chapter and book illustrations.
"""

from itertools import pairwise
from math import isclose, pi

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _check_routes(paper, lines, block, cards, cell):
    """Check all visited squares against the measured footprint of the starting block."""
    graph = bpy.context.evaluated_depsgraph_get()

    def bounds(obj):
        """Measure the finished mesh along each world axis."""
        part = obj.evaluated_get(graph)
        corners = [part.matrix_world @ Vector(vertex) for vertex in part.bound_box]
        return [(min(axis), max(axis)) for axis in zip(*corners)]

    sheet = bounds(paper)
    previous = sheet[0][1]
    for card in cards:
        (left, right), _, (bottom, _) = bounds(card)
        if left <= previous or not isclose(bottom, 0, abs_tol=1e-5):
            raise ValueError("Leave a gap between the sheet and each loose card on the table")
        previous = right
    start = bounds(block)
    if not isclose(start[2][0], sheet[2][1], abs_tol=1e-5):
        raise ValueError("The block must rest on the paper")
    edges = [[bounds(line)[axis] for line in group] for axis, group in enumerate(lines)]
    for axis, marks in enumerate(edges):
        if marks[0][0] < sheet[axis][0] or marks[-1][1] > sheet[axis][1]:
            raise ValueError("The grid must fit on the paper")
        for a, b in pairwise(marks):
            if not isclose((sum(b) - sum(a)) / 2, cell, abs_tol=1e-5):
                raise ValueError("Draw the lines one square apart")

    for expected, route in enumerate(("RRUU", "RUUR", "RURU"), 1):
        steps = [0, 0]
        clearance = cell
        for move in ("", *route):
            if move:
                steps["RU".index(move)] += 1
            for axis, index in enumerate(steps):
                if index > 2:
                    raise ValueError(f"{route} goes off the map")
                near, far = start[axis]
                low, high = edges[axis][index][1], edges[axis][index + 1][0]
                clearance = min(clearance, near + index * cell - low, high - far - index * cell)
        turns = sum(a != b for a, b in pairwise(route))
        if steps != [2, 2] or turns != expected or clearance <= 0:
            raise ValueError(f"Check route {route}, turn count and block size")
        print(f"{route}: {len(route)} steps, turn count {turns}, {clearance:.3f} cm minimum clearance")


def assemble() -> None:
    """Place the block at bottom left and show the first four commands beside the map."""
    d = dimensions()
    sheet, cell, size = d["sheet"], d["cell"], d["block"]
    card, gap, thick, line = d["card"], d["spacing"], d["thickness"], d["line"]
    table = material("Teal wood", (0.018, 0.19, 0.21), (0.1, 5, 6), 0.014)
    white = material("White paper", (0.95, 0.91, 0.81), (17, 17, 17), 0.004)
    yellow = material("Yellow paper", (1, 0.64, 0.044), (17, 17, 17), 0.004)
    blue = material("Blue beech", (0.02, 0.31, 0.88), (1.1, 12, 12), 0.025)
    ink = material("Dark marker", (0.009, 0.022, 0.053), (8, 8, 8), 0.002)
    box("Table", (0, 0, -1), (160, 160, 2), table, 0.1)
    centre = -2 * (card + gap)
    paper = box("Map", (centre, 0, thick / 2), (sheet, sheet, thick), white, thick / 4)
    lines: list[list[bpy.types.Object]] = [[], []]
    for i in range(4):
        offset = (i - 1.5) * cell
        lines[0].append(box("Column", (centre + offset, 0, thick + 0.001), (line, 3 * cell, 0.002), ink, 0))
        lines[1].append(box("Row", (centre, offset, thick + 0.002), (3 * cell, line, 0.002), ink, 0))
    for sign in (-1, 1):
        cross = box("Treasure", (centre + cell, cell, thick + 0.004), (cell * 0.8, line * 3, 0.002), ink, 0)
        cross.rotation_euler.z = sign * pi / 4
    block = box("Block", (centre - cell, -cell, thick + size / 2), (size, size, size), blue, 0.19)
    cards = []
    outline = [(-0.38, -0.07), (0.04, -0.07), (0.04, -0.29), (0.38, 0), (0.04, 0.29), (0.04, 0.07), (-0.38, 0.07)]
    for i in range(4):
        x = centre + sheet / 2 + gap + card / 2 + i * (card + gap)
        cards.append(box("Card", (x, 0, thick / 2), (card, card, thick), yellow, thick / 4))
        mesh = bpy.data.meshes.new("Arrow")
        mesh.from_pydata([(u * card, v * card, 0) for u, v in outline], [], [list(range(len(outline)))])
        arrow = bpy.data.objects.new("Move right" if i < 2 else "Move up", mesh)
        bpy.context.collection.objects.link(arrow)
        arrow.data.materials.append(ink)
        arrow.location = (x, 0, thick + 0.001)
        arrow.rotation_euler.z = 0 if i < 2 else pi / 2
    _check_routes(paper, lines, block, cards, cell)
    light((-24, 10, 36), (0, 0, 0), 18000, 21)
    light((26, -20, 33), (0, 0, 0), 8500, 30)
