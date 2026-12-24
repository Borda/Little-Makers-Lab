"""Set out the milk curds test before the first sample is poured.

Purpose: Show three marked cups of milk and an empty sieve seated on its bowl without revealing any result.
Scope: Dimensions are in centimetres and volumes in millilitres. Each cup holds the milk before the two teaspoons
    are added. The bowl must hold all three samples below the basket.
Usage: Run make model curd-flakes or make lab curd-flakes from the project root.
Outputs: Add the bowl, sieve, cups, milk, letters, table and lights to the shared studio and report the fits.
Failure: Raise ValueError if the sieve is unsupported, a cup overflows, parts touch or the bowl is too small.
Used by: tools/studio.py for the local model and illustrated covers.
"""

from itertools import pairwise
from math import atan2, cos, pi, sin, sqrt, tau

import bpy
from liquids import clear_wall
from studio import box, dimensions, light, material

SIDES = 96


def _lathe(name: str, profile: list[tuple], place: tuple, finish, *, capped: bool = True):
    """Sweep a radial profile.

    A capped profile closes its first and last ring.
    """
    points = [(r * cos(tau * i / SIDES), r * sin(tau * i / SIDES), z) for r, z in profile for i in range(SIDES)]
    faces: list[tuple] = [
        (start + i, start + (i + 1) % SIDES, start + (i + 1) % SIDES + SIDES, start + i + SIDES)
        for start in range(0, len(points) - SIDES, SIDES)
        for i in range(SIDES)
    ]
    if capped:
        faces += [tuple(reversed(range(SIDES))), tuple(range(len(points) - SIDES, len(points)))]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = len(face.vertices) == 4
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    part.location = place
    return part


def _volume(profile: list[tuple], level: float) -> float:
    """Measure the space inside a radial profile up to a level."""
    total = 0.0
    for (r1, z1), (r2, z2) in pairwise(profile):
        if z1 >= level:
            break
        if z2 > level:
            r2, z2 = r1 + (r2 - r1) * (level - z1) / (z2 - z1), level
        total += pi * (z2 - z1) * (r1 * r1 + r1 * r2 + r2 * r2) / 3
    return total


def _level(profile: list[tuple], volume: float) -> float:
    """Find the height at which the given volume stands inside a profile."""
    low, high = profile[0][1], profile[-1][1]
    if _volume(profile, high) < volume:
        raise ValueError(f"{volume} ml does not fit into the vessel")
    for _ in range(50):
        middle = (low + high) / 2
        low, high = (middle, high) if _volume(profile, middle) < volume else (low, middle)
    return high


def _basket(radius: float, seat: float, depth: float, wire: float, finish) -> None:
    """Form a shallow parabolic wire mesh with both sets reaching the rim."""
    curves = bpy.data.curves.new("Stainless mesh", "CURVE")
    curves.dimensions = "3D"
    curves.bevel_depth = wire
    curves.bevel_resolution = 2
    for reverse in (False, True):
        for index in range(-24, 25):
            fixed = radius * index / 25
            reach = sqrt(radius**2 - fixed**2)
            line = curves.splines.new("POLY")
            line.points.add(24)
            for segment, point in enumerate(line.points):
                free = -reach + 2 * reach * segment / 24
                x, y = (free, fixed) if reverse else (fixed, free)
                point.co = (x, y, seat - depth * (1 - (x**2 + y**2) / radius**2), 1)
    curves.materials.append(finish)
    bpy.context.collection.objects.link(bpy.data.objects.new(curves.name, curves))


def _sieve_on_bowl(d: dict) -> None:
    """Seat the sieve on the bowl and keep all three samples below its basket."""
    inner, wall, rim = d["bowl_rim_radius"], d["bowl_wall"], d["bowl_height"]
    foot, floor = d["bowl_floor_radius"], d["bowl_floor"]
    curve = [i / 12 for i in range(13)]
    inside = [(foot + (inner - foot) * sqrt(1 - (1 - t) ** 2), floor + (rim - floor) * t) for t in curve]
    outside = [(r + wall, z) for r, z in inside]
    glaze = material("Teal ceramic", (0.055, 0.40, 0.45), (8, 8, 10), 0.007, 0.26)
    _lathe("Receiving bowl", [(foot, 0), (foot, floor * 0.8), *outside, *reversed(inside)], (0, 0, 0), glaze)

    radius, wire = d["sieve_radius"], d["rim_wire_radius"]
    if not inner < radius < inner + wall:
        raise ValueError("The sieve rim must rest on the lip of the bowl")
    seat = rim + wire
    steel = material("Stainless sieve", (0.60, 0.66, 0.68), (7, 7, 7), 0.008, 0.33)
    bpy.ops.mesh.primitive_torus_add(
        major_segments=SIDES, minor_segments=16, location=(0, 0, seat), major_radius=radius, minor_radius=wire
    )
    ring = bpy.context.object
    ring.name = "Sieve rim"
    ring.data.materials.append(steel)
    for face in ring.data.polygons:
        face.use_smooth = True
    basket = radius - wire * 0.6
    _basket(basket, seat, d["sieve_depth"], d["wire_radius"], steel)
    orange = material("Orange plastic grip", (0.80, 0.22, 0.12), (13, 13, 13), 0.01, 0.28)
    box("Steel neck", (-radius - 0.9, 0, seat), (1.8, 0.7, 0.2), steel, 0.06)
    box("Sieve grip", (-radius - 4.4, 0, seat), (5.6, 1.3, 0.55), orange, 0.24)

    volume = d["samples"] * (d["milk_ml"] + d["additions_ml"])
    top = _level(inside, volume)
    clearance = seat - d["sieve_depth"] - d["wire_radius"] - top
    if clearance <= 0:
        raise ValueError("The three samples would reach the basket")
    print(f"Sieve {2 * (radius + wire):.2f} cm across rests on a {2 * (inner + wall):.2f} cm bowl")
    print(f"All samples: {volume} ml, {clearance:.2f} cm below the basket")


def _milk_cup(d: dict, x: float, letter: str, finishes: tuple) -> float:
    """Stand one marked cup of milk on the table and return the room left after both teaspoons."""
    clear, milk, ink = finishes
    foot, rim, wall, base, height = (
        d[key] for key in ("cup_foot_radius", "cup_rim_radius", "cup_wall", "cup_base", "cup_height")
    )
    inside = [(foot, base), (rim, height)]
    _lathe("Clear cup", [(foot + wall, 0), (rim + wall, height), *reversed(inside)], (x, 0, 0), clear)
    level = _level(inside, d["milk_ml"])
    surface = foot + (rim - foot) * (level - base) / (height - base)
    _lathe("Milk", [(foot - 0.01, base + 0.01), (surface - 0.01, level)], (x, 0, 0), milk)

    bpy.ops.object.text_add()
    mark = bpy.context.object
    mark.name = f"Letter {letter}"
    mark.data.body = letter
    mark.data.size = d["letter_size"]
    mark.data.offset = 0.05
    mark.data.extrude = 0.01
    mark.data.materials.append(ink)
    bpy.ops.object.convert(target="MESH")
    bpy.ops.object.origin_set(type="ORIGIN_GEOMETRY", center="BOUNDS")
    slope = atan2(rim - foot, height)
    middle = (level + height) / 2 + 0.1
    front = foot + wall + (rim - foot) * middle / height + 0.03
    # Wrap the pen stroke round the wall, so no corner floats in front of it.
    for vertex in mark.data.vertices:
        vertex.co.z -= front - sqrt(max(0, front**2 - vertex.co.x**2))
    mark.rotation_euler.x = pi / 2 + slope
    mark.location = (x, -front, middle)
    return height - _level(inside, d["milk_ml"] + d["additions_ml"])


def assemble() -> None:
    """Place the sieve on its bowl beside the three marked cups."""
    d = dimensions()
    _sieve_on_bowl(d)
    clear = material("Clear plastic", (0.95, 0.99, 1), (1, 1, 1), 0, 0.10)
    clear_wall(clear)
    milk = material("White milk", (0.96, 0.93, 0.84), (1, 1, 1), 0, 0.25)
    ink = material("Pen ink", (0.012, 0.03, 0.06), (1, 1, 1), 0, 0.5)
    outer = d["cup_rim_radius"] + d["cup_wall"]
    gaps = (d["first_cup_x"] - outer - d["sieve_radius"] - d["rim_wire_radius"], d["cup_spacing"] - 2 * outer)
    if min(gaps) <= 0:
        raise ValueError("Neighbouring parts touch")
    for i, letter in enumerate("ABC"):
        room = _milk_cup(d, d["first_cup_x"] + i * d["cup_spacing"], letter, (clear, milk, ink))
    print(f"Each cup keeps {room:.2f} cm to the rim after both teaspoons; gaps {gaps[0]:.2f} and {gaps[1]:.2f} cm")

    table = material("Pale maple table", (0.62, 0.42, 0.25), (0.4, 9, 8), 0.009)
    box("Kitchen table", (0, 0, -0.5), (110, 110, 1), table, 0.04)
    light((-12, -18, 26), (9, 0, 2), 9500, 12)
    light((30, 9, 20), (12, 0, 3), 6000, 12)
