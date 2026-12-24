"""Model an open and a closed paper tube with the straw that launches them.

Purpose: Check the fit of the tubes on the straw and show both tubes before the first launch.
Scope: Rigid parts in centimetres. Each tube is one strip of paper rolled round a pencil. One tube has its front end
    pressed flat, folded back and taped. It sits on the straw, the open tube lies beside it. Air is not simulated.
Usage: Run make model straw-rocket or make render straw-rocket from the repository root.
Outputs: Populate the shared studio with two tubes and one straw on a mat on the table.
Failure: A tight or leaky fit, a straw that reaches the flattened tip, too little straw for the mouth and the hand
    or windows under the tape stop generation.
Used by: The local studio workflow for the straw-rocket lab's illustrated opening.
"""

from math import cos, pi, radians, sin

import bpy
from playroom import kitchen_table
from studio import box, dimensions, light, material


def _skin(name: str, rings: list, finish: bpy.types.Material) -> bpy.types.Object:
    """Join (x, half width, half height, centre height) ellipses into one open skin."""
    n = 64
    points = [(x, w * cos(2 * pi * j / n), z + h * sin(2 * pi * j / n)) for x, w, h, z in rings for j in range(n)]
    faces = [
        (k * n + j, k * n + (j + 1) % n, (k + 1) * n + (j + 1) % n, (k + 1) * n + j)
        for k in range(len(rings) - 1)
        for j in range(n)
    ]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = True
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    return part


def _window(centre: float, radius: float, size: float, finish: bpy.types.Material) -> bpy.types.Object:
    """Lay a coloured disc on the curved paper, turned towards the reader."""
    n = 48
    turn = radians(-130)
    # Fan rings keep the disc close to the cylinder instead of cutting through it.
    rings = [(centre, radius * sin(turn), radius - radius * cos(turn))]
    for part in (0.34, 0.67, 1.0):
        for j in range(n):
            a = 2 * pi * j / n
            bend = turn + part * size / 2 * sin(a) / radius
            rings.append((centre + part * size / 2 * cos(a), radius * sin(bend), radius - radius * cos(bend)))
    faces: list = [(0, 1 + j, 1 + (j + 1) % n) for j in range(n)]
    for k in range(2):
        a0, b0 = 1 + k * n, 1 + (k + 1) * n
        faces += [(a0 + j, b0 + j, b0 + (j + 1) % n, a0 + (j + 1) % n) for j in range(n)]
    mesh = bpy.data.meshes.new("Drawn window")
    mesh.from_pydata(rings, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    disc = bpy.data.objects.new("Drawn window", mesh)
    bpy.context.collection.objects.link(disc)
    return disc


def _check(d: dict) -> tuple[float, float]:
    """Return the outer radius of a tube and the straw left for the mouth and the hand."""
    length, width = d["paper"]
    layers = width / (pi * d["pencil_diameter"])
    wall = layers * d["paper_thickness"]
    gap = d["pencil_diameter"] - d["straw_diameter"]
    closed = length - d["flap"]
    if not 0.1 <= gap <= 0.4:
        raise ValueError("The tube must slide on the straw without leaking most of the breath")
    if layers < 2:
        raise ValueError("The paper must wrap round the pencil at least twice")
    if closed < 10:
        raise ValueError("The closed tube must be too long for a mouth")
    if d["insertion"] > closed - d["flap"] - d["taper"]:
        raise ValueError("The straw must stop before the flattened tip")
    free = d["straw_length"] - d["insertion"]
    if free < d["lips"] + d["fist"]:
        raise ValueError("The straw needs room for the lips and the hand")
    if max(d["windows"]) + d["window_diameter"] / 2 > closed - d["flap"] - d["taper"]:
        raise ValueError("The windows must stay clear of the folded tip")
    if d["open_offset"] < 2 * d["pencil_diameter"]:
        raise ValueError("The two tubes must lie apart")
    return d["pencil_diameter"] / 2 + wall, free


def assemble() -> None:
    """Lay the closed tube on the straw and the open tube beside it."""
    d = dimensions()
    outer, free = _check(d)
    inner = d["pencil_diameter"] / 2
    length = d["paper"][0]
    paper = material("Orange paper", (0.93, 0.27, 0.02), (4, 4, 4), 0.004)
    shade = material("Orange paper inside", (0.55, 0.20, 0.03), (4, 4, 4), 0.004)
    blue = material("Blue pencil on paper", (0.05, 0.19, 0.62), (6, 6, 6), 0.004)
    white = material("White paper straw", (0.93, 0.94, 0.92), (4, 4, 4), 0.002)
    teal = material("Teal paper straw", (0.03, 0.46, 0.43), (4, 4, 4), 0.002)
    tape = material("Pale plastic tape", (0.86, 0.90, 0.90), (5, 5, 5), 0.002, 0.3)
    kitchen_table(44, 26, material("Pale blue cotton mat", (0.62, 0.76, 0.82), (9, 9, 9), 0.004))

    closed_x = -d["straw_length"] / 2 + free
    closed = length - d["flap"]
    flat = pi * outer / 2
    round_to = closed - d["flap"] - d["taper"]
    rings = [(0.0, inner, inner, outer), (0.0, outer, outer, outer), (round_to, outer, outer, outer)]
    for i in range(1, 13):
        t = i / 12
        ease = t * t * (3 - 2 * t)
        x = round_to + t * d["taper"]
        rings.append((x, outer + (flat - outer) * ease, outer + (0.03 - outer) * ease, outer))
    rings.append((closed, flat, 0.03, outer))
    parts = [
        _skin("Closed tube", rings, paper),
        _skin("Closed tube lining", [(0.0, inner, inner, outer), (round_to, inner, inner, outer)], shade),
    ]
    flap = closed - d["flap"] / 2
    parts.append(box("Folded flap", (flap, 0, outer + 0.07), (d["flap"], 2 * flat, 0.05), paper, 0.02))
    parts.append(box("Tape", (closed - d["flap"], 0, outer + 0.105), (1.3, 2 * flat, 0.02), tape, 0.005))
    for part in parts:
        part.location.x += closed_x
    for start, side in ((closed_x, 0.0), (closed_x - 6, d["open_offset"])):
        for centre in d["windows"]:
            disc = _window(centre, outer + 0.006, d["window_diameter"], blue)
            disc.location = (start, side, -0.006)

    walls = [(0.0, inner, inner, outer), (0.0, outer, outer, outer)]
    walls += [(length, outer, outer, outer), (length, inner, inner, outer)]
    for name, shape, finish in (
        ("Open tube", walls, paper),
        ("Open tube lining", [(0.0, inner, inner, outer), (length, inner, inner, outer)], shade),
    ):
        _skin(name, shape, finish).location = (closed_x - 6, d["open_offset"], 0)

    # The straw rests on the floor at one end and on the inside of the tube at the other.
    r = d["straw_diameter"] / 2
    lift = (outer - inner) / d["straw_length"]
    bands = 20
    step = d["straw_length"] / bands
    for i in range(bands):
        x0, x1 = i * step, (i + 1) * step
        shape = [(x0, r, r, r + lift * x0), (x1, r, r, r + lift * x1)]
        _skin("Straw", shape, teal if i % 2 else white).location.x = -d["straw_length"] / 2

    light((-30, -40, 60), (0, 0, 0), 15000, 35)
    light((40, -25, 50), (0, 0, 0), 6000, 40)
    print(f"Gap between tube and straw {d['pencil_diameter'] - 2 * r:.1f} cm, free straw {free:g} cm")
    print(f"Closed tube {closed:g} cm, open tube {length:g} cm, outer width {2 * outer:.2f} cm")
