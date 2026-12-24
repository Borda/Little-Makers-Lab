"""Build the closed jar with a stone under rice before the first shake.

Purpose: Check that the stone suits the jar, the rice hides it and the grains have room to jump.
Scope: Geometry comes from the lab dimensions in centimetres. The stone starts on the floor against the front wall,
    where it can be seen from outside. The model does not simulate shaking or claim where the stone ends.
Usage: Run make model shaken-stones or make render shaken-stones from the repository root.
Outputs: Add a taped clear jar, rice, the stone, a pouring mug and a lit tabletop to Blender.
Failure: Raise ValueError when a size, contact or clearance would spoil the test or the safety rule.
Used by: The shared studio renderer that prepares the opening for the hidden stone card.
"""

from math import cos, isclose, pi, sin, tau
from random import Random

import bpy
from mathutils import Euler, Vector
from studio import box, dimensions, light, material


def _turned(name: str, profile: list, finish: bpy.types.Material) -> bpy.types.Object:
    """Revolve a profile of radius and height around the vertical axis."""
    n = 96
    points = [(r * cos(tau * j / n), r * sin(tau * j / n), z) for r, z in profile for j in range(n)]
    faces = [
        (k + j, k + (j + 1) % n, k + (j + 1) % n + n, k + j + n) for k in range(0, len(points) - n, n) for j in range(n)
    ]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.update()
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = abs(face.normal.z) < 0.2
    return part


def _stone(size: list, centre: tuple, finish: bpy.types.Material) -> bpy.types.Object:
    """Shape a smooth pebble whose limits match the listed size."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=1, location=centre)
    stone = bpy.context.object
    stone.name = "Smooth stone"
    for vertex in stone.data.vertices:
        # Exponents below one square the ellipsoid slightly and keep its limits.
        vertex.co = Vector([abs(c) ** 0.86 * (1 if c > 0 else -1) * s / 2 for c, s in zip(vertex.co, size)])
    stone.data.materials.append(finish)
    for face in stone.data.polygons:
        face.use_smooth = True
    return stone


def _grains(spots: list, finish: bpy.types.Material) -> None:
    """Join long grains at the given centres and heading angles into one mesh."""
    rng = Random(5)
    around, along = 6, [(-1, 0.0), (-0.7, 0.7), (0, 1), (0.7, 0.7), (1, 0.0)]
    points: list[Vector] = []
    faces: list[tuple[int, ...]] = []
    for centre, normal in spots:
        turn = normal.to_track_quat("Z", "Y") @ Euler((0, 0, rng.uniform(0, pi))).to_quaternion()
        start = len(points)
        for x, r in along:
            for j in range(around):
                angle = tau * j / around
                points.append(centre + turn @ Vector((0.33 * x, 0.12 * r * cos(angle), 0.1 * r * sin(angle))))
        faces += [
            (start + k * around + j, start + k * around + (j + 1) % around)
            + (start + (k + 1) * around + (j + 1) % around, start + (k + 1) * around + j)
            for k in range(len(along) - 1)
            for j in range(around)
        ]
    mesh = bpy.data.meshes.new("Rice grains")
    mesh.from_pydata(points, [], faces)
    mesh.update()
    for face in mesh.polygons:
        face.use_smooth = True
    mesh.materials.append(finish)
    bpy.context.collection.objects.link(bpy.data.objects.new("Rice grains", mesh))


def _check(d: dict, stone: bpy.types.Object, jar: bpy.types.Object, lid: bpy.types.Object) -> None:
    """Measure the finished meshes against the limits printed on the card."""
    bpy.context.view_layer.update()
    r, wall, rice = d["jar_radius"], d["wall"], d["rice_height"]
    points = [stone.matrix_world @ v.co for v in stone.data.vertices]
    low, high = min(p.z for p in points), max(p.z for p in points)
    reach = max((p.x**2 + p.y**2) ** 0.5 for p in points)
    longest = max(p.x for p in points) - min(p.x for p in points)
    if longest <= d["child_mouth"]:
        raise ValueError("The stone must be larger than a child's mouth")
    if longest >= 1.6 * r:
        raise ValueError("The stone needs room for grains beside it")
    if not isclose(low, wall, abs_tol=0.001) or not r - 0.12 < reach <= r + 0.001:
        raise ValueError("The stone must rest on the floor and touch the wall")
    if wall + rice - high < 3:
        raise ValueError("At least 3 cm of rice must cover the stone")
    if rice > 0.6 * d["jar_height"]:
        raise ValueError("Leave two fifths of the jar empty so that the rice can jump")
    rim = max(v.co.z for v in jar.data.vertices)
    if not isclose(min(v.co.z for v in lid.data.vertices if v.co.x**2 + v.co.y**2 < 0.01), rim, abs_tol=0.001):
        raise ValueError("The lid must sit on the rim")
    if d["mug_x"] - d["mug_radius"] < r + wall + 1:
        raise ValueError("The mug must stand clear of the jar")
    volume = pi * r**2 * rice - 4 / 3 * pi * d["stone"][0] * d["stone"][1] * d["stone"][2] / 8
    print(f"Stone {longest:.1f} cm under {wall + rice - high:.1f} cm of rice, about {0.85 * volume:.0f} g of rice")


def assemble() -> None:
    """Stage the closed jar with its stone at the bottom beside the pouring mug."""
    d = dimensions()
    r, wall, height, rice = d["jar_radius"], d["wall"], d["jar_height"], d["rice_height"]
    rim, outside = wall + height, r + wall
    clear = material("Clear rigid plastic", (0.97, 0.98, 0.99), (6, 6, 6), 0.0003, 0.08)
    shader = clear.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Transmission Weight"].default_value = 1
    shader.inputs["IOR"].default_value = 1.1
    jar = _turned("Clear jar", [(0, 0), (outside, 0), (outside, rim), (r, rim), (r, wall), (0, wall)], clear)

    teal = material("Turquoise plastic lid", (0.028, 0.38, 0.38), (9, 9, 9), 0.005, 0.3)
    skirt, top = rim - 0.65 * d["lid_height"], rim + 0.35 * d["lid_height"]
    cap = outside + 0.3
    profile = [(0, rim), (outside + 0.02, rim), (outside + 0.02, skirt), (cap, skirt), (cap, top - 0.1)]
    lid = _turned("Screw lid", [*profile, (cap - 0.1, top), (0, top)], teal)
    tape = material("Yellow tape", (0.9, 0.62, 0.16), (9, 9, 9), 0.002)
    band = [(cap + 0.02, skirt + 0.75), (cap + 0.04, skirt + 0.75), (cap + 0.04, skirt), (outside + 0.03, skirt - 0.9)]
    _turned("Sealing tape", band, tape)

    size = d["stone"]
    grey = material("River stone", (0.16, 0.19, 0.22), (3, 3, 3), 0.01)
    centre = Vector((0, -(r - size[1] / 2 - 0.02), wall + size[2] / 2))
    stone = _stone(size, centre, grey)
    _check(d, stone, jar, lid)

    pale = material("Pale rice", (0.92, 0.78, 0.54), (9, 9, 9), 0.004, finish="food")
    core = r - 0.6
    _turned("Rice bed", [(0, wall), (core, wall), (core, wall + rice - 0.12), (0, wall + rice - 0.12)], pale)
    rng = Random(11)
    spots = []
    for _ in range(9000):
        angle, z = rng.uniform(0, tau), wall + rng.uniform(0.12, rice)
        shell = r - rng.choice((0.14, 0.42))
        spot = Vector((shell * cos(angle), shell * sin(angle), z))
        gap = spot - centre
        # Grains leave the face of the stone that lies against the front wall.
        if spot.y > 0 or (abs(gap.x) / size[0] * 2.1) ** 2.3 + (abs(gap.z) / size[2] * 2.1) ** 2.3 > 1:
            spots.append((spot, Vector((cos(angle), sin(angle), 0))))
    for _ in range(2200):
        angle, radius = rng.uniform(0, tau), (r - 0.35) * rng.random() ** 0.5
        tilt = Vector((rng.uniform(-0.3, 0.3), rng.uniform(-0.3, 0.3), 1)).normalized()
        spots.append((Vector((radius * cos(angle), radius * sin(angle), wall + rice - rng.uniform(0, 0.12))), tilt))
    _grains(spots, pale)

    glaze = material("Orange glazed mug", (0.75, 0.17, 0.06), (5, 5, 5), 0.002, finish="ceramic")
    m, h = d["mug_radius"], d["mug_height"]
    outline = [
        (0, 0),
        (m - 0.3, 0),
        (m, 0.3),
        (m, h - 0.1),
        (m - 0.12, h),
        (m - 0.3, h - 0.1),
        (m - 0.3, 0.5),
        (0, 0.5),
    ]
    _turned("Mug", outline, glaze).location.x = d["mug_x"]
    bpy.ops.mesh.primitive_torus_add(
        major_radius=2.3, minor_radius=0.45, location=(d["mug_x"] + m, 0, h / 2), rotation=(pi / 2, 0, 0)
    )
    bpy.context.object.name = "Mug handle"
    bpy.context.object.data.materials.append(glaze)

    surface = material("Pale blue tabletop", (0.5, 0.66, 0.72), (2, 14, 14), 0.005, 0.56)
    box("Table", (0, 0, -1), (110, 100, 2), surface, 0.15)
    light((-14, -22, 28), (2, 0, 5), 9000, 16)
    light((18, 8, 24), (4, 0, 5), 5200, 14)
