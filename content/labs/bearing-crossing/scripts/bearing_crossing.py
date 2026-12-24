"""Check the large map on which two threads single out one letter.

Purpose: Prove that each pair of threads crosses at exactly one letter and that every thread carries three.
Scope: The printed map, two loose threads and four piles of coins as they lie before the first round.
Usage: Run make model bearing-crossing to check the map before printing.
Outputs: The letters on each thread, the crossing for each table row and the shift caused by the lake.
Failure: Reject a clipped sign, a missed or ambiguous letter, crowded letters or a thread that is too short.
Used by: The shared Blender studio and the opening picture of the lab.
"""

from itertools import combinations
from math import dist, sin, tau

import bpy
from studio import box, dimensions, light, material

Point = tuple[float, float]


def crossing(first: list[Point], second: list[Point]) -> Point:
    """Return the point where two straight threads cross."""
    (x1, y1), (x2, y2) = first
    (x3, y3), (x4, y4) = second
    turn = (x2 - x1) * (y4 - y3) - (y2 - y1) * (x4 - x3)
    if abs(turn) < 0.001:
        raise ValueError("Parallel threads never cross")
    along = ((x3 - x1) * (y4 - y3) - (y3 - y1) * (x4 - x3)) / turn
    return x1 + along * (x2 - x1), y1 + along * (y2 - y1)


def letters_on(line: list[Point], sites: dict[str, Point]) -> set[str]:
    """Name the letters whose dots lie on the thread between its two signs."""
    start, end = line
    return {name for name, dot in sites.items() if dist(start, dot) + dist(dot, end) - dist(start, end) < 0.001}


def check(data: dict) -> None:
    """Measure the map and stop when a round has no single answer."""
    width, height = data["sheet"]
    signs = {name: data[name] for name in ("circles", "squares", "triangles")}
    for ends in signs.values():
        if any(abs(x) + 1 > width / 2 or abs(y) + 1 > height / 2 for x, y in ends):
            raise ValueError("A sign lies too close to the edge of the map")
        if dist(*ends) + 8 > data["thread"]:
            raise ValueError("The thread leaves no room for the coins")
    sites = data["sites"]
    if min(dist(a, b) for a, b in combinations(sites.values(), 2)) < 1.9:
        raise ValueError("Two letters lie too close together")
    held = {name: letters_on(ends, sites) for name, ends in signs.items()}
    if any(len(letters) != 3 for letters in held.values()):
        raise ValueError("Each thread must carry three letters")
    for one, two in combinations(signs, 2):
        shared = held[one] & held[two]
        point = crossing(signs[one], signs[two])
        if len(shared) != 1 or dist(point, sites[next(iter(shared))]) > 0.001:
            raise ValueError("Two threads must cross at exactly one letter")
        print(f"{one} + {two}: {shared}")
    moved = crossing([data["circles"][0], data["lake"]], data["squares"])
    shift = dist(moved, sites["C"])
    print(f"Letters on each thread: {held}, shift over the lake {shift * 10:.0f} mm")
    if not 20 < shift * 10 < 40:
        raise ValueError("The shift over the lake must be easy to measure")


def disc(name: str, centre: tuple, radius: float, depth: float, look: bpy.types.Material, sides: int = 64):
    """Add a flat sign, dot or coin."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=sides, radius=radius, depth=depth, location=centre)
    bpy.context.object.name = name
    bpy.context.object.data.materials.append(look)
    return bpy.context.object


def loose_thread(row: float, look: bpy.types.Material) -> None:
    """Lay a wavy thread beside the map."""
    curve = bpy.data.curves.new("Thread", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = 0.09
    spline = curve.splines.new("POLY")
    count = 240
    spline.points.add(count)
    for i, point in enumerate(spline.points):
        part = i / count
        point.co = (12.9 + 11.5 * part, row + 1.23 * sin(5 * tau * part), 0.09, 1)
    curve.materials.append(look)
    bpy.context.collection.objects.link(bpy.data.objects.new("Thread", curve))


def draw_map(data: dict) -> None:
    """Lay the printed page on the table with its signs, dots and letters."""
    width, height = data["sheet"]
    white = material("White paper", (0.93, 0.93, 0.9), (10, 10, 10), 0.004)
    paper = material("Map paper", (0.9, 0.72, 0.38), (10, 10, 10), 0.004)
    lake = material("Printed lake", (0.05, 0.42, 0.78), (5, 5, 5), 0)
    ink = material("Ink", (0.02, 0.05, 0.11), (8, 8, 8), 0)
    box("Page", (0, -4, 0.01), (*data["page"], 0.02), white, 0)
    sheet = box("Map", (0, 0, 0.025), (width, height, 0.02), paper, 0)
    if abs(sheet.dimensions.y - height) > 0.001:
        raise ValueError("The mesh and the printed map must have the same proportions")
    water = disc("Lake", (*data["lake"], 0.04), 1, 0.01, lake)
    water.scale = (1.25, 0.8, 1)
    looks = {
        "circles": (material("Blue print", (0.02, 0.23, 0.65), (7, 7, 7), 0), 64, 0.0, 1.0),
        "squares": (material("Orange print", (0.92, 0.2, 0.03), (7, 7, 7), 0), 4, tau / 8, 1.414),
        "triangles": (material("Green print", (0.03, 0.4, 0.17), (7, 7, 7), 0), 3, 0.0, 1.25),
    }
    dots = [data["lake"]]
    for name, (look, sides, turn, grow) in looks.items():
        for x, y in data[name]:
            sign = disc(name, (x, y, 0.045), data["symbol_radius"] * grow, 0.01, look, sides)
            sign.rotation_euler.z = turn
            dots.append((x, y))
    for x, y in dots:
        disc("White dot", (x, y, 0.055), 0.11, 0.01, white, 24)
    for name, (x, y) in data["sites"].items():
        disc("Site", (x, y, 0.045), 0.2, 0.01, ink, 32)
        bpy.ops.object.text_add(location=(*data["labels"][name], 0.05))
        letter = bpy.context.object
        letter.data.body = name
        letter.data.align_x = "CENTER"
        letter.data.align_y = "CENTER"
        letter.data.size = 1.7
        letter.data.offset = 0.02
        letter.data.materials.append(ink)


def assemble() -> None:
    """Check the map, then set out everything the child needs."""
    data = dimensions()
    check(data)
    desk = material("Blue-green wooden table", (0.2, 0.36, 0.4), (2, 12, 12), 0.01)
    metal = material("Brass coin", (0.83, 0.6, 0.18), (6, 6, 6), 0.004)
    box("Desk", (0, 0, -0.5), (160, 160, 1), desk, 0)
    draw_map(data)
    loose_thread(6.05, material("Blue thread", (0.02, 0.2, 0.62), (7, 7, 7), 0.01))
    loose_thread(2.6, material("Red thread", (0.75, 0.05, 0.02), (7, 7, 7), 0.01))
    for x in (16.6, 20.7):
        for y in (-2.2, -6):
            for layer in range(3):
                coin = disc("Coin", (x + 0.05 * layer, y, 0.1 + 0.19 * layer), data["coin"] / 2, 0.18, metal)
                bevel = coin.modifiers.new("Rim", "BEVEL")
                bevel.width = 0.04
                bevel.segments = 2
    light((-20, -14, 33), (0, 0, 0), 10000, 12)
    light((24, 15, 30), (0, 0, 0), 2600, 20)
