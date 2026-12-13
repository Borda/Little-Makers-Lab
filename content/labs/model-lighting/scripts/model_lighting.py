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
from math import atan2, isclose, pi

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _stroke(name, start, end, z, ink, width=0.11):
    """Paint a straight path between the given plan coordinates."""
    a, b = Vector(start), Vector(end)
    centre = (a + b) / 2
    mark = box(name, (*centre, z), ((b - a).length, width, 0.012), ink, 0)
    mark.rotation_euler.z = atan2(b.y - a.y, b.x - a.x)
    return mark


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
        _stroke("Lamp cross", (x - half, y - half * side), (x + half, y + half * side), z + 0.047, ink)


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
    if not -width / 2 < -rail < bulb - radius < bulb + radius < a < b < rail < width / 2:
        raise ValueError("Fit both lamps, switches and branch ends on the sheet")
    if min(kitchen, -bed) <= size / 2 or max(kitchen, -bed) + size / 2 >= depth / 2:
        raise ValueError("Switch cards must fit on separate rooms on the sheet")

    for y, wash in [(bed, mint), (kitchen, yellow)]:
        box("Room colour", (0, y * 0.87, board_top + 0.008), (14.4, 4.12, 0.016), wash, 0)
    outline = [(-7.2, -4.15), (-7.2, 4.15), (-3.9, 5), (3.9, 5), (7.2, 4.15), (7.2, -4.15), (-7.2, -4.15)]
    for start, end in pairwise(outline):
        _stroke("House outline", start, end, z, roof, 0.16)
    _stroke("Roof base", (-7.2, 4.15), (7.2, 4.15), z, roof, 0.16)
    _stroke("Room divider", (-7.2, 0), (7.2, 0), z, roof, 0.14)

    # Room marks sit clear of the pencil paths and match the printed house.
    stove = [(4.35, 1.05), (6.55, 1.05), (6.55, 1.9), (4.35, 1.9), (4.35, 1.05)]
    bed_mark = [
        (4.3, -3.72),
        (6.65, -3.72),
        (6.65, -3.46),
        (6.25, -3.16),
        (4.68, -3.16),
        (4.68, -2.91),
        (4.3, -2.91),
        (4.3, -3.72),
    ]
    for outline, name in [(stove, "Kitchen stove"), (bed_mark, "Bedroom bed")]:
        for start, end in pairwise(outline):
            _stroke(name, start, end, z, roof, 0.095)
    _stroke("Oven door", (4.63, 1.37), (5.55, 1.37), z, roof, 0.12)
    _stroke("Oven knob", (5.91, 1.37), (6.30, 1.37), z, roof, 0.12)
    _stroke("Bed foot", (6.55, -3.72), (6.55, -3.97), z, roof, 0.11)
    _stroke("Bed head foot", (4.39, -3.72), (4.39, -3.97), z, roof, 0.11)

    source_y = -4.78
    _stroke("Common return rail", (rail, source_y), (rail, kitchen), z, ink)
    _stroke("Common supply rail", (-rail, source_y), (-rail, kitchen), z, ink)
    _stroke("Battery positive lead", (-rail, source_y), (-0.38, source_y), z, ink)
    _stroke("Battery negative lead", (0.38, source_y), (rail, source_y), z, ink)
    _stroke("Long battery bar", (-0.38, source_y - 0.39), (-0.38, source_y + 0.39), z, ink)
    _stroke("Short battery bar", (0.38, source_y - 0.23), (0.38, source_y + 0.23), z, ink)
    _stroke("Positive dash", (-1.11, source_y + 0.33), (-0.67, source_y + 0.33), z, ink)
    _stroke("Positive cross", (-0.89, source_y + 0.11), (-0.89, source_y + 0.55), z, ink)
    _stroke("Negative dash", (0.67, source_y + 0.33), (1.11, source_y + 0.33), z, ink)

    switches = []
    for y in (kitchen, bed):
        _lamp(d, y, z, ink, paper)
        _stroke("From battery to lamp", (-rail, y), (bulb - radius, y), z, ink)
        before = _stroke("From lamp to switch", (bulb + radius, y), (a, y), z, ink)
        after = _stroke("From switch to return rail", (b, y), (rail, y), z, ink)
        tile = box("Switch card", (x, y, board_top + tile_height / 2), (size, size, tile_height), amber, 0.017)
        mark = _stroke("Switch line", (a, y), (b, y), board_top + tile_height + 0.007, ink)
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
