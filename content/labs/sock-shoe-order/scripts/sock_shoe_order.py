"""Set out two command cards beside a toy with the sock and the shoe they call for.

Purpose: Show the start of the test and check that the sock can stretch around the shoe.
Scope: Dimensions are in centimetres. The sock is a flattened knitted tube and the shoe a simple slip-on.
    The toy is a scale prop. Dressing the foot and the real stretch of the knit need a physical trial.
Usage: Run make model sock-shoe-order or make render sock-shoe-order from the repository root.
Outputs: Add the cards, the toy, the sock and the shoe on floorboards to the shared studio.
Failure: Raise ValueError if parts overlap, the foot does not fit the shoe or the sock cannot pass around it.
Used by: The shared Blender studio and the illustrated opening of this lab.
"""

from itertools import pairwise
from math import cos, pi, radians, sin

import bpy
from playroom import floorboards
from studio import box, dimensions, light, material


def _mesh(name: str, points: list, faces: list, finishes: list, slots: list | None = None) -> bpy.types.Object:
    """Link a smooth mesh whose faces may use several materials."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.update()
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    for finish in finishes:
        mesh.materials.append(finish)
    for face, slot in zip(mesh.polygons, slots or [0] * len(faces), strict=True):
        face.use_smooth = True
        face.material_index = slot
    return part


def _soft_part(name: str, location: tuple, size: tuple, finish: bpy.types.Material) -> None:
    """Add one ellipsoid of the plush toy."""
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=location, segments=32, ring_count=16)
    part = bpy.context.object
    part.name = name
    part.scale = size
    part.data.materials.append(finish)
    for face in part.data.polygons:
        face.use_smooth = True


def _toy(x: float) -> None:
    """Seat a plush bear, 17 cm tall, at the start of the row."""
    fur = material("Brown toy fabric", (0.42, 0.2, 0.08), (30, 30, 30), 0.05)
    pale = material("Tan toy fabric", (0.75, 0.55, 0.32), (30, 30, 30), 0.05)
    dark = material("Stitched details", (0.03, 0.02, 0.02), (22, 22, 22), 0.008)
    _soft_part("Teddy body", (x, 0.5, 4.6), (4.4, 3.6, 4.6), fur)
    _soft_part("Teddy head", (x, -0.6, 11.4), (4, 3.4, 3.4), fur)
    _soft_part("Muzzle", (x, -3.6, 10.8), (1.9, 1.3, 1.2), pale)
    _soft_part("Nose", (x, -4.8, 11.3), (0.6, 0.4, 0.4), dark)
    for side in (-1, 1):
        _soft_part("Ear", (x + side * 2.9, -0.4, 14.2), (1.5, 1, 1.5), fur)
        _soft_part("Eye", (x + side * 1.45, -3.6, 12.5), (0.36, 0.3, 0.42), dark)
        _soft_part("Arm", (x + side * 4.3, -0.8, 5.4), (1.6, 1.8, 2.5), fur)
        _soft_part("Foot", (x + side * 2.7, -4.2, 1.6), (1.7, 2.6, 1.6), fur)


def _sock(x: float, y: float, z: float, scale: float, d: dict, finishes: list, thickness: float) -> None:
    """Lay a flattened tube along the leg, around the heel and along the foot, with the toe to the left."""
    half, turn, bend = d["sock_width"] / 2, 5.0, radians(d["sock_bend"])
    line = [(0.0, d["sock_leg"] * (1 - i / 12), 0.0) for i in range(12)]
    line += [(-turn + turn * cos(a), -turn * sin(a), a) for a in (i * bend / 12 for i in range(13))]
    reach = d["sock_foot"] - turn
    px, py, _ = line[-1]
    line += [(px - reach * i / 16 * sin(bend), py - reach * i / 16 * cos(bend), bend) for i in range(1, 17)]
    n = 32
    points: list[tuple] = []
    faces: list[tuple] = []
    slots: list[int] = []
    for i, (px, py, a) in enumerate(line):
        # The toe closes in a rounded end over the last stations.
        left = (len(line) - 1 - i) / 6
        width = half * (1 if left >= 1 else max(0.04, (1 - (1 - left) ** 2) ** 0.5))
        for j in range(n):
            t = 2 * pi * j / n
            across, up = width * cos(t), thickness / 2 * (1 + sin(t))
            points.append((x + scale * (px + across * cos(a)), y + scale * (py - across * sin(a)), z + up))
        if i:
            band = 1 if i <= 2 or 13 <= i <= 23 or i >= len(line) - 6 else 0
            for j in range(n):
                k = (j + 1) % n
                faces.append(((i - 1) * n + j, (i - 1) * n + k, i * n + k, i * n + j))
                slots.append(band)
    faces.append(tuple(range(len(points) - n, len(points))))
    slots.append(1)
    _mesh("Sock", points, faces, finishes, slots)


def _outline(length: float, width: float, n: int) -> list:
    """Trace a sole that is widest at the ball of the foot, with the toe towards positive x."""
    return [
        (length / 2 * cos(t), width / 2 * sin(t) * (0.88 + 0.12 * cos(t))) for t in (2 * pi * j / n for j in range(n))
    ]


def _shoe(x: float, y: float, d: dict) -> None:
    """Loft a slip-on from its sole to a smaller opening above the heel."""
    length, width, height = d["shoe_length"], d["shoe_width"], d["shoe_height"]
    green = material("Green shoe fabric", (0.05, 0.42, 0.17), (14, 14, 14), 0.02)
    lining = material("Dark lining fabric", (0.02, 0.1, 0.05), (14, 14, 14), 0.02)
    white = material("White sole rubber", (0.88, 0.9, 0.9), (5, 5, 5), 0.004)
    n, sole = 64, 1.4
    base = _outline(length, width, n)
    rim = [(-length * 0.24 + px * 0.44, py * 0.66) for px, py in base]
    points = [(x + px, y + py, z) for z in (0, sole) for px, py in base]
    faces = [(j, (j + 1) % n, (j + 1) % n + n, j + n) for j in range(n)] + [tuple(range(n, 2 * n))]
    _mesh("Shoe sole", points, faces, [white])
    rings = 14

    def surface(i: float, j: int) -> tuple:
        """Return one point of the upper, from the sole at 0 to the opening at the last ring."""
        t, (bx, by), (rx, ry) = i / rings, base[j % n], rim[j % n]
        mix = t**2.4
        z = sole + (height - sole) * (1 - (1 - t) ** 1.7)
        return x + 0.97 * (bx * (1 - mix) + rx * mix), y + 0.95 * (by * (1 - mix) + ry * mix), z

    points = [surface(i, j) for i in range(rings + 1) for j in range(n)]
    top = rings * n
    points += [(x + rx * 0.9, y + ry * 0.85, sole + 0.6) for rx, ry in rim]
    faces = [
        (i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j)
        for i in range(rings + 1)
        for j in range(n)
    ]
    slots = [0] * top + [1] * n
    faces.append(tuple(range(top + n, top + 2 * n)))
    _mesh("Shoe upper", points, faces, [green, lining], [*slots, 1])
    for i in (9.5, 11.3, 13):
        curve = bpy.data.curves.new("Shoelace", "CURVE")
        curve.dimensions, curve.bevel_depth = "3D", 0.28
        strand = curve.splines.new("POLY")
        strand.points.add(18)
        for point, j in zip(strand.points, range(-9, 10), strict=True):
            point.co = (*surface(i, j), 1)
        lace = bpy.data.objects.new("Shoelace", curve)
        bpy.context.collection.objects.link(lace)
        curve.materials.append(white)


def _card(x: float, d: dict) -> float:
    """Lay one blank card on the floor and return the height of its face."""
    paper = material("White card paper", (0.94, 0.93, 0.88), (14, 14, 14), 0.003)
    box("Command card", (x, 0, d["card_thickness"] / 2), (d["card"], d["card"], d["card_thickness"]), paper, 0.02)
    return d["card_thickness"] + 0.01


def assemble() -> None:
    """Check the row of cards and the fit of the sock and the shoe, then set out the scene."""
    d = dimensions()
    first, second = d["card_centres"]
    # The bent foot of the sock points left, towards the cards.
    bend, sock = radians(d["sock_bend"]), d["sock_x"] + 8
    reach = 5 * (1 - cos(bend)) + (d["sock_foot"] - 5) * sin(bend) + d["sock_width"] / 2 * cos(bend)
    # The parts lie in one row: toy, sock card, shoe card, sock and shoe.
    spans = [
        ("toy", d["toy_x"] - 5.9, d["toy_x"] + 5.9),
        ("sock card", first - d["card"] / 2, first + d["card"] / 2),
        ("shoe card", second - d["card"] / 2, second + d["card"] / 2),
        ("sock", sock - reach, sock + d["sock_width"] / 2),
        ("shoe", d["shoe_x"] - d["shoe_length"] / 2, d["shoe_x"] + d["shoe_length"] / 2),
    ]
    for (left, _, end), (right, start, _) in pairwise(spans):
        if start <= end:
            raise ValueError(f"The {left} overlaps the {right}")
    if not 0.5 <= d["shoe_length"] - d["foot_length"] <= 3:
        raise ValueError("The bare foot must fit the shoe")
    around_shoe = 2 * (d["shoe_width"] + d["shoe_height"])
    around_sock = 2 * d["sock_width"] * d["sock_stretch"]
    if around_sock <= around_shoe or d["sock_foot"] < d["shoe_length"]:
        raise ValueError("The stretched sock must pass around the shoe and cover its length")

    coral = material("Coral sock fabric", (0.86, 0.2, 0.12), (9, 9, 9), 0.03)
    gold = material("Gold sock fabric", (0.9, 0.52, 0.09), (9, 9, 9), 0.03)
    floorboards()
    _toy(d["toy_x"])
    face = _card(first, d)
    coral_ink = material("Coral ink", (0.86, 0.2, 0.12), (9, 9, 9), 0.001)
    gold_ink = material("Gold ink", (0.9, 0.52, 0.09), (9, 9, 9), 0.001)
    _sock(first + 1.7, -0.5, face, 0.22, d, [coral_ink, gold_ink], 0.02)
    face = _card(second, d)
    ink = material("Green ink", (0.05, 0.42, 0.17), (9, 9, 9), 0.001)
    grey = material("Grey ink", (0.45, 0.52, 0.56), (9, 9, 9), 0.001)
    side = [
        (-3.6, 2.4),
        (-2.7, 2.2),
        (-1.6, 2.6),
        (0.4, 0.5),
        (1.4, -0.1),
        (3, -0.4),
        (3.7, -1),
        (3.8, -1.9),
        (-3.8, -1.9),
        (-3.9, 0.2),
    ]
    _mesh("Shoe picture", [(second + px, py, face) for px, py in side], [tuple(range(len(side)))[::-1]], [ink])
    box("Sole picture", (second, -2.2, face), (8, 0.6, 0.01), grey, 0)
    _sock(sock, -2, 0, 1, d, [coral, gold], 0.9)
    _shoe(d["shoe_x"], -1, d)
    light((-30, -40, 70), (0, 0, 0), 52000, 40)
    light((40, 20, 60), (0, 0, 0), 20000, 30)
    print(f"Cards {d['card']:g} cm, foot room {d['shoe_length'] - d['foot_length']:g} cm")
    print(f"Sock stretches to {around_sock:.1f} cm around a shoe of {around_shoe:g} cm")
