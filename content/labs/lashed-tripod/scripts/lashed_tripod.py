"""Stand three lashed sticks on a floor with a sock of potatoes hanging from the lashing.

Purpose: Check that one cord is long enough for every number of turns and that the stand, book and sock fit together.
Scope: Dimensions are nominal centimetres. The scene shows the last setting with the back foot still at the tape. The
    cord is woven over and under round the leaning sticks. The model has no friction, stiffness or weight, so it cannot
    say how far a leg slides.
Usage: Run make model lashed-tripod or make render lashed-tripod from the repository root.
Outputs: Add three sticks, two cords, a sock, a book, a strip of tape, a floor and lighting to the shared studio scene.
Failure: A short cord, a wrong weave, sticks that cut into each other or a sock on the floor stops the model.
Used by: The builder that prepares the illustrated image for the lashed-tripod lab.
"""

from itertools import pairwise
from math import acos, atan2, cos, dist, pi, sin, sqrt

import bpy
from mathutils import Vector
from playroom import floorboards
from studio import box, dimensions, light, material

#: Sticks in the order in which one turn passes them, with the sense of the bend: over, under, over, and back over.
WEAVE = ((0, 1), (1, -1), (2, 1), (1, -1))
#: Half the distance between the outer sticks at the lashing.
HALF = 2.2


class Stand:
    """Positions of the three sticks for a given distance between the front and the back feet."""

    def __init__(self, d: dict, turns: int) -> None:
        """Lean the sticks so that they meet in the middle of the lashing."""
        self.radius, self.width, self.turns, self.pitch = d["stick"] / 2, d["cord_width"], turns, d["pitch"]
        self.up = d["above"] + turns * d["pitch"] / 2
        self.down = d["stick_length"] - self.up
        self.side = d["front_feet"] / 2
        extra = (self.side - HALF) ** 2 / d["spread"]
        self.back, self.front = (d["spread"] + extra) / 2, (d["spread"] - extra) / 2
        self.height = sqrt(self.down**2 - self.back**2)

    def axis(self, stick: int, z: float) -> Vector:
        """Return the middle of a stick at the given height; the back leg is number 1."""
        t = (self.height - z) / self.height
        y = self.back * t if stick == 1 else -self.front * t
        return Vector(((stick - 1) * (HALF + (self.side - HALF) * t), y, z))

    def rise(self, along: float) -> float:
        """Turn a distance along the sticks from the middle of the lashing into a height."""
        return self.height * (1 + along / self.down)

    def cord(self) -> list:
        """Weave the cord round the sticks from the top down."""
        reach, points = self.radius + self.width / 2 + 0.05, []

        def leave(a: Vector, b: Vector, sense: int) -> float:
            return atan2(b.y - a.y, b.x - a.x) - sense * acos(min(1, 2 * reach / (b.xy - a.xy).length))

        for j in range(4 * self.turns):
            z = self.rise((self.turns / 2 - (j + 0.5) / 4) * self.pitch)
            stick, sense = WEAVE[j % 4]
            here = self.axis(stick, z)
            start = leave(self.axis(WEAVE[(j - 1) % 4][0], z), here, -sense) + pi
            sweep = (sense * (leave(here, self.axis(WEAVE[(j + 1) % 4][0], z), sense) - start)) % (2 * pi)
            for m in range(17):
                angle = start + sense * sweep * m / 16
                low = self.rise((self.turns / 2 - (j + m / 16) / 4) * self.pitch)
                points.append(Vector((here.x + reach * cos(angle), here.y + reach * sin(angle), low)))
        return points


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
    bpy.context.collection.objects.link(bpy.data.objects.new(name, curve))
    curve.materials.append(finish)


def _smooth(corners: list, steps: int = 14) -> list:
    """Run a soft curve through the given corners."""
    ends, points = [corners[0], *corners, corners[-1]], []
    for p, q, r, s in zip(ends, ends[1:], ends[2:], ends[3:]):
        p, q, r, s = (Vector(v) for v in (p, q, r, s))
        for k in range(steps):
            t = k / steps
            points.append(
                0.5 * (2 * q + (r - p) * t + (2 * p - 5 * q + 4 * r - s) * t**2 + (3 * q - p - 3 * r + s) * t**3)
            )
    return [*points, Vector(corners[-1])]


def _length(points: list) -> float:
    """Add up the straight pieces of a path."""
    return sum(dist(a, b) for a, b in pairwise(points))


def _stick(stand: Stand, number: int, d: dict, finish) -> None:
    """Stand one round stick with softly rounded ends on its foot."""
    foot, top = stand.axis(number, 0), stand.axis(number, stand.rise(stand.up))
    if abs((top - foot).length - d["stick_length"]) > 0.01:
        raise ValueError("A stick does not have the length in the supplies")
    lean = (top - foot).normalized()
    middle = (foot + top) / 2 + Vector((0, 0, stand.radius * sqrt(1 - lean.z**2)))
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=stand.radius, depth=d["stick_length"], location=middle)
    part = bpy.context.object
    part.name = "Pine wood stick"
    part.rotation_euler = lean.to_track_quat("Z", "Y").to_euler()
    part.data.materials.append(finish)
    bevel = part.modifiers.new("Blunt ends", "BEVEL")
    bevel.width, bevel.segments, bevel.limit_method = 0.18, 4, "ANGLE"
    for face in part.data.polygons:
        face.use_smooth = len(face.vertices) == 4


def _turned(name: str, center: tuple, profile: list, finish) -> None:
    """Turn a profile of radius and height into a soft body."""
    n = 72
    vertices = [
        (center[0] + r * cos(2 * pi * i / n), center[1] + r * sin(2 * pi * i / n), center[2] + z)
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


def _check(d: dict) -> None:
    """Compare all settings with the cord, the sticks and the printed instructions."""
    for turns in d["turns"]:
        stand = Stand(d, turns)
        woven = _length(stand.cord())
        free = d["cord"] - d["short_end"] - woven
        print(f"{turns} turns: {woven:.1f} cm woven, {free:.1f} cm long end left, lashing {stand.height:.1f} cm high")
        if free < 25:
            raise ValueError(f"{turns} turns leave too little cord for a bow")
        for along in (stand.up, 0, -stand.up):
            axes = [stand.axis(i, stand.rise(along)) for i in range(3)]
            if min(dist(axes[a], axes[b]) for a, b in ((0, 1), (1, 2), (0, 2))) < d["stick"]:
                raise ValueError("Two sticks cut into each other near the lashing")
        for i in range(2 * turns):
            z = stand.rise((turns / 2 - (i + 0.5) / 2) * d["pitch"])
            row = min(stand.cord(), key=lambda p: abs(p.z - z) + 9 * (abs(p.x) > 0.3))
            if (row.y > stand.axis(1, row.z).y) != (i % 2 == 0):
                raise ValueError("The cord must pass behind the middle stick there and in front of it on the way back")
    # Winding between two sticks goes round the lashing, which is 2 cm high and about 2.5 cm deep.
    gaps = 2 * 2 * 2 * (d["turns"][0] * d["pitch"] + 0.5 + 2.5 + 0.5)
    spare = d["cord"] - d["short_end"] - _length(Stand(d, d["turns"][0]).cord()) - gaps
    print(f"Four windings between the sticks take {gaps:.0f} cm and leave {spare:.1f} cm")
    if spare < 25:
        raise ValueError("The cord is too short for the challenge")


def assemble() -> None:
    """Stand up the six-turn tripod before the test, after checking all settings."""
    d = dimensions()
    _check(d)
    pine = material("Pine wood stick", (0.5, 0.27, 0.11), (14, 14, 0.5), 0.01)
    purple = material("Purple braided cord", (0.27, 0.12, 0.5), (14, 14, 14), 0.02)
    teal = material("Teal braided cord", (0.03, 0.4, 0.35), (14, 14, 14), 0.02)
    tape = material("Yellow masking tape", (0.95, 0.62, 0.14), (12, 12, 12), 0.004)
    knit = material("Coral sock knit", (0.9, 0.2, 0.13), (26, 26, 26), 0.05)
    gold = material("Golden sock knit", (0.95, 0.6, 0.12), (26, 26, 26), 0.05)
    page = material("Cream paper pages", (0.95, 0.9, 0.78), (1, 1, 40), 0.01)
    cover = material("Blue cloth book cover", (0.1, 0.32, 0.62), (20, 20, 20), 0.01)

    stand = Stand(d, d["turns"][-1])
    for number in range(3):
        _stick(stand, number, d, pine)
    thin = d["cord_width"] / 2
    woven = stand.cord()
    _tube("Purple cord turns", woven, thin, purple)
    # The two ends meet in a bow in front of the first stick, just below the turns.
    last = woven[-1]
    axis = stand.axis(0, last.z - 1.2)
    knot = Vector((axis.x - 0.1, axis.y - stand.radius - 0.75, axis.z))
    side = Vector((-0.95, -0.3, 0)).normalized()
    _tube("Purple cord to the bow", _smooth([last, last + Vector((-0.5, -0.9, -0.3)), knot]), thin, purple)
    start = woven[0]
    tail = [start, start + Vector((-0.5, -0.5, 0.05))]
    for z in (0.75, 0.5, 0.25):
        spot = stand.axis(0, knot.z + (start.z - knot.z) * z)
        tail.append(Vector((spot.x + 0.35, spot.y - stand.radius - 0.72, spot.z)))
    _tube("Purple cord short end", _smooth([*tail, knot]), thin, purple)
    for sign in (-1, 1):
        out = side * -sign
        loop = [
            knot,
            knot + out * 1.7 + Vector((0, -0.4, 0.8)),
            knot + out * 3 + Vector((0, -0.5, 0)),
            knot + out * 1.8 + Vector((0, -0.4, -0.8)),
            knot,
        ]
        _tube("Purple cord bow", _smooth(loop), thin, purple)
        end = [knot, knot + out * 0.8 + Vector((0, -0.4, -1.8)), knot + out * 1.3 + Vector((0, -0.4, -5))]
        _tube("Purple cord end", _smooth(end), thin, purple)
        _tube("Yellow tape on the cord", [end[-1] + Vector((-out.x * 0.05, 0, 0.6)), end[-1]], thin + 0.06, tape)
    _tube("Purple cord knot", [knot - side * 0.35, knot + side * 0.35], 0.42, purple)

    # The loop of the sock sits on the turns behind the middle stick and hangs down in front of the lashing.
    top = stand.rise(stand.turns / 2 + 0.3)
    rest = stand.axis(1, top)
    neck = top - d["hang"]
    depth = min(p.y for p in woven) - 0.35
    base = neck - d["sock_length"]
    print(f"Sock above the floor: {base:.1f} cm")
    if not 4 < base < 12:
        raise ValueError("The sock must hang clear of the floor and within reach of a palm")
    if stand.front < abs(depth) + d["sock_width"] / 2:
        raise ValueError("The sock hangs outside the feet")
    wrap = stand.radius + thin + 0.05
    behind = [(rest.x + wrap * cos(a), rest.y + 1.15 * wrap * sin(a), top) for a in (pi * k / 12 for k in range(13))]
    path = _smooth(
        [(0.5, depth, neck), (1, depth, neck + 4), (1.05, depth, top - 1.6), *behind]
        + [(-1.05, depth, top - 1.6), (-1, depth, neck + 4), (-0.5, depth, neck)],
        6,
    )
    needed = _length(path) + 2 * pi * 0.95
    print(f"Loop: {needed:.1f} cm without its knots")
    if needed + 6 > d["loop_cord"]:
        raise ValueError("The shorter cord does not reach round the sock and the stick")
    _tube("Teal cord loop", path, thin, teal)
    ring = [(1.05 * cos(a), depth + 1.05 * sin(a), neck) for a in (2 * pi * i / 48 for i in range(49))]
    _tube("Teal cord round the sock", ring, thin, teal)
    wide, tall = d["sock_width"] / 2, d["sock_length"]
    shape = [(0, 0), (0.45, 0.02), (0.78, 0.09), (0.96, 0.24), (1, 0.4), (0.93, 0.56), (0.72, 0.72), (0.45, 0.87)]
    body = _smooth([(r * wide, z * tall, 0) for r, z in shape] + [(0.95, tall, 0)], 8)
    _turned("Sock body", (0, depth, base), [(max(p.x, 0), p.y) for p in body], knit)
    _turned(
        "Sock cuff", (0, depth, neck), [(0.95, 0), (1.5, 0.9), (2.4, 2.4), (2.5, 2.8), (2.2, 2.7), (0.8, 0.6)], gold
    )

    wall = -stand.front - stand.radius * 1.1
    if d["book"] < d["front_feet"] + d["stick"]:
        raise ValueError("The book is too short for both front feet")
    thick, across = d["book_thickness"], 18
    for z in (0.2, thick - 0.2):
        box("Book cover", (0, wall - across / 2, z), (d["book"], across, 0.4), cover, 0.1)
    box("Book spine", (0, wall - 0.2, thick / 2), (d["book"], 0.4, thick), cover, 0.1)
    box(
        "Cream paper pages",
        (0, wall - across / 2 - 0.1, thick / 2),
        (d["book"] - 1, across - 0.6, thick - 0.8),
        page,
        0.05,
    )
    edge = stand.back - stand.radius * 1.1
    print(f"From the book to the tape edge: {edge - wall:.1f} cm")
    if abs(edge - wall - d["spread"]) > 0.2:
        raise ValueError("The tape does not lie at the printed distance")
    box("Yellow tape", (0, edge - 1.5, 0.03), (14, 3, 0.05), tape, 0.02)
    floorboards()
    light((60, -60, 80), (0, 0, 15), 60000, 50)
    light((70, 60, 60), (0, 0, 15), 30000, 45)
