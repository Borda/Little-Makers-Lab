"""Set a loaded box with a teddy on a row of cardboard tubes.

Purpose: Check the row of tubes and show the box at its starting place before the push.
Scope: Dimensions are in centimetres. The run is calculated for tubes that roll without slipping, so each tube
    moves half as far as the box. Friction, crushing of the tubes and the length of a real run need a trial.
Usage: Run make model box-on-rollers or make render box-on-rollers from the repository root.
Outputs: Add six tubes, an open box, books and a teddy on floorboards to the shared studio.
Failure: Raise ValueError if the box overhangs a tube, tubes collide or a challenge cannot give its result.
Used by: The shared Blender studio and the illustrated opening of this lab.
"""

from itertools import pairwise
from math import cos, sin, tau

import bpy
from geometry import check_length, evaluated_box_bounds
from playroom import floorboards
from studio import box, dimensions, material


def _run(count: int, pitch: float, start: float, d: dict) -> tuple[float, float]:
    """Roll the box forwards and return its distance before it tips and the smallest gap between tubes."""
    length = d["box"][0]
    tubes = [i * pitch for i in range(count)]
    travel, step, closest = 0.0, 0.05, pitch
    while travel < 200:
        rear = start + travel
        under = [i for i, x in enumerate(tubes) if rear <= x <= rear + length]
        middle = rear + length / 2
        if not under or not tubes[under[0]] <= middle <= tubes[under[-1]]:
            break
        for i in under:
            tubes[i] += step / 2
        travel += step
        closest = min(closest, *(b - a for a, b in pairwise(tubes)))
    return travel, closest - d["tube_diameter"]


def _check_runs(d: dict) -> None:
    """Check the row for a large and a small fist and the results of both measured challenges."""
    under, goal = d["tubes_under_box"], d["challenge_distance"]
    for gap in (d["fist_gap"], d["smallest_fist_gap"]):
        pitch = d["tube_diameter"] + gap
        start = (under - 1) * pitch / 2 - d["box"][0] / 2
        if start > 0 or start + d["box"][0] < (under - 1) * pitch:
            raise ValueError("The first three tubes must all lie under the box")
        reach = {n: _run(n, pitch, start, d) for n in range(under, d["tubes"] + 1)}
        if min(clear for _, clear in reach.values()) <= 0:
            raise ValueError("Tubes run into each other during the ride")
        if not reach[under][0] < goal < reach[under + 1][0]:
            raise ValueError("The box must miss the goal on three tubes and reach it on four")
        # The third tube still has to lie under the box when the child measures its way.
        third = (under - 1) * pitch + goal / 2
        if not start + goal < third < start + goal + d["box"][0]:
            raise ValueError("The measured tube leaves the box before the end of the challenge")
        runs = ", ".join(f"{n} tubes {way:.0f} cm" for n, (way, _) in reach.items())
        print(f"Fist {gap:g} cm: {runs}, closest tubes {min(c for _, c in reach.values()):.1f} cm apart")


def _tube(x: float, d: dict, finish: bpy.types.Material) -> bpy.types.Object:
    """Lay a hollow tube across the way of the box."""
    outer, length, n = d["tube_diameter"] / 2, d["tube_length"], 64
    inner = outer - d["tube_wall"]
    rings = [(outer, 0), (outer, length), (inner, length), (inner, 0)]
    points = [(r * cos(tau * j / n), y, r * sin(tau * j / n)) for r, y in rings for j in range(n)]
    faces = [
        (k * n + j, k * n + (j + 1) % n, (k + 1) % 4 * n + (j + 1) % n, (k + 1) % 4 * n + j)
        for k in range(4)
        for j in range(n)
    ]
    mesh = bpy.data.meshes.new("Tube")
    mesh.from_pydata(points, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = face.index // n in (0, 2)
    tube = bpy.data.objects.new("Cardboard tube", mesh)
    bpy.context.collection.objects.link(tube)
    tube.location = (x, 0, outer)
    return tube


def _teddy(x: float, y: float, z: float) -> None:
    """Seat a soft bear that looks over the front wall of the box."""
    fur = material("Cinnamon plush", (0.59, 0.235, 0.067), (36, 36, 36), 0.12, 0.95)
    cream = material("Cream velour", (1, 0.72, 0.39), (24, 24, 24), 0.06)
    thread = material("Chocolate stitching", (0.026, 0.011, 0.007), (15, 15, 15), 0.02)
    parts: list[tuple] = [
        ("Tummy", (0, 0, 4.6), (4.2, 3.4, 4.6), fur),
        ("Head", (0, -0.2, 11.4), (4.9, 4.1, 4.4), fur),
        ("Snout", (0, -3.7, 10.6), (2.2, 1.3, 1.6), cream),
        ("Nose", (0, -4.9, 11.1), (0.85, 0.42, 0.55), thread),
    ]
    for side in (-1, 1):
        parts += [
            ("Ear", (3.9 * side, 0, 14.6), (1.8, 1.1, 1.8), fur),
            ("Ear lining", (3.9 * side, -0.85, 14.6), (1.15, 0.4, 1.2), cream),
            ("Eye", (1.9 * side, -3.8, 12.4), (0.4, 0.32, 0.42), thread),
            ("Arm", (4.5 * side, -1, 5.6), (1.5, 1.6, 2.8), fur),
            ("Leg", (2.6 * side, -3.2, 1.4), (1.8, 3, 1.4), fur),
        ]
    for name, (dx, dy, dz), radii, finish in parts:
        bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, location=(x + dx, y + dy, z + dz))
        part = bpy.context.object
        part.name, part.scale = name, radii
        part.data.materials.append(finish)
        bpy.ops.object.shade_smooth()


def assemble() -> None:
    """Check the rides, then rest the loaded box on the first three tubes."""
    d = dimensions()
    length, width, height = d["box"]
    wall, top = d["wall"], d["tube_diameter"]
    if d["tube_length"] <= width:
        raise ValueError("Each tube must be longer than the box is wide")
    _check_runs(d)
    pitch = d["tube_diameter"] + d["fist_gap"]
    core = material("Grey cardboard", (0.62, 0.5, 0.37), (6, 6, 6), 0.004)
    tubes = [_tube(i * pitch, d, core) for i in range(d["tubes"])]
    bpy.context.view_layer.update()
    for tube in tubes:
        check_length("Tube on the floor", evaluated_box_bounds(tube)[2][0], 0)

    x, y = (d["tubes_under_box"] - 1) * pitch / 2, d["tube_length"] / 2
    card = material("Orange cardboard", (0.86, 0.4, 0.1), (5, 5, 5), 0.004)
    base = box("Box floor", (x, y, top + wall / 2), (length, width, wall), card, 0.05)
    check_length("Box on the tubes", evaluated_box_bounds(base)[2][0], evaluated_box_bounds(tubes[0])[2][1])
    for side in (-1, 1):
        box("Long wall", (x, y + side * (width - wall) / 2, top + height / 2), (length, wall, height), card, 0.05)
        box("Short wall", (x + side * (length - wall) / 2, y, top + height / 2), (wall, width, height), card, 0.05)

    paper = material("Cream paper", (0.93, 0.88, 0.76), (2, 2, 40), 0.004)
    covers = [("Teal paper cover", (0.02, 0.42, 0.38)), ("Blue paper cover", (0.06, 0.27, 0.6))]
    thick, z = d["books_height"] / len(covers), top + wall
    for i, (name, colour) in enumerate(covers):
        cover = material(name, colour, (6, 6, 6), 0.003)
        size = (length - 5 - 2 * i, width - 3 - i)
        box("Pages", (x, y, z + thick / 2), (size[0] - 0.8, size[1] - 0.8, thick - 0.4), paper, 0.05)
        for level in (z + 0.15, z + thick - 0.15):
            box("Cover", (x, y, level), (*size, 0.3), cover, 0.08)
        z += thick
    if z >= top + height:
        raise ValueError("The books must stay below the rim")
    _teddy(x, y + 0.5, z)
    floorboards(cool=True)
