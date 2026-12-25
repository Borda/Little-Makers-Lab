"""Check the spacing in a two-cup syrup demonstration.

Purpose: Model the dry support, turning cup, guide card and syrup annulus for the opening illustration.
Scope: Dimensions are in centimetres. The rendered dots are static starting markers and the syrup is a geometric fill.
    The model does not establish fluid trajectories or whether the dyes will trace reversibly.
Usage: Run make model colours-in-syrup or make lab colours-in-syrup at the repository root.
Outputs: Add the cups, card, tapes, ballast, spacer, strip and syrup to the studio and report the clearances and syrup level.
Failure: Raise ValueError if the fit prevents rotation, flotation outweighs the ballast or the pipette tip cannot pass.
Used by: The illustrated standalone lab, chapter and book through tools/studio.py.
"""

from math import cos, pi, radians, sin

import bpy
from geometry import cardboard_ring, check_length, flat_disc, mesh_extent, mesh_object, plan_stroke
from liquids import clear_wall, liquid
from studio import box, dimensions, light, material

WINDOW_ANGLE = -135
SYRUP_DENSITY = 1.42


def syrup_level(d: dict) -> float:
    """Return the height the poured syrup reaches once the narrow cup stands on its cap."""
    outer, inner = d["outer_inside_radius"], d["inner_outside_radius"]
    wall, spacer = d["wall"], d["spacer_height"]
    poured = pi * outer**2 * (d["pour_line"] - wall)
    return (poured - pi * inner**2 * spacer + pi * outer**2 * wall) / (pi * (outer**2 - inner**2))


def guide_card(d: dict, hole: float, bottom: float, finish) -> None:
    """Build the square card with a round hole and a pipette window on one diagonal."""
    half, reach, side = d["card_side"] / 2, hole + d["window_depth"], d["window_width"] / 2
    loops: list[list] = [[], []]
    steps = 720
    for i in range(steps):
        a = 2 * pi * i / steps
        offset = (a - radians(WINDOW_ANGLE) + pi) % (2 * pi) - pi
        r = hole
        if abs(offset) < pi / 2:
            r = max(hole, min(reach / cos(offset), side / max(abs(sin(offset)), 1e-6)))
        edge = half / max(abs(cos(a)), abs(sin(a)))
        loops[0].append((r * cos(a), r * sin(a)))
        loops[1].append((edge * cos(a), edge * sin(a)))
    top = bottom + d["card_thickness"]
    vertices = [(x, y, z) for z in (bottom, top) for loop in loops for x, y in loop]
    faces = []
    for i in range(steps):
        j, n = (i + 1) % steps, steps
        faces += [(2 * n + i, 3 * n + i, 3 * n + j, 2 * n + j), (i, j, n + j, n + i)]
        faces += [(i, 2 * n + i, 2 * n + j, j), (n + i, n + j, 3 * n + j, 3 * n + i)]
    mesh_object("Guide card", vertices, faces, finish)


def curved_patch(name: str, radius: float, start: float, end: float, low: float, high: float, finish) -> None:
    """Lay a thin strip between two angles on the outside of the wider cup."""
    n = 24
    points = [radians(start + (end - start) * i / n) for i in range(n + 1)]
    vertices = [(radius * cos(a), radius * sin(a), z) for z in (low, high) for a in points]
    mesh_object(name, vertices, [(i, i + 1, n + 2 + i, n + 1 + i) for i in range(n)], finish)


def folded_tape(name: str, radius: float, angle: float, fold: float, end: float, finish) -> None:
    """Stick a tape 1.3 cm wide to the wider cup from one height to a fold and lay its other half flat outwards."""
    n, half, reach = 12, 9, 1.8
    out = (reach * cos(radians(angle)), reach * sin(radians(angle)))
    points = [radians(angle - half + 2 * half * i / n) for i in range(n + 1)]
    wall = [(radius * cos(a), radius * sin(a)) for a in points]
    vertices = [(x, y, z) for z in (end, fold) for x, y in wall]
    vertices += [(x + out[0], y + out[1], fold) for x, y in wall]
    row = n + 1
    faces = [(k + i, k + i + 1, k + row + i + 1, k + row + i) for k in (0, row) for i in range(n)]
    mesh_object(name, vertices, faces, finish)


def assemble() -> None:
    """Check fit and assemble the initial state of the two-cup comparison."""
    d = dimensions()
    outer, inner, wall = d["outer_inside_radius"], d["inner_outside_radius"], d["wall"]
    outer_h, inner_h = d["outer_height"], d["inner_height"]
    spacer, fill = d["spacer_height"], d["fill_height"]
    play = d["card_clearance"]
    gap, hole = outer - inner, inner + play
    if gap - play <= 2 * d["pipette_radius"] or play <= 0:
        raise ValueError("The card must hold the inner cup clear of the wall and leave room for the pipette")
    if not wall < spacer < fill < outer_h < spacer + inner_h:
        raise ValueError("The spacer must fit below the syrup and the inner cup must project above the outer rim")
    if hole + d["window_depth"] <= outer + wall or outer + wall >= d["card_side"] / 2:
        raise ValueError("The window must open over the whole gap and the card must span the outside rim")
    level = syrup_level(d)
    if abs(level - fill) > 0.15:
        raise ValueError(f"The pour line gives a level of {level:.2f} cm instead of {fill} cm")
    ballast = pi * (inner - wall) ** 2 * d["ballast_depth"]
    lift = pi * inner**2 * (fill - spacer) * SYRUP_DENSITY
    if ballast <= lift:
        raise ValueError("The water must weigh more than the displaced syrup")
    plastic = material("Clear cups", (0.9, 0.96, 0.98), (1, 1, 1), 0, 0.18)
    clear_wall(plastic)
    syrup = material("Clear glucose syrup", (0.97, 0.87, 0.53), (1, 1, 1), 0, 0.11)
    liquid(syrup, tint=(0.96, 0.80, 0.36), index=1.44, ripple=0.005, transmission=0.45)
    card = material("Thin card", (0.85, 0.70, 0.45), (20, 20, 20), 0.01)
    water = material("Clear ballast water", (0.82, 0.92, 0.98), (1, 1, 1), 0, 0.12)
    liquid(water, ripple=0.004)
    cap = material("Red plastic cap", (0.71, 0.13, 0.08), (20, 20, 20), 0.01)
    tray = material("Teal plastic tray", (0.20, 0.55, 0.52), (10, 10, 10), 0.01)
    paper = material("White paper", (0.96, 0.96, 0.93), (10, 10, 10), 0)
    ink = material("Dark marker", (0.08, 0.13, 0.17), (8, 8, 8), 0)
    tape = material("Yellow paper tape", (0.95, 0.75, 0.22), (10, 10, 10), 0)
    left = cardboard_ring("Wider cup wall", (0, 0, 0), outer + wall, wall, outer_h, plastic)
    right = cardboard_ring("Turning inner wall", (0, 0, spacer), inner, wall, inner_h, plastic)
    under = flat_disc("Wider cup base", (0, 0, wall / 2), outer, wall, plastic)
    flat_disc("Inner cup base", (0, 0, spacer + wall / 2), inner - wall, wall, plastic)
    depth = d["ballast_depth"]
    flat_disc("Clear water ballast", (0, 0, spacer + wall + depth / 2), inner - wall - 0.01, depth, water)
    flat_disc("Supporting bottle cap", (0, 0, (wall + spacer) / 2), d["spacer_radius"], spacer - wall, cap)
    cardboard_ring("Syrup in the side gap", (0, 0, wall), outer - 0.006, gap - 0.012, fill - wall, syrup)
    cardboard_ring(
        "Syrup under the narrow cup", (0, 0, wall), inner + 0.002, inner - d["spacer_radius"], spacer - wall, syrup
    )
    guide_card(d, hole, outer_h, card)
    top = outer_h + d["card_thickness"]
    plan_stroke("Start mark", (0, -hole - 1.3), (0, -hole - 0.05), top, ink, 0.16)
    plan_stroke("Quarter-turn mark", (hole + 0.05, 0), (hole + 1.3, 0), top, ink, 0.16)
    box("Mark on the turning cup", (0, -inner - 0.01, spacer + inner_h - 0.6), (0.16, 0.03, 1.2), ink, 0)
    square = 180 / pi / (outer + wall)
    count = int(d["strip_squares"])
    first = WINDOW_ANGLE - 2 * square
    start = first - square / 2
    skin = outer + wall + 0.02
    curved_patch("Paper strip", skin, start, start + count * square, 0.02, d["strip_height"], paper)
    for name, order, color in (("Red square", 1, (0.86, 0.32, 0.36)), ("Blue square", 3, (0.30, 0.50, 0.86))):
        tint = material(name, color, (10, 10, 10), 0)
        a = start + order * square
        curved_patch(name, skin + 0.005, a, a + square, 0.02, d["strip_height"], tint)
    for i in range(count + 1):
        a = start + i * square
        curved_patch("Strip line", skin + 0.03, a - 0.55, a + 0.55, 0.02, d["strip_height"], ink)
    edge = d["strip_height"]
    curved_patch("Strip edge", skin + 0.03, start, start + count * square, edge - 0.07, edge, ink)
    near_wall = outer - d["pipette_radius"]
    red, blue = (0.71, 0.04, 0.10), (0.04, 0.25, 0.85)
    for squares, height, color in [(1, d["red_dot_height"], red), (3, d["blue_dot_height"], blue)]:
        a = radians(first + squares * square)
        dye = material("Syrup colour marker", color, (1, 1, 1), 0, 0.4)
        spot = (near_wall * cos(a), near_wall * sin(a), height)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=0.25, location=spot)
        bpy.ops.object.shade_smooth()
        bpy.context.object.name = "Starting dye dot"
        bpy.context.object.data.materials.append(dye)
        if abs(near_wall * sin(a - radians(WINDOW_ANGLE))) + d["pipette_radius"] > d["window_width"] / 2:
            raise ValueError("Both dots must lie below the window")
    box("Tray floor", (0, 0, -0.22), (26, 20, 0.44), tray, 0.05)
    for x in (-1, 1):
        box("Tray rim", (12.8 * x, 0, 0.2), (0.4, 20, 1.2), tray, 0.05)
        box("Tray rim", (0, 9.8 * x, 0.2), (26, 0.4, 1.2), tray, 0.05)
    # Both pairs sit at the sides, slightly towards the viewer, clear of the window and the paper strip.
    for angle in (-170, -26):
        folded_tape("Card tape", skin, angle, outer_h - 0.01, outer_h - 2.6, tape)
    for angle in (-180, -20):
        folded_tape("Tray tape", skin, angle, 0.02, 1.2, tape)
    check_length("Measured side gap", mesh_extent(left, 0)[1] - wall - mesh_extent(right, 0)[1], gap)
    check_length("Spacer height", mesh_extent(right, 2)[0] - mesh_extent(under, 2)[0], spacer)
    print(f"Syrup gap {gap:.2f} cm; minimum with card play {gap - play:.2f} cm.")
    print(f"Pour line {d['pour_line']:.2f} cm raises the syrup to {level:.2f} cm.")
    print(f"Water ballast {ballast:.0f} g; displaced syrup {lift:.0f} g.")
    light((10, -14, 21), (0, 0, 3), 2800, 10)
    light((-12, 8, 18), (0, 0, 3), 3500, 10)
