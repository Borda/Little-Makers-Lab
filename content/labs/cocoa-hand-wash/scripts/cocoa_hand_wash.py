"""Model two shallow washing bowls with a soap bottle and a teaspoon of cocoa.

Purpose: Check that a child's palm can circle on the bottom of each bowl without spilling the water.
Scope: Blender revolves two equal plastic bowls and fills both to one level. Foam marks the soapy one. The scene
    uses centimetres. How much cocoa water or soap removes needs a physical trial.
Usage: Run make model cocoa-hand-wash or make render cocoa-hand-wash from the repository root.
Outputs: Populate the shared studio with the bowls, water, foam, soap bottle, teaspoon, towel and a tabletop.
Failure: Touching parts, a spilling level or a bottom too small for a circling palm raise ValueError.
Used by: The local studio workflow for the cocoa-hand-wash lab's illustrated opening.
"""

from math import cos, pi, radians, sin

import bpy
from liquids import liquid
from studio import box, dimensions, light, material


def _revolve(
    name: str, profile: list[tuple[float, float]], place: tuple, finish: bpy.types.Material, flat: float = 1
) -> None:
    """Turn a list of radii and heights around an upright axis; flat squeezes the depth."""
    n = 72
    points = [(r * cos(2 * pi * j / n), flat * r * sin(2 * pi * j / n), z) for r, z in profile for j in range(n)]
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


def _ball(name: str, place: tuple, size: tuple, finish: bpy.types.Material) -> None:
    """Add one smooth ellipsoid."""
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=place, segments=32, ring_count=16)
    part = bpy.context.object
    part.name = name
    part.scale = size
    part.data.materials.append(finish)
    for face in part.data.polygons:
        face.use_smooth = True


def _bottle(x: float, y: float, base: float, width: float, height: float) -> None:
    """Stand the soap bottle beside the soapy bowl."""
    green = material("Green moulded plastic", (0.2, 0.55, 0.22), (5, 5, 5), 0.003)
    white = material("White moulded plastic", (0.86, 0.87, 0.86), (5, 5, 5), 0.003)
    red = material("Red moulded plastic", (0.76, 0.09, 0.06), (5, 5, 5), 0.003)
    r = width / 2
    neck, cap = 0.7 * height, 0.86 * height
    body = [(0, 0), (0.88 * r, 0), (r, 0.5), (r, 0.25 * height), (0.88 * r, 0.38 * height), (r, 0.55 * height)]
    body += [(0.86 * r, neck - 0.4), (0.4 * r, neck), (0, neck)]
    _revolve("Soap bottle", body, (x, y, base), green, 0.6)
    _revolve("Soap collar", [(0, neck), (0.42 * r, neck), (0.42 * r, cap), (0, cap)], (x, y, base), white)
    _revolve("Soap nozzle", [(0, cap), (0.24 * r, cap), (0.2 * r, height), (0, height)], (x, y, base), red)


def _spoon(x: float, y: float, base: float, length: float) -> None:
    """Lay the teaspoon on the towel with a heap of cocoa in its bowl, which points to the right."""
    steel = material("Brushed steel", (0.62, 0.66, 0.7), (60, 4, 4), 0.002)
    brown = material("Cocoa powder", (0.2, 0.075, 0.025), (60, 60, 60), 0.05)
    bowl = 0.17 * length
    _ball("Teaspoon bowl", (x + length / 2 - bowl, y, base + 0.45), (bowl, 0.68 * bowl, 0.45), steel)
    _ball("Cocoa", (x + length / 2 - bowl, y, base + 0.75), (0.84 * bowl, 0.56 * bowl, 0.62), brown)
    shaft = length - 1.8 * bowl
    box("Teaspoon handle", (x - length / 2 + shaft / 2, y, base + 0.3), (shaft, 0.9, 0.3), steel, 0.12)


def assemble() -> None:
    """Check clearances, the water level and the room for a circling palm before placing the scene."""
    d = dimensions()
    rim, height, wall, depth = d["opening"] / 2, d["height"], d["wall"], d["water_depth"]
    thick = d["towel_thickness"]
    outer = rim + wall
    heel = 0.68 * rim
    left, right = d["centres"]
    gap = right - left - 2 * outer
    if gap < d["hand_width"]:
        raise ValueError("Leave a hand's width between the bowls so that the arms do not cross")
    surface = heel - wall + (rim - heel + wall) * (depth - wall) / (height - wall)
    if 2 * (heel - wall) < d["hand_width"] + 5:
        raise ValueError("A palm needs 5 cm to spare on the bottom of the bowl to run in a circle")
    if d["opening"] < d["hand_length"] + 2:
        raise ValueError("The whole hand must fit inside the rim")
    if height - depth < 4:
        raise ValueError("Leave at least 4 cm above the water so that a circling hand does not make it spill")
    bottle = d["bottle_centre"]
    if bottle - d["bottle_width"] / 2 - right - outer < 1:
        raise ValueError("The soap bottle must stand clear of the bowl")
    if max(outer - left, bottle + d["bottle_width"] / 2) >= d["towel_width"] / 2 or outer >= d["towel_depth"] / 2:
        raise ValueError("Every part must stand wholly on the towel")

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
    fill = [(0, wall + 0.01), (heel - wall - 0.01, wall + 0.01), (surface - 0.01, depth), (0, depth)]
    water = material("Water", (0.79, 0.94, 0.99), (1, 1, 1), 0)
    liquid(water)
    pale = material("White moulded plastic bowl", (0.86, 0.87, 0.86), (5, 5, 5), 0.003)
    back = 2.5
    for name, x in (("plain", left), ("soapy", right)):
        _revolve(f"Bowl for the {name} water", shell, (x, back, thick), pale)
        _revolve(f"The {name} water", fill, (x, back, thick), water)
    foam = material("Soap foam", (0.95, 0.97, 1), (1, 1, 1), 0)
    for turn in range(0, 360, 9):
        reach, size = surface - 0.9 - 0.7 * (turn % 4), 0.35 + 0.1 * (turn % 5)
        place = (right + reach * cos(radians(turn)), back + reach * sin(radians(turn)), thick + depth)
        _ball("Foam bubble", place, (size, size, 0.7 * size), foam)
    _bottle(bottle, back + 3, thick, d["bottle_width"], d["bottle_height"])
    _spoon((left + right) / 2, -13, thick, d["spoon_length"])

    cloth = material("Turquoise towel", (0.32, 0.66, 0.62), (30, 30, 30), 0.05)
    box("Towel", (0, 0, thick / 2), (d["towel_width"], d["towel_depth"], thick), cloth, 0.25)
    maple = material("Maple table", (0.78, 0.6, 0.4), (0.2, 9, 6), 0.009)
    box("Table", (0, 0, -1), (170, 100, 2), maple, 0.2)
    light((-30, -45, 60), (0, 0, 4), 14000, 35)
    litres = pi * (depth - wall) / 3 * (surface**2 + surface * (heel - wall) + (heel - wall) ** 2) / 1000
    print(f"Gap {gap:.1f} cm, flat bottom {2 * (heel - wall):.1f} cm across, {litres:.2f} l in each bowl")
