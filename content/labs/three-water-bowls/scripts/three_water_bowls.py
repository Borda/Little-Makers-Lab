"""Model three water bowls on a towel with a toy bear behind the middle one.

Purpose: Check that the bowls stand clear of each other, hold the same water and leave room for two hands.
Scope: Blender revolves three equal plastic bowls and fills each to one level. The bear is a scale prop. The scene
    uses centimetres. Water temperature and what a hand feels need a physical trial.
Usage: Run make model three-water-bowls or make render three-water-bowls from the repository root.
Outputs: Populate the shared studio with the bowls, their water, the towel, the bear and a tabletop.
Failure: Touching bowls, a spilling water level, too little room for two hands or a short towel raise ValueError.
Used by: The local studio workflow for the three-water-bowls lab's illustrated opening.
"""

from itertools import pairwise
from math import cos, pi, sin

import bpy
from geometry import check_length
from liquids import liquid
from studio import box, dimensions, light, material


def _revolve(name: str, profile: list[tuple[float, float]], x: float, base: float, finish: bpy.types.Material) -> None:
    """Turn a list of radii and heights around the axis of one bowl."""
    n = 72
    points = [(r * cos(2 * pi * j / n), r * sin(2 * pi * j / n), z) for r, z in profile for j in range(n)]
    faces = [
        (k + j, k + (j + 1) % n, k + (j + 1) % n + n, k + j + n) for k in range(0, len(points) - n, n) for j in range(n)
    ]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = True
    body = bpy.data.objects.new(name, mesh)
    body.location = (x, 0, base)
    bpy.context.collection.objects.link(body)


def _soft(name: str, place: tuple, size: tuple, fabric: bpy.types.Material) -> None:
    """Add one stuffed ellipsoid of the toy bear."""
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=place, segments=32, ring_count=16)
    part = bpy.context.object
    part.name = name
    part.scale = size
    part.data.materials.append(fabric)
    for face in part.data.polygons:
        face.use_smooth = True


def _bear(y: float, base: float) -> None:
    """Sit the bear on the towel, looking over the middle bowl."""
    brown = material("Brown toy fabric", (0.5, 0.26, 0.1), (65, 65, 65), 0.05)
    cream = material("Cream toy fabric", (0.9, 0.76, 0.53), (65, 65, 65), 0.05)
    dark = material("Stitched details", (0.03, 0.02, 0.02), (22, 22, 22), 0.008)
    _soft("Bear body", (0, y, base + 5.4), (4.6, 3.4, 5.4), brown)
    _soft("Bear head", (0, y - 0.5, base + 13.6), (4.7, 3.9, 4.2), brown)
    _soft("Bear muzzle", (0, y - 4, base + 12.6), (2.1, 1.3, 1.5), cream)
    _soft("Bear nose", (0, y - 5.2, base + 13.3), (0.75, 0.4, 0.5), dark)
    for side in (-1, 1):
        _soft("Bear ear", (side * 3.7, y - 0.3, base + 17), (1.7, 1, 1.7), brown)
        _soft("Bear eye", (side * 1.8, y - 3.95, base + 14.7), (0.42, 0.3, 0.5), dark)
        _soft("Bear arm", (side * 4.9, y - 0.8, base + 6.6), (1.7, 1.8, 3), brown)


def assemble() -> None:
    """Check spacing, water level and room for two hands before placing the scene."""
    d = dimensions()
    rim, height, wall, depth = d["opening"] / 2, d["height"], d["wall"], d["water_depth"]
    towel, thick = (d["towel_width"], d["towel_depth"]), d["towel_thickness"]
    outer = rim + wall
    heel = 0.68 * rim
    gaps = [b - a - 2 * outer for a, b in pairwise(d["centres"])]
    if min(gaps) < 1:
        raise ValueError("Leave at least 1 cm between neighbouring bowls")
    if height - wall - depth < 2:
        raise ValueError("Leave at least 2 cm above the water so that two hands do not make it spill")
    # The bowl narrows downwards, so measure the room for hands at the water surface.
    surface = heel - wall + (rim - heel + wall) * depth / (height - wall)
    if 2 * surface < 2 * d["hand_width"] + 2:
        raise ValueError("Two hands side by side need 2 cm to spare in the middle bowl")
    if max(map(abs, d["centres"])) + outer >= towel[0] / 2 or outer >= towel[1] / 2:
        raise ValueError("Every bowl must stand wholly on the towel")
    check_length("Outer bowls stand equally far from the middle", -d["centres"][0], d["centres"][-1])

    shell = [
        (0, 0),
        (heel, 0),
        (heel + wall, wall),
        (outer, height - 2 * wall),
        (outer, height - wall / 2),
        (rim + wall / 2, height),
        (rim, height),
        (rim - wall / 3, height - wall),
        (heel - wall, wall),
        (0, wall),
    ]
    # A single open surface refracts the bowl once. A closed volume would mirror its own side as a dark band.
    fill = [(surface - 0.01, wall + depth), (0, wall + depth)]
    water = material("Water", (0.79, 0.94, 0.99), (1, 1, 1), 0)
    liquid(water, (0.36, 0.74, 0.9), transmission=0.6)
    colours = (("Blue", (0.05, 0.27, 0.68)), ("White", (0.86, 0.87, 0.86)), ("Red", (0.76, 0.09, 0.06)))
    for x, (name, colour) in zip(d["centres"], colours, strict=True):
        finish = material(f"{name} moulded plastic", colour, (5, 5, 5), 0.003)
        _revolve(f"{name} bowl", shell, x, thick, finish)
        _revolve(f"Water in the {name.lower()} bowl", fill, x, thick, water)

    cloth = material("Turquoise towel", (0.32, 0.66, 0.62), (30, 30, 30), 0.05)
    box("Towel", (0, 0, thick / 2), (*towel, thick), cloth, 0.25)
    _bear(rim + wall + 4.2, thick)
    maple = material("Maple table", (0.78, 0.6, 0.4), (0.2, 9, 6), 0.009)
    box("Table", (0, 0, -1), (170, 100, 2), maple, 0.2)
    light((-30, -45, 60), (0, 0, 4), 14000, 35)
    litres = pi * depth / 3 * (surface**2 + surface * (heel - wall) + (heel - wall) ** 2) / 1000
    print(f"Gap {min(gaps):.1f} cm, water surface {2 * surface:.1f} cm across, {litres:.2f} l in each bowl")
