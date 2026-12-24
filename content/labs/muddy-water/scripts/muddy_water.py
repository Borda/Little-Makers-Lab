"""Model two filter assemblies and a matching unfiltered sample cup.

Purpose: Check the fitted funnels, clear cups and equal-depth inspection positions for the visibility comparison.
Scope: Revolved meshes describe hollow clear cups, two funnel liners, matching marked water levels, a sheet with crosses and a tray.
    The static scene locates the components before observations are scored and makes no performance prediction.
Usage: Run make model muddy-water or make render muddy-water from the repository root.
Outputs: Populate the studio with cups, funnels, liners, cross targets, tray and lighting.
Failure: The Blender build stops if a stem reaches a cup base or the openings cannot support the funnels.
Used by: The local studio workflow for the muddy-water lab's opening views.
"""

from itertools import pairwise
from math import cos, isclose, pi, sin

import bpy
from studio import box, dimensions, light, material


def _lathe(name: str, x: float, rings: list[tuple], finish: bpy.types.Material, close: bool = True) -> None:
    """Build a hollow vessel by connecting successive cylindrical rings."""
    n = 64
    points = [(r * cos(2 * pi * j / n), r * sin(2 * pi * j / n), z) for r, z in rings for j in range(n)]
    faces: list[tuple[int, ...]] = [
        (k + j, k + (j + 1) % n, k + (j + 1) % n + n, k + j + n) for k in range(0, len(points) - n, n) for j in range(n)
    ]
    if close:
        faces.extend([tuple(reversed(range(n))), tuple(range(len(points) - n, len(points)))])
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.location.x = x
    obj.data.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = len(face.vertices) == 4


def _funnels(d: dict, cup_rim: float, plastic: bpy.types.Material, liners: list[bpy.types.Material]) -> float:
    """Seat the outer cone on the cup rim and locate the liner inside it."""
    radius, throat = d["funnel_radius"], d["funnel_throat_radius"]
    length, stem = d["cone_height"], d["stem_length"]
    wall = d["cup_wall"]
    h = d["cup_height"]
    seat_height = length * (cup_rim - throat) / (radius - throat)
    taper_start = h - seat_height
    tip = taper_start - stem
    if not 0 < wall < throat < cup_rim < radius or tip <= wall:
        raise ValueError("The funnel must straddle the cup rim and clear the bottom")
    contact = throat + (radius - throat) * (h - taper_start) / length
    if not isclose(contact, cup_rim, abs_tol=0.00001):
        raise ValueError("The cone does not contact the cup rim")
    rim = taper_start + length
    for x, finish in zip(d["cup_centres"][:2], liners):
        _lathe(
            "Funnel",
            x,
            [
                (throat, tip),
                (throat, taper_start),
                (radius, rim),
                (radius - wall, rim),
                (throat - wall, taper_start),
                (throat - wall, tip),
                (throat, tip),
            ],
            plastic,
            close=False,
        )
        _lathe(
            "Filter liner",
            x,
            [(0.01, taper_start + 0.3), (throat - wall, taper_start + 0.3), (radius - wall, rim + 0.12)],
            finish,
            close=False,
        )
    return tip


def assemble() -> None:
    """Place identical cups and confirm matching depths and safe clearances."""
    d = dimensions()
    h, outer, wall = d["cup_height"], d["cup_outer_radius"], d["cup_wall"]
    cup_radius = outer - wall
    level = d["mark_height"]
    dose_level = wall + d["dose_ml"] / (pi * (cup_radius - 0.09) ** 2)
    if not 0 < wall < level < dose_level < h - wall:
        raise ValueError("The common sample fill must lie inside the cup")
    xs = d["cup_centres"]
    if min(b - a for a, b in pairwise(xs)) <= 2 * d["funnel_radius"]:
        raise ValueError("Funnels need clearance from one another")
    clear = material("Clear rigid plastic", (0.87, 0.94, 0.95), (9, 9, 9), 0.0005, 0.10)
    clear.node_tree.nodes.get("Principled BSDF").inputs["Alpha"].default_value = 0.12
    funnel = material("Teal plastic", (0.025, 0.47, 0.42), (10, 10, 10), 0.004, 0.36)
    paper = material("Coffee paper", (0.82, 0.63, 0.38), (21, 21, 21), 0.012)
    cotton = material("Blue cotton", (0.42, 0.60, 0.82), (35, 40, 4), 0.014)
    ink = material("Black target", (0.024, 0.02, 0.018), (15, 15, 15), 0)
    suspension = material("Unscored water samples", (0.36, 0.16, 0.05), (0.5, 0.5, 0.5), 0.0005, 0.18)
    mark = material("Red pen mark", (0.72, 0.05, 0.03), (15, 15, 15), 0)
    sheet = material("Target paper", (0.94, 0.91, 0.80), (20, 20, 20), 0.003)
    tray_finish = material("Slate tray", (0.14, 0.25, 0.42), (9, 9, 9), 0.006)
    tw, td = d["tray"]
    box("Tray", (0, 0, -0.4), (tw, td, 0.7), tray_finish, 0.24)
    if max(map(abs, xs)) + d["funnel_radius"] >= tw / 2 or d["funnel_radius"] >= td / 2:
        raise ValueError("The whole assembly must fit above the tray")
    sw, sd = d["sheet"]
    line = d["cross_length"]
    if sw >= tw or sd >= td or max(map(abs, xs)) + line / 2 >= sw / 2:
        raise ValueError("The sheet must lie on the tray and hold all three crosses")
    box("Target sheet", (0, 0, -0.027), (sw, sd, 0.042), sheet, 0.005)
    for x in xs:
        box("Cross horizontal", (x, 0, -0.004), (line, 0.38, 0.004), ink, 0)
        box("Cross vertical", (x, 0, -0.004), (0.38, line, 0.004), ink, 0)
        box("Level mark", (x, -outer + 0.12, level), (1.3, 0.08, 0.14), mark, 0)
        _lathe(
            "Clear cup",
            x,
            [(outer - 0.2, 0), (outer, h), (cup_radius, h), (cup_radius - 0.2, wall)],
            clear,
        )
        _lathe(
            "Sample",
            x,
            [(cup_radius - 0.21, wall), (cup_radius - 0.19, level)],
            suspension,
        )
    tip = _funnels(d, cup_radius, funnel, [paper, cotton])
    if tip <= dose_level:
        raise ValueError("The funnel stem must stay above a full dose")
    top = material("Pale warm worktop", (0.68, 0.64, 0.54), (12, 9, 10), 0.005)
    box("Table", (0, 0, -1.75), (160, 140, 2), top, 0.12)
    light((-17, -16, 29), (0, 0, 5), 11000, 21)
    light((21, 7, 26), (0, 0, 4), 5400, 20)
    print(f"Two funnels seat on {2 * cup_radius:g} cm openings, stem tips {tip:.2f} cm above the tray")
    print(f"Three matching cup meshes and marks {level:g} cm above the tray, full dose at {dose_level:.2f} cm")
