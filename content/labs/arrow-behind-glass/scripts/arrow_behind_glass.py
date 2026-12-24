"""Stage the arrow test with a folded window card, a dry glass and a marked ruler.

Purpose: Check the common sightline, the water level and what each arrow position can show.
Scope: Model household parts in centimetres, with an exact horizontal ray trace through a water cylinder.
Usage: Run make model arrow-behind-glass or make render arrow-behind-glass.
Outputs: Draw the dry setup with the arrow at the last mark and report the traced positions of both arrow tips.
Failure: Raise ValueError if the sightline misses the water or a marked position hides or fails to turn the arrow.
Used by: Standalone, chapter and book builds through the shared studio.
"""

from itertools import pairwise
from math import asin, cos, radians, sin, sqrt, tau

import bpy
from geometry import mesh_object
from liquids import clear_wall
from studio import box, dimensions, material

WATER = 1.333


def landing(share: float, radius: float, eye: float, gap: float) -> float:
    """Follow one sight line through the water and return where it meets the arrow card.

    The share tells how far from the middle of the glass the line enters, from 0 to 1. Thin glass is neglected.
    """
    angle = asin(share * radius / (eye + radius))
    x, y, dx, dy = -eye - radius, 0.0, cos(angle), sin(angle)
    for far, ratio in ((-1, 1 / WATER), (1, WATER)):
        along = x * dx + y * dy
        travel = -along + far * sqrt(along**2 - x * x - y * y + radius**2)
        x, y = x + travel * dx, y + travel * dy
        nx, ny = -far * x / radius, -far * y / radius
        incidence = -(dx * nx + dy * ny)
        bend = ratio * incidence - sqrt(1 - ratio**2 * (1 - incidence**2))
        dx, dy = ratio * dx + bend * nx, ratio * dy + bend * ny
    return y + (radius + gap - x) * dy / dx


def tip_share(radius: float, eye: float, gap: float, tip: float) -> float:
    """Return where the tip first shows, as a share of the glass radius.

    A minus sign means the other side.
    """
    shares = [step / 200 for step in range(1, 196)]
    for low, high in pairwise(shares):
        before, after = landing(low, radius, eye, gap), landing(high, radius, eye, gap)
        for side in (1, -1):
            if (before - side * tip) * (after - side * tip) <= 0:
                return side * low
    raise ValueError(f"The arrow tip stays hidden at a gap of {gap:g} cm.")


def slab(name: str, outline: list[tuple], thickness: tuple, finish: bpy.types.Material) -> bpy.types.Object:
    """Give a flat outline a small thickness, so that a card has two faces and an edge."""
    count = len(outline)
    back = [tuple(a + b for a, b in zip(point, thickness, strict=True)) for point in outline]
    faces = [tuple(range(count)), tuple(reversed(range(count, 2 * count)))]
    faces += [(i, (i + 1) % count, (i + 1) % count + count, i + count) for i in range(count)]
    return mesh_object(name, outline + back, faces, finish)


def tumbler(radius: float, top: float, wall: float, base: float) -> None:
    """Turn the straight glass with an open top and a thick bottom."""
    glass = bpy.data.materials.new("Clear drinking glass")
    glass.use_nodes = True
    clear_wall(glass)
    rings = [(radius, 0), (radius, top), (radius - wall, top), (radius - wall, base)]
    sides = 80
    angles = [tau * index / sides for index in range(sides)]
    vertices = [(r * cos(a), r * sin(a), h) for r, h in rings for a in angles]
    faces = [tuple(reversed(range(sides))), tuple(range(3 * sides, 4 * sides))]
    for ring in range(3):
        for i in range(sides):
            a, b = ring * sides + i, ring * sides + (i + 1) % sides
            faces.append((a, b, b + sides, a + sides))
    cup = mesh_object("Tumbler with visible rim", vertices, faces, glass)
    for face in cup.data.polygons[2:]:
        face.use_smooth = face.index <= sides + 1 or face.index >= 2 * sides + 2


def window_card(d: dict, fold: float, finish: bpy.types.Material) -> None:
    """Stand the folded card with its fold towards the glass and a snipped window in the fold."""
    z, half, wing, stand = d["eye_height"], d["window"] / 2, d["wing"], d["stand"]
    outline = [(0, 0), (wing, 0), (wing, stand), (0, stand), (0, z + half), (half, z), (0, z - half)]
    turn = 1 / sqrt(2)
    for side in (-1, 1):
        points = [(side * u * turn, fold - u * turn, h) for u, h in outline]
        slab("Window card wing", points, (0, -0.06, 0), finish)


def arrow_card(d: dict, y: float, paper: bpy.types.Material, ink: bpy.types.Material) -> None:
    """Stand the card on its foot, which points away from the glass."""
    stand, foot, z, x = d["stand"], d["foot"], d["eye_height"], d["arrow_width"] / 2
    box("Arrow card", (0, y + 0.03, stand / 2), (stand, 0.06, stand), paper, 0)
    box("Arrow foot", (0, y + foot / 2, 0.03), (stand, foot, 0.06), paper, 0)
    outline = [(-x, 0.18), (0.05, 0.18), (0.05, 0.58), (x, 0), (0.05, -0.58), (0.05, -0.18), (-x, -0.18)]
    mesh_object("Arrow at eye height", [(a, y - 0.01, z + b) for a, b in outline], [tuple(range(len(outline)))], ink)


def assemble() -> None:
    """Keep the arrow, glass and window on the same axis."""
    d = dimensions()
    radius = d["glass_diameter"] / 2
    z, fill, marks, tip = d["eye_height"], d["fill_height"], d["marks"], d["arrow_width"] / 2
    if not d["glass_base"] < z - 0.6 < z + 0.6 < fill < d["glass_height"]:
        raise ValueError("The whole arrow must lie behind the water.")
    eye = d["window_gap"] + d["eye_behind"]
    shares = [tip_share(radius, eye, gap, tip) for gap in marks]
    if not (shares[0] > 0 > shares[-1] and abs(shares[0]) < 0.6 and abs(shares[-1]) < 0.6):
        raise ValueError("The first mark should keep the arrow and the last one should turn it.")

    table = material("Light wooden tabletop", (0.62, 0.46, 0.28), (11, 13, 14), 0.004)
    white = material("White paper card", (0.82, 0.82, 0.78), (10, 15, 10), 0.003)
    ochre = material("Yellow paper card", (0.90, 0.62, 0.18), (10, 10, 10), 0.003)
    ink = material("Deep blue arrow ink", (0.02, 0.10, 0.30), (10, 10, 10), 0)
    blue = material("Blue plastic ruler", (0.07, 0.30, 0.62), (10, 10, 10), 0)
    tape = material("Yellow paper tape", (0.90, 0.62, 0.04), (10, 10, 10), 0)

    fold = -radius - d["window_gap"]
    box("Table", (0, 4, -1), (90, 90, 2), table, 0.10)
    window_card(d, fold, ochre)
    tumbler(radius, d["glass_height"], d["glass_wall"], d["glass_base"])
    strip = [radians(-95 + 6 * i) for i in range(8)]
    for a, b in pairwise(strip):
        r = radius + 0.02
        corners = [(r * cos(a), r * sin(a)), (r * cos(b), r * sin(b))]
        quad = [(*corners[0], fill), (*corners[1], fill), (*corners[1], fill + 1.2), (*corners[0], fill + 1.2)]
        mesh_object("Level tape", quad, [(0, 1, 2, 3)], tape)
    arrow_card(d, radius + marks[-1], white, ink)
    left, start = d["stand"] / 2 + 0.6, radius
    box("Ruler", (left + 1.5, start + 15, 0.1), (3, 30, 0.2), blue, 0.03)
    for mark in range(1, 30):
        length = 1.5 if mark % 5 == 0 else 0.8
        box("Ruler mark", (left + length / 2, start + mark, 0.21), (length, 0.09, 0.02), ink, 0)
    print(f"Common sightline {z:g} cm, fill {fill:g} cm, window fold {-radius - fold:g} cm from the glass.")
    for gap, share in zip(marks, shares, strict=True):
        print(f"Gap {gap:g} cm: the tip shows {share * radius:+.1f} cm from the middle of the glass.")
