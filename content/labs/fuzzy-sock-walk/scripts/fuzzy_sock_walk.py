"""Stand a child's feet on a lawn beside tall grass, with a fuzzy sock pulled over one shoe.

Purpose: Show the start of the walk and check that an adult sock passes over children's shoes.
Scope: Dimensions are in centimetres. The feet are cropped by the picture. The knit, the plants and the paper
    are simplified, and the number of seeds that catch needs a physical trial.
Usage: Run make model fuzzy-sock-walk or make render fuzzy-sock-walk from the repository root.
Outputs: Add two feet, one fuzzy sock, a mown lawn and tall seeding grass to the shared studio.
Failure: Raise ValueError if a sock cannot pass over a shoe, does not fit the paper or the grasses are too alike.
Used by: The shared Blender studio and the illustrated opening of this lab.
"""

from math import cos, pi, sin, sqrt, tau
from random import Random

import bpy
from mathutils import Vector
from studio import box, dimensions, material

# Rings of the side view: front or top point, back or bottom point, half width.
SOCK = [
    ((0.4, 25), (-8.4, 25), 4.5),
    ((0.6, 18), (-8.6, 18), 4.6),
    ((0.9, 12.5), (-8.8, 12.5), 4.5),
    ((2, 10), (-9.8, 7), 4.5),
    ((3.2, 9), (-10.7, 3), 4.5),
    ((4.4, 8.2), (-9.4, 0.1), 4.4),
    ((5.6, 7.6), (-4, 0), 4.4),
    ((7.2, 6.8), (2, 0), 4.7),
    ((9, 5.8), (6.5, 0), 4.8),
    ((10.6, 4.6), (9.4, 0.1), 4.2),
    ((11.7, 3.4), (11.2, 0.6), 2.7),
    ((12, 2.4), (11.9, 1.5), 0.8),
]


def _curve(points: list, steps: int) -> list:
    """Return a smooth line through all points."""
    padded = [Vector(p) for p in (points[0], *points, points[-1])]
    line = []
    for a, b, c, d in zip(padded, padded[1:], padded[2:], padded[3:]):
        for i in range(steps):
            t = i / steps
            line.append(
                0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t**2 + (3 * b - a - 3 * c + d) * t**3)
            )
    return [*line, padded[-1]]


def _mesh(name: str, points: list, faces: list, finishes: list, slots: list, *, smooth: bool) -> bpy.types.Object:
    """Link a mesh whose faces may use several materials."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.update()
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    for finish in finishes:
        mesh.materials.append(finish)
    mesh.polygons.foreach_set("material_index", slots)
    mesh.polygons.foreach_set("use_smooth", [smooth] * len(faces))
    return part


def _loft(name: str, place: tuple, rings: list, finishes: list, slot_of=lambda i, n: 0) -> bpy.types.Object:
    """Close a soft tube through rings, each given by two points of the side view and a half width."""
    x, y = place
    line = _curve([(*a, *b[:1]) for a, b, _ in rings], 6)
    rest = _curve([(b[1], w, 0) for _, b, w in rings], 6)
    n = 48
    points: list[tuple] = []
    faces: list[tuple] = []
    slots: list[int] = []
    for i, ((ax, az, bx), (bz, wide, _)) in enumerate(zip(line, rest, strict=True)):
        for j in range(n):
            up, across = cos(tau * j / n), sin(tau * j / n)
            px, pz = (ax + bx) / 2 + (ax - bx) / 2 * up, (az + bz) / 2 + (az - bz) / 2 * up
            points.append((x + px, y + wide * across, pz))
            if i:
                k = (j + 1) % n
                faces.append((i * n + j, i * n + k, (i - 1) * n + k, (i - 1) * n + j))
                slots.append(slot_of(i, len(line)))
    faces += [tuple(range(n)), tuple(range(len(points) - n, len(points)))[::-1]]
    slots += [slot_of(0, len(line)), slot_of(len(line) - 1, len(line))]
    return _mesh(name, points, faces, finishes, slots, smooth=True)


def _fuzz(part: bpy.types.Object, finishes: list, rng: Random) -> None:
    """Cover the sock with short loose hairs that point outwards."""
    points, faces, slots = [], [], []
    for face in part.data.polygons:
        if len(face.vertices) > 4:
            continue
        a, b, c, d = (part.data.vertices[i].co for i in face.vertices)
        for _ in range(max(1, round(face.area * 70))):
            u, v = rng.random(), rng.random()
            root = a * (1 - u) * (1 - v) + b * u * (1 - v) + c * u * v + d * (1 - u) * v
            lean = Vector([rng.uniform(-0.6, 0.6) for _ in range(3)])
            tip = root + (face.normal + lean).normalized() * rng.uniform(0.6, 1.2)
            if tip.z < 0:
                continue
            side = face.normal.cross(lean).normalized() * 0.035
            points += [root - side, root + side, tip]
            faces.append((len(points) - 3, len(points) - 2, len(points) - 1))
            slots.append(face.material_index)
    _mesh("Sock hairs", points, faces, finishes, slots, smooth=False)


def _leg(x: float, y: float, low: float) -> None:
    """Let a trouser leg rise out of the picture."""
    denim = material("Blue denim", (0.09, 0.22, 0.5), (9, 9, 9), 0.02)
    _loft(
        "Trouser leg",
        (x, y),
        [((0, z), (-8, z), 3.9 + 0.2 * (i % 2)) for i, z in enumerate((low, 34, 48, 64))],
        [denim],
    )


def _shoe(x: float, y: float) -> None:
    """Set a closed green shoe with a white sole on the lawn."""
    green = material("Green shoe fabric", (0.05, 0.42, 0.17), (14, 14, 14), 0.02)
    white = material("White sole rubber", (0.88, 0.9, 0.9), (5, 5, 5), 0.004)
    upper = [
        ((0.6, 10), (-8.6, 10), 4),
        ((2.4, 8), (-9.4, 6), 3.9),
        ((4, 6.9), (-9.7, 3.4), 3.8),
        ((5.4, 6.2), (-8, 1.4), 3.8),
        ((7, 5.5), (1, 1.2), 4),
        ((8.6, 4.5), (6, 1.2), 3.9),
        ((9.6, 3.2), (9, 1.4), 2.6),
        ((9.9, 2.4), (9.8, 1.8), 0.8),
    ]
    _loft("Shoe upper", (x, y), upper, [green, white], lambda i, n: int(i >= n - 15))
    n = 64
    edge = [(0.2 + 10.1 * cos(t), 4 * sin(t) * (0.9 + 0.1 * cos(t))) for t in (tau * j / n for j in range(n))]
    points = [(x + px, y + py, z) for z in (0, 1.7) for px, py in edge]
    faces: list[tuple] = [(j, (j + 1) % n, (j + 1) % n + n, j + n) for j in range(n)]
    faces += [tuple(range(n))[::-1], tuple(range(n, 2 * n))]
    _mesh("Shoe sole", points, faces, [white], [0] * len(faces), smooth=False)
    for px, pz in ((2.6, 7.75), (4, 6.8), (5.4, 6.05)):
        box("Shoelace", (x + px, y, pz), (0.6, 3.4, 0.35), white, 0.12)


def _blades(name: str, spots: list, height: float, spread: float, rng: Random) -> None:
    """Grow a bent blade in three sections at each spot."""
    points: list[tuple] = []
    faces: list[tuple] = []
    for x, y in spots:
        a, tall = rng.random() * tau, height * rng.uniform(0.6, 1)
        wide, bend = 0.12 + 0.004 * height, spread * rng.uniform(0.4, 1)
        for t in (0, 0.55, 0.85):
            cx, cy, half = x + bend * t * t * cos(a), y + bend * t * t * sin(a), wide * (1 - t * 0.6)
            points += [
                (cx - half * sin(a), cy + half * cos(a), tall * t),
                (cx + half * sin(a), cy - half * cos(a), tall * t),
            ]
        points.append((x + bend * cos(a), y + bend * sin(a), tall))
        k = len(points) - 7
        faces += [(k, k + 1, k + 3, k + 2), (k + 2, k + 3, k + 5, k + 4), (k + 4, k + 5, k + 6)]
    greens = [(0.17, 0.34, 0.046), (0.31, 0.43, 0.076), (0.064, 0.23, 0.032)]
    finishes = [material(f"{name} blades {i}", c, (3, 5, 5), 0.006, finish="plain") for i, c in enumerate(greens)]
    slots = [s for s in (rng.randrange(3) for _ in spots) for _ in range(3)]
    _mesh(name, points, faces, finishes, slots, smooth=False)


def _seed_heads(spots: list, height: float, rng: Random) -> float:
    """Raise thin stems with ripe grains along the top and return the lowest grain."""
    straw = [
        material(f"Ripe seed {i}", c, (6, 6, 6), 0.004) for i, c in enumerate(((0.62, 0.4, 0.13), (0.5, 0.29, 0.08)))
    ]
    stalk = material("Dry stem", (0.42, 0.42, 0.12), (4, 4, 4), 0.004)
    points: list[tuple] = []
    faces: list[tuple] = []
    slots: list[int] = []
    lowest = height
    for x, y in spots:
        a, tall, lean = rng.random() * tau, height * rng.uniform(0.75, 1), rng.uniform(1, 5)

        def at(t: float, *, x=x, y=y, a=a, tall=tall, lean=lean) -> tuple:
            """Return the point of the bent stem at the given share of its height."""
            return x + lean * t * t * cos(a), y + lean * t * t * sin(a), tall * t

        for low, high in ((0, 0.35), (0.35, 0.7), (0.7, 1)):
            (px, py, pz), (qx, qy, qz) = at(low), at(high)
            k = len(points)
            points += [(px - 0.1, py, pz), (px + 0.1, py, pz), (qx + 0.08, qy, qz), (qx - 0.08, qy, qz)]
            faces.append((k, k + 1, k + 2, k + 3))
            slots.append(2)
        for i in range(18):
            px, py, pz = at(0.8 + 0.2 * i / 17)
            lowest = min(lowest, pz)
            b = i * 2.4
            ux, uy, k = cos(b), sin(b), len(points)
            points += [(px, py, pz), (px + 0.55 * ux - 0.24 * uy, py + 0.55 * uy + 0.24 * ux, pz + 0.7)]
            points += [
                (px + 0.85 * ux, py + 0.85 * uy, pz + 1.7),
                (px + 0.55 * ux + 0.24 * uy, py + 0.55 * uy - 0.24 * ux, pz + 0.7),
            ]
            points.append((px + 0.2 * ux, py + 0.2 * uy, pz + 1.0))
            faces += [(k, k + 1, k + 2, k + 3), (k + 4, k + 2, k + 1), (k + 4, k + 3, k + 2)]
            slots += [i % 2] * 3
    _mesh("Seed heads", points, faces, [*straw, stalk], slots, smooth=False)
    return lowest


def _check(d: dict) -> None:
    """Compare the sock with every shoe, the paper and both grasses."""
    around = 2 * d["sock_width"] * d["sock_stretch"]
    for length, width, height in zip(d["shoe_lengths"], d["shoe_widths"], d["shoe_heights"], strict=True):
        if around <= 2 * (width + height):
            raise ValueError(f"The sock cannot pass around a shoe {width} cm wide")
        if d["sock_foot"] * d["sock_stretch"] < length + 3:
            raise ValueError(f"The sock does not cover a shoe {length} cm long")
    # Laid flat, the sock forms an L around its heel.
    across = d["sock_foot"] + d["sock_width"] / 2
    along = d["sock_leg"] + d["sock_heel_radius"] + d["sock_width"] / 2
    if along > d["paper"][0] or across > d["paper"][1]:
        raise ValueError(f"The flat sock {along:g} × {across:g} cm must lie on one sheet")
    if d["lawn_height"] >= min(d["shoe_heights"]) or d["meadow_height"] < 1.5 * 25:
        raise ValueError("The lawn must stay below the shoe and the tall grass must rise above the sock")
    print(
        f"Sock stretches to {around:g} cm around shoes up to {2 * (d['shoe_widths'][-1] + d['shoe_heights'][-1]):g} cm"
    )
    print(f"Flat sock {along:g} × {across:g} cm on paper {d['paper'][0]} × {d['paper'][1]} cm")


def assemble() -> None:
    """Check the fit, then set both feet at the border of the two grasses."""
    d = dimensions()
    _check(d)
    rng = Random(11)
    cream = material("Cream sock fabric", (0.86, 0.74, 0.52), (7, 7, 7), 0.05)
    coral = material("Coral sock fabric", (0.86, 0.2, 0.12), (7, 7, 7), 0.05)
    x, y = 2, -6
    sock = _loft("Fuzzy sock", (x, y), SOCK, [cream, coral], lambda i, n: int(i <= 4 or i >= n - 16))
    xs = [v.co.x for v in sock.data.vertices]
    ys = [v.co.y for v in sock.data.vertices]
    shown = d["shown_shoe"]
    if max(xs) - min(xs) <= d["shoe_lengths"][shown] or max(ys) - min(ys) <= d["shoe_widths"][shown]:
        raise ValueError("The shoe must fit inside the pulled-on sock")
    if min(v.co.z for v in sock.data.vertices) < -0.25:
        raise ValueError("The sock must rest on the ground")
    if max(xs) >= d["meadow_edge"]:
        raise ValueError("The foot must still stand on the lawn")
    _fuzz(sock, [cream, coral], rng)
    _leg(x, y, 23)
    _shoe(x - 27, y + 13)
    _leg(x - 27, y + 13, 9.2)

    box("Turf", (0, 95, -1), (260, 290, 2), material("Mown lawn", (0.089, 0.19, 0.026), (0.8, 0.8, 1), 0.3), 0)

    def border(depth: float) -> float:
        """Return the uneven edge of the tall grass at the given depth."""
        return d["meadow_edge"] + 2.5 + 2 * sin(depth / 7)

    def trodden(px: float, py: float) -> bool:
        """Keep blades out of both soles."""
        return any(abs(px - cx) < 11.8 and abs(py - cy) < 4.6 for cx, cy in ((x + 0.6, y), (x - 27, y + 13)))

    spots = [(rng.uniform(-52, 60), -30 + 235 * sqrt(rng.random()) * rng.random()) for _ in range(75000)]
    short = [(px, py) for px, py in spots if px < border(py) + 3 and not trodden(px, py)]
    _blades("Short lawn", [(px, py) for px, py in short if py > -9 or rng.random() < 0.8], d["lawn_height"], 1.6, rng)
    deep = [(rng.uniform(15, 64), rng.uniform(-34, 90)) for _ in range(7000)]
    _blades("Tall grass", [(px, py) for px, py in deep if px > border(py) + 2], 0.72 * d["meadow_height"], 9, rng)
    stems = [(rng.uniform(15, 60), rng.uniform(-30, 80)) for _ in range(330)]
    lowest = _seed_heads([(px, py) for px, py in stems if px > border(py) + 3], d["meadow_height"], rng)
    if lowest <= 2 * d["lawn_height"]:
        raise ValueError("The seeds must hang well above the lawn")

    bpy.ops.object.light_add(type="SUN", location=(-90, -110, 130))
    sun = bpy.context.object
    sun.rotation_euler = (-sun.location).to_track_quat("-Z", "Y").to_euler()
    sun.data.energy, sun.data.angle, sun.data.color = 3.8, pi / 60, (1, 0.92, 0.8)
