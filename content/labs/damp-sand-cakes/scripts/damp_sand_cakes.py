"""Stage dry sand, an upside-down cup and a jug of water in a baking tin.

Purpose: Check that the cup, the sand and both amounts of water give a dry, a damp and a soaked mix that fit the tin.
Scope: Geometry comes from the lab dimensions in centimetres. The damp and soaked mixes are compared with an estimated
    share of space between the grains. The model does not simulate water, cohesion or slumping.
Usage: Run make model damp-sand-cakes or make render damp-sand-cakes from the repository root.
Outputs: Add the tin, a heap of dry sand, the cup before its first lift, the jug and a lit tabletop to Blender.
Failure: Raise ValueError when a volume, contact or clearance would spoil the test or the safety rule.
Used by: The shared studio renderer that prepares the opening for the sand cake card.
"""

from math import cos, exp, pi, radians, sin, tan, tau
from random import Random

import bpy
from studio import box, dimensions, light, material


def _mesh(name: str, points: list, faces: list, finish: bpy.types.Material) -> bpy.types.Object:
    """Link a smooth mesh with one finish to the scene."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.update()
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = True
    return part


def _turned(name: str, profile: list, finish: bpy.types.Material) -> bpy.types.Object:
    """Revolve a profile of radius and height around the vertical axis."""
    n = 96
    points = [(r * cos(tau * j / n), r * sin(tau * j / n), z) for r, z in profile for j in range(n)]
    faces = [
        (k + j, k + (j + 1) % n, k + (j + 1) % n + n, k + j + n) for k in range(0, len(points) - n, n) for j in range(n)
    ]
    return _mesh(name, points, faces, finish)


def _heap(radius: float, height: float, finish: bpy.types.Material) -> bpy.types.Object:
    """Shape a cone with a blunt tip and an uneven, grainy surface."""
    rng = Random(9)
    rings, n = 60, 160
    waves = [(rng.randint(3, 13), rng.uniform(0, tau), rng.uniform(0.006, 0.016)) for _ in range(7)]
    points = []
    for i in range(rings + 1):
        t = i / rings
        for j in range(n):
            angle = tau * j / n
            sway = 1 + t * sum(a * sin(k * angle + p) for k, p, a in waves)
            z = height * (1 - t) - 0.05 * height * exp(-((t / 0.07) ** 2)) + rng.uniform(-0.025, 0.025) * (0 < t < 1)
            points.append((radius * t * sway * cos(angle), radius * t * sway * sin(angle), max(z, 0)))
    faces = [
        (i * n + j, (i + 1) * n + j, (i + 1) * n + (j + 1) % n, i * n + (j + 1) % n)
        for i in range(rings)
        for j in range(n)
    ]
    return _mesh("Sand heap", points, faces, finish)


def _check_mixes(d: dict) -> None:
    """Compare the water of each mix with the space between the grains."""
    sand = d["dry_cups"] * d["cup_volume"]
    pores = d["pore_share"] * sand
    damp = d["spoons"] * d["spoon_volume"]
    if not 0.2 * pores < damp < 0.6 * pores:
        raise ValueError("The spoons must leave plenty of air between the damp grains")
    if d["water"] < 1.5 * pores:
        raise ValueError("The whole jug must bring much more water than the grains can hold between them")
    if d["water"] > 0.85 * d["pore_share"] * (sand + d["later_cups"] * d["cup_volume"]):
        raise ValueError("The cups added in the challenge must take up the water again")
    if (d["dry_cups"] + d["later_cups"]) * d["cup_volume"] * d["sand_kg_per_litre"] / 1000 > d["sand_kg"]:
        raise ValueError("The listed sand must cover the test and the challenge")
    if sand + d["water"] > 0.5 * d["tray"][0] * d["tray"][1] * d["tray_rim"]:
        raise ValueError("The tin must hold the soaked sand with room to stir")
    print(f"Water in {sand} ml of sand: {damp} ml damp, {d['water']} ml soaked, {pores:.0f} ml between the grains")


def _check_places(d: dict) -> tuple[float, float]:
    """Check the cup and the clearances in the tin.

    Return the radius and height of the heap.
    """
    a, b, h = d["cup_rim_radius"] - d["cup_wall"], d["cup_base_radius"] - d["cup_wall"], d["cup_height"]
    volume = pi * h * (a * a + a * b + b * b) / 3
    if not d["cup_volume"] <= volume <= 1.2 * d["cup_volume"]:
        raise ValueError(f"The cup holds {volume:.0f} ml instead of {d['cup_volume']} ml")
    if a - b < 0.5:
        raise ValueError("The cup must widen towards the rim, so that a damp cake slides out")
    if 2 * d["cup_base_radius"] <= d["child_mouth"]:
        raise ValueError("The cup must be wider than a child's mouth")
    slope = radians(d["slope_degrees"])
    radius = (3 * (d["dry_cups"] - 1) * d["cup_volume"] / (pi * tan(slope))) ** (1 / 3)
    half = d["tray"][0] / 2
    if d["heap_x"] - 1.06 * radius < -half or d["heap_x"] + 1.06 * radius > d["cup_x"] - d["cup_rim_radius"] - 0.2:
        raise ValueError("The heap must fit between the end of the tin and the cup")
    if d["cup_x"] + d["cup_rim_radius"] + 1 > d["jug_x"] - d["jug_radius"] or d["jug_x"] + d["jug_radius"] + 3 > half:
        raise ValueError("The jug must stand clear of the cup and the end of the tin")
    if d["water"] / (pi * (d["jug_radius"] - 0.2) ** 2) > d["jug_height"] - 1.5:
        raise ValueError("The jug is too small for its water")
    print(f"Cup {volume:.0f} ml, {2 * d['cup_rim_radius']:g} cm across. Sand left in the tin: {2 * radius:.1f} cm wide")
    return radius, radius * tan(slope)


def _tin(d: dict) -> None:
    """Build the baking tin around a floor whose upper face lies at zero."""
    width, depth = d["tray"]
    rim, wall = d["tray_rim"], d["tray_wall"]
    teal = material("Pale turquoise enamel tin", (0.24, 0.58, 0.56), (7, 7, 7), 0.004, 0.4)
    box("Tin floor", (0, 0, -wall / 2), (width + 2 * wall, depth + 2 * wall, wall), teal, 0.15)
    high, middle = rim + wall, (rim - wall) / 2
    for side in (-1, 1):
        box("Short rim", (side * (width + wall) / 2, 0, middle), (wall, depth + 2 * wall, high), teal, 0.2)
        box("Long rim", (0, side * (depth + wall) / 2, middle), (width + 2 * wall, wall, high), teal, 0.2)


def _cup(d: dict) -> None:
    """Stand the cup upside down on its rim, as it is before the child lifts it."""
    blue = material("Blue smooth plastic cup", (0.05, 0.30, 0.68), (5, 5, 5), 0.001, 0.3, finish="plastic")
    a, b, h, w = d["cup_rim_radius"], d["cup_base_radius"], d["cup_height"], d["cup_wall"]
    lip = 0.2
    outline = [(a - w, 0), (a + lip, 0), (a + lip, 0.45), (a, 0.6), (b + 0.12, h - 0.12), (b, h), (0, h)]
    cup = _turned("Cup", outline, blue)
    cup.location.x = d["cup_x"]
    if abs(min(v.co.z for v in cup.data.vertices)) > 1e-6:
        raise ValueError("The rim of the cup must rest on the tin")


def _jug(d: dict) -> None:
    """Fill a pale jug with the whole measured water."""
    white = material("White plastic jug", (0.82, 0.84, 0.84), (5, 5, 5), 0.001, 0.3, finish="plastic")
    water = material("Water", (0.16, 0.50, 0.74), (3, 3, 3), 0.001, 0.08)
    r, h, x = d["jug_radius"], d["jug_height"], d["jug_x"]
    inner = r - 0.2
    level = 0.2 + d["water"] / (pi * inner**2)
    outline = [(0, 0), (r - 0.3, 0), (r, 0.3), (r, h - 0.1), (r - 0.1, h), (inner, h - 0.1), (inner, 0.2), (0, 0.2)]
    jug = _turned("Jug", outline, white)
    # Pull the front left of the rim outwards to form a spout.
    for v in jug.data.vertices:
        reach = max(0.0, -v.co.x / r) ** 14 * max(0.0, (v.co.z - 0.72 * h) / (0.28 * h))
        v.co.x -= 1.1 * reach
        v.co.z += 0.35 * reach
    jug.location.x = x
    _turned("Water in the jug", [(0, 0.2), (inner, 0.2), (inner, level), (0, level)], water).location.x = x
    bpy.ops.mesh.primitive_torus_add(
        major_radius=2.4, minor_radius=0.4, location=(x + r - 0.15, 0, 0.52 * h), rotation=(pi / 2, 0, 0)
    )
    handle = bpy.context.object
    handle.name = "Jug handle"
    handle.data.materials.append(white)
    # Keep the part of the ring that would cross the inside of the jug out of the water.
    for v in handle.data.vertices:
        v.co.x = max(v.co.x, 0.1)


def assemble() -> None:
    """Show the first cup turned over, with the result still hidden and the water still in the jug."""
    d = dimensions()
    _check_mixes(d)
    radius, height = _check_places(d)
    _tin(d)
    sand = material("Dry play sand", (0.80, 0.56, 0.27), (14, 14, 14), 0.02)
    _heap(radius, height, sand).location.x = d["heap_x"]
    _cup(d)
    _jug(d)
    wall = d["tray_wall"]
    surface = material("Pale maple tabletop", (0.72, 0.55, 0.36), (0.3, 9, 9), 0.004, 0.5)
    box("Table", (0, 0, -wall - 1), (130, 100, 2), surface, 0.15)
    light((-22, -20, 26), (0, 0, 2), 9000, 12)
    light((20, 8, 26), (2, 0, 3), 3800, 16)
