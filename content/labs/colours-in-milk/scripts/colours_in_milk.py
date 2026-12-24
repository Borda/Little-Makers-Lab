"""Show two matching milk samples with one drop of colour each, before either one is touched.

Purpose: Check the matched milk volumes, the room under the ruler and the fit of all parts on the spill tray.
Scope: Two shallow dishes, a central drop in each, and a cap with a wet cotton bud before each dish. The scene shows the
    start of the test, so it does not reveal or simulate the flow.
Usage: Run make model colours-in-milk or make render colours-in-milk from the project root.
Outputs: Add the dishes, milk, drops, caps, buds, tray, table and lights to the shared studio. Log volumes and gaps.
Failure: Raise ValueError when a volume, the ruler, a drop, a cap or a cotton bud does not fit.
Used by: tools/studio.py during Blender model checks and preparation of the two opening views.
"""

from math import asin, cos, isclose, pi, sin

import bmesh
import bpy
from geometry import cardboard_ring, flat_disc
from mathutils import Vector
from studio import box, dimensions, light, material


def _rod(name: str, ends: tuple[Vector, Vector], radius: float, finish: bpy.types.Material) -> None:
    """Join two points with a round stem."""
    start, end = ends
    way = end - start
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=radius, depth=way.length, location=(start + end) / 2)
    part = bpy.context.object
    part.name = name
    part.rotation_euler = way.to_track_quat("Z", "Y").to_euler()
    part.data.materials.append(finish)
    for face in part.data.polygons:
        face.use_smooth = len(face.vertices) == 4


def _tip(name: str, centre: Vector, way: Vector, radius: float, finish: bpy.types.Material) -> None:
    """Wind one cotton tip round the end of the stem."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=radius, location=centre)
    part = bpy.context.object
    part.name = name
    part.scale = (1, 1, 2.4)
    part.rotation_euler = way.to_track_quat("Z", "Y").to_euler()
    part.data.materials.append(finish)
    for face in part.data.polygons:
        face.use_smooth = True


def _bud(d: dict, place: tuple[float, float], finishes: tuple) -> float:
    """Rest a bud on the rim of its cap with the wet tip inside and return the room left under its dry tip."""
    cap, bud = d["cap"], d["bud"]
    wet, dry, stem = finishes
    reach = 2.4 * bud["tip"]
    # The stem leans on the rim and the dry tip rests on the tray.
    rim = Vector((place[0] + cap["radius"], place[1], cap["height"] + bud["stem"]))
    beyond = bud["length"] - reach - cap["radius"]
    drop = asin((rim.z - bud["tip"]) / beyond)
    way = Vector((cos(drop), 0, -sin(drop)))
    far = rim + way * beyond
    near = far - way * (bud["length"] - 2 * reach)
    if near.x - reach < place[0] - cap["radius"] + cap["wall"]:
        raise ValueError("The wet tip does not fit into the cap.")
    _rod("Paper cotton bud stem", (near, far), bud["stem"], stem)
    _tip("Wet cotton tip", near, way, bud["tip"], wet)
    _tip("Dry cotton tip", far, way, bud["tip"], dry)
    return far.x + reach


def _sample(d: dict, x: float, y: float, finishes: tuple) -> None:
    """Fill one dish, float the drop in its middle and check the volume and the room under the ruler."""
    dish, milk, dye = finishes
    radius, floor, rim = d["inner_radius"], d["floor"], d["rim"]
    outer = radius + d["wall"]
    depth = d["milk_ml"] / (pi * radius**2)
    height = floor + depth
    flat_disc("Dish base", (x, y, floor / 2), outer, floor, dish, sides=96)
    cardboard_ring("Dish rim", (x, y, floor), outer, d["wall"], rim - floor, dish)
    sample = flat_disc("Milk sample", (x, y, floor + depth / 2), radius, depth, milk, sides=96)
    flat_disc("Drop of colour", (x, y, height + 0.004), d["drop_width"] / 2, 0.008, dye, sides=64)

    # The polygonal mesh slightly undercounts an ideal circular volume.
    mesh = bmesh.new()
    mesh.from_mesh(sample.data)
    volume = mesh.calc_volume()
    mesh.free()
    if not isclose(volume, d["milk_ml"], abs_tol=0.06):
        raise ValueError(f"Milk mesh contains {volume:.2f} ml, expected {d['milk_ml']} ml.")
    print(f"Dish fit: {volume:.2f} ml, {depth:.2f} cm deep, {rim - height:.2f} cm between milk and ruler.")


def assemble() -> None:
    """Set both samples and their buds on the tray and check every fit."""
    d = dimensions()
    cap, tray = d["cap"], d["tray"]
    outer = d["inner_radius"] + d["wall"]
    height = d["floor"] + d["milk_ml"] / (pi * d["inner_radius"] ** 2)
    if not (height + 0.5 < d["rim"] and d["ruler"] > 2 * outer and d["spacing"] > 2 * outer):
        raise ValueError("The ruler must rest on the rim clear of the milk, and the dishes need a gap.")
    back, front = 3.8, -6.6
    if back - outer <= front + cap["radius"] or back + outer > tray["depth"] / 2 - tray["edge"]:
        raise ValueError("The caps and dishes do not fit on the tray.")

    china = material("Teal china", (0.05, 0.36, 0.33), (10, 10, 8), 0.004, 0.24)
    milk = material("Whole milk", (0.98, 0.93, 0.82), (10, 10, 13), 0.002, 0.32)
    dye = material("Red food colouring", (0.74, 0.05, 0.09), (10, 11, 12), 0.002, 0.36)
    plastic = material("White plastic cap", (0.86, 0.89, 0.92), (6, 6, 6), 0.002, 0.35)
    stem = material("Blue paper stem", (0.12, 0.42, 0.78), (6, 6, 6), 0.002, 0.5)
    cotton = material("Cotton", (0.93, 0.94, 0.95), (9, 9, 9), 0.01, 0.9)
    metal = material("Grey tray", (0.55, 0.62, 0.66), (11, 11, 9), 0.004, 0.5)
    wood = material("Warm maple", (0.64, 0.42, 0.23), (0.2, 8, 5), 0.008)
    liquids = {
        "Water": ((0.22, 0.55, 0.86), (0.45, 0.72, 0.92)),
        "Washing-up liquid": ((0.95, 0.62, 0.08), (0.98, 0.76, 0.22)),
    }
    for side, (kind, (pool, soaked)) in zip((-1, 1), liquids.items(), strict=True):
        x = side * d["spacing"] / 2
        _sample(d, x, back, (china, milk, dye))
        place = (x - 3.4, front)
        flat_disc("Cap base", (*place, 0.06), cap["radius"], 0.12, plastic, sides=64)
        cardboard_ring("Cap rim", (*place, 0.12), cap["radius"], cap["wall"], cap["height"] - 0.12, plastic)
        fill = material(kind, pool, (5, 5, 5), 0.001, 0.15)
        flat_disc(kind, (*place, 0.17), cap["pool"], 0.1, fill, sides=64)
        wet = material(f"Cotton with {kind.lower()}", soaked, (9, 9, 9), 0.008, 0.6)
        end = _bud(d, place, (wet, cotton, stem))
        if end > tray["width"] / 2 - tray["edge"]:
            raise ValueError("The cotton bud reaches over the edge of the tray.")
        print(f"{kind}: bud ends {tray['width'] / 2 - tray['edge'] - end:.2f} cm before the tray edge.")

    wide, deep, edge = tray["width"], tray["depth"], tray["edge"]
    box("Spill tray", (0, 0, -0.15), (wide, deep, 0.3), metal, 0.15)
    for x in (-(wide - edge) / 2, (wide - edge) / 2):
        box("Tray end", (x, 0, 0.3), (edge, deep, 0.9), metal, 0.2)
    for y in (-(deep - edge) / 2, (deep - edge) / 2):
        box("Tray side", (0, y, 0.3), (wide, edge, 0.9), metal, 0.2)
    box("Kitchen table", (0, 0, -0.9), (130, 85, 1.2), wood, 0.08)
    light((-20, -14, 33), (0, 0, 0), 4900, 16)
    light((17, 15, 27), (0, 0, 0), 2900, 12)
