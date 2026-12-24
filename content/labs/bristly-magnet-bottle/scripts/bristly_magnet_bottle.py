"""Lay a closed bottle of loose fuzzy wire pieces beside a bar magnet and check that they fit together.

Purpose: Show the setup before the first test and check the wire pieces, the neck and the magnet.
Scope: Blender builds a clear bottle with a taped cap, 30 fuzzy pieces at rest on its floor and a covered
    bar magnet. Magnetism is not simulated.
Usage: Run make model bristly-magnet-bottle or make render bristly-magnet-bottle from the repository root.
Outputs: Populate the shared studio with the bottle, the magnet and a table and print the measured fit.
Failure: Pieces too big for the neck, a magnet longer than the straight body or a magnet near the bottle
    stop model generation.
Used by: The local studio workflow for the bristly-magnet-bottle lab's illustrated opening.
"""

from math import cos, hypot, pi, sin, sqrt
from random import Random

import bpy
from geometry import check_length, mesh_extent, mesh_object, smooth_cylinder
from liquids import clear_wall
from studio import box, dimensions, light, material

SIDES = 72


def _check_fit(d: dict) -> int:
    """Confirm the piece count and the room for the magnet under the straight body."""
    count = d["stem_count"] * d["stem_length"] / d["piece_length"]
    if count != int(count):
        raise ValueError("Each stem must divide into whole pieces")
    if d["piece_width"] * 1.5 > d["neck_inside"]:
        raise ValueError("The pieces must drop through the neck with ease")
    if d["magnet"][0] + 2 * d["slide"] > d["flat_body"]:
        raise ValueError("The whole magnet must stay under the straight body during the slide")
    if d["magnet"][0] <= d["bottle"][1]:
        raise ValueError("A crossways magnet must reach beyond both sides of the bottle")
    if -d["magnet_y"] - (d["bottle"][1] + d["magnet"][1]) / 2 < 5:
        raise ValueError("Keep the waiting magnet clear of the bottle")
    print(f"{count:g} pieces, slide {d['slide']} cm each way over a straight body of {d['flat_body']} cm")
    return int(count)


def _bottle(d: dict) -> None:
    """Revolve the closed bottle around its long axis and wrap the cap with tape."""
    long, across = d["bottle"]
    r, neck = across / 2, d["neck_inside"] / 2 + 0.2
    foot, shoulder = -long / 2, long / 2 - 2.6
    start = foot + d["flat_body"] + 1
    outer = [(0, foot + 0.5), (r - 0.9, foot), (r - 0.2, foot + 0.35), (r, foot + 1), (r, start)]
    for i in range(1, 15):
        s = i / 14
        outer.append((r + (neck - r) * (1 - cos(pi * s)) / 2, start + (shoulder - start) * s))
    outer.append((neck, long / 2 - 0.4))
    vertices = [
        (x, q * cos(2 * pi * i / SIDES), r + q * sin(2 * pi * i / SIDES)) for q, x in outer for i in range(SIDES)
    ]
    faces = [
        (j * SIDES + i, j * SIDES + (i + 1) % SIDES, (j + 1) * SIDES + (i + 1) % SIDES, (j + 1) * SIDES + i)
        for j in range(len(outer) - 1)
        for i in range(SIDES)
    ]
    pet = material("Clear PET plastic", (0.8, 0.92, 0.97), (1, 1, 1), 0, 0.1)
    clear_wall(pet)
    shell = mesh_object("Bottle", vertices, faces, pet)
    for face in shell.data.polygons:
        face.use_smooth = True
    wall = shell.modifiers.new("Bottle wall", "SOLIDIFY")
    wall.thickness = d["wall"]
    wall.offset = -1
    red = material("Red plastic cap", (0.86, 0.13, 0.08), (4, 4, 4), 0.001, 0.35)
    film = material("Yellow tape", (0.95, 0.68, 0.16), (12, 12, 12), 0.002, 0.42)
    cap = smooth_cylinder("Cap", (long / 2 - 0.9, 0, r), 1.55, 1.8, red, sides=SIDES)
    tape = smooth_cylinder("Tape around the cap", (long / 2 - 1.9, 0, r), 1.6, 1.5, film, sides=SIDES)
    for part in (cap, tape):
        part.rotation_euler = (0, pi / 2, 0)
    bpy.context.view_layer.update()
    check_length("Bottle length", mesh_extent(cap, 0)[1] - mesh_extent(shell, 0)[0], long)


def _apart(first: tuple, second: tuple, reach: float) -> float:
    """Measure the smallest distance between two pieces lying on the floor, from sampled points."""
    points = [
        [(x + s * reach * cos(a) / 4, y + s * reach * sin(a) / 4) for s in range(-4, 5)] for x, y, a in (first, second)
    ]
    return min(hypot(p[0] - q[0], p[1] - q[1]) for p in points[0] for q in points[1])


def _rest(d: dict, count: int) -> list[tuple]:
    """Scatter the pieces over the floor of the bottle in two loose layers without crossings in a layer."""
    rng = Random(11)
    reach, width = d["piece_length"] / 2, d["piece_width"]
    radius = d["bottle"][1] / 2 - d["wall"]
    layers: list[list[tuple]] = [[], []]
    for _ in range(40000):
        if sum(map(len, layers)) == count:
            break
        layer = 0 if len(layers[0]) < 0.7 * count else 1
        half = 1.6 - 0.5 * layer
        spot = (rng.uniform(-9.2, 3.6), rng.uniform(-half, half), rng.uniform(-pi / 2, pi / 2))
        side = abs(spot[1]) + reach * abs(sin(spot[2]))
        height = d["bottle"][1] / 2 - sqrt(radius**2 - side**2) + width / 2 + 0.75 * width * layer
        if side < 2.3 and all(_apart(spot, other[:3], reach) > 0.75 * width for other in layers[layer]):
            layers[layer].append((*spot, height))
    pieces = [(x, y, a, z) for x, y, a, z in layers[0] + layers[1]]
    if len(pieces) != count:
        raise ValueError(f"Only {len(pieces)} of {count} pieces found a place on the floor of the bottle")
    return pieces


def _piece(d: dict, place: tuple, rng: Random, fuzz: bpy.types.Material, steel: bpy.types.Material) -> None:
    """Twist short fibres around one steel wire."""
    x, y, turn, z = place
    long, r = d["piece_length"], d["piece_width"] / 2
    vertices: list[tuple] = []
    faces: list[tuple] = []
    for i in range(420):
        t = i / 419 * (long - 0.12) - (long - 0.12) / 2
        a = rng.uniform(0, 2 * pi)
        tip = r * rng.uniform(0.75, 1)
        lean = rng.uniform(-0.09, 0.09)
        base = len(vertices)
        for q, s, w in ((0, t - 0.035, a), (0, t + 0.035, a), (tip, t + lean, a + 0.12), (tip, t + lean, a - 0.12)):
            u, v = q * cos(w), q * sin(w)
            vertices.append((x + s * cos(turn) - u * sin(turn), y + s * sin(turn) + u * cos(turn), z + v))
        faces.append((base, base + 1, base + 2, base + 3))
    mesh_object("Fuzzy wire piece", vertices, faces, fuzz)
    core = smooth_cylinder("Steel core", (x, y, z), 0.035, long, steel, sides=12)
    core.rotation_euler = (0, pi / 2, turn)


def _magnet(d: dict) -> None:
    """Lay the covered bar magnet in front of the bottle with both ends coloured."""
    long, wide, high = d["magnet"]
    for side, name, colour in ((-1, "Blue", (0.03, 0.14, 0.42)), (1, "Red", (0.62, 0.05, 0.03))):
        finish = material(f"{name} plastic", colour, (12, 12, 12), 0.001, 0.32)
        box(f"{name} end", (side * long / 4, d["magnet_y"], high / 2), (long / 2, wide, high), finish, 0.1)
    white = material("White paint", (0.95, 0.95, 0.92), (9, 9, 9), 0, 0.5)
    for x, letter in ((-long / 4, "S"), (long / 4, "N")):
        bpy.ops.object.text_add(location=(x, d["magnet_y"], high + 0.005))
        mark = bpy.context.object
        mark.data.body = letter
        mark.data.align_x, mark.data.align_y = "CENTER", "CENTER"
        mark.data.size = 1.5
        mark.data.extrude = 0.005
        mark.data.materials.append(white)


def assemble() -> None:
    """Check the fit, then show the bottle with loose pieces and the magnet out of reach."""
    d = dimensions()
    count = _check_fit(d)
    _bottle(d)
    fuzz = material("Orange chenille fibre", (0.72, 0.27, 0.06), (18, 18, 18), 0.002, 0.85)
    steel = material("Bright steel", (0.7, 0.74, 0.78), (15, 15, 16), 0.001, 0.3)
    rng = Random(5)
    for place in _rest(d, count):
        _piece(d, place, rng, fuzz, steel)
    _magnet(d)
    maple = material("Pale maple", (0.8, 0.62, 0.42), (0.2, 9, 6), 0.006)
    box("Kitchen table", (0, 0, -1), (160, 90, 2), maple, 0.2)
    light((-18, -30, 34), (0, 0, 2), 9000, 16)
    light((24, 14, 30), (0, 0, 2), 4500, 18)
