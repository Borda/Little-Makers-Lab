"""Build the paper motor circuit with interchangeable straight and crossed leads.

Purpose: Let the reader compare the same motor with the two connections exchanged.
Scope: Read centimetres from the studio geometry input, place the two paper cards in turn and check the four
    ends of their ink paths against the fixed port positions. The saved artwork shows the straight card in use.
Usage: Run make model reversing-motor or make render reversing-motor at the repository root.
Outputs: Log the measured terminal changes for three poses and provide the fitted scene to the studio.
Failure: Raise ValueError for unsupported cards or route ends that fail to align with their expected ports.
Used by: The studio for the illustrated lab image and chapter artwork.
"""

from itertools import pairwise
from math import atan2, cos, isclose, radians, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _stroke(name, start, end, z, ink, width=0.11):
    """Make a visible straight stroke with its local X axis along the stroke."""
    a, b = Vector(start), Vector(end)
    centre = (a + b) / 2
    mark = box(name, (*centre, z), ((b - a).length, width, 0.012), ink, 0)
    mark.rotation_euler.z = atan2(b.y - a.y, b.x - a.x)
    return mark


def _corners(obj):
    """Return world-space corners of a finished mesh."""
    mesh = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    return [mesh.matrix_world @ Vector(vertex) for vertex in mesh.bound_box]


def _make_card(d, x, sheet_top, tone, paint, *, crossed):
    """Draw the chosen pair of routes on a paper tile that can move as one piece."""
    y = d["slot_y"]
    half, card_top = d["card_side"] / 2, sheet_top + d["card_thickness"]
    port = d["contact_spacing"] / 2
    red, ink, rim = paint
    tile = box(
        "Crossed lead card" if crossed else "Straight lead card",
        (x, y, (sheet_top + card_top) / 2),
        (2 * half, 2 * half, d["card_thickness"]),
        tone,
        0.02,
    )
    marks = []
    for side, color in [(1, ink), (-1, red)]:
        start = (x + side * port, y - half)
        end = (x + (-side if crossed else side) * port, y + half)
        z = card_top + (0.03 if side < 0 and crossed else 0.01)
        marks.append(_stroke("Positive route" if side < 0 else "Return route", start, end, z, color, 0.14))
    if crossed:
        # Pale ink beneath the crossing makes the independent routes visible in greyscale.
        a = (x - 0.27 * port, y - 0.27 * half)
        b = (x + 0.27 * port, y + 0.27 * half)
        marks.append(_stroke("Crossing bridge outline", a, b, card_top + 0.022, rim, 0.33))
        spine = [(x + 0.83, y - 0.43), (x + 0.83, y + 0.43), (x + 1.20, y + 0.43)]
        loops = [
            (x + 1.20, y + 0.43),
            (x + 1.30, y + 0.29),
            (x + 1.21, y + 0.02),
            (x + 0.83, y + 0.02),
            (x + 1.23, y + 0.02),
            (x + 1.36, y - 0.21),
            (x + 1.19, y - 0.43),
            (x + 0.83, y - 0.43),
        ]
        letter = [*pairwise(spine), *pairwise(loops)]
    else:
        letter = [
            ((x - 0.29, y - 0.42), (x, y + 0.43)),
            ((x, y + 0.43), (x + 0.29, y - 0.42)),
            ((x - 0.16, y - 0.05), (x + 0.16, y - 0.05)),
        ]
    for start, end in letter:
        marks.append(_stroke("Card mark", start, end, card_top + 0.012, ink, 0.09))
    bpy.context.view_layer.update()
    for mark in marks:
        mark.parent = tile
        mark.matrix_parent_inverse = tile.matrix_world.inverted()
    return tile, marks[1], marks[0]


def _fixed_diagram(d, z, ink, blue, teal):
    """Draw the unchanging motor, battery and the four open lead ends."""
    x, y = d["slot_x"], d["slot_y"]
    half, port = d["card_side"] / 2, d["contact_spacing"] / 2
    motor, radius, source = d["motor_y"], d["motor_radius"], d["source_y"]
    for scale, finish in [(1, ink), (0.89, teal)]:
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=48, radius=radius * scale, depth=0.025, location=(x, motor, z + 0.025 * (1 - scale) / 0.11)
        )
        bpy.context.object.name = "Motor outline" if scale == 1 else "Motor face"
        bpy.context.object.data.materials.append(finish)
    arrow = [(x + 0.63 * cos(radians(a)), motor + 0.63 * sin(radians(a))) for a in range(165, 29, -15)]
    for start, end in pairwise(arrow):
        _stroke("Reference rotation arrow", start, end, z + 0.047, blue)
    tip = arrow[-1]
    _stroke("Arrow head", (tip[0] + 0.02, tip[1] + 0.30), tip, z + 0.047, blue)
    _stroke("Arrow head", (tip[0] - 0.29, tip[1] + 0.06), tip, z + 0.047, blue)
    for side in (-1, 1):
        rail = x + side * port
        bar = x + side * 0.38
        battery_height = 0.45 if side < 0 else 0.28
        for start, end in [
            ((rail, y + half), (rail, motor - radius)),
            ((rail, motor - radius), (x + side * radius / 2, motor - 0.84 * radius)),
            ((rail, y - half), (rail, source)),
            ((rail, source), (bar, source)),
            ((bar, source - battery_height), (bar, source + battery_height)),
            ((rail - 0.27, source - 0.60), (rail + 0.27, source - 0.60)),
        ]:
            _stroke("Fixed ink", start, end, z, ink)
    _stroke("Positive cross", (x - port, source - 0.85), (x - port, source - 0.35), z, ink)


def assemble() -> None:
    """Check that the same four ports align with both cards and record the changed pairing."""
    d = dimensions()
    paper = material("Warm paper", (0.92, 0.83, 0.66), (15, 15, 17), 0.012)
    amber = material("Golden card", (0.93, 0.56, 0.18), (15, 15, 17), 0.010)
    ink = material("Blueprint charcoal", (0.024, 0.047, 0.064), (15, 17, 15), 0.003)
    red = material("Red felt pen", (0.59, 0.042, 0.031), (17, 15, 14), 0.003)
    blue = material("Blue felt pen", (0.054, 0.19, 0.34), (15, 17, 17), 0.003)
    teal = material("Teal motor surround", (0.42, 0.66, 0.67), (17, 17, 16), 0.007)
    table = material("Deep teal tabletop", (0.17, 0.32, 0.32), (11, 12, 12), 0.008)

    width, depth, thickness = d["sheet_width"], d["sheet_depth"], d["sheet_thickness"]
    sheet = box("Paper circuit base", (0, 0, thickness / 2), (width, depth, thickness), paper, 0.02)
    sheet_top = max(corner.z for corner in _corners(sheet))
    x, y, spare = d["slot_x"], d["slot_y"], d["spare_x"]
    size, port = d["card_side"], d["contact_spacing"] / 2
    if not -width / 2 < x - size / 2 < x + size / 2 < spare - size / 2 < spare + size / 2 < width / 2:
        raise ValueError("Both lead cards must fit beside each other on the sheet")
    if not -depth / 2 < d["source_y"] - 0.85 < y - size / 2 < y + size / 2 < d["motor_y"] - d["motor_radius"]:
        raise ValueError("Keep the card between the battery and the motor")
    if d["motor_y"] + d["motor_radius"] >= depth / 2 or not 0 < port < size / 2:
        raise ValueError("Leave room for the motor symbol and the four card endpoints")

    _fixed_diagram(d, sheet_top + 0.013, ink, blue, teal)
    straight = _make_card(d, x, sheet_top, amber, (red, ink, paper), crossed=False)
    crossed = _make_card(d, spare, sheet_top, amber, (red, ink, paper), crossed=True)
    for trial, active, inactive, swap in [
        ("A", straight, crossed, 1),
        ("B", crossed, straight, -1),
        ("C", straight, crossed, 1),
    ]:
        card, positive, negative = active
        card.location.x, inactive[0].location.x = x, spare
        bpy.context.view_layer.update()
        if not isclose(min(corner.z for corner in _corners(card)), sheet_top, abs_tol=0.00002):
            raise ValueError(f"{trial}: card must rest on the paper")
        for wire, side in [(positive, -1), (negative, 1)]:
            # Boxes are drawn with their local X axis along the wire and root anchored at the centre.
            half_length = max(corner[0] for corner in wire.bound_box)
            start, end = [wire.matrix_world @ Vector((end * half_length, 0, 0)) for end in (-1, 1)]
            for actual, expected in zip(
                (start.x, start.y, end.x, end.y), (x + side * port, y - size / 2, x + side * swap * port, y + size / 2)
            ):
                if not isclose(actual, expected, abs_tol=0.00002):
                    raise ValueError(f"{trial}: a wire end misses its port")
        print(
            f"{trial}: port spacing {2 * port:.2f} cm; positive lead ends at {'left' if swap == 1 else 'right'} port."
        )

    box("Table", (0, 0, -0.5), (140, 140, 1), table, 0.1)
    light((-12, -9, 20), (0, 0, 0), 4700, 15)
    light((10, 8, 15), (0, 0, 0), 1800, 13)
