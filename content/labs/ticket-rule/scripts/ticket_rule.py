"""Lay out four paper tickets with a different mark on each.

Purpose: Show a complete set for testing the two single conditions and their inclusive union.
Scope: Read centimetres from the isolated lab's out/geometry.json. All three rounds reuse
    the same cards. A solid mark stands for red and an outline for blue even in greyscale.
Usage: Run make model ticket-rule or make render ticket-rule from the project root.
Outputs: Add four tickets, two coloured pencils, a tabletop and lights to the studio.
    Report the measured card size, mark extent and smallest clear margin for each ticket.
Failure: Raise ValueError before saving if a mark will not fit, the tickets overlap or
    the evaluated meshes differ from the specified dimensions.
Used by: The shared Blender studio for the ticket sorter lab and chapter opening.
"""

from math import cos, isclose, pi, sin, tau

import bpy
from studio import box, dimensions, light, material


def _mark(d, card, round_mark, filled, pigment):
    """Draw either a filled face or a continuous band just above the paper."""
    outline = (
        [(cos(tau * i / 80), sin(tau * i / 80)) for i in range(80)]
        if round_mark
        else [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    )
    radius = d["mark_size"] / 2
    rings = [radius] if filled else [radius, radius - d["stroke"]]
    n = len(outline)
    points = [(x * r, y * r, 0) for r in rings for x, y in outline]
    faces = [list(range(n))] if filled else [(i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)]
    mesh = bpy.data.meshes.new("Circle" if round_mark else "Square")
    mesh.from_pydata(points, [], faces)
    mesh.update()
    mark = bpy.data.objects.new(f"{pigment.name} {mesh.name}", mesh)
    bpy.context.collection.objects.link(mark)
    mark.parent = card
    mark.location.z = d["thickness"] / 2 + 0.001
    mesh.materials.append(pigment)
    return mark


def _pencil(d, x, paint, wood):
    """Rest a sharpened coloured pencil beside its matching column."""
    radius = d["pencil_radius"]
    y = -d["pencil_length"] / 2
    for length, base, tip, finish in (
        (d["pencil_length"] - 1.5, radius, radius, paint),
        (1.2, radius, 0.1, wood),
        (0.3, 0.1, 0.025, paint),
    ):
        bpy.ops.mesh.primitive_cone_add(
            vertices=24,
            radius1=base,
            radius2=tip,
            depth=length,
            location=(x, y + length / 2, radius),
            rotation=(-pi / 2, 0, 0),
        )
        part = bpy.context.object
        part.data.materials.append(finish)
        part.name = finish.name
        y += length


def _check_fit(d, tickets):
    """Measure finished marks, margins and the gaps between neighbouring tickets."""
    graph = bpy.context.evaluated_depsgraph_get()

    def bounds(obj):
        """Measure each axis in the tabletop coordinate system."""
        part = obj.evaluated_get(graph)
        points = [part.matrix_world @ v.co for v in part.data.vertices]
        return [(min(axis), max(axis)) for axis in zip(*points)]

    def check(label, actual, expected):
        """Allow for Blender's single-precision coordinates."""
        if not isclose(actual, expected, abs_tol=1e-5):
            raise ValueError(f"{label}: measured {actual:g} cm, expected {expected:g} cm")

    for (column, row), (card, mark) in tickets.items():
        (left, right), (low, high), (base, top) = bounds(card)
        (a, b), (c, e), (z, _) = bounds(mark)
        check("Width", right - left, d["width"])
        check("Height", high - low, d["height"])
        check("Table contact", base, 0)
        check("Card thickness", top - base, d["thickness"])
        check("Mark width", b - a, d["mark_size"])
        check("Mark height", e - c, d["mark_size"])
        check("Pigment offset", z - top, 0.001)
        margin = min(a - left, right - b, c - low, high - e)
        if margin <= 0:
            raise ValueError("Keep the whole mark inside the ticket")
        if column == 1:
            check("Column gap", left - bounds(tickets[-1, row][0])[0][1], d["gap"])
        if row == 1:
            check("Row gap", low - bounds(tickets[column, -1][0])[1][1], d["gap"])
        print(f"{mark.name}: {right - left:g} × {high - low:g} cm, mark {b - a:g} cm, margin {margin:g} cm")


def assemble() -> None:
    """Pair each colour with both shapes before the child sorts the tickets."""
    d = dimensions()
    width, height, thickness, gap = d["width"], d["height"], d["thickness"], d["gap"]
    if min(width, height, thickness, gap) <= 0 or not 0 < d["stroke"] < d["mark_size"] / 2:
        raise ValueError("Use separate cards and leave an open centre inside each blue outline")
    red = material("Red", (0.81, 0.013, 0.028), (8, 41, 12), 0.006)
    blue = material("Blue", (0.008, 0.14, 0.76), (8, 41, 12), 0.006)
    paper = material("Ivory card", (0.96, 0.91, 0.81), (24, 24, 24), 0.009)
    wood = material("Cedar", (0.84, 0.54, 0.22), (17, 1, 17), 0.009)
    tickets = {}
    for column, pigment in ((-1, red), (1, blue)):
        _pencil(d, column * (width + 1.5 * gap + d["pencil_radius"]), pigment, wood)
        for row in (1, -1):
            centre = (column * (width + gap) / 2, row * (height + gap) / 2, thickness / 2)
            card = box("Ticket", centre, (width, height, thickness), paper, 0.01)
            mark = _mark(d, card, row == 1, column == -1, pigment)
            tickets[column, row] = card, mark
    _check_fit(d, tickets)
    desk = material("Teal wood", (0.037, 0.22, 0.21), (0.17, 14, 6), 0.018)
    box("Desk", (0, 0, -1), (120, 100, 2), desk, 0.12)
    light((-16, 8, 19), (0, 0, 0), 4700, 9)
    light((22, -18, 30), (0, 0, 0), 4500, 20)
