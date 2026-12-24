"""Lay a running loop and a bowline of the same size on a table, one of them round a full bottle.

Purpose: Check every crossing of both knots, the length of the cords and the room that a fixed loop leaves.
Scope: Dimensions are nominal centimetres. The knots are drawn before the pull. The model has no friction or
    stiffness, so it cannot say whether a knot slips.
Usage: Run make model loop-that-holds or make render loop-that-holds from the repository root.
Outputs: Add two cords with taped ends, a bottle, a table and lighting to the shared studio scene.
Failure: A wrong crossing, cords that run into each other, a short cord or unequal loops stop the model.
Used by: The builder that prepares the illustrated image for the loop-that-holds lab.
"""

from itertools import pairwise
from math import acos, cos, dist, pi, sin, sqrt

import bpy
from studio import box, dimensions, light, material

#: Knots in twentieths of a centimetre with a layer: 1 passes above 0. The long part leaves at -y, the loop at +y.
UNIT = 20
B_LONG = [(20, -64, 1), (20, -44, 0), (17, -17, 0)]
B_CAVE = [(16, 2, 0), (0, 15, 1), (-17, 0, 1), (-2, -15, 0), (18, -17, 1)]
B_UP = [(-7, 15, 0), (-7, 0, 0), (-7, -15, 1), (-7, -42, 1)]
B_ROUND = [(2, -62, 0), (20, -66, 0), (36, -54, 0)]
B_BACK = [(20, -40, 1), (8, -30, 1), (6, -15, 1), (6, 0, 0), (6, 15, 0)]
A_END = [(62, 22, 0), (31, 4, 0)]
A_HOLE = [(14, -21, 1), (0, -26, 1), (-26, 0, 0), (0, 26, 0), (20, 18, 0), (32, 2, 1)]
A_FOLD = [(34, -26, 0), (28, -44, 0), (18, -48, 0), (9, -40, 0), (9, -26, 0), (9, 0, 0), (9, 26, 1)]
A_LONG = [(-9, 26, 1), (-9, 0, 0), (-9, -26, 0), (-9, -70, 0)]
#: Cord in half of the small loop, in the turn round the long part and in the way back through the small loop.
KNOT_B = 12
#: Over and under along each cord. A runs from its taped end, B from its long end.
CROSSINGS = {"A": "UOOUUOUOOU", "B": "OUUOOUUOUOUOOU"}


def _sample(points: list, count: int = 14) -> list:
    """Lead a smooth centripetal curve through the control points."""
    ends = [tuple(2 * a - b for a, b in zip(points[i], points[j], strict=True)) for i, j in ((0, 1), (-1, -2))]
    guide = [ends[0], *points, ends[1]]
    smooth = []
    for i in range(1, len(guide) - 2):
        p = guide[i - 1 : i + 3]
        t = [0.0]
        for a, b in pairwise(p):
            t.append(t[-1] + max(1e-6, dist(a[:2], b[:2])) ** 0.5)
        for k in range(count):
            now = t[1] + (t[2] - t[1]) * k / count
            row = p
            for low, span in ((0, 1), (0, 2), (1, 1)):
                row = [
                    tuple(
                        ((t[j + low + span] - now) * u + (now - t[j + low]) * v) / (t[j + low + span] - t[j + low])
                        for u, v in zip(a, b, strict=True)
                    )
                    for j, (a, b) in enumerate(pairwise(row))
                ]
            smooth.append(row[0])
    return [*smooth, points[-1]]


def _crossings(path: list) -> list:
    """Return the place along the path, the mark and the height difference for both strands of every crossing."""
    found = []
    pieces = list(pairwise(path))
    for i, (a, b) in enumerate(pieces):
        for j in range(i + 3, len(pieces)):
            c, e = pieces[j]
            turn = (b[0] - a[0]) * (e[1] - c[1]) - (b[1] - a[1]) * (e[0] - c[0])
            if abs(turn) < 1e-9:
                continue
            t = ((c[0] - a[0]) * (e[1] - c[1]) - (c[1] - a[1]) * (e[0] - c[0])) / turn
            u = ((c[0] - a[0]) * (b[1] - a[1]) - (c[1] - a[1]) * (b[0] - a[0])) / turn
            if 0 <= t < 1 and 0 <= u < 1:
                rise = a[2] + (b[2] - a[2]) * t - c[2] - (e[2] - c[2]) * u
                found += [(i + t, "O" if rise > 0 else "U", abs(rise)), (j + u, "U" if rise > 0 else "O", abs(rise))]
    return sorted(found)


def _tube(name: str, points: list, radius: float, finish) -> None:
    """Sweep a round cord along the given points."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 6
    curve.use_fill_caps = True
    spline = curve.splines.new("POLY")
    spline.points.add(len(points) - 1)
    for point, position in zip(spline.points, points, strict=True):
        point.co = (*position, 1)
    part = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(part)
    curve.materials.append(finish)


def _length(path: list) -> float:
    return sum(dist(a, b) for a, b in pairwise(path))


def _room(around: float, radius: float) -> float:
    """Return the gap from the bottle to the knot when a loop of fixed length is pulled straight."""
    low, high = radius + 0.01, around
    while high - low > 1e-4:
        h = (low + high) / 2
        used = 2 * sqrt(h * h - radius * radius) + 2 * radius * (pi - acos(radius / h))
        low, high = (h, high) if used < around else (low, h)
    return low - radius


def _knot(name: str, x: float, y: float, d: dict, exits: list) -> tuple[list, float]:
    """Return the cord with its knot at x, y and the length of its big loop."""
    level, lift = d["cord_width"] / 2 + 0.02, d["cord_width"] + 0.3

    def place(points: list) -> list:
        # Seen from above, the long part runs to the right and the first side of the loop to the front.
        return [(x - b / UNIT, y - a / UNIT, level + lift * z) for a, b, z in points]

    far, side = x - d["loop"], d["bottle_width"] / 2 + 0.9
    middle = far + side
    big = [
        (x - 4.5, y - side * 0.9, level),
        (middle, y - side, level),
        (far, y, level),
        (middle, y + side, level),
        (x - 4.5, y + side * 0.9, level),
    ]
    out = [(a, b, level) for a, b in exits]
    if name == "A":
        head = [*place(A_END), *place(A_HOLE), *place(A_FOLD)]
        need = d["short_end"] - _length(_sample(head[:2]))
        a, b = head[1], head[0]
        ratio = need / dist(a, b)
        start = (b[0] + (b[0] - a[0]) * ratio, b[1] + (b[1] - a[1]) * ratio, level)
        points = [start, *head, *big, *place(A_LONG), *out]
        first = 1 + len(head) - 1
    else:
        head = [*out[::-1], *place(B_LONG), *place(B_CAVE)]
        points = [*head, *big, *place(B_UP), *place(B_ROUND), *place(B_BACK)]
        first = len(head) - 1
        end = points[-1]
        points.append((end[0] - 4, end[1], level))
    path = _sample(points)
    marks = _crossings(path)
    order = "".join(mark for _, mark, _ in marks)
    if order != CROSSINGS[name]:
        raise ValueError(f"The crossings of {name} are {order} instead of {CROSSINGS[name]}")
    least = min(gap for *_, gap in marks)
    if least < d["cord_width"]:
        raise ValueError(f"The strands of {name} run into each other: {least:.2f} cm apart")
    around = _length(path[first * 14 : (first + 6) * 14 + 1])
    print(f"Knot {name}: crossings {order}, strands at least {least:.2f} cm apart, big loop {around:.1f} cm round")
    return path, around


def _bottle(x: float, y: float, d: dict) -> None:
    """Stand one closed full bottle with a label and a cap on the table."""
    wide, tall, n = d["bottle_width"] / 2, d["bottle_height"], 96
    clear = material("Pale blue bottle plastic", (0.6, 0.8, 0.92), (8, 8, 8), 0.002)
    label = material("Blue paper label", (0.08, 0.36, 0.72), (12, 12, 12), 0.002)
    cap = material("Coral bottle cap plastic", (0.9, 0.2, 0.13), (20, 20, 20), 0.002)
    shapes = (
        (
            "Bottle",
            clear,
            [(0, 0), (0.88, 0), (1, 0.03), (1, 0.52), (0.93, 0.62), (0.62, 0.76), (0.4, 0.83), (0.4, 0.86)],
        ),
        ("Label", label, [(0.99, 0.24), (1.015, 0.24), (1.015, 0.5), (0.99, 0.5)]),
        ("Cap", cap, [(0.3, 0.85), (0.53, 0.85), (0.55, 0.87), (0.55, 0.98), (0.5, 1), (0, 1)]),
    )
    for name, finish, profile in shapes:
        vertices = [
            (x + r * wide * cos(2 * pi * i / n), y + r * wide * sin(2 * pi * i / n), z * tall)
            for r, z in profile
            for i in range(n)
        ]
        faces = [
            (j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i)
            for j in range(len(profile) - 1)
            for i in range(n)
        ]
        mesh = bpy.data.meshes.new(name)
        mesh.from_pydata(vertices, [], faces)
        mesh.materials.append(finish)
        for face in mesh.polygons:
            face.use_smooth = True
        bpy.context.collection.objects.link(bpy.data.objects.new(name, mesh))


def assemble() -> None:
    """Lay out both loops before the pull and compare their sizes."""
    d = dimensions()
    violet = material("Purple braided cord", (0.27, 0.12, 0.5), (14, 14, 14), 0.02)
    orange = material("Orange braided cord", (0.95, 0.36, 0.05), (14, 14, 14), 0.02)
    tape = material("Yellow masking tape", (0.95, 0.72, 0.2), (12, 12, 12), 0.004)
    radius = d["bottle_width"] / 2
    layout: dict[str, tuple[float, float, bpy.types.Material, list, int]] = {
        "A": (4.0, 0.0, violet, [(8, 3), (10.5, 9), (13, 20), (11, 34), (3, 42)], 0),
        "B": (30.5, 0.0, orange, [(37, 1.5), (46, 1), (58, 6), (69, 14)], -1),
    }
    rounds = {}
    for name, (x, y, finish, exits, end) in layout.items():
        path, around = _knot(name, x, y, d, exits)
        rounds[name] = around
        # The knot stays; what is left of the cord belongs to the long part outside the picture.
        long = d["cord"] - _length(path) + _length([(x, y), *exits])
        tail = dist(path[0], path[14]) if name == "A" else 4 + 0.75
        print(f"Cord {name}: long part {long:.1f} cm")
        if long < 30 or tail < 4:
            raise ValueError(f"Cord {name} is too short to pull or its taped end is too short")
        _tube(f"{finish.name} {name}", path, d["cord_width"] / 2, finish)
        near = path[:6] if end == 0 else path[-6:]
        a, b = (near[0], near[-1]) if end == 0 else (near[-1], near[0])
        step = [(q - p) / dist(a, b) for p, q in zip(a, b, strict=True)]
        _tube(
            f"Yellow masking tape {name}",
            [
                tuple(p - 0.05 * s for p, s in zip(a, step, strict=True)),
                tuple(p + 1.1 * s for p, s in zip(a, step, strict=True)),
            ],
            d["cord_width"] / 2 + 0.06,
            tape,
        )
    if abs(rounds["A"] - rounds["B"]) > 2:
        raise ValueError("The two loops start with different sizes")
    room = _room(rounds["B"], radius + d["cord_width"] / 2)
    print(
        f"Gap from the bottle to the knot: {d['loop'] - 2 * radius - 0.9:.1f} cm before the pull, {room:.1f} cm for a fixed loop"
    )
    if room < 6:
        raise ValueError("A loop that keeps its size leaves too little room to tell it from one that closes")
    # Loop B is made of what the small loop in the middle of the cord leaves up to the taped end.
    spent = d["cord"] - d["cave_at"] - rounds["B"] - KNOT_B
    print(f"Taped end of B below the small loop: {spent:.1f} cm")
    if spent < 5:
        raise ValueError("The small loop of B lies too close to the taped end")
    if rounds["A"] <= pi * (d["bottle_width"] + 1):
        raise ValueError("The loop does not fit over the bottle")
    _bottle(4.0 - d["loop"] + 0.9 + radius, 0, d)
    birch = material("Pale birch wood", (0.9, 0.76, 0.55), (1, 12, 12), 0.01)
    box("Pale birch wood table", (16, 4, -1.5), (160, 100, 3), birch, 0.3)
    light((-50, -60, 90), (10, 0, 0), 60000, 60)
    light((70, -30, 70), (10, 0, 0), 26000, 50)
