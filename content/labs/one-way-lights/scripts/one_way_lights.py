"""Build the paper circuit with a movable, directional LED card.

Purpose: Give the paper experiment a legible tabletop view with the battery, current limiter and one movable tile.
Scope: Read centimetres from the studio geometry input and measure the fitted card over a fixed opening.
    The same triangle turns with the tile and serves as a visible directional cue for the tracing experiment.
Usage: Run make model one-way-lights or make render one-way-lights at the repository root.
Outputs: Log the measured opening, contact alignment and symbol orientation in each trial and retain the forward pose.
Failure: Raise ValueError when the card does not sit on the sheet, reaches the wrong contacts or faces the wrong way.
Used by: The studio for the illustrated lab image and chapter artwork.
"""

from itertools import pairwise
from math import atan2, isclose, pi

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _stroke(name, start, end, z, ink, width=0.11):
    """Make an ink stroke between two points on a horizontal paper surface."""
    a, b = Vector(start), Vector(end)
    centre = (a + b) / 2
    mark = box(name, (*centre, z), ((b - a).length, width, 0.012), ink, 0)
    mark.rotation_euler.z = atan2(b.y - a.y, b.x - a.x)
    return mark


def _bounds(obj):
    """Read extents in centimetres from the transformed mesh."""
    mesh = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    corners = [mesh.matrix_world @ Vector(vertex) for vertex in mesh.bound_box]
    return tuple((min(axis), max(axis)) for axis in zip(*corners))


def _led(card, d, z, ink):
    """Ink the diode and emission marks on the same movable card."""
    x = d["card_x"]
    y = d["path_back"]
    half = d["card_side"] / 2
    before, after = x - half, x + half
    marks = [
        _stroke("LED anode lead", (before, y), (x - 0.74, y), z, ink),
        _stroke("LED cathode lead", (x + 0.63, y), (after, y), z, ink),
        _stroke("Cathode bar", (x + 0.63, y - 0.68), (x + 0.63, y + 0.68), z, ink, 0.13),
    ]
    mesh = bpy.data.meshes.new("Diode triangle")
    mesh.from_pydata([(x - 0.74, y - 0.64, z), (x + 0.63, y, z), (x - 0.74, y + 0.64, z)], [], [(0, 1, 2)])
    mesh.update()
    triangle = bpy.data.objects.new("Diode direction", mesh)
    bpy.context.collection.objects.link(triangle)
    triangle.data.materials.append(ink)
    marks.append(triangle)
    for dx in (-0.08, 0.46):
        tail, tip = (x + dx, y + 0.58), (x + dx + 0.4, y + 1.15)
        marks.append(_stroke("Light ray", tail, tip, z, ink, 0.08))
        for side in (-1, 1):
            barb = (tip[0] - 0.12 + side * 0.15, tip[1] - 0.18 - side * 0.10)
            marks.append(_stroke("Light arrowhead", tip, barb, z, ink, 0.08))
    bpy.context.view_layer.update()
    for mark in marks:
        mark.parent = card
        mark.matrix_parent_inverse = card.matrix_world.inverted()
    return triangle, marks[0], marks[1]


def assemble() -> None:
    """Check all three tile poses while leaving the source and circuit in place."""
    d = dimensions()
    paper = material("Warm paper", (0.90, 0.80, 0.60), (17, 15, 20), 0.011)
    orange = material("Orange card", (0.97, 0.48, 0.10), (16, 16, 20), 0.009)
    violet = material("Felt-tip violet", (0.064, 0.026, 0.11), (20, 20, 20), 0.002)
    teal = material("Arrow ink", (0.025, 0.22, 0.26), (18, 19, 20), 0.003)
    surface = material("Mauve tabletop", (0.24, 0.25, 0.36), (11, 12, 12), 0.010)

    width, depth = d["sheet_width"], d["sheet_depth"]
    thickness = d["sheet_thickness"]
    sheet = box("Circuit sheet", (0, 0, thickness / 2), (width, depth, thickness), paper, 0.015)
    sheet_top = _bounds(sheet)[2][1]
    z = sheet_top + 0.009
    x, y = d["card_x"], d["path_back"]
    size, height = d["card_side"], d["card_thickness"]
    rail, near = d["path_x"], d["path_front"]
    left, right = x - size / 2, x + size / 2
    if not -width / 2 < -rail < -6 < -4 < left < right < rail < width / 2:
        raise ValueError("Keep the resistor, LED tile and fixed leads in order on the paper")
    if not -depth / 2 < near < y - size / 2 < y + size / 2 < depth / 2:
        raise ValueError("Leave room for the battery and the entire LED card")

    positive = _stroke("Positive lead at the card", (-4, y), (left, y), z, violet)
    negative = _stroke("Negative lead at the card", (right, y), (rail, y), z, violet)
    for start, end in [
        ((-rail, y), (-6, y)),
        ((-rail, y), (-rail, near)),
        ((-rail, near), (-0.55, near)),
        ((rail, y), (rail, near)),
        ((rail, near), (0.55, near)),
        ((-0.55, near - 0.56), (-0.55, near + 0.56)),
        ((0.55, near - 0.34), (0.55, near + 0.34)),
        ((-1.6, near - 0.76), (-0.94, near - 0.76)),
        ((-1.27, near - 1.09), (-1.27, near - 0.43)),
        ((0.95, near - 0.76), (1.61, near - 0.76)),
    ]:
        _stroke("Circuit ink", start, end, z, violet)
    resistor = [(-6, y - 0.32), (-6, y + 0.32), (-4, y + 0.32), (-4, y - 0.32), (-6, y - 0.32)]
    for start, end in pairwise(resistor):
        _stroke("Resistor outline", start, end, z, violet)
    for start in [(-3.55, y + 0.87), (-1.90, y + 1.19), (-1.90, y + 0.55)]:
        _stroke("Trace toward LED", start, (-1.47, y + 0.87), z, teal, 0.12)

    tile = box("LED paper card", (x, y, sheet_top + height / 2), (size, size, height), orange, 0.022)
    triangle, a, b = _led(tile, d, sheet_top + height + 0.013, violet)
    fixed_left, fixed_right = _bounds(positive)[0][1], _bounds(negative)[0][0]
    for trial, rotation in [("A", 0), ("B", pi), ("C", 0)]:
        tile.rotation_euler.z = rotation
        bpy.context.view_layer.update()
        edges, _, support = _bounds(tile)
        if not isclose(support[0], sheet_top, abs_tol=0.00002):
            raise ValueError(f"{trial}: LED card must rest on the paper")
        for actual, expected in zip(edges, (fixed_left, fixed_right)):
            if not isclose(actual, expected, abs_tol=0.00002):
                raise ValueError(f"{trial}: tile must bridge the fixed 4 cm gap")
        first, second = sorted((_bounds(a)[0], _bounds(b)[0]))
        if not isclose(first[0], fixed_left, abs_tol=0.00002) or not isclose(second[1], fixed_right, abs_tol=0.00002):
            raise ValueError(f"{trial}: align both marked leads to the tracks on the sheet")
        base, tip = (triangle.matrix_world @ triangle.data.vertices[i].co for i in (0, 1))
        direction = tip.x - base.x
        if not isclose(direction, -1.37 if rotation else 1.37, abs_tol=0.00002):
            raise ValueError(f"{trial}: wrong LED pointing direction")
        print(f"{trial}: {fixed_right - fixed_left:.2f} cm opening; LED tip displacement {direction:+.2f} cm.")

    box("Table", (0, 0, -0.5), (140, 140, 1), surface, 0.1)
    light((-12, -9, 20), (0, 0, 0), 4700, 15)
    light((10, 8, 15), (0, 0, 0), 1800, 13)
