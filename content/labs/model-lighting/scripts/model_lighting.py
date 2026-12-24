"""Build the paper house with two movable switches on independent paths.

Purpose: Give the paper circuit the same two branches, lamps and switches as the printed diagram.
Scope: Read centimetres from the studio geometry input, then measure the finished sheet, each tile and its ink line.
    The circuit is arranged as a pencil model on a tabletop. Each tile can bridge its branch or turn clear of it.
Usage: Run make model model-lighting or make render model-lighting at the repository root.
Outputs: Log the branch gaps in three poses and give the studio the scene with both paths joined.
Failure: Raise ValueError for uneven support, a missed connection or an incorrect opening.
Used by: The studio for the illustrated lab image and chapter artwork.
"""

from itertools import pairwise
from math import isclose, pi

import bpy
from geometry import plan_stroke
from mathutils import Vector
from studio import box, dimensions, light, material


def _bounds(obj):
    """Measure the transformed mesh on each axis."""
    mesh = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    corners = [mesh.matrix_world @ Vector(vertex) for vertex in mesh.bound_box]
    return tuple((min(axis), max(axis)) for axis in zip(*corners))


def _lamp(d, y, z, ink, paper):
    """Draw a bulb symbol with a blank face and a crossed centre."""
    x = d["lamp_x"]
    radius = d["lamp_radius"]
    for scale, finish in [(1.0, ink), (0.87, paper)]:
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=48, radius=scale * radius, depth=0.025, location=(x, y, z + 0.027 * (1 - scale) / 0.13)
        )
        bpy.context.object.name = "Lamp outline" if scale == 1 else "Lamp face"
        bpy.context.object.data.materials.append(finish)
    half = radius / 2
    for side in (-1, 1):
        plan_stroke("Lamp cross", (x - half, y - half * side), (x + half, y + half * side), z + 0.047, ink)


def assemble() -> None:
    """Verify alignment at both branch gaps while turning each switch independently."""
    d = dimensions()
    paper = material("Ivory paper", (0.92, 0.84, 0.65), (12, 12, 12), 0.009)
    amber = material("Ochre switch card", (0.91, 0.49, 0.07), (16, 16, 16), 0.011)
    blue = material("Blue tabletop", (0.15, 0.30, 0.39), (10, 10, 10), 0.007)
    ink = material("Blue-black ink", (0.025, 0.052, 0.075), (19, 19, 19), 0.002)
    roof = material("Terracotta pencil", (0.53, 0.14, 0.087), (16, 16, 16), 0.006)
    yellow = material("Kitchen wash", (0.83, 0.55, 0.31), (13, 13, 13), 0.009)
    mint = material("Bedroom wash", (0.40, 0.69, 0.60), (13, 13, 13), 0.009)

    width, depth, thickness = d["board_width"], d["board_depth"], d["board_thickness"]
    board = box("House sheet", (0, 0, thickness / 2), (width, depth, thickness), paper, 0.01)
    board_top = _bounds(board)[2][1]
    z = board_top + 0.048
    x, size, tile_height = d["switch_x"], d["tile_size"], d["tile_thickness"]
    rail, bulb, radius = d["rail_x"], d["lamp_x"], d["lamp_radius"]
    bed, kitchen = d["branch_rows"]
    a, b = x - size / 2, x + size / 2
    side, floor, bottom = d["house_width"] / 2, d["floor_height"], d["house_bottom"]
    middle, top = bottom + floor, bottom + 2 * floor
    if not -width / 2 < -rail < -side < bulb - radius < bulb + radius < a < b < side < rail < width / 2:
        raise ValueError("Fit both lamps, switches and branch ends on the sheet")
    if not (isclose(bed, bottom + floor / 2) and isclose(kitchen, middle + floor / 2) and size < floor):
        raise ValueError("Centre each switch card on its own floor")
    source_y, half, tall = d["battery_y"], d["battery_width"] / 2, d["battery_height"] / 2
    if source_y - size / 2 < -depth / 2 or source_y + tall >= bottom or top + d["roof_height"] >= depth / 2:
        raise ValueError("Leave room for the roof, the battery and a main switch on the sheet")

    for y, wash in [(bed, mint), (kitchen, yellow)]:
        box("Room colour", (0, y, board_top + 0.008), (2 * side, floor, 0.016), wash, 0)
    ridge = top + d["roof_height"]
    outline = [(-side, bottom), (-side, top), (-4, ridge), (4, ridge), (side, top), (side, bottom), (-side, bottom)]
    for start, end in pairwise(outline):
        plan_stroke("House outline", start, end, z, roof, 0.16)
    plan_stroke("Roof base", (-side, top), (side, top), z, roof, 0.16)
    plan_stroke("Room divider", (-side, middle), (side, middle), z, roof, 0.14)

    # Room marks sit clear of the pencil paths and match the printed house.
    marks = {
        "Cooker": [(4.2, 0.7), (4.2, 1.5), (6.4, 1.5), (6.4, 0.7)],
        "Oven door": [(4.6, 1.1), (6.0, 1.1)],
        "Pot": [(4.8, 1.5), (4.8, 2.0), (5.8, 2.0), (5.8, 1.5)],
        "Bed head": [(4.1, -3.4), (4.1, -2.2)],
        "Bed": [(4.1, -3.0), (6.5, -3.0), (6.5, -3.4)],
        "Pillow": [(4.4, -3.0), (4.4, -2.6), (5.1, -2.6), (5.1, -3.0)],
    }
    for name, points in marks.items():
        for start, end in pairwise(points):
            plan_stroke(name, start, end, z, roof, 0.1)

    low, high = source_y - tall, source_y + tall
    case = [(-half, low), (-half, high), (half, high), (half, low), (-half, low)]
    nub = [
        (-half, source_y - 0.3),
        (-half - 0.3, source_y - 0.3),
        (-half - 0.3, source_y + 0.3),
        (-half, source_y + 0.3),
    ]
    for start, end in [*pairwise(case), *pairwise(nub)]:
        plan_stroke("Battery outline", start, end, z, ink)
    plan_stroke("Positive dash", (-1.6, source_y), (-0.8, source_y), z, ink)
    plan_stroke("Positive cross", (-1.2, source_y - 0.4), (-1.2, source_y + 0.4), z, ink)
    plan_stroke("Negative dash", (0.8, source_y), (1.6, source_y), z, ink)
    plan_stroke("Common return rail", (rail, source_y), (rail, kitchen), z, ink)
    plan_stroke("Common supply rail", (-rail, source_y), (-rail, kitchen), z, ink)
    plan_stroke("Battery positive lead", (-rail, source_y), (-half - 0.3, source_y), z, ink)
    plan_stroke("Battery negative lead", (half, source_y), (rail, source_y), z, ink)

    switches = []
    for y in (kitchen, bed):
        _lamp(d, y, z, ink, paper)
        plan_stroke("From battery to lamp", (-rail, y), (bulb - radius, y), z, ink)
        before = plan_stroke("From lamp to switch", (bulb + radius, y), (a, y), z, ink)
        after = plan_stroke("From switch to return rail", (b, y), (rail, y), z, ink)
        tile = box("Switch card", (x, y, board_top + tile_height / 2), (size, size, tile_height), amber, 0.017)
        mark = plan_stroke("Switch line", (a, y), (b, y), board_top + tile_height + 0.007, ink)
        switches.append((tile, mark, before, after))

    for trial, rotations in [("A", (0, 0)), ("B", (pi / 2, 0)), ("C", (0, pi / 2))]:
        gaps = []
        for (tile, mark, before, after), turn in zip(switches, rotations):
            tile.rotation_euler.z = mark.rotation_euler.z = turn
            bpy.context.view_layer.update()
            tile_x, _, tile_z = _bounds(tile)
            left, right = _bounds(before)[0][1], _bounds(after)[0][0]
            line_x = _bounds(mark)[0]
            gap = line_x[0] - left + right - line_x[1]
            if any(not isclose(actual, expected, abs_tol=0.00002) for actual, expected in zip(tile_x, (left, right))):
                raise ValueError("Align each tile edge to the branch opening")
            if not isclose(tile_z[0], board_top, abs_tol=0.00002):
                raise ValueError("Rest both switch cards on the paper")
            if not isclose(gap, size - (0.11 if turn else size), abs_tol=0.00002):
                raise ValueError("Match or isolate each ink path at the switch")
            gaps.append(f"{gap:.2f}")
        print(f"{trial} uncovered branch widths, kitchen/bedroom: {' / '.join(gaps)} cm")
    for tile, mark, _, _ in switches:
        tile.rotation_euler.z = mark.rotation_euler.z = 0

    box("Table", (0, 0, -0.5), (150, 150, 1), blue, 0.1)
    light((-12, -9, 20), (0, 0, 0), 4300, 15)
    light((10, 8, 15), (0, 0, 0), 1700, 12)
