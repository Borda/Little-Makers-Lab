"""Build one flat lace wound in a circle round a tin and one in a figure eight round two tins.

Purpose: Show both windings with the same lace and the same number of loops, and count the twists they leave.
Scope: Dimensions are nominal centimetres. The lace stands on its edge and climbs the straight wall of the tin. The
    model checks lengths, clearances and the signed crossings that turn into twists. It has no friction or stiffness.
Usage: Run make model rope-coiling or make render rope-coiling from the repository root.
Outputs: Add two laces, three tins, two pieces of tape, a floor and lighting to the shared studio scene.
Failure: A lace that is too short, touches a tin or gives an unexpected number of twists stops the model.
Used by: The builder that prepares the illustrated image for the rope-coiling lab.
"""

from itertools import pairwise
from math import asin, cos, dist, isclose, pi, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material

STEP = 0.2


def _arc(center: float, radius: float, start: float, stop: float) -> list:
    """Sample one loop round a tin at sub-millimetre chord error."""
    angles = [start + (stop - start) * i / 120 for i in range(121)]
    return [(center + radius * cos(a), radius * sin(a)) for a in angles]


def _circle(center: float, radius: float, d: dict) -> list:
    """Return the taped start and the turns round one tin."""
    points = [(center - d["can_radius"] - d["start"], -radius)]
    for _ in range(d["turns"]):
        points += _arc(center, radius, -pi / 2, 3 * pi / 2)
    return points


def _eight(center: float, radius: float, d: dict) -> list:
    """Return the taped start and the figure eights round two tins."""
    middle = d["can_radius"] + d["gap"] / 2
    lean = asin(radius / middle)
    points = [(center - d["can_radius"] - d["start"], -radius), *_arc(center, radius, -pi / 2, lean - pi / 2)]
    for lap in range(d["eights"]):
        stop = 3 * pi / 2 + (lean if lap < d["eights"] - 1 else 0)
        points += _arc(center + 2 * middle, radius, pi / 2 + lean, -pi / 2 - lean)
        points += _arc(center, radius, pi / 2 - lean, stop)
    return points


def _twists(points: list) -> int:
    """Add the signed crossings of the wound part seen from above, where the later strand lies on top.

    Growing each loop by a hair separates strands that lie exactly above each other.
    """
    total = 0
    for i, (a, b) in enumerate(pairwise(points)):
        for c, e in list(pairwise(points))[i + 2 :]:
            u, v, w = Vector(b) - Vector(a), Vector(e) - Vector(c), Vector(c) - Vector(a)
            turn = u.cross(v)
            if abs(turn) > 1e-12 and 0 <= w.cross(v) / turn < 1 and 0 <= w.cross(u) / turn < 1:
                total += 1 if turn > 0 else -1
    return total


def _route(name: str, wound: list, pitch: float, bend: tuple, d: dict) -> list:
    """Lift the winding turn by turn and lay the free end in front of the tins until the lace is used up."""
    points = [Vector(wound[0])]
    for a, b in pairwise(wound):
        run = Vector(b) - Vector(a)
        count = max(1, int(run.length / STEP))
        points += [Vector(a) + run * (i / count) for i in range(1, count + 1)]
    tail = d["can_radius"] + d["start"]
    gone, path = 0.0, [Vector((*points[0], 0.0))]
    for a, b in pairwise(points):
        gone += (b - a).length
        path.append(Vector((*b, pitch * max(0.0, gone - tail))))
    top, used = path[-1].z, gone
    if used + 25 > d["length"]:
        raise ValueError(f"{name} leaves less than 25 cm of lace to pull")
    straight, radius, left = bend
    while used < d["length"]:
        free = used - gone
        heading = -min(pi, max(0.0, free - straight) / radius)
        heading += min(pi, max(0.0, free - straight - pi * radius - left) / 2.4)
        here = path[-1]
        path.append(Vector((here.x + STEP * cos(heading), here.y + STEP * sin(heading), top * max(0.0, 1 - free / 10))))
        used += STEP
    print(f"{name}: {gone:.1f} cm from the tape to the last turn, {used - gone:.1f} cm free end")
    return path


def _lace(name: str, path: list, d: dict, finish) -> None:
    """Sweep a flat strip that lies flat under the tape and stands on its edge round the tins."""
    half = d["lace_width"] / 2
    vertices, gone = [], 0.0
    for i, point in enumerate(path):
        ahead = path[min(i + 1, len(path) - 1)] - path[max(i - 1, 0)]
        side = Vector((-ahead.y, ahead.x, 0)).normalized()
        gone += (point - path[i - 1]).length if i else 0
        rise = min(1.0, gone / 6) * pi / 2
        across = side * cos(rise) * half + Vector((0, 0, half * sin(rise)))
        center = point + Vector((0, 0, d["lace_thickness"] / 2 + half * sin(rise)))
        vertices += [center - across, center + across]
    faces = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(path) - 1)]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = True
    lace = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(lace)
    thick = lace.modifiers.new("Thickness", "SOLIDIFY")
    thick.thickness = d["lace_thickness"]
    thick.offset = 0


def _can(x: float, d: dict, steel, label) -> None:
    """Stand one closed tin with a paper label and raised rims on the floor."""
    radius, height = d["can_radius"], d["can_height"]
    for name, r, z, tall, finish in (
        ("Tin body", radius - 0.06, height / 2, height - 0.3, steel),
        ("Paper label", radius - 0.02, height / 2, height - 1.4, label),
    ):
        bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=r, depth=tall, location=(x, 0, z))
        part = bpy.context.object
        part.name = name
        part.data.materials.append(finish)
        for face in part.data.polygons:
            face.use_smooth = len(face.vertices) == 4
    for r, z in ((radius - 0.13, 0.13), (radius - 0.13, height - 0.13), (radius - 1.1, height - 0.18)):
        bpy.ops.mesh.primitive_torus_add(
            major_radius=r, minor_radius=0.13, major_segments=96, minor_segments=16, location=(x, 0, z)
        )
        bpy.context.object.data.materials.append(steel)
        for face in bpy.context.object.data.polygons:
            face.use_smooth = True


def assemble() -> None:
    """Place both windings on the floor and check loops, clearances, lace length and twists."""
    d = dimensions()
    lace = material("Orange woven fabric lace", (0.86, 0.30, 0.06), (18, 18, 18), 0.006)
    steel = material("Brushed steel tin", (0.62, 0.66, 0.68), (6, 6, 40), 0.004)
    label = material("Soft sage paper label", (0.36, 0.60, 0.46), (15, 15, 15), 0.006)
    tape = material("Yellow masking tape", (0.95, 0.62, 0.14), (12, 12, 12), 0.004)
    floor = material("Pale wood floor", (0.74, 0.62, 0.47), (9, 1, 9), 0.006)
    radius = d["can_radius"] + 0.12
    middle = d["can_radius"] + d["gap"] / 2
    left, right = -14.6, 7.0
    if not isclose(d["turns"], 2 * d["eights"]):
        raise ValueError("Both windings need the same number of loops")

    lap = 2 * pi * radius
    circle = _route("Circle", _circle(left, radius, d), 1.06 * d["lace_width"] / lap, (1, 4.5, 9), d)
    lean = asin(radius / middle)
    lap = 2 * radius * (pi + 2 * lean) + 4 * middle * cos(lean)
    # The two diagonals of one eight cross half a lap apart, so half a lap must rise by the width of the lace.
    eight = _route("Figure eight", _eight(right, radius, d), 2.12 * d["lace_width"] / lap, (4, 6, 99), d)
    for name, path, centers in (("Circle", circle, (left,)), ("Figure eight", eight, (right, right + 2 * middle))):
        gap = min(dist(p.xy, (x, 0)) for p in path for x in centers) - d["can_radius"] - d["lace_thickness"] / 2
        if gap <= 0 or max(p.z for p in path) + d["lace_width"] > d["can_height"]:
            raise ValueError(f"{name} touches a tin or climbs over its rim")
        print(f"{name}: {gap:.3f} cm between lace and tin, top of the coil {max(p.z for p in path) + 0.8:.1f} cm")
        _lace(f"{name} lace", path, d, lace)
        box("Tape", (path[0].x - 0.2, path[0].y, 0.12), (1.6, 2.4, 0.05), tape, 0.02)

    grown = [(x * (1 + 1e-5 * i), y * (1 + 1e-5 * i)) for i, (x, y) in enumerate(_circle(0, radius, d))]
    counts = (_twists([*grown, (40, -9)]), _twists([*_nested(radius, d), (40, -9)]))
    if (abs(counts[0]), counts[1]) != (d["turns"], 0):
        raise ValueError(f"Unexpected twists after pulling straight: {counts}")
    print(f"Full twists after pulling straight: circle {abs(counts[0])}, figure eight {abs(counts[1])}")

    for x in (left, right, right + 2 * middle):
        _can(x, d, steel, label)
    box("Floor", (0, 0, -0.9), (170, 120, 1.8), floor, 0.1)
    light((-22, -16, 34), (0, -3, 3), 17000, 22)
    light((26, 8, 28), (0, -3, 3), 9000, 20)


def _nested(radius: float, d: dict) -> list:
    """Return the figure eight with a hair of extra room in each lap, so no two strands coincide from above."""
    middle = d["can_radius"] + d["gap"] / 2
    inner = radius - 0.05
    points = [(-middle - 20, -inner), *_arc(-middle, inner, -pi / 2, asin(inner / middle) - pi / 2)]
    for lap in range(d["eights"]):
        r = radius + 0.05 * lap
        lean = asin(r / middle)
        points += _arc(middle, r, pi / 2 + lean, -pi / 2 - lean)
        points += _arc(-middle, r, pi / 2 - lean, 3 * pi / 2 + (lean if lap < d["eights"] - 1 else 0))
    return points
