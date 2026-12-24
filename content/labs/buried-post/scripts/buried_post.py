"""Stage two cardboard tubes and a soft ball in a sandpit before the first roll.

Purpose: Check that the two depths differ clearly and that the ball can reach one tube without touching the other.
Scope: Geometry comes from the lab dimensions in centimetres. The buried part of each tube continues below the sand.
    The model does not simulate the strength of sand or predict which tube falls.
Usage: Run make model buried-post or make render buried-post from the repository root.
Outputs: Add the sandpit, its wooden border, the lawn, both tubes and the ball to Blender.
Failure: Raise ValueError when a depth, contact or clearance would spoil the test or the safety rule.
Used by: The shared studio renderer that prepares the opening for the buried post card.
"""

from math import cos, hypot, isclose, sin, tau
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


def _check(d: dict) -> None:
    """Compare the depths, the sand and the path of the ball with the instructions."""
    length, shallow, deep = d["tube_length"], d["shallow_depth"], d["deep_depth"]
    ball, wide = d["ball_diameter"], d["tube_diameter"]
    if not isclose(deep, length / 2) or shallow != d["two_child_fingers"]:
        raise ValueError("The deep tube must be half buried and the shallow one two fingers deep")
    if deep < 4 * shallow or not shallow < d["challenge_depth"] < deep:
        raise ValueError("The two depths must differ clearly, with the challenge between them")
    if d["sand_depth"] < deep + 5:
        raise ValueError("Sand must continue below the deep tube")
    if ball / 2 >= length - deep:
        raise ValueError("The ball must touch the deep tube below its top")
    if min(ball, length) <= d["child_mouth"]:
        raise ValueError("The ball and the tubes must be larger than a child's mouth")
    (ax, ay), (bx, by) = d["shallow_place"], d["deep_place"]
    if hypot(ax - bx, ay - by) < ball + wide + 5:
        raise ValueError("The ball must fit between the tubes")
    x, y = d["ball_place"]
    # Distance of the other tube from the straight path to each target.
    for (tx, ty), (ox, oy) in (((ax, ay), (bx, by)), ((bx, by), (ax, ay))):
        run = hypot(tx - x, ty - y)
        along = ((ox - x) * (tx - x) + (oy - y) * (ty - y)) / run
        aside = abs((ox - x) * (ty - y) - (oy - y) * (tx - x)) / run
        if 0 < along < run and aside < (ball + wide) / 2:
            raise ValueError("The ball would hit the other tube on its way")
    width, depth = d["sandpit"]
    if max(abs(ax), abs(bx), abs(x)) + ball / 2 > width / 2 or max(abs(ay), abs(by), abs(y)) + ball / 2 > depth / 2:
        raise ValueError("The tubes and the ball must stay inside the sandpit")
    print(f"Buried {shallow} and {deep} cm of {length} cm, {length - shallow} and {length - deep} cm above the sand")


def _tube(d: dict, name: str, place: list, buried: float, finish: bpy.types.Material) -> None:
    """Stand an open cardboard tube upright with its lower part below the sand."""
    n, outer = 72, d["tube_diameter"] / 2
    inner, top = outer - d["tube_wall"], d["tube_length"] - buried
    profile = [(outer, -buried), (outer, top), (inner, top), (inner, -buried)]
    points = [
        (place[0] + r * cos(tau * j / n), place[1] + r * sin(tau * j / n), z) for r, z in profile for j in range(n)
    ]
    faces = [
        (k * n + j, k * n + (j + 1) % n, (k + 1) % 4 * n + (j + 1) % n, (k + 1) % 4 * n + j)
        for k in range(4)
        for j in range(n)
    ]
    part = _mesh(name, points, faces, finish)
    part.data.shade_flat()
    heights = [v.co.z for v in part.data.vertices]
    if not isclose(max(heights) - min(heights), d["tube_length"], abs_tol=0.001):
        raise ValueError("Both tubes must keep the same length")


def _ground(d: dict) -> None:
    """Fill a plank border with level sand and surround it with lawn."""
    width, depth = d["sandpit"]
    thick, tall = d["plank"]
    rng = Random(8)
    sand = material("Damp play sand", (0.78, 0.55, 0.24), (9, 9, 9), 0.08)
    wood = material("Pale larch planks", (0.60, 0.40, 0.22), (0.3, 8, 8), 0.02)
    turf = material("Mown lawn", (0.10, 0.20, 0.03), (0.8, 0.8, 1), 0.4)
    n = 150
    waves = [(rng.uniform(-0.35, 0.35), rng.uniform(-0.35, 0.35), rng.uniform(0, tau)) for _ in range(9)]
    points = []
    for i in range(n + 1):
        for j in range(n + 1):
            x, y = width * (i / n - 0.5), depth * (j / n - 0.5)
            z = sum(0.035 * sin(a * x + b * y + c) for a, b, c in waves) + rng.uniform(-0.04, 0.04)
            points.append((x, y, z - 0.1))
    faces = [
        (i * (n + 1) + j, (i + 1) * (n + 1) + j, (i + 1) * (n + 1) + j + 1, i * (n + 1) + j + 1)
        for i in range(n)
        for j in range(n)
    ]
    _mesh("Sand", points, faces, sand)
    rim = 4
    for side in (-1, 1):
        middle = rim - tall / 2
        box("Border plank", (0, side * (depth + thick) / 2, middle), (width + 2 * thick, thick, tall), wood, 0.3)
        box("Border plank", (side * (width + thick) / 2, 0, middle), (thick, depth, tall), wood, 0.3)
    box("Turf", (0, 0, -23), (420, 420, 40), turf, 0)
    greens = [(0.17, 0.34, 0.05), (0.30, 0.43, 0.08), (0.07, 0.23, 0.03)]
    for shade, color in enumerate(greens):
        points = []
        blades: list = []
        while len(blades) < 42000:
            x, y = rng.uniform(-125, 125), rng.uniform(-70, 160)
            if abs(x) < width / 2 + thick + 1 and abs(y) < depth / 2 + thick + 1:
                continue
            for _ in range(4):
                angle, k = rng.random() * tau, len(points)
                dx, dy = cos(angle), sin(angle)
                points += [(x - 0.17 * dy, y + 0.17 * dx, -3.2), (x + 0.17 * dy, y - 0.17 * dx, -3.2)]
                points.append((x + 1.3 * dx, y + 1.3 * dy, rng.uniform(-1.6, 1.2)))
                blades.append((k, k + 1, k + 2))
        _mesh(f"Grass {shade}", points, blades, material(f"Grass {shade}", color, (3, 5, 5), 0.006))


def _ball(d: dict) -> None:
    """Rest the soft ball on the sand."""
    r = d["ball_diameter"] / 2
    x, y = d["ball_place"]
    foam = material("White foam ball", (0.78, 0.84, 0.88), (6, 6, 6), 0.004, 0.6)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=48, radius=r, location=(x, y, r - 0.1))
    ball = bpy.context.object
    ball.name = "Soft ball"
    ball.data.materials.append(foam)
    ball.data.shade_smooth()


def assemble() -> None:
    """Show both tubes standing and the ball ready, before anything is hit."""
    d = dimensions()
    _check(d)
    _ground(d)
    card = material("Brown cardboard tube", (0.46, 0.30, 0.17), (5, 5, 5), 0.004)
    _tube(d, "Shallow tube", d["shallow_place"], d["shallow_depth"], card)
    _tube(d, "Deep tube", d["deep_place"], d["deep_depth"], card)
    _ball(d)
    bpy.ops.object.light_add(type="SUN", location=(-80, -70, 110))
    sun = bpy.context.object
    sun.rotation_euler = (-sun.location).to_track_quat("-Z", "Y").to_euler()
    sun.data.energy, sun.data.angle, sun.data.color = 3.6, 0.06, (1, 0.92, 0.80)
