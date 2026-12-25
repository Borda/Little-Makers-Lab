"""Build the card house front with two switches turning on split pins.

Purpose: Give the drawn circuit the same two branches, lamps and switches as the printed diagram.
Scope: Read centimetres from the studio geometry input, then measure the finished house, each switch, its ink line and
    its split pin. The house lies on a tabletop. Each switch can bridge its branch or turn clear of it.
Usage: Run make model model-lighting or make render model-lighting at the repository root.
Outputs: Log the branch gaps in three poses and give the studio the scene with both paths joined.
Failure: Raise ValueError for a part that leaves its floor, a missed connection or an incorrect opening.
Used by: The studio for the illustrated lab image and chapter artwork.
"""

from itertools import pairwise
from math import hypot, isclose, pi

import bpy
from geometry import mesh_bounds, mesh_object, plan_stroke
from studio import box, dimensions, light, material


def _prism(name, points, low, high, finish):
    """Raise a flat outline to a sheet of the given thickness."""
    count = len(points)
    vertices = [(x, y, z) for z in (low, high) for x, y in points]
    sides = [(i, (i + 1) % count, count + (i + 1) % count, count + i) for i in range(count)]
    return mesh_object(name, vertices, [tuple(reversed(range(count))), tuple(range(count, 2 * count)), *sides], finish)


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


def _pin(d, y, top, metal):
    """Set the round head on the switch and spread both legs flat below the board."""
    x, leg = d["switch_x"], d["pin_leg_thickness"]
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=d["pin_head"] / 2, location=(x, y, top))
    head = bpy.context.object
    head.name = "Split pin head"
    head.scale.z = 0.4
    head.data.materials.append(metal)
    for face in head.data.polygons:
        face.use_smooth = True
    legs = box("Split pin legs", (x, y, -leg / 2), (2 * d["pin_leg"], 0.35, leg), metal, 0)
    return head, legs


def _room_marks(d, z, pencil):
    """Draw a cooker and a bed that sit clear of the paths and match the printed house."""
    bed, kitchen = -d["board_depth"] / 2 + d["floor_height"], -d["board_depth"] / 2 + 2 * d["floor_height"]
    marks = {
        "Cooker": [(4.2, 0.2), (4.2, 1.2), (6.5, 1.2), (6.5, 0.2)],
        "Oven door": [(4.6, 0.7), (6.1, 0.7)],
        "Pot": [(4.8, 1.2), (4.8, 1.7), (5.8, 1.7), (5.8, 1.2)],
    }
    beds = {
        "Bed head": [(4.1, 0.2), (4.1, 1.5)],
        "Bed": [(4.1, 0.7), (6.6, 0.7), (6.6, 0.2)],
        "Pillow": [(4.4, 0.7), (4.4, 1.1), (5.1, 1.1), (5.1, 0.7)],
    }
    for floor, group in ((kitchen, marks), (bed, beds)):
        for name, points in group.items():
            for start, end in pairwise(points):
                plan_stroke(name, (start[0], floor + start[1]), (end[0], floor + end[1]), z, pencil, 0.1)


def _circuit(d, rows, cellar, z, ink, paper):
    """Draw the battery, the common rails and both branches up to the edges of the switches."""
    x, half, tall, rail = d["switch_x"], d["battery_width"] / 2, d["battery_height"] / 2, d["rail_x"]
    a, b = x - d["tile_size"] / 2, x + d["tile_size"] / 2
    low, high = cellar - tall, cellar + tall
    case = [(-half, low), (-half, high), (half, high), (half, low), (-half, low)]
    nub = [(-half, cellar - 0.3), (-half - 0.3, cellar - 0.3), (-half - 0.3, cellar + 0.3), (-half, cellar + 0.3)]
    for start, end in [*pairwise(case), *pairwise(nub)]:
        plan_stroke("Battery outline", start, end, z, ink)
    plan_stroke("Positive dash", (-1.6, cellar), (-0.8, cellar), z, ink)
    plan_stroke("Positive cross", (-1.2, cellar - 0.4), (-1.2, cellar + 0.4), z, ink)
    plan_stroke("Negative dash", (0.8, cellar), (1.6, cellar), z, ink)
    plan_stroke("Common supply rail", (-rail, cellar), (-rail, max(rows)), z, ink)
    plan_stroke("Common return rail", (rail, cellar), (rail, max(rows)), z, ink)
    plan_stroke("Battery positive lead", (-rail, cellar), (-half - 0.3, cellar), z, ink)
    plan_stroke("Battery negative lead", (half, cellar), (rail, cellar), z, ink)
    ends = []
    for y in rows:
        _lamp(d, y, z, ink, paper)
        plan_stroke("From battery to lamp", (-rail, y), (d["lamp_x"] - d["lamp_radius"], y), z, ink)
        before = plan_stroke("From lamp to switch", (d["lamp_x"] + d["lamp_radius"], y), (a, y), z, ink)
        ends.append((before, plan_stroke("From switch to return rail", (b, y), (rail, y), z, ink)))
    return ends


def _check_layout(d, rows, cellar, eave):
    """Check the drawn plan before any part is measured."""
    size, side, x = d["tile_size"], d["board_width"] / 2, d["switch_x"]
    lamp, radius, rail = d["lamp_x"], d["lamp_radius"], d["rail_x"]
    half, bottom = d["battery_width"] / 2, -d["board_depth"] / 2
    order = [-side, -rail, lamp - radius, lamp + radius, x - size / 2, x + size / 2, rail, side]
    if any(a >= b for a, b in pairwise(order)):
        raise ValueError("Fit both lamps, switches and branch ends on the house")
    if size >= d["floor_height"] or max(rows) + size / 2 >= eave:
        raise ValueError("Keep each switch at rest inside its own floor")
    if hypot(size, size) / 2 >= min(rail - x - size / 2, rows[0] - rows[1]):
        raise ValueError("Let the corners of a turning switch clear the other parts")
    if cellar - size / 2 <= bottom or half + size >= rail:
        raise ValueError("Leave room in the cellar for a main switch beside the battery")
    if 2 * d["pin_leg"] >= size or d["pin_head"] >= size / 2:
        raise ValueError("Keep the pin head and legs inside the switch, clear of the path ends")


def _check_poses(d, switches, top):
    """Turn each switch by a quarter turn and measure what is left uncovered on its branch."""
    size = d["tile_size"]
    for trial, rotations in [("A", (0, 0)), ("B", (pi / 2, 0)), ("C", (0, pi / 2))]:
        gaps = []
        for (tile, mark, before, after), turn in zip(switches, rotations, strict=True):
            tile.rotation_euler.z = mark.rotation_euler.z = turn
            bpy.context.view_layer.update()
            tile_x, _, tile_z = mesh_bounds(tile)
            left, right = mesh_bounds(before)[0][1], mesh_bounds(after)[0][0]
            line = mesh_bounds(mark)[0]
            gap = line[0] - left + right - line[1]
            if any(not isclose(a, b, abs_tol=0.00002) for a, b in zip(tile_x, (left, right), strict=True)):
                raise ValueError("Align each switch edge to the branch opening")
            if not isclose(tile_z[0], top, abs_tol=0.00002):
                raise ValueError("Rest both switches on the paper")
            if not isclose(gap, size - (0.11 if turn else size), abs_tol=0.00002):
                raise ValueError("Match or isolate each ink path at the switch")
            gaps.append(f"{gap:.2f}")
        print(f"{trial} uncovered branch widths, kitchen/bedroom: {' / '.join(gaps)} cm")
    for tile, mark, _, _ in switches:
        tile.rotation_euler.z = mark.rotation_euler.z = 0


def assemble() -> None:
    """Verify alignment at both branch gaps while turning each switch independently."""
    d = dimensions()
    paper = material("Ivory paper", (0.92, 0.84, 0.65), (12, 12, 12), 0.009)
    card = material("Kraft corrugated cardboard", (0.55, 0.34, 0.17), (14, 14, 14), 0.01)
    amber = material("Ochre switch card", (0.91, 0.49, 0.07), (16, 16, 16), 0.011)
    blue = material("Blue tabletop", (0.15, 0.30, 0.39), (10, 10, 10), 0.007)
    ink = material("Blue-black ink", (0.025, 0.052, 0.075), (19, 19, 19), 0.002)
    pencil = material("Terracotta pencil", (0.53, 0.14, 0.087), (16, 16, 16), 0.006)
    metal = material("Brass split pin", (0.80, 0.55, 0.17), (160, 160, 100), 0.004)
    washes = [
        material("Cellar paper wash", (0.62, 0.66, 0.70), (13, 13, 13), 0.009),
        material("Bedroom paper wash", (0.40, 0.69, 0.60), (13, 13, 13), 0.009),
        material("Kitchen paper wash", (0.83, 0.55, 0.31), (13, 13, 13), 0.009),
    ]
    roof = material("Roof paper wash", (0.76, 0.36, 0.25), (13, 13, 13), 0.009)

    side, bottom, floor = d["board_width"] / 2, -d["board_depth"] / 2, d["floor_height"]
    lines = [bottom + i * floor for i in range(1, 4)]
    eave, ridge, cut = lines[-1], d["board_depth"] / 2, d["roof_cut"]
    cellar, bed, kitchen = (bottom + (i + 0.5) * floor for i in range(3))
    rows = (kitchen, bed)
    _check_layout(d, rows, cellar, eave)

    outline = [(-side, bottom), (side, bottom), (side, eave), (side - cut, ridge), (cut - side, ridge), (-side, eave)]
    thick, sheet = d["board_thickness"], d["sheet_thickness"]
    board = _prism("House board", outline, 0, thick, card)
    front = _prism("House sheet", outline, thick, thick + sheet, paper)
    top = mesh_bounds(front)[2][1]
    if not isclose(mesh_bounds(board)[2][1], mesh_bounds(front)[2][0], abs_tol=0.00002):
        raise ValueError("Glue the sheet flat on the board")
    for y, wash in zip((cellar, bed, kitchen), washes, strict=True):
        box("Room colour", (0, y, top + 0.004), (2 * side, floor, 0.008), wash, 0)
    _prism("Roof colour", outline[2:], top, top + 0.008, roof)
    z = top + 0.014
    for y in lines:
        plan_stroke("Floor line", (-side, y), (side, y), z, pencil, 0.14)
    _room_marks(d, z, pencil)

    x, size, thin = d["switch_x"], d["tile_size"], d["tile_thickness"]
    switches, pins = [], []
    base = top + 0.02
    for y, (before, after) in zip(rows, _circuit(d, rows, cellar, z, ink, paper), strict=True):
        tile = box("Switch card", (x, y, base + thin / 2), (size, size, thin), amber, 0.012)
        mark = plan_stroke("Switch line", (x - size / 2, y), (x + size / 2, y), base + thin + 0.007, ink)
        switches.append((tile, mark, before, after))
        pins.append(_pin(d, y, base + thin, metal))
    _check_poses(d, switches, base)
    under = min(mesh_bounds(legs)[2][0] for _, legs in pins)
    print(
        f"House {2 * side:.1f} x {2 * ridge:.1f} cm, {thick + sheet:.2f} cm thick; pin legs {2 * d['pin_leg']:.1f} cm "
        f"across below a {size:.1f} cm switch; switch holes {x + side:.1f} cm from the left edge"
    )

    box("Table", (0, 0, under - 0.5), (150, 150, 1), blue, 0.1)
    light((-12, -9, 20), (0, 0, 0), 4300, 15)
    light((10, 8, 15), (0, 0, 0), 1700, 12)
