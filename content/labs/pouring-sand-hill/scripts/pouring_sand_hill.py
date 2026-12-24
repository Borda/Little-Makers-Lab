"""Stage a sand hill, a parked toy car and a second full mug on a tray.

Purpose: Check that one and two mugs of sand fit the tray and that the second hill can reach the car.
Scope: Geometry comes from the lab dimensions in centimetres. Each hill is a cone with the listed volume and slope.
    The model does not simulate pouring or sliding.
Usage: Run make model pouring-sand-hill or make render pouring-sand-hill from the repository root.
Outputs: Add the tray, the first hill, the car, the full mug and a lit tabletop to Blender.
Failure: Raise ValueError when a size, contact or clearance would spoil the test or the safety rule.
Used by: The shared studio renderer that prepares the opening for the sand mountain card.
"""

from math import cos, exp, hypot, pi, radians, sin, tan, tau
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


def _hill_size(volume: float, slope: float) -> tuple[float, float]:
    """Return the radius and height of a cone of sand."""
    radius = (3 * volume / (pi * tan(slope))) ** (1 / 3)
    return radius, radius * tan(slope)


def _heap(name: str, radius: float, height: float, finish: bpy.types.Material, seed: int) -> bpy.types.Object:
    """Shape a cone with a blunt tip and an uneven, grainy surface."""
    rng = Random(seed)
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
    return _mesh(name, points, faces, finish)


def _stray_grains(centre: float, radius: float, finish: bpy.types.Material) -> None:
    """Scatter a few loose grains just outside the foot of the hill."""
    rng = Random(4)
    points: list[tuple] = []
    faces: list[tuple] = []
    for _ in range(420):
        angle, away = rng.uniform(0, tau), radius * (0.98 + abs(rng.gauss(0, 0.05)))
        x, y, s = centre + away * cos(angle), away * sin(angle), rng.uniform(0.035, 0.07)
        k = len(points)
        points += [(x + s, y, s), (x, y + s, s), (x - s, y, s), (x, y - s, s), (x, y, 2 * s), (x, y, 0)]
        faces += [(k + a, k + (a + 1) % 4, k + 4) for a in range(4)] + [
            (k + (a + 1) % 4, k + a, k + 5) for a in range(4)
        ]
    _mesh("Loose grains", points, faces, finish)


def _car(x: float, size: list) -> None:
    """Build a small saloon car with its nose towards the hill."""
    length, width, height = size
    red = material("Red plastic paint", (0.75, 0.05, 0.035), (5, 5, 5), 0.001, 0.25, finish="plastic")
    window = material("Pale window plastic", (0.45, 0.66, 0.75), (5, 5, 5), 0.001, 0.15)
    tyre = material("Tyre rubber", (0.03, 0.04, 0.05), (9, 9, 9), 0.004)
    hub = material("Pale plastic hub", (0.8, 0.83, 0.85), (9, 9, 9), 0.002)
    wheel = 0.26 * height
    box("Car body", (x, 0, wheel + 0.27 * height), (length, width - 0.3, 0.4 * height), red, 0.35)
    half, low, top = 0.5 * width - 0.32, wheel + 0.42 * height, height
    outline = [(-0.27, low), (0.26, low), (0.13, top), (-0.16, top)]
    points = [(x + a * length, side * (half if z == low else half - 0.2), z) for side in (-1, 1) for a, z in outline]
    faces = [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)]
    cabin = _mesh("Car cabin", points, faces, red)
    for face in cabin.data.polygons:
        face.use_smooth = False
    soft = cabin.modifiers.new("Soft edges", "BEVEL")
    soft.width, soft.segments = 0.12, 3
    for left, right in ((-0.2, -0.03), (0.0, 0.17)):
        panes = []
        for a, z in ((left, 0), (right, 0), (min(right, 0.095), 1), (max(left, -0.13), 1)):
            share = 0.16 + 0.62 * z
            panes.append((x + a * length, -half + 0.2 * share - 0.025, low + share * (top - low)))
        _mesh("Side window", panes, [(0, 1, 2, 3)], window)
    for end in (-0.29, 0.29):
        for side in (-1, 1):
            for name, radius, depth, out, finish in (
                ("Wheel", wheel, 0.7, 0, tyre),
                ("Hub", 0.45 * wheel, 0.72, 0, hub),
            ):
                bpy.ops.mesh.primitive_cylinder_add(
                    vertices=48,
                    radius=radius,
                    depth=depth,
                    location=(x + end * length, side * (width / 2 - 0.35 + out), wheel),
                    rotation=(pi / 2, 0, 0),
                )
                bpy.context.object.name = f"Car {name.lower()}"
                bpy.context.object.data.materials.append(finish)


def _check(d: dict) -> tuple[float, float, float]:
    """Compare both hills, the car and the mug with the tray.

    Return the first hill and the place of the car.
    """
    slope, volume = radians(d["slope_degrees"]), d["mug_volume"]
    first, height = _hill_size(volume, slope)
    second, _ = _hill_size(2 * volume, slope)
    half, depth = d["tray"][0] / 2, d["tray"][1] / 2
    length = d["car"][0]
    car_x = d["hill_x"] - first - d["car_gap"] - length / 2
    if length <= d["child_mouth"]:
        raise ValueError("The car must be longer than a child's mouth")
    if second + 2 > depth or d["hill_x"] + second > half or car_x - length / 2 < -half:
        raise ValueError("Two mugs of sand and the car must fit the tray")
    if second - first < 3 * d["car_gap"]:
        raise ValueError("The second mug must bring sand well past the front of the car")
    if (pi * (d["mug_radius"] - 0.3) ** 2) * (d["mug_height"] - 1.5) < volume:
        raise ValueError("The mug is too small for its sand")
    if d["mug_x"] - d["mug_radius"] < d["hill_x"] + first + 0.3 or d["mug_x"] + d["mug_radius"] + 2.8 > half:
        raise ValueError("The full mug must stand clear of the hill and the rim")
    print(f"One mug: {2 * first:.1f} cm wide, {height:.1f} cm tall. Two mugs: {2 * second:.1f} cm wide")
    return first, height, car_x


def assemble() -> None:
    """Show the first hill with the car parked at its foot before the second mug is poured."""
    d = dimensions()
    first, height, car_x = _check(d)
    width, depth = d["tray"]
    rim, wall = d["tray_rim"], d["tray_wall"]
    teal = material("Pale turquoise plastic tray", (0.24, 0.58, 0.56), (7, 7, 7), 0.004, 0.4)
    box("Tray floor", (0, 0, -wall / 2), (width + 2 * wall, depth + 2 * wall, wall), teal, 0.15)
    for side in (-1, 1):
        box(
            "Short rim",
            (side * (width + wall) / 2, 0, rim / 2 - wall / 2),
            (wall, depth + 2 * wall, rim + wall),
            teal,
            0.2,
        )
        box(
            "Long rim",
            (0, side * (depth + wall) / 2, rim / 2 - wall / 2),
            (width + 2 * wall, wall, rim + wall),
            teal,
            0.2,
        )

    sand = material("Dry play sand", (0.80, 0.56, 0.27), (14, 14, 14), 0.02)
    hill = _heap("Sand hill", first, height, sand, 9)
    hill.location.x = d["hill_x"]
    reach = max(hypot(v.co.x, v.co.y) for v in hill.data.vertices)
    if reach > first + d["car_gap"]:
        raise ValueError("The first hill must stop just before the car")
    _stray_grains(d["hill_x"], first, sand)
    _car(car_x, d["car"])

    glaze = material("Orange glazed mug", (0.75, 0.17, 0.06), (5, 5, 5), 0.002, finish="ceramic")
    m, h = d["mug_radius"], d["mug_height"]
    inner = m - 0.3
    outline = [(0, 0), (inner, 0), (m, 0.3), (m, h - 0.1), (m - 0.12, h), (inner, h - 0.1), (inner, 0.5), (0, 0.5)]
    _turned("Mug", outline, glaze).location.x = d["mug_x"]
    bpy.ops.mesh.primitive_torus_add(
        major_radius=2.3, minor_radius=0.45, location=(d["mug_x"] + m, 0, h / 2), rotation=(pi / 2, 0, 0)
    )
    bpy.context.object.name = "Mug handle"
    bpy.context.object.data.materials.append(glaze)
    load = _heap("Sand in the mug", inner - 0.02, 0.9, sand, 3)
    load.scale = (0.94, 0.94, 1)
    load.location = (d["mug_x"], 0, h - 1.1)
    _turned(
        "Sand below the rim", [(0, 0.5), (inner - 0.02, 0.5), (inner - 0.02, h - 1), (0, h - 1)], sand
    ).location.x = d["mug_x"]

    surface = material("Pale maple tabletop", (0.72, 0.55, 0.36), (0.3, 9, 9), 0.004, 0.5)
    box("Table", (0, 0, -wall - 1), (130, 100, 2), surface, 0.15)
    light((-22, -20, 26), (0, 0, 2), 9000, 12)
    light((20, 8, 26), (2, 0, 3), 3800, 16)
