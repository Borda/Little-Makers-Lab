"""Build the bottle and soap-film experiment in the shared Blender studio.

Purpose: Give the illustrator three matching bottles and show the film meeting the inside of each neck.
Scope: Read centimetres via out/geometry.json and show three illustrative film poses. Check the ring geometry,
    nominal retained volume and clearances for the dipping dish, tray and cold-water bowl.
Usage: Run make model bottle-bubble or make render bottle-bubble from the repository root.
Outputs: Populate the tabletop scene and print measured film and vessel fit information.
Failure: Raise ValueError if the neck, dish, bowl or bottle positions fail the geometry checks.
Used by: Standalone proof and optional illustrated opening rendering for the bubble on a bottle activity.
"""

from itertools import pairwise
from math import acos, cos, dist, isclose, sin, tau

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material

SIDES = 80


def _lathe(name, origin, profile, finish, *, caps=(False, False)):
    """Sweep section rings around a vertical axis and optionally close the ends."""
    vertices = [(r * cos(tau * i / SIDES), r * sin(tau * i / SIDES), z) for r, z in profile for i in range(SIDES)]
    faces = [
        (a + i, a + (i + 1) % SIDES, a + (i + 1) % SIDES + SIDES, a + i + SIDES)
        for a in range(0, len(vertices) - SIDES, SIDES)
        for i in range(SIDES)
    ]
    if caps[0]:
        faces.append(tuple(reversed(range(SIDES))))
    if caps[1]:
        faces.append(tuple(range(len(vertices) - SIDES, len(vertices))))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.location = origin
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = len(face.vertices) == 4
    return obj


def _film(name, origin, mouth, height, finish):
    """Finish a plane or a spherical cap on the actual inside edge of the neck."""
    if height == 0:
        bpy.ops.mesh.primitive_circle_add(vertices=SIDES, radius=mouth, fill_type="NGON", location=origin)
        film = bpy.context.object
        film.name = name
        film.data.materials.append(finish)
        return film
    cap_radius = (mouth**2 + height**2) / (2 * abs(height))
    angle = acos(1 - abs(height) / cap_radius)
    fraction = 1 if height > 0 else -1
    rings = [
        (cap_radius * sin(angle * i / 18), height - fraction * cap_radius * (1 - cos(angle * i / 18)))
        for i in range(1, 19)
    ]
    return _lathe(name, origin, rings, finish, caps=(True, False))


def assemble() -> None:
    """Check all three poses and stage the same bottles on a dry tray and in a shallow bowl."""
    d = dimensions()
    pet = material("Slightly green PET", (0.62, 0.93, 0.90), (3, 3, 3), 0.009, 0.17)
    soap = material("Soap film", (0.28, 0.80, 0.70), (1, 1, 1), 0.001, 0.08)
    bath = material("Cold tap water", (0.55, 0.75, 0.96), (1, 1, 1), 0, 0.08)
    for surface, index, transmission in ((pet, 1.47, 0.87), (soap, 1.33, 0.42), (bath, 1.33, 0.70)):
        shader = surface.node_tree.nodes.get("Principled BSDF")
        shader.inputs["Transmission Weight"].default_value = transmission
        shader.inputs["IOR"].default_value = index

    profile = d["bottle_profile"]
    wall = d["wall"]
    radius, rim = profile[-1]
    mouth = radius - wall
    base = 0.20
    inside = [(r - wall, max(z, base)) for r, z in profile]
    section = SIDES * sin(tau / SIDES) / 2
    volume = sum(section * (z2 - z1) * (r1 * r1 + r1 * r2 + r2 * r2) / 3 for (r1, z1), (r2, z2) in pairwise(inside))
    if not 460 < volume < 540:
        raise ValueError(f"Nominal 500 mL bottle section has {volume:.1f} mL capacity")
    outside = max(r for r, _ in profile)
    w, length = d["tray"]
    y = (2.8, -0.9, 2.8)
    x = (-10.9, -0.5, 9.6)
    bowl_radius = d["bowl_inside"] + d["bowl_wall"]
    stations = [
        (x[0], y[0], outside),
        (x[1], y[1], outside),
        (x[2], y[2], bowl_radius),
        (-9.1, -6.0, d["soap_dish_radius"]),
    ]
    for i, (sx, sy, footprint) in enumerate(stations):
        if abs(sx) + footprint >= w / 2 or abs(sy) + footprint >= length / 2:
            raise ValueError("Keep the bowl, saucer and bottles inside the tray")
        if any(dist((sx, sy), (cx, cy)) <= footprint + cr for cx, cy, cr in stations[:i]):
            raise ValueError("Leave a gap between the bottles, saucer and bowl")
    clearance = d["bowl_inside"] - outside
    if clearance <= 0 or d["bowl_height"] <= d["bowl_floor"] + d["water_depth"]:
        raise ValueError("Bottle and water must fit in the cold-water bowl")
    if mouth <= 0 or radius >= d["soap_dish_radius"]:
        raise ValueError("The opening needs a clear bore and has to dip into the soap dish")

    for index, height in enumerate(d["bulges"]):
        z = d["bowl_floor"] if index == 2 else 0
        bottle = _lathe(
            f"Bottle {index + 1}", (x[index], y[index], z), [*profile, *reversed(inside)], pet, caps=(True, True)
        )
        bottle_rim = bottle.data.vertices[(len(profile) - 1) * SIDES]
        film = _film(f"Film {index + 1}", (x[index], y[index], z + bottle_rim.co.z), mouth, height, soap)
        edge = [v for v in film.data.vertices if abs(v.co.z) < 0.00001]
        if len(edge) != SIDES or not all(isclose(v.co.xy.length, mouth, abs_tol=0.00001) for v in edge):
            raise ValueError("Film must meet the bottle all around the inner rim")
        if height < 0 and min(v.co.z for v in film.data.vertices) <= 17.83 - rim:
            raise ValueError("The inward film must clear the neck shoulder")
        print(
            f"Bottle {index + 1}: {volume:.1f} mL nominal capacity, mouth {2 * mouth:.2f} cm, film pose {height:+.2f} cm"
        )

    bowl = material("Coral bowl", (0.85, 0.31, 0.20), (8, 8, 8), 0.004, 0.44)
    inner = d["bowl_inside"]
    floor = d["bowl_floor"]
    height = d["bowl_height"]
    bowl_position = (x[2], y[2], 0)
    _lathe(
        "Bowl",
        bowl_position,
        [(bowl_radius - 0.35, 0), (bowl_radius, 0.32), (bowl_radius, height), (inner, height), (inner, floor)],
        bowl,
        caps=(True, True),
    )
    level = floor + d["water_depth"]
    _lathe(
        "Shallow water around the bottle",
        bowl_position,
        [
            (inner - 0.001, floor),
            (inner - 0.001, level),
            (outside + 0.003, level),
            (outside + 0.003, floor),
            (inner - 0.001, floor),
        ],
        bath,
    )

    dish = d["soap_dish_radius"]
    dish_origin = (-9.1, -6.0, 0)
    _lathe(
        "Dipping saucer",
        dish_origin,
        [(dish - 0.4, 0), (dish, 0.39), (dish, 0.52), (dish - 0.38, 0.33), (dish - 0.5, 0.21)],
        bowl,
        caps=(True, True),
    )
    _lathe(
        "Bubble solution",
        dish_origin,
        [(dish - 0.53, 0.21), (dish - 0.53, 0.21 + d["soap_depth"])],
        soap,
        caps=(True, True),
    )
    print(
        f"Cold-water depth {d['water_depth']:g} cm, radial bottle clearance {clearance:.2f} cm, saucer radius {dish:g} cm"
    )

    tray = material("Pale blue tray", (0.42, 0.62, 0.75), (14, 14, 14), 0.01)
    box("Tray", (0, 0, -0.25), (w, length, 0.5), tray, 0.22)
    table = material("Light birch", (0.74, 0.57, 0.37), (1, 7, 4), 0.012, 0.53)
    box("Table", (0, 0, -1.51), (180, 155, 2), table, 0.19)
    focus = Vector((0, 0, 10))
    light((-20, -17, 42), focus, 20500, 25)
    light((17, 20, 35), focus, 17000, 22)
