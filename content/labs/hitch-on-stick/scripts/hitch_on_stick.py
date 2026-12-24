"""Hang an apple in a sock on a cord over a stick that lies on two chairs.

Purpose: Check that one cord is long enough for all three windings and that the sock hangs clear of the floor.
Scope: Dimensions are nominal centimetres. The scene shows the cord put once over the stick, with the sock resting on
    the books before the test. The windings are checked by length and by the order of their crossings. The model has no
    friction, stiffness or weight, so it cannot say how many pegs hold the sock.
Usage: Run make model hitch-on-stick or make render hitch-on-stick from the repository root.
Outputs: Add two chairs, a stick, a cord, a sock, a pile of books, two pegs, a floor and lighting to the studio scene.
Failure: A short cord, a sock that touches the floor, a pile of the wrong height or a wrong crossing stops the model.
Used by: The builder that prepares the illustrated image for the hitch-on-stick lab.
"""

from itertools import pairwise
from math import cos, dist, isclose, pi, sin

import bpy
from playroom import floorboards
from studio import box, dimensions, light, material

#: Front passes of the clove hitch in the order in which the end is led: lower place, upper place and layer.
HITCH = {"load": (0.0, -1.6, 0), "crossing": (-2.1, 2.8, 1), "end": (3.1, 0.9, 0)}
#: Share of a full turn that touches the stick in each winding.
TURNS = {"A": 0.5, "B": 1.5, "C": 2.0}


def _crosses(first: str, second: str) -> bool:
    """Tell whether two front passes swap sides between the lower and the upper edge of the stick."""
    a, b = HITCH[first], HITCH[second]
    return (a[0] - b[0]) * (a[1] - b[1]) < 0


def _check(d: dict) -> None:
    """Compare the cord, the heights and the crossings with the printed instructions."""
    lap = pi * (d["stick"] + d["cord_width"])
    for name, turns in TURNS.items():
        # The hitch climbs over itself twice and runs at a slant, which takes about 3 cm more.
        free = d["cord"] - d["tie"] - d["hang"] - turns * lap - (3 if name == "C" else 0)
        print(f"{name}: {turns * lap:.1f} cm round the stick, {free:.1f} cm free end")
        if free < 14:
            raise ValueError(f"Winding {name} leaves no room for a hand and the pegs")
        if free > d["seat_height"] - 5:
            raise ValueError(f"The free end of winding {name} reaches the floor")
    clearance = d["seat_height"] - d["hang"] - d["sock_length"]
    print(f"Sock above the floor: {clearance:.1f} cm")
    if clearance < 7 or abs(clearance - d["books"]) > 1:
        raise ValueError("The pile of books does not carry the sock at the length of the cord")
    if not (_crosses("load", "crossing") and _crosses("end", "crossing")) or _crosses("load", "end"):
        raise ValueError("The passes do not form a clove hitch")
    if HITCH["crossing"][2] <= max(HITCH["load"][2], HITCH["end"][2]):
        raise ValueError("The slanting pass must lie over both ends")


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


def _rod(name: str, start: tuple, length: float, radius: float, finish) -> None:
    """Lay a round bar along x with its middle at the given point."""
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=96, radius=radius, depth=length, location=start, rotation=(0, pi / 2, 0)
    )
    part = bpy.context.object
    part.name = name
    part.data.materials.append(finish)
    for face in part.data.polygons:
        face.use_smooth = len(face.vertices) == 4


def _turned(name: str, center: tuple, profile: list, finish) -> None:
    """Turn a profile of radius and height into a closed soft body."""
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


def _sock(d: dict, y: float, base: float) -> None:
    """Close a sock round the apple, tie its neck and let the ribbed cuff flare above the knot."""
    knit = material("Coral sock knit", (0.9, 0.2, 0.13), (26, 26, 26), 0.05)
    cuff = material("Golden sock knit", (0.95, 0.6, 0.12), (26, 26, 26), 0.05)
    wide, tall = d["sock_width"] / 2, d["sock_length"]
    shape = [(0.0, 0.0), (0.45, 0.02), (0.78, 0.09), (0.96, 0.24), (1, 0.4), (0.93, 0.56), (0.72, 0.72), (0.45, 0.87)]
    body = [(r * wide, z * tall) for r, z in shape] + [(0.95, tall)]
    smooth = []
    for i, (a, b) in enumerate(pairwise(body)):
        before, after = body[max(i - 1, 0)], body[min(i + 2, len(body) - 1)]
        for k in range(8):
            t = k / 8
            smooth.append(
                tuple(
                    0.5 * (2 * q + (r - p) * t + (2 * p - 5 * q + 4 * r - s) * t**2 + (3 * q - p - 3 * r + s) * t**3)
                    for p, q, r, s in zip(before, a, b, after, strict=True)
                )
            )
    _turned("Sock body", (0, y, base), [(max(r, 0), z) for r, z in smooth] + [body[-1]], knit)
    _turned(
        "Sock cuff", (0, y, base + tall), [(0.95, 0), (1.5, 0.9), (2.4, 2.4), (2.5, 2.8), (2.2, 2.7), (0.8, 0.6)], cuff
    )


def _chair(side: int, d: dict, wood, pale) -> None:
    """Stand one plain wooden chair so that its seat ends at the gap."""
    top, near = d["seat_height"], d["seat_gap"] / 2
    middle = side * (near + 20)
    box("Wood seat", (middle, 6, top - 1.5), (40, 40, 3), wood, 0.5)
    for x in (near + 3, near + 37):
        box("Wood front leg", (side * x, -11, (top - 3) / 2), (4, 4, top - 3), wood, 0.3)
        box("Wood back leg", (side * x, 24, 34), (4, 3, 68), wood, 0.3)
    for z in (64, 53):
        box("Wood back rail", (middle, 24, z), (32, 1.6, 7), pale, 0.4)


def _peg(x: float, y: float, z: float, d: dict, wood, steel) -> None:
    """Clip one wooden peg to the cord with its handles pointing away from the sock."""
    long = d["peg_length"]
    for sign in (-1, 1):
        half = box("Beech wood peg half", (x + long / 2 - 0.6, y, z + sign * 0.34), (long, 0.95, 0.56), wood, 0.08)
        half.rotation_euler.y = -sign * 0.05
    bpy.ops.mesh.primitive_cylinder_add(radius=0.34, depth=1.05, location=(x + 2.4, y, z), rotation=(pi / 2, 0, 0))
    bpy.context.object.data.materials.append(steel)


def assemble() -> None:
    """Set up the first winding before the test, after checking all three."""
    d = dimensions()
    _check(d)
    wood = material("Beech wood", (0.72, 0.47, 0.25), (1, 12, 12), 0.01)
    pale = material("Pale birch wood", (0.85, 0.66, 0.43), (1, 12, 12), 0.01)
    handle = material("Light pine wood stick", (0.9, 0.7, 0.42), (0.4, 14, 14), 0.008)
    cord = material("Purple braided cord", (0.27, 0.12, 0.5), (14, 14, 14), 0.02)
    tape = material("Yellow masking tape", (0.95, 0.62, 0.14), (12, 12, 12), 0.004)
    steel = material("Steel spring", (0.6, 0.63, 0.66), (10, 10, 10), 0.004)
    page = material("Cream paper pages", (0.95, 0.9, 0.78), (1, 1, 40), 0.01)

    radius, axis = d["stick"] / 2, d["seat_height"] + d["stick"] / 2
    if d["stick_length"] < d["seat_gap"] + 40:
        raise ValueError("The stick needs 20 cm of support on each seat")
    for side in (-1, 1):
        _chair(side, d, wood, pale)
        box("Yellow tape", (side * 34, 0, axis + radius + 0.02), (4.4, 1.6, 0.05), tape, 0.02)
        for y in (-1, 1):
            strip = box("Yellow tape", (side * 34, y * 1.75, axis - 0.1), (4.4, 0.06, 2.95), tape, 0.02)
            strip.rotation_euler.x = y * 0.5
    _rod("Light pine wood stick", (0, 0, axis), d["stick_length"], radius, handle)

    reach = radius + d["cord_width"] / 2
    knot = d["books"] + d["sock_length"]
    shift = 5.0
    arc = [
        (shift * (0.1 + 0.8 * i / 48), -reach * cos(pi * i / 48), axis + reach * sin(pi * i / 48)) for i in range(49)
    ]
    path = [(0, -reach, knot), (0, -reach, axis - 3), *arc, (shift, reach, axis - 3)]
    used = sum(dist(a, b) for a, b in pairwise(path))
    end = axis - 3 - (d["cord"] - d["tie"] - used)
    path.append((shift, reach, end))
    if not isclose(sum(dist(a, b) for a, b in pairwise(path)), d["cord"] - d["tie"], abs_tol=0.01):
        raise ValueError("The drawn cord does not have the length in the supplies")
    if end < 5:
        raise ValueError("The taped end reaches the floor")
    print(f"Taped end: {end:.1f} cm above the floor")
    _tube("Purple braided cord", path, d["cord_width"] / 2, cord)
    _tube("Yellow tape on the cord", [(shift, reach, end - 0.1), (shift, reach, end + 1.6)], 0.32, tape)
    ring = [(1.05 * cos(a), -reach + 1.05 * sin(a), knot) for a in (2 * pi * i / 48 for i in range(49))]
    _tube("Purple cord round the neck", ring, d["cord_width"] / 2, cord)
    _tube("Purple cord knot", [(-0.6, -reach - 1.2, knot - 0.3), (0.6, -reach - 1.3, knot + 0.3)], 0.42, cord)

    _sock(d, -reach, d["books"])
    if d["peg_length"] + shift > d["seat_gap"] / 2:
        raise ValueError("The pegs touch a chair")
    for z in (39, 35):
        if z - 1 < knot + 3 or z + 1 > axis - radius:
            raise ValueError("A peg touches the sock or the stick")
        _peg(shift, reach, z, d, pale, steel)
    for z, x, finish in ((0, -0.5, (0.1, 0.32, 0.62)), (d["books"] / 2, 0.8, (0.05, 0.42, 0.38))):
        cover = material("Cloth book cover", finish, (20, 20, 20), 0.01)
        thick = d["books"] / 2
        for level in (z + 0.2, z + thick - 0.2):
            box("Book cover", (x, -reach, level), (19, 14, 0.4), cover, 0.1)
        box("Book spine", (x - 9.3, -reach, z + thick / 2), (0.4, 14, thick), cover, 0.1)
        box("Cream paper pages", (x + 0.1, -reach, z + thick / 2), (18.2, 13.2, thick - 0.8), page, 0.05)
    floorboards()
    light((-70, -90, 120), (0, 0, 30), 120000, 70)
    light((80, -60, 90), (0, 0, 30), 60000, 60)
