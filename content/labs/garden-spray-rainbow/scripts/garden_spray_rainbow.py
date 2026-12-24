"""Stage a child who faces their own shadow on a lawn and sprays a fine mist.

Purpose: Check that the shadow is a usable guide and that the mist reaches the rainbow angle in one direction only.
Scope: Work in centimetres with the feet at the origin and the shadow along x. The drops fill an assumed cone. The
    model compares angles from the eye and does not render colours or simulate a real spray.
Usage: Run make model garden-spray-rainbow or make render garden-spray-rainbow from the repository root.
Outputs: Print the shadow length and the counts of drops at the rainbow angle, and leave the scene in the studio.
Failure: Raise an error when the shadow is shorter than the child or reaches the hedge, when the mist touches the
    hedge, or when the two directions do not differ for the range of Sun heights on the card.
Used by: The studio for the opening picture of the garden rainbow card.
"""

from math import acos, cos, degrees, pi, radians, sin, tan
from random import Random

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _oval(name: str, center: tuple, size: tuple, finish: bpy.types.Material) -> None:
    """Add one smooth rounded part."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=0.5, location=center)
    part = bpy.context.object
    part.name = name
    part.dimensions = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    part.data.materials.append(finish)
    for face in part.data.polygons:
        face.use_smooth = True


def _limb(name: str, points: list, radius: float, finish: bpy.types.Material) -> None:
    """Sweep a round bar along straight pieces and round every joint."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 8
    spline = curve.splines.new("POLY")
    spline.points.add(len(points) - 1)
    for node, point in zip(spline.points, points):
        node.co = (*point, 1)
    limb = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(limb)
    curve.materials.append(finish)
    for point in points:
        _oval(f"{name} joint", point, (2 * radius,) * 3, finish)


def _mesh(name: str, vertices: list, faces: list, finishes: list, rng: Random) -> None:
    """Batch many small faces in one mesh with mixed finishes."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    bpy.context.collection.objects.link(bpy.data.objects.new(name, mesh))
    for finish in finishes:
        mesh.materials.append(finish)
    mesh.polygons.foreach_set("material_index", [rng.randrange(len(finishes)) for _ in faces])


def _lawn(rng: Random) -> None:
    """Lay short, pale grass so the shadow stays readable."""
    turf = material("Mown lawn", (0.30, 0.46, 0.13), (0.4, 0.4, 1), 0.3)
    box("Turf", (100, 200, -4), (1100, 1000, 8), turf, 0)
    vertices: list[tuple] = []
    faces: list[tuple] = []
    for _ in range(60000):
        x, y, angle = rng.uniform(-170, 330), rng.uniform(-110, 330), rng.random() * 2 * pi
        dx, dy, n = cos(angle), sin(angle), len(vertices)
        vertices += [
            (x - 0.25 * dy, y + 0.25 * dx, 0),
            (x + 0.25 * dy, y - 0.25 * dx, 0),
            (x + dx, y + dy, rng.uniform(1, 2.6)),
        ]
        faces.append((n, n + 1, n + 2))
    greens = [(0.36, 0.54, 0.15), (0.42, 0.58, 0.18), (0.29, 0.47, 0.12)]
    _mesh("Grass", vertices, faces, [material("Grass", g, (3, 5, 5), 0.006) for g in greens], rng)


def _hedge(d: dict, rng: Random) -> None:
    """Grow a clipped dark hedge that begins at the given distance ahead of the child."""
    depth, width, height = d["hedge"][1], d["hedge"][0], d["hedge"][2]
    x0 = d["hedge_distance"]
    core = material("Dark hedge", (0.03, 0.09, 0.02), (4, 4, 4), 0.2)
    box("Hedge core", (x0 + depth / 2 + 3, 40, height / 2), (depth - 6, width - 6, height - 6), core, 6)
    vertices: list[tuple] = []
    faces: list[tuple] = []
    for _ in range(26000):
        side = rng.randrange(3)
        x = rng.uniform(x0, x0 + depth) if side else x0 + rng.uniform(0, 5)
        y = rng.uniform(40 - width / 2, 40 + width / 2) if side != 1 else 40 - width / 2 + rng.uniform(0, 5)
        z = rng.uniform(2, height) if side != 2 else height - rng.uniform(0, 5)
        a = Vector((rng.uniform(-1, 1), rng.uniform(-1, 1), rng.uniform(-0.5, 1))).normalized()
        b = a.cross(Vector((rng.uniform(-1, 1), rng.uniform(-1, 1), 0.3))).normalized()
        base, n = Vector((x, y, z)), len(vertices)
        vertices += [tuple(base), tuple(base + 2.4 * a + 1.2 * b), tuple(base + 5 * a), tuple(base + 2.4 * a - 1.2 * b)]
        faces.append((n, n + 1, n + 2, n + 3))
    greens = [(0.05, 0.17, 0.03), (0.08, 0.23, 0.04), (0.04, 0.13, 0.03)]
    _mesh("Hedge leaves", vertices, faces, [material("Hedge leaf", g, (3, 5, 5), 0.006) for g in greens], rng)


def _child(d: dict) -> None:
    """Stand the child in profile, facing along x, with both hands on the bottle."""
    skin = material("Figure skin", (0.86, 0.56, 0.38), (8, 8, 8), 0.004)
    hair = material("Brown painted hair", (0.24, 0.105, 0.045), (8, 8, 8), 0.01)
    ink = material("Ink eye", (0.03, 0.06, 0.11), (8, 8, 8), 0.004)
    shirt = material("Green cotton shirt", (0.2, 0.55, 0.3), (18, 18, 18), 0.01)
    denim = material("Blue denim", (0.1, 0.28, 0.58), (18, 18, 18), 0.01)
    violet = material("Violet shoe", (0.42, 0.28, 0.7), (8, 8, 8), 0.004)
    nx, nz = d["nozzle"]
    for y in (-6, 6):
        _limb("Leg denim", [(0, y, 52), (1, y, 28), (0, y, 8)], 4.8, denim)
        _oval("Shoe violet", (4, y, 3.6), (19, 8.5, 7.2), violet)
    box("Shirt cotton body", (0, 0, 69), (15, 22, 36), shirt, 5)
    _limb("Neck skin", [(0, 0, 84), (0, 0, 93)], 3.4, skin)
    # The near hand works the trigger and the far hand supports the bottle.
    for y, grip in ((-9, nz - 8), (9, nz - 18)):
        side = -1 if y < 0 else 1
        _limb("Sleeve cotton", [(0, y, 82), (13, side * 10, 78)], 3.5, shirt)
        _limb("Arm skin", [(13, side * 10, 78), (nx - 13, side * 4.5, grip)], 2.3, skin)
        _oval("Hand skin", (nx - 10.5, side * 3.3, grip), (6.5, 5, 6.5), skin)
    z = d["child_height"] - 12.5
    _oval("Head skin", (0, 0, z), (20, 19, 23), skin)
    _oval("Hair", (-2.6, 0, z + 3.4), (19.8, 21.4, 19.6), hair)
    _oval("Nose skin", (10.2, 0, z - 1), (3, 2.6, 2.8), skin)
    for side in (-1, 1):
        _oval("Ink eye", (8.4, side * 4.2, z + 1), (1.8, 2, 2.8), ink)
        _oval("Ear skin", (0, side * 9.6, z), (4, 2.4, 6), skin)
    if abs(z + 1 - 1 - d["eye_height"]) > 1.5:
        raise ValueError("The eyes of the figure must sit at the stated eye height")


def _bottle(d: dict) -> None:
    """Build the spray bottle with its nozzle mouth at the given point."""
    x, z = d["nozzle"]
    red = material("Red moulded plastic", (0.85, 0.18, 0.1), (5, 5, 5), 0.003, 0.37)
    clear = material("Pale plastic", (0.86, 0.93, 0.97), (5, 5, 5), 0.003, 0.3)
    water = material("Blue water band", (0.25, 0.6, 0.85), (5, 5, 5), 0.003, 0.25)
    box("Spray head", (x - 8, 0, z), (14, 5, 5), red, 1.2)
    box("Nozzle", (x - 0.6, 0, z), (1.2, 3.4, 3.4), clear, 0.4)
    box("Trigger", (x - 4.4, 0, z - 6), (1.4, 2.4, 8), red, 0.5)
    _limb("Bottle neck", [(x - 10.5, 0, z - 2), (x - 10.5, 0, z - 9)], 1.7, clear)
    box("Bottle top", (x - 10.5, 0, z - 13), (9, 7, 9), clear, 2.5)
    box("Bottle water", (x - 10.5, 0, z - 21.5), (9, 7, 9), water, 1.6)


def _drops(d: dict, count: int, rng: Random, pitch: float = 0) -> list:
    """Scatter drops evenly over an assumed cone ahead of the nozzle, tilted up by the given pitch."""
    x, z = d["nozzle"]
    spread = tan(radians(d["mist_half_angle"]))
    drops = []
    for _ in range(count):
        along = 6 + (d["mist_length"] - 6) * rng.random() ** 0.6
        reach, turn = along * spread * rng.random() ** 0.5, rng.random() * 2 * pi
        rise, lift = reach * sin(turn), radians(pitch)
        ahead, up = along * cos(lift) - rise * sin(lift), along * sin(lift) + rise * cos(lift)
        drops.append(Vector((x + ahead, reach * cos(turn), z + up)))
    return drops


def _at_bow(d: dict, drops: list, height: float, turned: bool) -> int:
    """Count the drops at the rainbow angle from the point opposite the Sun, as seen by the eye."""
    eye = Vector((d["eye_forward"], 0, d["eye_height"]))
    level, down = cos(radians(height)), -sin(radians(height))
    # The mist always lies ahead along x. Side-on, the light crosses it from one side.
    away = Vector((0, level, down)) if turned else Vector((level, 0, down))
    low, high = d["bow"]
    return sum(low <= degrees(acos((drop - eye).normalized().dot(away))) <= high for drop in drops)


def _check(d: dict, rng: Random) -> None:
    """Compare the two directions of the card and measure the shadow."""
    shadow = d["child_height"] / tan(radians(d["sun_elevation"]))
    if shadow <= d["child_height"]:
        raise ValueError("The shadow must be longer than the child")
    if max(shadow, d["nozzle"][0] + d["mist_length"]) >= d["hedge_distance"]:
        raise ValueError("The shadow and the mist must end before the hedge")
    clouds = [_drops(d, 20000, rng, pitch) for pitch in d["pitches"]]
    low, high = d["sun_range"]
    for height in range(low, high + 1, 5):
        facing = [_at_bow(d, drops, height, False) for drops in clouds]
        side = [_at_bow(d, drops, height, True) for drops in clouds]
        # At least one of the two sprays must show the bow, and none of them may show it side-on.
        if max(facing) < len(clouds[0]) / 100 or any(side):
            raise ValueError(f"Sun {height} degrees high: {facing} drops facing and {side} side-on")
        shares = ", ".join(f"{100 * count / len(clouds[0]):.1f} %" for count in facing)
        print(f"Sun {height} degrees high: drops at the bow facing, high then level: {shares}. Side-on: {sum(side)}")
    print(f"Shadow {shadow:.0f} cm for a child of {d['child_height']:g} cm")


def assemble() -> None:
    """Check the angles and stage the lawn, the hedge, the child and one cloud of mist."""
    d, rng = dimensions(), Random(7)
    _check(d, rng)
    _lawn(rng)
    _hedge(d, rng)
    _child(d)
    _bottle(d)
    mist = material("White water mist", (0.9, 0.96, 1), (5, 5, 5), 0.002, 0.2)
    vertices: list[tuple] = []
    faces: list[tuple] = []
    for drop in _drops(d, 1100, rng):
        n, r = len(vertices), rng.uniform(0.22, 0.6)
        corners = [(r, 0, 0), (-r, 0, 0), (0, r, 0), (0, -r, 0), (0, 0, r), (0, 0, -r)]
        vertices += [tuple(drop + Vector(c)) for c in corners]
        faces += [(n + a, n + b, n + c) for a in (0, 1) for b in (2, 3) for c in (4, 5)]
    _mesh("Mist", vertices, faces, [mist], rng)
    bpy.ops.object.light_add(type="SUN", location=(-300, 0, 300 * tan(radians(d["sun_elevation"]))))
    lamp = bpy.context.object
    lamp.rotation_euler = (-lamp.location).to_track_quat("-Z", "Y").to_euler()
    lamp.data.energy = 3.6
    lamp.data.angle = 0.02
    lamp.data.color = (1, 0.93, 0.8)
    # A weak, broad lamp opens the side that faces the reader.
    light((60, -420, 260), (40, 0, 60), 500000, 300)
