"""Lay out six paper house cards and verify the junction and all possible starts.

Purpose: Model a repeatable comparison of one-stroke routes on identically marked cards.
Scope: Read centimetres from dimensions.yaml via the shared studio. Model each house as
    ten connected printed segments on its own card, with a clear dot at the diagonal
    crossing. Each start trial uses the same shape. A second edge set omits the base
    for the closed-route challenge.
Usage: Run make model one-stroke-drawing or make render one-stroke-drawing.
Outputs: Add the marked cards and tabletop to the scene and print the measured minimum
    margin, point degrees and route totals from all six starting points.
Failure: Raise ValueError when ink falls outside the paper, the crossing is misplaced,
    or the permitted starts differ from the expected outcomes.
Used by: The Blender studio for the lab and publication opening illustrations.
"""

from collections import Counter
from math import hypot, pi

import bpy
from geometry import beveled_cylinder, check_length, flat_disc, mesh_bounds, plan_stroke
from studio import box, dimensions, light, material

EDGES = ((1, 2), (1, 3), (2, 4), (3, 4), (3, 5), (4, 5), (1, 6), (2, 6), (3, 6), (4, 6))


def _count_routes(start: int, unused: tuple[tuple[int, int], ...]) -> int:
    """Count complete traces from one point, consuming a segment at each move."""
    if not unused:
        return 1
    return sum(
        _count_routes(b if start == a else a, unused[:index] + unused[index + 1 :])
        for index, (a, b) in enumerate(unused)
        if start in (a, b)
    )


def assemble() -> None:
    """Render a fresh foreground card and stack the five matching trials beside it."""
    d = dimensions()
    width, height, thickness = d["card_width"], d["card_height"], d["paper_thickness"]
    side, roof, line = d["square"], d["roof_height"], d["line_width"]
    half, bottom = side / 2, -(side + roof) / 2
    points = {
        1: (-half, bottom),
        2: (half, bottom),
        3: (-half, bottom + side),
        4: (half, bottom + side),
        5: (0, bottom + side + roof),
        6: (0, bottom + half),
    }
    for a, b in EDGES[6:]:
        x, y = points[a]
        check_length("Half-diagonal at junction", hypot(x - points[b][0], y - points[b][1]), hypot(half, half))

    canvas = material("Paper fibres", (0.91, 0.85, 0.71), (14, 14, 14), 0.003)
    graphite = material("Graphite", (0.037, 0.051, 0.059), (13, 13, 13), 0.002)
    table = material("Blue tabletop", (0.035, 0.14, 0.20), (0.2, 8, 8), 0.011)
    box("Table", (0, 0, -1), (100, 100, 2), table, 0.15)

    margin = min(width, height)
    for index in range(6):
        x, y = (-4.2 + 0.17 * index, -0.5 + 0.14 * index) if index < 5 else (2.7, 0)
        base = index * (thickness + 0.014) if index < 5 else 0
        card = box(f"Trial card {index + 1}", (x, y, base + thickness / 2), (width, height, thickness), canvas, 0)
        card_bounds = mesh_bounds(card)
        marked = {key: (x + px, y + py) for key, (px, py) in points.items()}
        ink_height = base + thickness + 0.006
        ink = [plan_stroke(f"Segment {a}–{b}", marked[a], marked[b], ink_height, graphite, line) for a, b in EDGES]
        ink.append(flat_disc("Junction", (*marked[6], ink_height), d["junction_radius"], 0.012, graphite, sides=32))
        for mark in ink:
            bounds = mesh_bounds(mark)
            margin = min(
                margin,
                *(bounds[axis][0] - card_bounds[axis][0] for axis in (0, 1)),
                *(card_bounds[axis][1] - bounds[axis][1] for axis in (0, 1)),
            )
            check_length("Ink touches paper", bounds[2][0], card_bounds[2][1])
    if margin <= 0:
        raise ValueError(f"Keep the ink on the card. Measured margin: {margin:.3f} cm.")

    degrees = Counter(point for edge in EDGES for point in edge)
    counts = [_count_routes(point, EDGES) for point in points]
    if degrees != {1: 3, 2: 3, 3: 4, 4: 4, 5: 2, 6: 4} or [i + 1 for i, count in enumerate(counts) if count] != [1, 2]:
        raise ValueError(f"Unexpected junction counts {dict(degrees)} or route counts {counts}.")
    closed_counts = [_count_routes(point, EDGES[1:]) for point in points]
    if not all(closed_counts):
        raise ValueError(f"The base-free house should support a closed route from each point: {closed_counts}.")
    print(f"Six {width:g} × {height:g} cm cards, minimum ink margin {margin:.3f} cm.")
    print(f"Route totals by start: {counts}. With no base segment: {closed_counts}.")
    # Place the sharpened pencil beside the free trial card to show its scale.
    radius, length, tip = d["pencil_radius"], d["pencil_length"], d["pencil_tip"]
    pencil_x = 7.9
    pigment = material("Terracotta pencil", (0.54, 0.095, 0.043), (1, 7, 7), 0.004)
    wood = material("Sharpened cedar", (0.70, 0.46, 0.22), (12, 1, 12), 0.003)
    body = beveled_cylinder(
        "Coloured pencil", (pencil_x, tip / 2, radius), radius, length - tip, pigment, horizontal=True
    )
    body.rotation_euler.z = pi / 2
    bpy.ops.mesh.primitive_cone_add(
        vertices=48,
        radius1=radius * 0.15,
        radius2=radius,
        depth=tip,
        location=(pencil_x, (tip - length) / 2, radius),
        rotation=(-pi / 2, 0, 0),
    )
    point = bpy.context.object
    point.name = "Sharpened tip"
    point.data.materials.append(wood)
    check_length("Pencil end meets sharpened tip", mesh_bounds(body)[1][0], mesh_bounds(point)[1][1])
    if mesh_bounds(body)[0][0] <= card_bounds[0][1]:
        raise ValueError("Keep the pencil clear of the active card.")
    light((-16, 10, 25), (0, 0, 0), 6500, 14)
    light((17, -13, 20), (0, 0, 0), 2500, 18)
