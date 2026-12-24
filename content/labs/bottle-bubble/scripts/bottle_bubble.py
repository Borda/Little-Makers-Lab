"""Build the bottle and soap-film experiment in the shared Blender studio.

Purpose: Give the illustrator three matching bottles ready for the trials without showing the result.
Scope: Read centimetres via out/geometry.json and lay a flat film on the first bottle. Check the ring geometry,
    nominal retained volume, drawn film shapes and clearances for the dipping dish, tray and cold-water bowl.
Usage: Run make model bottle-bubble or make render bottle-bubble from the repository root.
Outputs: Populate the tabletop scene and print measured film and vessel fit information.
Failure: Raise ValueError if the neck, dish, bowl or bottle positions fail the geometry checks.
Used by: Standalone proof and optional illustrated opening rendering for the bubble on a bottle activity.
"""

from itertools import pairwise
from math import cos, dist, isclose, pi, sin, tau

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


def _film(name, origin, mouth, finish):
    """Span the inside edge of the neck with a flat film."""
    bpy.ops.mesh.primitive_circle_add(vertices=SIDES, radius=mouth, fill_type="NGON", location=origin)
    film = bpy.context.object
    film.name = name
    film.data.materials.append(finish)
    return film


def _check_bulges(heights, mouth, volume, neck):
    """Print the air that each drawn film shape moves and the warming that would move it."""
    for index, height in enumerate(heights, 1):
        if height <= -neck:
            raise ValueError("The inward film must clear the neck shoulder")
        moved = pi * height * (3 * mouth**2 + height**2) / 6
        kelvin = 293 * moved / volume
        print(
            f"Trial {index}: film {height:+.2f} cm, {moved:+.1f} mL of air, about {kelvin:+.1f} K at constant pressure"
        )


def assemble() -> None:
    """Check the trials and stage three bottles beside the saucer and the cold-water bowl."""
    d = dimensions()
    pet = material("Slightly green PET", (0.80, 0.96, 0.94), (3, 3, 3), 0.009, 0.17)
    soap = material("Soap film", (0.95, 0.42, 0.66), (1, 1, 1), 0.001, 0.08)
    bath = material("Cold tap water", (0.35, 0.70, 0.98), (1, 1, 1), 0, 0.08)
    for surface, index, transmission in ((pet, 1.47, 0.87), (soap, 1.33, 0.15), (bath, 1.33, 0.35)):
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
    bottles = ((-13.2, 3.6), (-6.4, 3.6), (0.2, 3.6))
    bowl_place = (10.0, 2.4)
    dish_place = (-5.0, -5.2)
    bowl_radius = d["bowl_inside"] + d["bowl_wall"]
    stations = [
        *((bx, by, outside) for bx, by in bottles),
        (*bowl_place, bowl_radius),
        (*dish_place, d["soap_dish_radius"]),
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

    _check_bulges(d["bulges"], mouth, volume, rim - profile[-4][1])
    for index, place in enumerate(bottles, 1):
        bottle = _lathe(f"Bottle {index}", (*place, 0), [*profile, *reversed(inside)], pet, caps=(True, True))
        print(f"Bottle {index}: {volume:.1f} mL nominal capacity, mouth {2 * mouth:.2f} cm")
        if index > 1:
            continue
        bottle_rim = bottle.data.vertices[(len(profile) - 1) * SIDES]
        film = _film(f"Film {index}", (*place, bottle_rim.co.z), mouth, soap)
        if not all(isclose(v.co.xy.length, mouth, abs_tol=0.00001) for v in film.data.vertices):
            raise ValueError("Film must meet the bottle all around the inner rim")

    bowl = material("Coral bowl", (0.85, 0.31, 0.20), (8, 8, 8), 0.004, 0.44)
    inner = d["bowl_inside"]
    floor = d["bowl_floor"]
    height = d["bowl_height"]
    bowl_position = (*bowl_place, 0)
    _lathe(
        "Bowl",
        bowl_position,
        [(bowl_radius - 0.35, 0), (bowl_radius, 0.32), (bowl_radius, height), (inner, height), (inner, floor)],
        bowl,
        caps=(True, True),
    )
    level = floor + d["water_depth"]
    _lathe("Shallow water", bowl_position, [(inner - 0.001, floor), (inner - 0.001, level)], bath, caps=(True, True))

    dish = d["soap_dish_radius"]
    dish_origin = (*dish_place, 0)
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

    tray = material("Teal tray", (0.22, 0.60, 0.53), (14, 14, 14), 0.01)
    box("Tray", (0, 0, -0.25), (w, length, 0.5), tray, 0.22)
    table = material("Light birch", (0.74, 0.57, 0.37), (1, 7, 4), 0.012, 0.53)
    box("Table", (0, 0, -1.51), (180, 155, 2), table, 0.19)
    focus = Vector((0, 0, 10))
    light((-20, -17, 42), focus, 30000, 25)
    light((17, 20, 35), focus, 25000, 22)
