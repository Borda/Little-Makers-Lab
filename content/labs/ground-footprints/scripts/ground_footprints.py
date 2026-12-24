"""Stage shoes, a stick, a cup and a jug of water on a bare patch of garden soil.

Purpose: Check that the patch holds three separate places for a shoe and that the water turns one place into mud.
Scope: Geometry comes from the lab dimensions in centimetres. The share of water in the soil uses an estimated crumb
    density. The model does not simulate soil strength or predict the depth of a print.
Usage: Run make model ground-footprints or make render ground-footprints from the repository root.
Outputs: Add the level soil before the first step, the grass around it, the shoes and the tools to Blender.
Failure: Raise ValueError when a place, an amount of water, a contact or a clearance would spoil the test.
Used by: The shared studio renderer that prepares the opening for the footprint card.
"""

from math import cos, pi, radians, sin, tau
from random import Random

import bpy
from studio import box, dimensions, material


def _mesh(name: str, points: list, faces: list, finish: bpy.types.Material, smooth: bool = True) -> bpy.types.Object:
    """Link a mesh with one finish to the scene."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.update()
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = smooth
    return part


def _rings(name: str, rings: list, finish: bpy.types.Material) -> bpy.types.Object:
    """Join closed rings of equally many points and cap both ends."""
    n = len(rings[0])
    faces = [
        (k * n + j, k * n + (j + 1) % n, (k + 1) * n + (j + 1) % n, (k + 1) * n + j)
        for k in range(len(rings) - 1)
        for j in range(n)
    ]
    caps = [tuple(reversed(range(n))), tuple(range((len(rings) - 1) * n, len(rings) * n))]
    return _mesh(name, [p for ring in rings for p in ring], faces + caps, finish)


def _turned(name: str, x: float, profile: list, finish: bpy.types.Material) -> bpy.types.Object:
    """Revolve a profile of radius and height around an upright axis at x."""
    n = 72
    rings = [[(x + r * cos(tau * j / n), r * sin(tau * j / n), z) for j in range(n)] for r, z in profile]
    return _rings(name, rings, finish)


def _check_places(d: dict) -> None:
    """Check the room for the shoes and the amount of water in each muddy place."""
    width, depth = d["patch"]
    spot = d["spot"]
    if d["spots"] * spot > width or 2 * spot > depth:
        raise ValueError("The patch must hold the dry place and both muddy places in two rows")
    if max(d["largest_boot"]) + 2 > spot or 2 * d["largest_boot"][1] + 6 > spot:
        raise ValueError("Two prints of the largest shoe must fit side by side in one place")
    if d["loose_depth"] <= d["print_depth"] or d["print_depth"] <= 2 * d["lug_depth"]:
        raise ValueError("The mud must be deeper than the print and the print deeper than the sole pattern")
    dry = spot**2 * d["loose_depth"] * d["crumb_density"]
    shares = [d["start_water"] + cups * d["cup_volume"] / dry for cups in (d["first_cups"], d["later_cups"])]
    if not (0.2 <= shares[0] <= 0.3 and shares[1] >= 1.5 * shares[0]):
        raise ValueError("The first mud must be soft and the later one clearly wetter")
    if (d["first_cups"] + d["later_cups"]) * d["cup_volume"] > d["jug_volume"]:
        raise ValueError("The jug must hold the water for the test and the challenge")
    if min(2 * d["cup_radius"], d["stick"][0]) <= d["child_mouth"]:
        raise ValueError("The cup and the stick must be larger than a child's mouth")
    print(f"Water per mass of dry soil: {shares[0]:.0%} in the first mud, {shares[1]:.0%} in the later one")


def _ground(d: dict) -> None:
    """Lay level, crumbly soil flush with the surrounding grass."""
    width, depth = d["patch"]
    rng = Random(4)
    soil = material("Dry garden soil", (0.40, 0.25, 0.14), (9, 9, 9), 0.12)
    crumb = material("Crumbs of dry soil", (0.44, 0.28, 0.16), (9, 9, 9), 0.05)
    turf = material("Mown lawn", (0.10, 0.20, 0.03), (0.8, 0.8, 1), 0.4)
    box("Garden soil", (0, 0, -2), (width, depth, 4), soil, 0)
    box("Turf", (0, 60, -3.2), (420, 420, 6), turf, 0)
    points: list = []
    faces: list = []
    for _ in range(900):
        x, y = rng.uniform(-width / 2, width / 2), rng.uniform(-depth / 2, depth / 2)
        r, n = rng.uniform(0.12, 0.42), len(points)
        points += [(x + r * a, y + r * b, r * c * 0.7) for a, b, c in ((1, 0, 0), (0, 1, 0), (-1, 0, 0), (0, -1, 0))]
        points += [(x + 0.2 * r, y, r * 0.7), (x, y, -r * 0.5)]
        faces += [(n + i, n + (i + 1) % 4, n + 4) for i in range(4)]
    _mesh("Soil crumbs", points, faces, crumb, smooth=False)
    greens = [(0.17, 0.34, 0.05), (0.30, 0.43, 0.08), (0.07, 0.23, 0.03)]
    for shade, color in enumerate(greens):
        points, faces = [], []
        while len(faces) < 42000:
            x, y = rng.uniform(-105, 105), rng.uniform(-60, 150)
            if abs(x) < width / 2 + 0.4 and abs(y) < depth / 2 + 0.4:
                continue
            for _ in range(4):
                angle, n = rng.random() * tau, len(points)
                dx, dy = cos(angle), sin(angle)
                points += [(x - 0.17 * dy, y + 0.17 * dx, -0.3), (x + 0.17 * dy, y - 0.17 * dx, -0.3)]
                points.append((x + 1.3 * dx, y + 1.3 * dy, rng.uniform(1.2, 3.6)))
                faces.append((n, n + 1, n + 2))
        _mesh(f"Grass {shade}", points, faces, material(f"Grass {shade}", color, (3, 5, 5), 0.006))


def _shoe(d: dict, middle: tuple, turn: float) -> None:
    """Shape a sturdy shoe on a lugged sole that stands on the soil."""
    length, width = d["boot"]
    height, lug = d["boot_height"], d["lug_depth"]
    green = material("Green canvas shoe", (0.06, 0.40, 0.18), (14, 14, 14), 0.01)
    dark = material("Dark shoe lining", (0.03, 0.10, 0.06), (14, 14, 14), 0.01)
    white = material("White rubber sole", (0.80, 0.82, 0.82), (6, 6, 6), 0.002, 0.5)
    c, s = cos(turn), sin(turn)

    def place(x: float, y: float, z: float) -> tuple:
        return middle[0] + c * x - s * y, middle[1] + s * x + c * y, z

    n = 64
    # Outline of a foot: the heel is narrower than the ball and both ends are round.
    outline = []
    for j in range(n):
        angle = tau * j / n
        x = abs(cos(angle)) ** 0.8 * (1 if cos(angle) > 0 else -1)
        y = abs(sin(angle)) ** 0.8 * (1 if sin(angle) > 0 else -1)
        outline.append((x * length / 2, y * width / 2 * (0.88 + 0.12 * x)))
    sole = 2.0
    levels = [(lug, 0.98), (lug + 0.15, 1), (sole + 0.25, 1), (sole + 0.4, 0.97)]
    base = _rings("Shoe sole", [[place(x * k, y * k, z) for x, y in outline] for z, k in levels], white)
    for i in range(9):
        x = (i - 4) * length / 10
        box("Sole lug", place(x, 0, lug / 2 + 0.05), (1.1, width * (0.72 + 0.01 * i), lug + 0.1), white, 0.08)
        bpy.context.object.rotation_euler.z = turn

    # The upper narrows from the whole sole to the ankle opening above the heel.
    rings = []
    for step in range(25):
        t = step / 24
        reach = length * (0.485 - 0.255 * t**0.62)
        shift = -length * 0.245 * t**0.62
        side = 0.95 - 0.33 * t**1.4
        ring = []
        for x, y in outline:
            across = x / (length / 2)
            z = sole + 0.3 + (height - sole - 0.3) * t * (1 - 0.10 * across * t)
            ring.append(place(shift + across * reach, y * side, z))
        rings.append(ring)
    upper = _rings("Shoe upper", rings, green)
    top = rings[-1]
    centre = [sum(p[i] for p in top) / n for i in range(3)]
    inner = [tuple(centre[i] + (p[i] - centre[i]) * 0.84 + (0.06 if i == 2 else 0) for i in range(3)) for p in top]
    deep = [(p[0], p[1], p[2] - 0.05) for p in inner]
    _rings("Shoe opening", [deep, inner], dark)
    for i in range(4):
        t = 0.80 - 0.17 * i
        front = length * (0.485 - 0.255 * t**0.62) - length * 0.245 * t**0.62
        z = sole + 0.3 + (height - sole - 0.3) * t * (1 - 0.10 * t)
        curve = bpy.data.curves.new("Shoelace", "CURVE")
        curve.dimensions, curve.bevel_depth = "3D", 0.2
        lace = curve.splines.new("NURBS")
        lace.points.add(4)
        for point, (y, back) in zip(lace.points, ((-1.9, 0.75), (-1.1, 0.18), (0, -0.12), (1.1, 0.18), (1.9, 0.75))):
            point.co = (*place(front - back, y, z + 0.12), 1)
        lace.use_endpoint_u = True
        curve.materials.append(white)
        bpy.context.collection.objects.link(bpy.data.objects.new("Shoelace", curve))
    bpy.context.view_layer.update()
    xs = [(v.co.x - middle[0]) * c + (v.co.y - middle[1]) * s for v in base.data.vertices]
    if abs(max(xs) - min(xs) - length) > 0.05 or min(v.co.z for v in upper.data.vertices) < lug:
        raise ValueError("The shoe must keep its measured length and stand on the lugs of its sole")


def _tools(d: dict) -> None:
    """Lay down the stick and stand the empty cup and the full jug behind it."""
    if d["cup_x"] + d["cup_radius"] + 3 > d["jug_x"] - d["jug_radius"] - 1 or d["jug_x"] + 14 > d["patch"][0] / 2:
        raise ValueError("The cup and the jug must stand apart inside the patch")
    wood = material("Peeled wooden stick", (0.50, 0.28, 0.13), (0.4, 9, 9), 0.02)
    length, thick = d["stick"]
    x, y = d["stick_place"]
    rng, n, r = Random(2), 20, thick / 2
    rings = []
    for i in range(24):
        t = i / 23
        bend, k = 0.35 * sin(5 * t), r * rng.uniform(0.9, 1)
        z = r * 0.94
        rings.append(
            [(x + length * (t - 0.5), y + bend + k * cos(tau * j / n), z + k * sin(tau * j / n)) for j in range(n)]
        )
    _rings("Stick", rings, wood)

    blue = material("Blue plastic cup", (0.05, 0.30, 0.68), (5, 5, 5), 0.001, 0.3, finish="plastic")
    a, h = d["cup_radius"], d["cup_height"]
    b, wall = 0.74 * a, 0.1
    volume = pi * h * (a * a + a * b + b * b) / 3
    if not 0.98 * d["cup_volume"] <= volume <= 1.25 * d["cup_volume"]:
        raise ValueError(f"The cup holds {volume:.0f} ml instead of {d['cup_volume']} ml")
    cup = [
        (0.01, 0),
        (b, 0),
        (a, h),
        (a + 0.15, h),
        (a + 0.15, h + 0.2),
        (a - wall, h + 0.2),
        (b - wall, 0.2),
        (0.01, 0.2),
    ]
    _turned("Cup", d["cup_x"], cup, blue)

    white = material("White plastic jug", (0.82, 0.84, 0.84), (5, 5, 5), 0.001, 0.3, finish="plastic")
    water = material("Water", (0.16, 0.50, 0.74), (3, 3, 3), 0.001, 0.08)
    r, h, x = d["jug_radius"], d["jug_height"], d["jug_x"]
    inner = r - 0.25
    level = 0.3 + d["jug_volume"] / (pi * inner**2)
    if level > h - 1:
        raise ValueError("The jug is too small for its water")
    outline = [(0.01, 0), (r, 0), (r, h), (inner, h), (inner, 0.3), (0.01, 0.3)]
    jug = _turned("Jug", x, outline, white)
    for v in jug.data.vertices:
        reach = max(0.0, (x - v.co.x) / r) ** 14 * max(0.0, (v.co.z - 0.75 * h) / (0.25 * h))
        v.co.x -= 1.6 * reach
    _turned("Water in the jug", x, [(0.01, 0.3), (inner, 0.3), (inner, level), (0.01, level)], water)
    curve = bpy.data.curves.new("Jug handle", "CURVE")
    curve.dimensions, curve.bevel_depth = "3D", 0.75
    handle = curve.splines.new("BEZIER")
    handle.bezier_points.add(2)
    for point, (dx, z) in zip(handle.bezier_points, ((r - 0.1, 0.82 * h), (r + 5, 0.55 * h), (r - 0.1, 0.25 * h))):
        point.co = (x + dx, 0, z)
        point.handle_left_type = point.handle_right_type = "AUTO"
    curve.materials.append(white)
    bpy.context.collection.objects.link(bpy.data.objects.new("Jug handle", curve))


def assemble() -> None:
    """Show the level soil and everything the child brings, before the first step."""
    d = dimensions()
    _check_places(d)
    _ground(d)
    turn = radians(-24)
    gap = d["boot"][1] + 3
    for side in (-0.5, 0.5):
        _shoe(d, (d["boot_x"] - side * gap * sin(turn), side * gap * cos(turn), 0), turn)
    _tools(d)
    bpy.ops.object.light_add(type="SUN", location=(-80, -70, 110))
    sun = bpy.context.object
    sun.rotation_euler = (-sun.location).to_track_quat("-Z", "Y").to_euler()
    sun.data.energy, sun.data.angle, sun.data.color = 3.6, 0.06, (1, 0.92, 0.80)
