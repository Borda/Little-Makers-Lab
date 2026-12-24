"""Lay out one squared sheet with a pencil house and verify every possible start.

Purpose: Model the house whose segments the child walks with a finger and covers with beans.
Scope: Read centimetres from dimensions.yaml via the shared studio. Draw ten connected
    segments on one half of an A4 sheet, with a dot at the diagonal crossing, and lay ten
    beans on the free half. Further edge sets omit the base or the diagonals for the
    challenge and the easier start.
Usage: Run make model one-stroke-drawing or make render one-stroke-drawing.
Outputs: Add the sheet, beans, crayon and tabletop to the scene and print the
    ink margin, the free drawing space, the bean fit and the fewest beans left per start.
Failure: Raise ValueError when ink leaves its half of the sheet, a bean hides more than
    its own segment, the beans overlap or a start gives an unexpected number of beans.
Used by: The Blender studio for the lab and publication opening illustrations.
"""

from collections import Counter
from math import hypot, pi, radians

import bpy
from geometry import beveled_cylinder, check_length, flat_disc, mesh_bounds, plan_stroke
from studio import box, dimensions, light, material

Edges = tuple[tuple[int, int], ...]

EDGES: Edges = ((1, 2), (1, 3), (2, 4), (3, 4), (3, 5), (4, 5), (1, 6), (2, 6), (3, 6), (4, 6))
# Loose heap on the free half, as centre x, centre y and turn in degrees.
BEANS = (
    (5.2, 0.3, 20),
    (7.1, 0.9, -35),
    (9.0, 0.2, 70),
    (6.0, -1.4, 80),
    (8.0, -1.3, 10),
    (9.9, -1.6, -50),
    (7.0, -3.1, -15),
    (9.0, -3.3, 40),
    (6.3, 2.6, 55),
    (8.6, 2.4, -10),
)


def _fewest_left(start: int, unused: Edges) -> int:
    """Return the fewest segments left when a walk from one point can go no further."""
    left = [
        _fewest_left(b if start == a else a, unused[:index] + unused[index + 1 :])
        for index, (a, b) in enumerate(unused)
        if start in (a, b)
    ]
    return min(left, default=len(unused))


def _check_starts() -> None:
    """Compare the drawn network with the results that the card explains."""
    degrees = Counter(point for edge in EDGES for point in edge)
    if degrees != {1: 3, 2: 3, 3: 4, 4: 4, 5: 2, 6: 4}:
        raise ValueError(f"Unexpected junction counts {dict(degrees)}.")
    full = [_fewest_left(point, EDGES) for point in range(1, 7)]
    no_base = [_fewest_left(point, EDGES[1:]) for point in range(1, 7)]
    no_diagonals = [_fewest_left(point, EDGES[:6]) for point in range(1, 6)]
    if full != [0, 0, 1, 1, 1, 1] or any(no_base) or no_diagonals != [1, 1, 0, 0, 1]:
        raise ValueError(f"Unexpected beans left: {full}, {no_base}, {no_diagonals}.")
    print(f"Fewest beans left by start: {full}. No base: {no_base}. No diagonals: {no_diagonals}.")


def _house(d: dict, points: dict[int, tuple[float, float]], top: float) -> None:
    """Draw the ten segments and the crossing dot and keep them on one half of the sheet."""
    graphite = material("Graphite", (0.037, 0.051, 0.059), (13, 13, 13), 0.002)
    ink = [plan_stroke(f"Segment {a}–{b}", points[a], points[b], top, graphite, d["line_width"]) for a, b in EDGES]
    ink.append(flat_disc("Junction", (*points[6], top), d["junction_radius"], 0.012, graphite, sides=32))
    bounds = [mesh_bounds(mark) for mark in ink]
    left, right = min(b[0][0] for b in bounds), max(b[0][1] for b in bounds)
    low, high = min(b[1][0] for b in bounds), max(b[1][1] for b in bounds)
    margin = min(left + d["sheet_width"] / 2, low + d["sheet_height"] / 2, d["sheet_height"] / 2 - high)
    if margin <= 0 or right >= 0:
        raise ValueError(f"Keep the ink on one half of the sheet. Margin {margin:.3f}, right edge {right:.3f} cm.")
    check_length("House height", points[5][1] - points[1][1], d["square"] + d["roof_height"])
    print(
        f"Ink margin {margin:.2f} cm. Free half {d['sheet_width'] / 2:.2f} cm wide for a {right - left:.2f} cm house."
    )


def _beans(d: dict, points: dict[int, tuple[float, float]], top: float) -> None:
    """Lay the loose beans and check that each segment has room for one."""
    shortest = min(hypot(points[a][0] - points[b][0], points[a][1] - points[b][1]) for a, b in EDGES)
    if len(BEANS) != d["bean_count"] or d["bean_count"] != len(EDGES) or d["bean_length"] > shortest / 2:
        raise ValueError("Provide one bean per segment, shorter than half of the shortest segment.")
    gap = min(hypot(a[0] - b[0], a[1] - b[1]) for i, a in enumerate(BEANS) for b in BEANS[:i])
    if gap < d["bean_length"]:
        raise ValueError(f"Beans overlap at a centre distance of {gap:.2f} cm.")
    skin = material("Dry bean", (0.66, 0.43, 0.20), (3, 3, 3), 0.002)
    for index, (x, y, turn) in enumerate(BEANS, 1):
        bpy.ops.mesh.primitive_uv_sphere_add(
            segments=40, ring_count=20, radius=0.5, location=(x, y, top + d["bean_height"] / 2)
        )
        bean = bpy.context.object
        bean.name = f"Bean {index}"
        # Bend the ball into a kidney before giving it the measured length, width and height.
        for vertex in bean.data.vertices:
            vertex.co.y += 0.8 * vertex.co.x**2 - 0.1
        bean.scale = (d["bean_length"], d["bean_width"], d["bean_height"])
        bean.rotation_euler.z = radians(turn)
        bean.data.materials.append(skin)
        bpy.ops.object.shade_smooth()
    print(f"{len(BEANS)} beans {d['bean_length']:g} cm long on segments of at least {shortest:.2f} cm.")


def _crayon(d: dict) -> None:
    """Lay an orange wax crayon with a paper sleeve on the table beside the sheet."""
    radius, length, tip, sleeve = d["crayon_radius"], d["crayon_length"], d["crayon_tip"], d["crayon_sleeve"]
    x = d["sheet_width"] / 2 + 1.9
    wax = material("Orange wax crayon", (0.86, 0.24, 0.030), (2, 7, 7), 0.003)
    wrapper = material("Paper sleeve", (0.90, 0.47, 0.17), (12, 12, 12), 0.002)
    thickness = d["paper_thickness"]
    body = beveled_cylinder("Crayon", (x, tip / 2, radius), radius - thickness, length - tip, wax, horizontal=True)
    cover = beveled_cylinder("Crayon sleeve", (x, tip / 2, radius), radius, sleeve, wrapper, horizontal=True)
    body.rotation_euler.z = cover.rotation_euler.z = pi / 2
    bpy.ops.mesh.primitive_cone_add(
        vertices=48,
        radius1=radius * 0.3,
        radius2=radius * 0.8,
        depth=tip,
        location=(x, (tip - length) / 2, radius),
        rotation=(-pi / 2, 0, 0),
    )
    point = bpy.context.object
    point.name = "Crayon tip"
    point.data.materials.append(wax)
    check_length("Crayon body meets its tip", mesh_bounds(body)[1][0], mesh_bounds(point)[1][1])


def assemble() -> None:
    """Place the sheet with its house, the beans and the crayon on a pale table."""
    d = dimensions()
    width, height, thickness = d["sheet_width"], d["sheet_height"], d["paper_thickness"]
    side, half = d["square"], d["square"] / 2
    middle, bottom = -width / 4, -(side + d["roof_height"]) / 2
    points = {
        1: (middle - half, bottom),
        2: (middle + half, bottom),
        3: (middle - half, bottom + side),
        4: (middle + half, bottom + side),
        5: (middle, bottom + side + d["roof_height"]),
        6: (middle, bottom + half),
    }
    table = material("Light wooden tabletop", (0.55, 0.36, 0.19), (0.2, 8, 8), 0.011)
    box("Table", (0, 0, -1), (100, 100, 2), table, 0.15)
    paper = material("Paper fibres", (0.92, 0.91, 0.87), (14, 14, 14), 0.003)
    box("Squared sheet", (0, 0, thickness / 2), (width, height, thickness), paper, 0)
    pale = material("Printed grid", (0.50, 0.66, 0.76), (13, 13, 13), 0.001)
    grid = d["grid_spacing"]
    for index in range(1, int(width / grid) + 1):
        x = -width / 2 + index * grid
        plan_stroke(f"Column {index}", (x, -height / 2), (x, height / 2), thickness + 0.001, pale, 0.025)
    for index in range(1, int(height / grid)):
        y = -height / 2 + index * grid
        plan_stroke(f"Row {index}", (-width / 2, y), (width / 2, y), thickness + 0.001, pale, 0.025)
    _check_starts()
    _house(d, points, thickness + 0.012)
    _beans(d, points, thickness)
    _crayon(d)
    light((-16, 10, 25), (0, 0, 0), 6500, 14)
    light((17, -13, 20), (0, 0, 0), 2500, 18)
