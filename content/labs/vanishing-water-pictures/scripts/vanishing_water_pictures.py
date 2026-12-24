"""Stage two equal water fish on paving, one in the shade of a wall and one in the sun.

Purpose: Check that one fish lies wholly in the shade and the other wholly in the sun before the watching starts.
Scope: Geometry comes from the lab dimensions in centimetres. The edge of the shadow follows the direction of the
    lamp that lights the scene. The model does not simulate drying or predict how long either fish lasts.
Usage: Run make model vanishing-water-pictures or make render vanishing-water-pictures from the repository root.
Outputs: Add the paving, the wall, the grass, both wet fish, the cup of water and the brush to Blender.
Failure: Raise ValueError when a fish nears the edge of the shadow, differs in size or a tool does not fit.
Used by: The shared studio renderer that prepares the opening for the water picture card.
"""

from math import atan2, cos, hypot, pi, radians, sin, tau
from random import Random

import bpy
from mathutils import Vector
from studio import box, dimensions, material


def _mesh(name: str, points: list, faces: list, finish: bpy.types.Material, smooth: bool = False) -> bpy.types.Object:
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


def _turned(name: str, place: tuple, profile: list, finish: bpy.types.Material) -> bpy.types.Object:
    """Revolve a profile of radius and height around an upright axis."""
    n = 64
    points = [
        (place[0] + r * cos(tau * j / n), place[1] + r * sin(tau * j / n), z) for r, z in profile for j in range(n)
    ]
    faces = [
        (k + j, k + (j + 1) % n, k + (j + 1) % n + n, k + j + n) for k in range(0, len(points) - n, n) for j in range(n)
    ]
    return _mesh(name, points, faces, finish, smooth=True)


def _shadow_edge(d: dict, y: float) -> float:
    """Return where the shadow of the free end of the wall crosses the paving at a given depth."""
    x_sun, y_sun, _ = d["sun"]
    return d["wall_end"] - (d["wall_face"] - y) * x_sun / y_sun


def _check_places(d: dict) -> None:
    """Keep one fish in the shade and one in the sun, both clear of the moving edge."""
    length, width = d["picture"]
    shade, sunny = d["places"]
    clear = d["edge_clearance"]
    if _shadow_edge(d, -width / 2) - (shade + length / 2) < clear:
        raise ValueError("The shaded fish comes too close to the edge of the shadow")
    if (sunny - length / 2) - _shadow_edge(d, width / 2) < clear:
        raise ValueError("The sunny fish comes too close to the edge of the shadow")
    reach = d["wall_height"] * d["sun"][1] / d["sun"][2]
    if d["wall_face"] - reach > -width / 2 - clear:
        raise ValueError("The wall is too low to shade the whole fish")
    if d["cup_place"][0] - d["cup_radius"] < sunny + length / 2 + 3:
        raise ValueError("The cup must stand beside the sunny fish")
    print(f"The shadow crosses the middle of the paving at {_shadow_edge(d, 0):.1f} cm, both fish keep {clear} cm away")


def _stroke(points: list, half: float, z: float, finish: bpy.types.Material) -> bpy.types.Object:
    """Paint a closed wet stroke of nearly even width along a line."""
    rng, n = Random(5), len(points)
    ribbon = []
    for i, (x, y) in enumerate(points):
        (ax, ay), (bx, by) = points[i - 1], points[(i + 1) % n]
        size = hypot(bx - ax, by - ay)
        nx, ny = (ay - by) / size, (bx - ax) / size
        for side in (-1, 1):
            k = side * half * rng.uniform(0.94, 1)
            ribbon.append((x + k * nx, y + k * ny, z))
    faces = [(2 * i, 2 * i + 1, (2 * i + 3) % (2 * n), (2 * i + 2) % (2 * n)) for i in range(n)]
    return _mesh("Wet stroke", ribbon, faces, finish)


def _dab(start: tuple, end: tuple, half: float, z: float, finish: bpy.types.Material) -> bpy.types.Object:
    """Paint one straight stroke with round ends."""
    lean, n = atan2(end[1] - start[1], end[0] - start[0]), 16
    points = [
        (x + half * cos(lean + turn + pi * j / n), y + half * sin(lean + turn + pi * j / n), z)
        for (x, y), turn in ((end, -pi / 2), (start, pi / 2))
        for j in range(n + 1)
    ]
    return _mesh("Wet stroke", points, [tuple(range(len(points)))], finish)


def _fish(d: dict, middle: float, wet: bpy.types.Material) -> None:
    """Paint the body, the tail and the eye of one fish and measure it."""
    length, width = d["picture"]
    half = d["stroke"] / 2
    nose, joint = -length / 2 + half, length * 0.22
    centre, reach = (nose + joint) / 2, (joint - nose) / 2
    n = 72
    body = [
        (
            middle + centre + reach * cos(tau * j / n),
            (width / 2 - half) * sin(tau * j / n) * (1 - 0.12 * cos(tau * j / n)),
        )
        for j in range(n)
    ]
    end, high = length / 2 - half, width * 0.36
    corners = [(joint + 0.6, 0.0), (end, high), (end, -high)]
    parts = [_stroke(body, half, 0.03, wet)]
    for i, (a, b) in enumerate(zip(corners, corners[1:] + corners[:1])):
        parts.append(_dab((middle + a[0], a[1]), (middle + b[0], b[1]), half, 0.036 + 0.006 * i, wet))
    eye = [(middle + nose + 6 + 0.9 * cos(tau * j / 24), 2 + 0.9 * sin(tau * j / 24), 0.03) for j in range(24)]
    _mesh("Wet eye", eye, [tuple(range(24))], wet)
    xs = [v.co.x for part in parts for v in part.data.vertices]
    ys = [v.co.y for part in parts for v in part.data.vertices]
    if abs(max(xs) - min(xs) - length) > 1 or abs(max(ys) - min(ys) - width) > 1:
        raise ValueError(f"The fish measures {max(xs) - min(xs):.1f} × {max(ys) - min(ys):.1f} cm")


def _place(d: dict) -> None:
    """Lay equal slabs, raise the wall behind the shaded half and grow grass behind the sunny one."""
    rng, slab = Random(8), d["slab"]
    joint = material("Sand in the joints", (0.34, 0.29, 0.22), (9, 9, 9), 0.05)
    box("Ground", (0, 0, -3.4), (500, 400, 6), joint, 0)
    for i in range(-4, 4):
        for j in range(-3, 1):
            tone = rng.uniform(0.95, 1.05)
            finish = material("Concrete slab", (0.56 * tone, 0.54 * tone, 0.49 * tone), (4, 4, 4), 0.03)
            centre = ((i + 0.5) * slab, d["wall_face"] + (j - 0.5) * slab, -2)
            box("Slab", centre, (slab - 0.8, slab - 0.8, 4), finish, 0.25)
    low, thick = d["wall_height"], 14
    plaster = material("Pale plaster wall", (0.80, 0.63, 0.42), (3, 3, 3), 0.05)
    cap = material("Red clay cap", (0.52, 0.17, 0.09), (5, 5, 5), 0.03)
    left = -170
    span = d["wall_end"] - left
    middle = left + span / 2
    box("Wall", (middle, d["wall_face"] + thick / 2, (low - 3) / 2), (span, thick, low - 3), plaster, 0.3)
    box("Wall cap", (middle, d["wall_face"] + thick / 2, low - 1.5), (span, thick, 3), cap, 0.4)
    greens = [(0.17, 0.34, 0.05), (0.30, 0.43, 0.08), (0.07, 0.23, 0.03)]
    for shade, color in enumerate(greens):
        points: list = []
        faces: list = []
        while len(faces) < 40000:
            x, y = rng.uniform(d["wall_end"] - 5, 150), rng.uniform(d["wall_face"] + 1, 190)
            angle, n = rng.random() * tau, len(points)
            dx, dy = cos(angle), sin(angle)
            points += [(x - 0.2 * dy, y + 0.2 * dx, -0.5), (x + 0.2 * dy, y - 0.2 * dx, -0.5)]
            points.append((x + 1.5 * dx, y + 1.5 * dy, rng.uniform(2, 5.5)))
            faces.append((n, n + 1, n + 2))
        _mesh(f"Grass {shade}", points, faces, material(f"Grass {shade}", color, (3, 5, 5), 0.006))


def _tools(d: dict) -> None:
    """Stand the cup of water on the paving and lay the brush in front of it."""
    a, h, wall = d["cup_radius"], d["cup_height"], 0.12
    b = 0.76 * a
    volume = pi * h * (a * a + a * b + b * b) / 3
    if volume < 300 or 2 * a <= d["child_mouth"] or d["brush"][1] >= 2 * b:
        raise ValueError("The cup must hold 300 ml, take the brush and be wider than a child's mouth")
    blue = material("Blue plastic cup", (0.05, 0.30, 0.68), (5, 5, 5), 0.001, 0.3, finish="plastic")
    water = material("Water", (0.16, 0.50, 0.74), (3, 3, 3), 0.001, 0.08)
    profile = [(0.01, 0), (b, 0), (a, h), (a - wall, h), (b - wall, 0.2), (0.01, 0.2)]
    _turned("Cup", d["cup_place"], profile, blue)
    level = 0.8 * h
    _turned("Water in the cup", d["cup_place"], [(0.01, level), (b + (a - b) * 0.8 - wall, level)], water)

    length, head = d["brush"]
    x, y = d["brush_place"]
    turn = radians(12)
    wood = material("Red painted wood handle", (0.70, 0.09, 0.05), (1, 9, 9), 0.004, 0.35)
    metal = material("Steel ferrule", (0.6, 0.62, 0.64), (6, 6, 6), 0.002, 0.3, finish="metal")
    hair = material("Brown bristles", (0.20, 0.10, 0.04), (0.5, 12, 12), 0.06)
    half = head / 2
    shapes = [
        ("Brush bristles", [(0, 0.35), (0.12, 0.75), (0.25, 1)], hair),
        ("Brush ferrule", [(0.25, 1.02), (0.36, 0.9)], metal),
        ("Brush handle", [(0.36, 0.75), (0.5, 0.62), (0.75, 0.42), (0.97, 0.36), (1, 0.15)], wood),
    ]
    n = 24
    for name, outline, finish in shapes:
        points = []
        for t, r in outline:
            for j in range(n):
                along, across = length * t, half * r * cos(tau * j / n)
                up = half * r * (1 + sin(tau * j / n))
                points.append(
                    (x + along * cos(turn) - across * sin(turn), y + along * sin(turn) + across * cos(turn), up)
                )
        rings = len(outline)
        faces: list = [
            (k * n + j, k * n + (j + 1) % n, (k + 1) * n + (j + 1) % n, (k + 1) * n + j)
            for k in range(rings - 1)
            for j in range(n)
        ]
        faces += [tuple(reversed(range(n))), tuple(range((rings - 1) * n, rings * n))]
        _mesh(name, points, faces, finish, smooth=True)


def assemble() -> None:
    """Show both fish freshly painted, one in the shade and one in the sun."""
    d = dimensions()
    _check_places(d)
    _place(d)
    wet = material("Wet concrete", (0.042, 0.041, 0.038), (4, 4, 4), 0.02, 0.95)
    for middle in d["places"]:
        _fish(d, middle, wet)
    _tools(d)
    direction = Vector(d["sun"])
    bpy.ops.object.light_add(type="SUN", location=direction * 2)
    sun = bpy.context.object
    sun.rotation_euler = (-direction).to_track_quat("-Z", "Y").to_euler()
    sun.data.energy, sun.data.angle, sun.data.color = 4.2, 0.02, (1, 0.93, 0.82)
