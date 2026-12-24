"""Show a brush and a cotton bud beside three rows of paper flowers used to model pollen transfer.

Purpose: Illustrate three rows of eight equal flowers with fresh yellow paint in the first flower of the first row.
    Also measure the optional cut-out flower that is pushed into the cup of an egg carton.
Scope: Build the paper, drawn flowers, paint drops, brush and cotton bud using illustrative sizes in centimetres.
    The scene shows the setup before a trial and leaves the receiving centres blank.
    The egg-carton flower is checked for the narrowest and widest assumed cup and hidden from the render.
Usage: Run make model flower-pollination or make lab flower-pollination from the repository root.
Outputs: Add the parts and tabletop to the shared studio and report the flower, tool and cup clearances.
Failure: Raise ValueError if the flowers touch, a flower falls outside the sheet or a tool misses the centre in width.
    Raise ValueError if the cut-out flower does not fit the cup or a fingertip cannot reach its centre.
Used by: tools/studio.py when it saves the Blender scene and renders the opening.
"""

from itertools import pairwise
from math import atan2, cos, pi, sin

import bpy
from geometry import flat_disc, mesh_bounds, mesh_object
from studio import box, dimensions, light, material

#: Smallest space between neighbouring flowers so that a tap on one cannot mark the next.
MIN_FLOWER_GAP = 0.4


def _bloom(name: str, centre: tuple, radius: float, surface: bpy.types.Material) -> bpy.types.Object:
    """Draw one flower with five round petals as a single flat outline.

    Args:
        name: Blender object name.
        centre: Centre of the flower in centimetres.
        radius: Distance from the centre to a petal tip.
        surface: Material for the outline.

    Returns:
        The flat flower.

    Examples:
        >>> _bloom("Flower", (0, 0, 0.05), 1.5, violet)  # doctest: +SKIP
    """
    x, y, z = centre
    points = [centre]
    for index in range(200):
        angle = 2 * pi * index / 200
        reach = radius * (0.5 + 0.5 * abs(cos(2.5 * (angle - pi / 2))) ** 0.45)
        points.append((x + reach * cos(angle), y + reach * sin(angle), z))
    # A fan from the centre keeps the notches between the petals clean.
    faces = [(0, 1 + index, 1 + (index + 1) % 200) for index in range(200)]
    return mesh_object(name, points, faces, surface)


def _check_cup(d: dict, rim: float, surface: bpy.types.Material) -> None:
    """Push a cut-out flower into one egg-carton cup, measure it and hide it from the render.

    Args:
        d: Lab dimensions in centimetres.
        rim: Outer rim diameter of the cup.
        surface: Material for the paper.

    Raises:
        ValueError: If the flat middle is wider than the cup bottom, a petal rises above the rim
            or the opening between the petals is narrower than a fingertip.

    Examples:
        >>> _check_cup(d, 4.4, paper)  # doctest: +SKIP
    """
    core, span = d["cutout_core"] / 2, d["cutout_flower"] / 2
    slope = atan2(d["cup_depth"], rim / 2 - d["cup_wall"] - d["cup_bottom"] / 2)
    vertices, faces = [(0.0, 0.0, 0.0)], []
    for index in range(5):
        angle = 2 * pi * index / 5
        for turn, reach in ((-pi / 5, core), (-0.35, span), (0.35, span), (pi / 5, core)):
            out = core + (reach - core) * cos(slope)
            vertices.append((out * cos(angle + turn), out * sin(angle + turn), max(0.0, (reach - core) * sin(slope))))
        first = 1 + 4 * index
        faces += [(0, first, first + 3), (first, first + 1, first + 2, first + 3)]
    flower = mesh_object(f"Cut-out flower in a {rim} cm cup", vertices, faces, surface)
    bpy.context.view_layer.update()
    height = mesh_bounds(flower)[2][1]
    flower.hide_render = True
    flower.hide_set(True)
    print(
        f"Egg-carton cup {rim} cm: flat middle {2 * core:.2f} cm on a {d['cup_bottom']:.2f} cm bottom, "
        f"petal tips {height:.2f} cm up in a {d['cup_depth']:.2f} cm deep cup"
    )
    if 2 * core > d["cup_bottom"]:
        raise ValueError("The middle of the flower must lie flat on the cup bottom")
    if height > d["cup_depth"]:
        raise ValueError("The petals must stay inside the cup")
    if d["fingertip"] >= 2 * core:
        raise ValueError("A fingertip must reach the centre between the petals")


def _tools(d: dict, table_y: float) -> None:
    """Lay the brush and the cotton bud beside the sheet.

    Args:
        d: Lab dimensions in centimetres.
        table_y: Position of the lower ends of both tools.

    Raises:
        ValueError: If a tip is wider than a flower centre.

    Examples:
        >>> _tools(d, -7.5)  # doctest: +SKIP
    """
    wood = material("Ochre wood", (0.73, 0.33, 0.064), (8, 3, 8), 0.009)
    metal = material("Brushed aluminium", (0.53, 0.6, 0.65), (16, 7, 9), 0.004)
    bristle = material("Teal bristles", (0.01, 0.2, 0.18), (8, 18, 19), 0.015)
    stick = material("Blue bud stick", (0.16, 0.42, 0.72), (8, 8, 8), 0.004)
    cotton = material("Cotton wool", (0.93, 0.93, 0.92), (40, 40, 40), 0.03)
    x, width = d["brush_x"], d["brush_tip"]
    tip = box("Brush tip", (x, table_y + 0.9, 0.35), (width, 1.8, 0.5), bristle, 0.24)
    box("Ferrule", (x, table_y + 2.5, 0.37), (0.8, 1.6, 0.62), metal, 0.17)
    box("Paintbrush handle", (x, table_y + 8.9, 0.37), (0.65, 11.4, 0.62), wood, 0.27)
    length, bud_width, bud_tip = d["cotton_bud"]
    x = d["bud_x"]
    box("Bud stick", (x, table_y + length / 2, 0.3), (0.24, length - bud_tip, 0.24), stick, 0.1)
    for end in (bud_tip / 2, length - bud_tip / 2):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=1, location=(x, table_y + end, 0.3))
        ball = bpy.context.object
        ball.name = f"Bud tip at {end:g}"
        ball.scale = (bud_width / 2, bud_tip / 2, bud_width / 2)
        ball.data.materials.append(cotton)
    bpy.context.view_layer.update()
    left, right = mesh_bounds(tip)[0]
    centre = 2 * d["centre_radius"]
    print(f"Tips on a {centre:.2f} cm centre: brush {right - left:.2f} cm, cotton bud {bud_width:.2f} cm")
    if max(right - left, bud_width) > centre:
        raise ValueError("Each tool must fit on a flower centre")


def assemble() -> None:
    """Stage three rows of equal flowers and measure their gaps and margins."""
    d = dimensions()
    width, length, depth = d["paper"]
    pitch, radius, centre_radius = d["flower_pitch"], d["flower_radius"], d["centre_radius"]
    shift = d["paper_x"]
    columns = [shift + (index - (d["flowers"] - 1) / 2) * pitch for index in range(d["flowers"])]
    table = material("Pale blue worktop", (0.1, 0.24, 0.31), (3, 4, 5), 0.013)
    paper = material("White drawing paper", (0.95, 0.94, 0.9), (16, 16, 16), 0.007)
    violet = material("Violet pencil", (0.1, 0.03, 0.22), (28, 28, 28), 0.008)
    lilac = material("Lilac petals", (0.42, 0.2, 0.68), (20, 20, 20), 0.006)
    yellow = material("Golden yellow paint", (0.95, 0.42, 0.005), (12, 12, 12), 0.007, 0.31)
    box("Table", (0, 0, -1), (90, 70, 2), table, 0)
    box("Drawing paper", (shift, 0, depth / 2), (width, length, depth), paper, 0)

    for row in d["row_centres"]:
        spans = []
        for column, x in enumerate(columns, start=1):
            bloom = _bloom(f"Flower {column} at {row:g}", (x, row, depth + 0.02), radius, violet)
            _bloom(f"Petals {column} at {row:g}", (x, row, depth + 0.045), radius - 0.1, lilac)
            flat_disc(f"Ring {column} at {row:g}", (x, row, depth + 0.065), centre_radius + 0.07, 0.02, violet)
            flat_disc(f"Centre {column} at {row:g}", (x, row, depth + 0.09), centre_radius, 0.02, paper)
            bpy.context.view_layer.update()
            spans.append(mesh_bounds(bloom))
        if row == d["row_centres"][0]:
            flat_disc(f"Paint at {row:g}", (columns[0], row, depth + 0.14), d["drop"] / 2, 0.09, yellow)
        gap = min(right[0][0] - left[0][1] for left, right in pairwise(spans))
        side = min(spans[0][0][0] - shift + width / 2, shift + width / 2 - spans[-1][0][1])
        edge = min(length / 2 - max(s[1][1] for s in spans), length / 2 + min(s[1][0] for s in spans))
        print(
            f"Row {row:g}: {len(spans)} flowers, span {spans[0][0][1] - spans[0][0][0]:.2f} cm, gap {gap:.2f} cm, "
            f"side margin {side:.2f} cm, edge margin {edge:.2f} cm"
        )
        if gap < MIN_FLOWER_GAP or min(side, edge) <= 0:
            raise ValueError("The flowers must stay apart and inside the sheet")
    if d["drop"] >= 2 * centre_radius:
        raise ValueError("The paint drop must fit inside the first centre")

    _tools(d, -length / 2 + 2.5)
    for rim in d["cup_rims"]:
        _check_cup(d, rim, paper)
    light((-20, -14, 29), (0, 0, 0), 7500, 9)
    light((14, 9, 26), (0, 0, 0), 5000, 12)
