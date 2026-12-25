"""Assemble a toy car with a folded card sail that locks into a slotted turret on the roof.

Purpose: Check the mast step, the slits and the projected width of three sail positions on a single chassis.
Scope: Read centimetres from out/geometry.json and model the visible toy, platform, turret, straw and folded sail.
    The cardboard fan is hand-held behind the marked line and is omitted from the close vehicle view.
Usage: Run make model sail-car or make lab sail-car from the repository root.
Outputs: Add the car, its diagonal sail and a contrasting floor to the Blender opening scene. Report clearances
    and projected widths for all three variants.
Failure: Raise ValueError when the platform, turret, mast or sail cannot fit at the marked height or rotation.
Used by: tools/studio.py during local geometry checks and illustrated opening builds.
"""

from math import cos, pi, radians, sin

import bpy
from playroom import floorboards
from studio import box, dimensions, light, material


def _solid(name: str, vertices: list, faces: list, color, bevel: float = 0) -> bpy.types.Object:
    """Create one flat-faced part from its corners."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    part.data.materials.append(color)
    if bevel:
        edge = part.modifiers.new("Rounded edges", "BEVEL")
        edge.width, edge.segments = bevel, 4
    return part


def _disc(name: str, center: tuple, radius: float, depth: float, color, *, axle: bool = False) -> bpy.types.Object:
    """Add a round part standing upright or lying along the axle."""
    turn = (pi / 2, 0, 0) if axle else (0, 0, 0)
    bpy.ops.mesh.primitive_cylinder_add(radius=radius, depth=depth, location=center, rotation=turn, vertices=64)
    part = bpy.context.object
    part.name = name
    part.data.materials.append(color)
    return part


def _car(d: dict) -> float:
    """Build the toy car and return the height of its flat roof."""
    length, width, height = d["body"]
    base, radius, tread = d["ground_clearance"], d["wheel_diameter"] / 2, d["wheel_width"]
    red = material("Red toy shell", (0.72, 0.055, 0.035), (12, 12, 12), 0.003)
    tyre = material("Rubber", (0.035, 0.034, 0.042), (24, 24, 24), 0.008)
    hub = material("Pale wheel hub", (0.82, 0.84, 0.85), (12, 12, 12), 0.002)
    window = material("Pale blue window", (0.55, 0.76, 0.85), (12, 12, 12), 0.002, 0.2)
    lamp = material("Yellow lamp", (0.96, 0.62, 0.08), (12, 12, 12), 0.002)
    box("Toy body", (0, 0, base + height / 2), d["body"], red, 0.3)
    for x in (-d["axle_spacing"] / 2, d["axle_spacing"] / 2):
        for side in (-1, 1):
            y = side * (width + tread) / 2
            _disc("Toy wheel", (x, y, radius), radius, tread, tyre, axle=True)
            _disc("Wheel hub", (x, y + side * tread / 2, radius), 0.62, 0.1, hub, axle=True)
    for y in (-1.6, 1.6):
        box("Front lamp", (length / 2, y, base + height * 0.62), (0.1, 0.8, 0.5), lamp, 0.04)

    # The cabin narrows towards a flat roof.
    deck = base + height
    long, wide, tall = d["cabin"]
    flat, across = d["flat_roof"]
    roof = deck + tall
    low = [
        (-long / 2 + 0.2, -wide / 2),
        (long / 2 + 0.2, -wide / 2),
        (long / 2 + 0.2, wide / 2),
        (-long / 2 + 0.2, wide / 2),
    ]
    high = [(-flat / 2, -across / 2), (flat / 2, -across / 2), (flat / 2, across / 2), (-flat / 2, across / 2)]
    corners = [(x, y, deck) for x, y in low] + [(x, y, roof) for x, y in high]
    sides = [(i, (i + 1) % 4, (i + 1) % 4 + 4, i + 4) for i in range(4)]
    _solid("Flat cabin roof", corners, [(3, 2, 1, 0), (4, 5, 6, 7), *sides], red, 0.1)
    panes = [
        (0, ((0.1, 0.46), (0.54, 0.9))),
        (2, ((0.1, 0.46), (0.54, 0.9))),
        (1, ((0.14, 0.86),)),
        (3, ((0.14, 0.86),)),
    ]
    outward = [(0, -1), (1, 0), (0, 1), (-1, 0)]
    for side, spans in panes:
        a, b, c, e = (corners[i] for i in sides[side])
        for left, right in spans:
            pane = []
            for u, w in ((left, 0.2), (right, 0.2), (right, 0.82), (left, 0.82)):
                point = [(1 - w) * ((1 - u) * p + u * q) + w * ((1 - u) * s + u * r) for p, q, r, s in zip(a, b, c, e)]
                pane.append((point[0] + 0.03 * outward[side][0], point[1] + 0.03 * outward[side][1], point[2] + 0.01))
            _solid("Toy window", pane, [(0, 1, 2, 3)], window)
    return roof


def _strip(name: str, rows: list, color) -> bpy.types.Object:
    """Lay one piece of tape over rows of points that run across its width."""
    wide = len(rows[0])
    vertices = [point for row in rows for point in row]
    faces = [
        (i * wide + j, i * wide + j + 1, (i + 1) * wide + j + 1, (i + 1) * wide + j)
        for i in range(len(rows) - 1)
        for j in range(wide - 1)
    ]
    return _solid(name, vertices, faces, color)


def _turret(d: dict, roof: float) -> float:
    """Build the platform and the slotted tube and return the height of the slit bottoms."""
    length, width, gauge = d["platform"]
    diameter, height = d["turret"]
    radius, base = diameter / 2, roof + gauge
    card = material("Kraft cardboard platform", (0.62, 0.41, 0.22), (10, 10, 10), 0.006)
    kraft = material("Kraft cardboard tube", (0.5, 0.34, 0.2), (14, 14, 14), 0.004)
    tape = material("Yellow paper tape", (0.93, 0.68, 0.16), (24, 24, 24), 0.003)
    box("Platform", (0, 0, roof + gauge / 2), d["platform"], card, 0.03)

    # Six cuts from the rim: four a quarter turn apart and one pair halfway between them.
    count, wall = 144, 0.08
    cuts = {round(angle / 360 * count) for angle in (0, 90, 180, 270, 45, 225)}
    for i in range(count):
        top = base + height - (d["slit"] if i in cuts else 0)
        a, b = (2 * pi * (i + k) / count for k in (-0.5, 0.5))
        ring = [(r * cos(t), r * sin(t)) for r, t in ((radius, a), (radius, b), (radius - wall, b), (radius - wall, a))]
        corners = [(x, y, z) for z in (base, top) for x, y in ring]
        sides = [(k, (k + 1) % 4, (k + 1) % 4 + 4, k + 4) for k in range(4)]
        _solid("Tube wall", corners, [(3, 2, 1, 0), (4, 5, 6, 7), *sides], kraft)

    # Four short tapes join tube and platform, two long ones join platform and car.
    spread = [k * 0.045 for k in range(-6, 7)]
    for turn, reach in ((0, 0.75), (pi, 0.75), (pi / 2, width / 2 - radius), (-pi / 2, width / 2 - radius)):
        rows = [
            [((radius + out) * cos(turn + s), (radius + out) * sin(turn + s), z) for s in spread]
            for out, z in ((0.02, base + 1.8), (0.02, base + 0.02), (reach, base + 0.02))
        ]
        _strip("Tube tape", rows, tape)
    deck = d["ground_clearance"] + d["body"][2]
    for side in (-1, 1):
        path = [
            (length / 2 - 0.95, base + 0.03),
            (length / 2 + 0.02, base + 0.03),
            (4.9, deck + 0.02),
            (5.65, deck + 0.02),
        ]
        _strip("Platform tape", [[(side * x, y, z) for y in (-1, 1)] for x, z in path], tape)
    return base + height - d["slit"]


def _sail(d: dict, bottom: float) -> tuple:
    """Build the folded sheet round the straw and the emblem on its front."""
    width, gauge, height = d["sail"]
    paper = material("White paper sail", (0.93, 0.93, 0.9), (18, 18, 18), 0.002)
    pencil = material("Blue drawn emblem", (0.09, 0.36, 0.75), (18, 18, 18), 0.002)

    def face(y: float) -> float:
        """Return how far the sheet stands out over the straw at this distance from the middle."""
        return gauge / 2 + (d["mast_radius"] + 0.02) * 2.718 ** (-((y / 0.42) ** 4))

    columns = [-width / 2 + width * i / 240 for i in range(241)]
    corners = [(s * face(y), y, z) for y in columns for s, z in ((-1, 0), (1, 0), (1, height), (-1, height))]
    faces = [
        (4 * i + k, 4 * i + (k + 1) % 4, 4 * i + 4 + (k + 1) % 4, 4 * i + 4 + k) for i in range(240) for k in range(4)
    ]
    sheet = _solid("Sail", corners, [(0, 1, 2, 3), (963, 962, 961, 960), *faces], paper)

    # Narrow upright strips let the emblem follow the bulge over the straw.
    star = [((3.2 if i % 2 == 0 else 1.45), i * pi / 5) for i in range(10)]
    outline = [(r * sin(a), height / 2 + r * cos(a)) for r, a in star]
    points: list[tuple] = []
    quads: list[tuple] = []
    pitch = 0.02
    for i in range(int(6.4 / pitch)):
        y = -3.2 + (i + 0.5) * pitch
        hits = sorted(
            p[1] + (y - p[0]) * (q[1] - p[1]) / (q[0] - p[0])
            for p, q in zip(outline, outline[1:] + outline[:1])
            if min(p[0], q[0]) <= y < max(p[0], q[0])
        )
        for low, high in zip(hits[::2], hits[1::2]):
            first = len(points)
            for edge, z in ((-1, low), (1, low), (1, high), (-1, high)):
                at = y + edge * pitch / 2
                points.append((-face(at) - 0.01, at, z))
            quads.append((first, first + 1, first + 2, first + 3))
    emblem = _solid("Drawn star", points, quads, pencil)
    for part in (sheet, emblem):
        part.location.z = bottom
    return sheet, emblem


def assemble() -> None:
    """Check the sail in every pair of slits before parking it diagonally."""
    d = dimensions()
    mast_height, mast_radius = d["mast_height"], d["mast_radius"]
    sail_width, _, sail_height = d["sail"]
    roof = _car(d)
    straw = material("Cream paper straw", (0.98, 0.9, 0.66), (12, 12, 12), 0.002)
    length, width, gauge = d["platform"]
    diameter, height = d["turret"]
    if width > d["body"][1] or length > d["body"][0] or diameter > width or min(d["flat_roof"]) >= width:
        raise ValueError("Keep the platform inside the body and the turret on the platform")
    if not mast_radius < d["platform_hole"] / 2 < 2 * mast_radius:
        raise ValueError("Pass the mast through the platform without a loose hole")
    seat = _turret(d, roof)
    _disc("Paper straw", (0, 0, roof + mast_height / 2), mast_radius, mast_height, straw)

    # The mast stands on the roof, the sail hangs in the slits just above their ends.
    bottom = roof + mast_height - sail_height
    gap, grip = bottom - seat, seat + d["slit"] - bottom
    if not 0 <= gap <= 0.2 or grip < 0.7:
        raise ValueError("Stand the mast on the roof with the sail well inside both slits")
    print(f"Mast through {gauge:.2f} cm of card, sail {gap:.2f} cm above the slit ends and {grip:.2f} cm inside them")
    parts = _sail(d, bottom)
    sail, last = parts[0], float("inf")
    for angle in d["sail_turns"]:
        turn = radians(angle)
        for part in parts:
            part.rotation_euler.z = turn
        bpy.context.view_layer.update()
        vertices = [sail.matrix_world @ vertex.co for vertex in sail.data.vertices]
        across = max(v.y for v in vertices) - min(v.y for v in vertices)
        if not sail_width * cos(turn) <= across < last:
            raise ValueError("Each marked turn needs to narrow the sail seen from the fan")
        last = across
        print(f"Turn {angle} degrees: frontal width {across:.2f} cm")
    for part in parts:
        part.rotation_euler.z = radians(45)
    print(f"Turret in the air: {diameter:.2f} x {height:.2f} cm at every turn")

    floorboards(cool=True)
    light((-20, -23, 35), (0, 0, 3), 6500, 18)
    light((-38, -34, 26), (0, 0, 9), 5200, 16)
    light((15, 20, 20), (0, 0, 5), 3300, 17)
