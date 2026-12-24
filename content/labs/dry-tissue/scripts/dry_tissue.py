"""Model the tissue, inverted cup and tabletop water tub.

Purpose: Check that the cup can be completely under water when straight and on its side inside the same tub.
Scope: Dimensions in centimetres describe one model cup and tub. The turning envelope uses the actual cup
    mesh and the tissue shape is only a scale illustration. The scene shows the start, before the first dip.
Usage: Run make model dry-tissue or make lab dry-tissue from the project root.
Outputs: Add the parts and tabletop to the shared studio and report clearances across the trial positions.
Failure: Raise ValueError if the tissue protrudes, the cup crosses a tub wall, stays exposed or fills the tub over.
Used by: The Blender studio for the standalone lab, the air chapter and the illustrated book.
"""

from math import cos, isclose, pi, radians, sin

import bpy
from liquids import clear_wall, liquid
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
    """Measure tissue fit, both submerged positions, the turn between them and the room for the risen water."""
    water_top = max(p.co.z for p in water.data.vertices)
    tub_floor = max((face for face in tub.data.polygons if face.normal.z > 0.99), key=lambda face: face.area).center.z
    if not isclose(water_top - tub_floor, 10, abs_tol=0.00001):
        raise ValueError("The water layer must match the illustrated 10 cm depth")

    radius = d["tissue_radius"]
    height, base, rim, wall = d["cup_height"], d["cup_base_radius"], d["cup_rim_radius"], d["cup_wall"]
    vertices = [p.co for p in tissue.data.vertices]
    spread = max(Vector((p.x, p.y)).length for p in vertices)
    if spread > radius or spread >= base - wall or max(p.z for p in vertices) > height - 2 * wall + 0.00001:
        raise ValueError("The tissue must fit near the inside of the closed base")

    floors, sides, depths = [], [], []
    # Check every degree because the cup can pass closest to the floor before it reaches its final angle.
    for angle in range(d["side_degrees"] + 1):
        c, s = cos(radians(angle)), sin(radians(angle))
        centre = d["straight_rim_z"] + (d["side_rim_z"] - d["straight_rim_z"]) * angle / d["side_degrees"]
        points = [(p.co.x * c + p.co.z * s, p.co.y, centre - p.co.x * s + p.co.z * c) for p in cup.data.vertices]
        floors.append(min(z for _, _, z in points) - tub_floor)
        sides.append(d["tub_radius"] - d["wall"] - max(Vector((x, y)).length for x, y, _ in points))
        depths.append(water_top - max(z for _, _, z in points))
    if min(*floors, *sides) <= 0:
        raise ValueError("Cup intersects the tub during the turn")
    if min(depths[0], depths[-1]) <= 0:
        raise ValueError("The cup must be completely below the surface when straight and on its side")

    # Allow for the cup and about as much hand again, which both push the surface up.
    cup_volume = pi * height * (rim**2 + rim * base + base**2) / 3
    rise = 2 * cup_volume / (pi * (d["tub_radius"] - d["wall"]) ** 2)
    spare = d["tub_height"] - water_top - rise
    if spare <= 1:
        raise ValueError("Leave at least 1 cm between the risen water and the tub rim")
    print(f"Cup below water: straight {depths[0]:.2f} cm, on its side {depths[-1]:.2f} cm")
    print(f"Tissue span {2 * spread:.2f} cm fits inside closed base {2 * (base - wall):.2f} cm wide")
    print(f"Cup clears floor by {min(floors):.2f} cm and wall by {min(sides):.2f} cm through the turn")
    print(f"Water rises about {rise:.2f} cm with cup and hand and stays {spare:.2f} cm below the rim")


def assemble() -> None:
    """Stand the cup with its tissue beside the filled tub, so the picture keeps the result open."""
    d = dimensions()
    r, h, wall = d["tub_radius"], d["tub_height"], d["wall"]
    tub_finish = material("Clear plastic tub", (0.90, 0.97, 0.99), (1, 1, 1), 0, 0.09)
    cup_finish = material("Clear plastic cup", (0.90, 0.97, 0.99), (1, 1, 1), 0, 0.09)
    water_finish = material("Water", (0.60, 0.85, 0.92), (1, 1, 1), 0, 0.06)
    clear_wall(tub_finish)
    clear_wall(cup_finish)
    liquid(water_finish, (0.46, 0.80, 0.95))

    tub = _vessel("Tub", [(r - 0.3, 0), (r, 0.35), (r, h), (r - wall, h), (r - wall, 0.4), (r - 0.4, wall)], tub_finish)
    water = _vessel(
        "Water", [(r - 0.402, wall), (r - wall - 0.002, 0.4), (r - wall - 0.002, d["water_z"])], water_finish
    )
    t = d["cup_wall"]
    a, b, top = d["cup_rim_radius"], d["cup_base_radius"], d["cup_height"]
    cup = _vessel(
        "Inverted cup",
        [(b - t, top), (b, top - t), (a, 0.12), (a + 0.06, 0), (a - t, 0), (b - t, top - 2 * t)],
        cup_finish,
        inverted=True,
    )
    # An irregular surface distinguishes crumpled tissue from a solid white disk.
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=5)
    tissue = bpy.context.object
    tissue.name = "Crumpled tissue"
    for p in tissue.data.vertices:
        x, y, z = p.co
        folds = abs(sin(5 * x + 3 * y + 1)) + abs(sin(4 * y - 6 * z)) + abs(sin(7 * z + 4 * x + 2))
        w = 0.72 + 0.09 * folds
        p.co = (
            x * d["tissue_radius"] * w,
            y * d["tissue_radius"] * w,
            top - 2 * t - (1 - z * w) * d["tissue_depth"] / 2,
        )
    tissue.data.update()
    tissue.data.materials.append(material("White tissue paper", (0.92, 0.91, 0.87), (45, 12, 12), 0.02))
    _check_fit(d, tub, cup, tissue, water)
    x, y = d["cup_place"]
    length, width, thick = d["towel"]
    cup.location = tissue.location = (x, y, thick)
    cloth = material("Teal cloth", (0.10, 0.42, 0.42), (9, 9, 9), 0.03)
    box("Towel", (x, y, thick / 2), (length, width, thick), cloth, 0.12)
    table = material("Pale limestone", (0.74, 0.73, 0.66), (3, 3, 3), 0.014)
    box("Table", (0, 0, -1), (250, 250, 2), table, 0)
    target = (-5, 0, 5)
    light((-26, -14, 26), target, 7800, 15)
    light((16, 17, 24), target, 7200, 14)
    light((14, -18, 12), target, 2600, 12)
