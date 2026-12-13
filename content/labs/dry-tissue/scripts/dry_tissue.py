"""Model the tissue, inverted cup and tabletop water tub.

Purpose: Check that the cup can be completely under water in trial A and can turn inside the same tub.
Scope: Dimensions in centimetres describe one model cup and tub. The turning envelope uses the actual cup
    mesh and the tissue shape is only a scale illustration. An illustrated water surface represents trial A.
Usage: Run make model dry-tissue or make lab dry-tissue from the project root.
Outputs: Add the parts and tabletop to the shared studio and report clearances across the trial positions.
Failure: Raise ValueError if the tissue protrudes, the cup crosses a tub wall or the straight cup is exposed.
Used by: The Blender studio for the standalone lab, the air chapter and the illustrated book.
"""

from math import cos, isclose, pi, radians, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _vessel(name, profile, finish, *, inverted=False):
    """Spin a rim and wall section with solid end faces for a closed floor."""
    sides = 96
    vertices = [(r * cos(2 * pi * k / sides), r * sin(2 * pi * k / sides), z) for r, z in profile for k in range(sides)]
    faces = [tuple(reversed(range(sides)))]
    for level in range(len(profile) - 1):
        for k in range(sides):
            a = level * sides + k
            b = level * sides + (k + 1) % sides
            faces.append((a, b, b + sides, a + sides))
    faces.append(tuple(range(len(vertices) - sides, len(vertices))))
    if inverted:
        faces = [tuple(reversed(face)) for face in faces]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = abs(face.normal.z) < 0.99
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    return obj


def _check_fit(d, tub, cup, tissue, water):
    """Measure tissue fit, straight submersion and the swept cup clearance."""
    water_top = max(p.co.z for p in water.data.vertices)
    tub_floor = max((face for face in tub.data.polygons if face.normal.z > 0.99), key=lambda face: face.area).center.z
    if not isclose(water_top - tub_floor, 11, abs_tol=0.00001):
        raise ValueError("The water layer must match the illustrated 11 cm depth")

    radius = d["tissue_radius"]
    height, base, wall = d["cup_height"], d["cup_base_radius"], d["cup_wall"]
    vertices = [p.co for p in tissue.data.vertices]
    spread = max(Vector((p.x, p.y)).length for p in vertices)
    if spread > radius or spread >= base - wall or max(p.z for p in vertices) > height - 2 * wall + 0.00001:
        raise ValueError("The tissue must fit near the inside of the closed base")

    clearances = []
    # Check every degree because the cup can pass closest to the floor before it reaches its final angle.
    for angle in range(d["tilted_degrees"] + 1):
        c, s = cos(radians(angle)), sin(radians(angle))
        points = [(p.co.x * c + p.co.z * s, p.co.y, d["rim_z"] - p.co.x * s + p.co.z * c) for p in cup.data.vertices]
        floor = min(z for _, _, z in points) - tub_floor
        side = d["tub_radius"] - d["wall"] - max(Vector((x, y)).length for x, y, _ in points)
        if min(floor, side) <= 0:
            raise ValueError(f"Cup intersects the tub at {angle} degrees")
        if angle == 0:
            submerged = water_top - max(z for _, _, z in points)
            if submerged <= 0:
                raise ValueError("The straight cup is not completely below the water surface")
            print(f"Straight cup top {submerged:.2f} cm below water")
        clearances.append((floor, side))
    print(f"Tissue span {2 * spread:.2f} cm fits inside closed base {2 * (base - wall):.2f} cm wide")
    print(
        f"Cup clears floor by {min(f for f, _ in clearances):.2f} cm and wall by "
        f"{min(s for _, s in clearances):.2f} cm through {d['tilted_degrees']} degrees"
    )


def assemble() -> None:
    """Show the inverted cup and tissue beneath the surrounding water surface."""
    d = dimensions()
    r, h, wall = d["tub_radius"], d["tub_height"], d["wall"]
    tub_finish = material("Clear tub", (0.25, 0.7, 0.77), (4, 4, 4), 0.002, 0.15)
    cup_finish = material("Clear cup", (0.96, 0.62, 0.24), (9, 9, 9), 0.001, 0.19)
    water_finish = material("Water", (0.015, 0.39, 0.65), (2, 2, 2), 0.002, 0.1)
    for finish, alpha in ((tub_finish, 0.25), (cup_finish, 0.35), (water_finish, 0.27)):
        finish.node_tree.nodes.get("Principled BSDF").inputs["Alpha"].default_value = alpha

    tub = _vessel("Tub", [(r - 0.3, 0), (r, 0.35), (r, h), (r - wall, h), (r - wall, 0.4), (r - 0.4, wall)], tub_finish)
    water = _vessel("Water", [(r - 0.35, wall + 0.01), (r - wall - 0.01, d["water_z"])], water_finish)
    t = d["cup_wall"]
    a, b, top = d["cup_rim_radius"], d["cup_base_radius"], d["cup_height"]
    cup = _vessel(
        "Inverted cup",
        [(b - t, top), (b, top - t), (a, 0.12), (a + 0.06, 0), (a - t, 0), (b - t, top - 2 * t)],
        cup_finish,
        inverted=True,
    )
    # An irregular surface distinguishes crumpled tissue from a solid white disk.
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3)
    tissue = bpy.context.object
    tissue.name = "Crumpled tissue"
    for p in tissue.data.vertices:
        x, y, z = p.co
        w = 0.9 + 0.07 * sin(11 * x + 7 * y + 5 * z)
        p.co = (
            x * d["tissue_radius"] * w,
            y * d["tissue_radius"] * w,
            top - 2 * t - (1 - z) * d["tissue_depth"] / 2,
        )
    tissue.data.update()
    tissue.data.materials.append(material("White tissue", (0.92, 0.9, 0.83), (45, 12, 12), 0.027))
    _check_fit(d, tub, cup, tissue, water)
    cup.location.z = tissue.location.z = d["rim_z"]
    table = material("Pale limestone", (0.66, 0.72, 0.74), (8, 8, 8), 0.012)
    box("Table", (0, 0, -1), (250, 250, 2), table, 0)
    for pos, power, size in [((-20, -23, 28), 12500, 25), ((24, 5, 28), 8400, 19)]:
        light(pos, Vector((0, 0, 6)), power, size)
