"""Arrange five chia seeds in a shallow dish for the soaking comparison.

Purpose: Check how a shallow water dose, isolated seeds and a dark backing fit together.
Scope: Read centimetres from dimensions.yaml as prepared by the shared studio. The gel
    shapes illustrate a possible hydrated state and do not predict how fast a coat grows.
Usage: Run make model seed-gel at the repository root or build the default Czech card
    to render the opening image. A magnifier beside the dish represents the optional tool.
Outputs: Add the dish, water, seeds, backing and lighting to the scene and print
    the clearances and water depth.
Failure: Raise ValueError if the water or seed halos do not fit the dish or the
    individual halos touch.
Used by: tools/studio.py during model preparation and illustrated builds.
"""

from itertools import combinations
from math import cos, dist, hypot, isclose, pi, sin, tau

import bpy
from studio import box, dimensions, light, material


def _dish(x, d, finish):
    """Build the dish wall and base from four concentric rings."""
    r, wall, h, floor = d["dish_radius"], d["dish_wall"], d["dish_height"], d["dish_floor"]
    sides = 128
    rings = [(r + wall, 0), (r + wall, h), (r, h), (r, floor)]
    points = [(x + rad * cos(tau * i / sides), rad * sin(tau * i / sides), z) for rad, z in rings for i in range(sides)]
    faces = [tuple(reversed(range(sides))), tuple(range(3 * sides, 4 * sides))]
    for start in range(0, 3 * sides, sides):
        for i in range(sides):
            a, b = start + i, start + (i + 1) % sides
            faces.append((a, b, b + sides, a + sides))
    mesh = bpy.data.meshes.new("Shallow dish")
    mesh.from_pydata(points, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = abs(face.normal.z) < 0.01
    obj = bpy.data.objects.new(mesh.name, mesh)
    bpy.context.collection.objects.link(obj)
    return obj


def _oval(name, center, radii, angle, finish):
    """Add a rounded seed or gel shape in the dish."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=1, location=center)
    obj = bpy.context.object
    obj.name = name
    obj.scale = radii
    obj.rotation_euler.z = angle
    obj.data.materials.append(finish)
    for face in obj.data.polygons:
        face.use_smooth = True
    return obj


def assemble() -> None:
    """Place seeds with room for visible outlines and measure the assembled scene."""
    d = dimensions()
    r, floor, rim = d["dish_radius"], d["dish_floor"], d["dish_height"]
    volume = d["water_ml"]
    depth = volume / (pi * r**2)
    if not 0 < d["seed_height"] <= d["halo_height"] < depth < rim - floor:
        raise ValueError("Both water and gel must fit below the dish rim")
    if min(d["card_width"], d["card_depth"]) / 2 <= r + d["dish_wall"]:
        raise ValueError("The dark sheet must cover the entire dish footprint")

    clear = material("Clear dish", (0.90, 0.96, 1), (2, 2, 2), 0, 0.10)
    water = material("Water", (0.90, 0.97, 1), (1, 1, 1), 0, 0.07)
    gel = material("Clear gel highlight", (0.72, 0.86, 0.88), (39, 39, 30), 0.001, 0.18)
    for finish, opacity, transmission, index in (
        (clear, 0.37, 0.75, 1.47),
        (water, 0.16, 0.94, 1.33),
        (gel, 0.35, 0.87, 1.35),
    ):
        shader = finish.node_tree.nodes["Principled BSDF"]
        # Preserve the edges of the clear surfaces without obscuring the seeds beneath them.
        shader.inputs["Alpha"].default_value = opacity
        shader.inputs["Transmission Weight"].default_value = transmission
        shader.inputs["IOR"].default_value = index
    seed = material("Mottled chia coat", (0.12, 0.085, 0.058), (170, 170, 170), 0.001, 0.44)
    charcoal = material("Charcoal card", (0.058, 0.067, 0.075), (10, 10, 10), 0.003)
    table = material("Sage table", (0.43, 0.61, 0.50), (3, 10, 4), 0.01)
    frame = material("Amber magnifier frame", (0.83, 0.36, 0.047), (5, 5, 5), 0.004, 0.28)
    x = -2.35
    dish = _dish(x, d, clear)
    box("Dark viewing sheet", (x, 0, -0.02), (d["card_width"], d["card_depth"], 0.04), charcoal, 0)
    box("Table", (0, 0, -0.54), (140, 140, 1), table, 0)
    bpy.ops.mesh.primitive_cylinder_add(vertices=128, radius=r, depth=depth, location=(x, 0, floor + depth / 2))
    liquid = bpy.context.object
    liquid.name = "Shallow water sample"
    liquid.data.materials.append(water)
    for face in liquid.data.polygons:
        face.use_smooth = abs(face.normal.z) < 0.01

    # Seat each seed and its illustrative halo on the inside floor.
    halos = []
    reach = d["seed_pattern_radius"]
    for index in range(5):
        angle = tau * index / 5 + 0.28
        sx, sy = x + reach * cos(angle), reach * sin(angle)
        seed_size = (d["seed_length"] / 2, d["seed_width"] / 2, d["seed_height"] / 2)
        _oval(f"Chia seed {index + 1}", (sx, sy, floor + seed_size[2]), seed_size, angle, seed)
        halo_size = (d["halo_radius"], d["halo_radius"] * 0.81, d["halo_height"] / 2)
        halos.append(_oval(f"Gel outline {index + 1}", (sx, sy, floor + halo_size[2]), halo_size, angle, gel))

    bpy.context.view_layer.update()
    halo_points = [h.matrix_world @ v.co for h in halos for v in h.data.vertices]
    liquid_top = liquid.location.z + liquid.dimensions.z / 2
    measured_floor = max(p.center.z for p in dish.data.polygons if p.normal.z > 0.99 and len(p.vertices) > 4)
    headroom = dish.dimensions.z - liquid_top
    clearance = r - max(hypot(p.x - x, p.y) for p in halo_points)
    gap = min(dist(a.location.xy, b.location.xy) - a.scale.x - b.scale.x for a, b in combinations(halos, 2))
    if min(headroom, clearance, gap, liquid_top - max(p.z for p in halo_points)) <= 0 or not isclose(
        min(p.z for p in halo_points), measured_floor, abs_tol=0.00001
    ):
        raise ValueError("The visible halos must rest apart on the floor, submerged and clear of the wall")
    measured_volume = pi * (liquid.dimensions.x / 2) ** 2 * liquid.dimensions.z
    if not isclose(measured_volume, volume, abs_tol=0.0001):
        raise ValueError("The starting water mesh must hold the specified volume")
    print(
        f"Water {measured_volume:.0f} mL, depth {depth:.2f} cm, gap between halos ≥ {gap:.2f} cm, rim clearance {headroom:.2f} cm"
    )

    # Lay the optional magnifier beside the dish so it does not hide any of the five seeds.
    bpy.ops.mesh.primitive_torus_add(major_radius=1.63, minor_radius=0.13, location=(4, 1.1, 0.15))
    bpy.context.object.name = "Magnifier rim"
    bpy.context.object.data.materials.append(frame)
    _oval("Magnifier lens", (4, 1.1, 0.15), (1.55, 1.55, 0.13), 0, clear)
    handle = box("Magnifier grip", (5.33, -1.78, 0.16), (0.54, 3.4, 0.30), frame, 0.13)
    handle.rotation_euler.z = 0.42
    light((-5, -8, 15), (0, 0, 0), 1600, 8)
    light((9, 6, 9), (0, 0, 0), 950, 7)
