"""Model two bowls of shallow water, a sponge on a plate and a toy bear.

Purpose: Check that the water stays shallower than the sponge and that the sponge and a hand fit into each bowl.
Scope: Blender revolves two equal plastic bowls and fills both to one level. The bear is a scale prop. The scene
    uses centimetres. The amount of foam needs a physical trial, so the opening shows none.
Usage: Run make model sponge-foam-mountain or make render sponge-foam-mountain from the repository root.
Outputs: Populate the shared studio with the bowls, their water, the sponge, the plate, the bear, a towel and a table.
Failure: Deep water, a sponge that does not lie flat, too little room for a hand or touching parts raise ValueError.
Used by: The local studio workflow for the sponge-foam-mountain lab's illustrated opening.
"""

from math import cos, hypot, pi, sin

import bpy
from geometry import check_length, mesh_bounds
from liquids import liquid
from studio import box, dimensions, light, material


def _revolve(name: str, profile: list, place: tuple, finish: bpy.types.Material) -> bpy.types.Object:
    """Turn a list of radii and heights around the axis of one round part."""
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
    body.location = place
    bpy.context.collection.objects.link(body)
    return body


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
    """Sit the bear on the towel, looking over the plate."""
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
        _soft("Bear leg", (side * 3.1, y - 3.6, base + 1.7), (1.8, 3, 1.7), brown)


def _sponge(size: list, place: tuple) -> bpy.types.Object:
    """Lay the sponge on its largest face and scatter open pores over the sides that show."""
    yellow = material("Yellow sponge", (0.96, 0.52, 0.03), (14, 14, 14), 0.05)
    hollow = material("Sponge hollows", (0.62, 0.34, 0.02), (14, 14, 14), 0.02)
    x, y, z = place
    long, wide, high = size
    body = box("Sponge", (x, y, z + high / 2), (long, wide, high), yellow, 0.4)
    for i in range(80):
        # Golden-ratio steps spread the pores evenly without a visible grid.
        u, v = (i * 0.618034) % 1 - 0.5, (i * 0.754878) % 1 - 0.5
        r = 0.13 + 0.05 * (i % 4)
        if i % 5 < 3:
            _soft("Sponge pore", (x + u * (long - 1), y + v * (wide - 1), z + high), (r * 1.3, r, 0.03), hollow)
        else:
            _soft(
                "Sponge pore", (x + u * (long - 1), y - wide / 2, z + high / 2 + v * (high - 1)), (r, 0.03, r), hollow
            )
    return body


def assemble() -> None:
    """Check water depth, sponge fit and spacing before placing the scene."""
    d = dimensions()
    rim, height, wall, depth = d["opening"] / 2, d["height"], d["wall"], d["water_depth"]
    long, wide, high = d["sponge"]
    towel, thick, plate = (d["towel_width"], d["towel_depth"]), d["towel_thickness"], d["plate"] / 2
    outer = rim + wall
    heel = 0.72 * rim
    floor = heel - wall
    if high - depth < 2:
        raise ValueError("The sponge must stand at least 2 cm out of the water to draw in air")
    if hypot(long, wide) / 2 >= floor:
        raise ValueError("The sponge must lie flat on the bottom of the bowl in any direction")
    # The hand presses from above, so it needs room beside the sponge at the height of its top.
    room = floor + (rim - floor) * high / (height - wall)
    if room - wide / 2 < d["hand_room"]:
        raise ValueError("Leave room for the fingers between the sponge and the wall of the bowl")
    left, right = d["centres"]
    check_length("Bowls stand equally far from the middle", -left, right)
    if right - outer - plate < 1:
        raise ValueError("Leave at least 1 cm between the plate and each bowl")
    if right + outer >= towel[0] / 2 or outer >= towel[1] / 2:
        raise ValueError("Every bowl must stand wholly on the towel")

    shell = [
        (0, 0),
        (heel, 0),
        (heel + wall, wall),
        (outer, height - 2 * wall),
        (outer, height - wall / 2),
        (rim + wall / 2, height),
        (rim, height),
        (rim - wall / 3, height - wall),
        (floor, wall),
        (0, wall),
    ]
    surface = floor + (rim - floor) * depth / (height - wall)
    fill = [(0, wall + 0.01), (floor - 0.01, wall + 0.01), (surface - 0.02, wall + depth), (0, wall + depth)]
    water = material("Water", (0.79, 0.94, 0.99), (1, 1, 1), 0)
    liquid(water, (0.5, 0.82, 0.95), ripple=0.02, transmission=0.6)
    for x, name, colour in ((left, "Blue", (0.1, 0.36, 0.76)), (right, "Red", (0.8, 0.13, 0.09))):
        finish = material(f"{name} moulded plastic", colour, (5, 5, 5), 0.003)
        bowl = _revolve(f"{name} bowl", shell, (x, 0, thick), finish)
        check_length(f"{name} bowl stands on the towel", mesh_bounds(bowl)[2][0], thick)
        _revolve(f"Water in the {name.lower()} bowl", fill, (x, 0, thick), water)

    front = -6.5
    if plate - front >= towel[1] / 2:
        raise ValueError("The plate must stand wholly on the towel")
    china = material("White glazed ceramic", (0.9, 0.91, 0.9), (5, 5, 5), 0.002)
    dish = [(0, 0), (0.6 * plate, 0), (plate, 1.5), (plate, 1.75), (0.62 * plate, 0.4), (0, 0.4)]
    _revolve("Plate", dish, (0, front, thick), china)
    if hypot(long, wide) / 2 >= 0.62 * plate:
        raise ValueError("The sponge must lie on the flat part of the plate")
    body = _sponge(d["sponge"], (0, front, thick + 0.4))
    check_length("Sponge lies on the plate", mesh_bounds(body)[2][0], thick + 0.4)

    cloth = material("Turquoise towel", (0.32, 0.66, 0.62), (30, 30, 30), 0.05)
    box("Towel", (0, 0, thick / 2), (*towel, thick), cloth, 0.25)
    _bear(10.5, thick)
    maple = material("Maple table", (0.78, 0.6, 0.4), (0.2, 9, 6), 0.009)
    box("Table", (0, 0, -1), (170, 100, 2), maple, 0.2)
    light((-30, -45, 60), (0, 0, 4), 14000, 35)
    millilitres = pi * depth / 3 * (surface**2 + surface * floor + floor**2)
    print(f"Sponge stands {high - depth:g} cm out of the water, {millilitres:.0f} ml in each bowl")
