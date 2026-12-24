"""Build the sketch map, ruler and thread used to measure winding routes.

Purpose: Check the distance traced by thread on each route and give the illustrator a realistic tabletop view.
Scope: Record centimetres and corresponding ground lengths at the chosen plan scale. Each bend is a
    half circle divided into short segments, and all three routes share their endpoints.
Usage: Run make model trail-bends or make render trail-bends at the repository root.
Outputs: Populate the shared Blender studio with a sheet, three traced paths, ruler and thread with its spare end.
Failure: Insufficient thread or ruler, misplaced points or incorrect lengths stop the build.
Used by: The workspace model and PDF builders. Physical measurements can vary with string placement.
"""

from itertools import pairwise
from math import cos, dist, isclose, pi, sin

import bpy
from studio import box, dimensions, light, material


def _route(gap, radii):
    """Follow the half circles from the left dot, or the straight line when there is no bend."""
    x = -gap / 2
    points = [(x, 0.0)]
    for bend in radii:
        r = abs(bend)
        points += [(x + r - r * cos(pi * i / 48), bend * sin(pi * i / 48)) for i in range(1, 48)]
        x += 2 * r
        points.append((x, 0.0))
    return points if radii else [(x, 0.0), (gap / 2, 0.0)]


def _tail(gap, shape, spare):
    """Lay the unused end of the thread to the right of the finish dot."""
    turn, straight = shape
    x = gap / 2
    points = [(x + turn - turn * cos(pi * i / 48), -turn * sin(pi * i / 48)) for i in range(1, 25)]
    x += turn + straight
    points += [(x + turn * sin(pi * i / 48), -turn * cos(pi * i / 48)) for i in range(25)]
    rest = spare - pi * turn - straight
    if rest < 0:
        raise ValueError("The spare thread is shorter than its drawn turns")
    return [*points, (x + turn, rest)]


def _trace(name, points, base, radius, ink):
    """Make a visible round-section trace with its centreline through the supplied points."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 4
    curve.use_fill_caps = True
    path = curve.splines.new("POLY")
    path.points.add(len(points) - 1)
    for vertex, (x, y) in zip(path.points, points, strict=True):
        vertex.co = (x, y, base, 1)
    obj = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(obj)
    curve.materials.append(ink)
    return obj


def _disc(name, at, radius, depth, finish):
    """Model a paper endpoint mark."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=radius, depth=depth, location=at)
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(finish)


def assemble() -> None:
    """Place the sketch and verify the three paths against the ruler and available thread."""
    d = dimensions()
    paper = material("Cream drawing paper", (0.95, 0.86, 0.62), (20, 20, 20), 0.006)
    wood = material("Beech ruler", (0.72, 0.46, 0.22), (2, 15, 15), 0.014)
    ink_dot = material("Dark ink", (0.01, 0.03, 0.06), (15, 15, 15), 0.005)
    graphite = material("Graphite line", (0.04, 0.06, 0.09), (15, 15, 15), 0.005)
    orange = material("Orange cotton thread", (0.80, 0.11, 0.01), (36, 36, 36), 0.018)
    surface = material("Pale blue desk", (0.10, 0.27, 0.38), (8, 8, 8), 0.014)
    origin_x, origin_y = d["sheet_center"]
    width, length, base = d["sheet"]
    ruler_width, _, ruler_height = d["ruler"]
    box("Sketch paper", (origin_x, origin_y, base / 2), d["sheet"], paper, 0)
    box("30 cm ruler", (origin_x, -7.5, base + ruler_height / 2), d["ruler"], wood, 0.055)
    for mark in range(int(ruler_width) + 1):
        tick_length = 1.10 if mark % 5 == 0 else 0.65
        x = origin_x - ruler_width / 2 + mark
        box("Ruler tick", (x, -6.60 - tick_length / 2, base + ruler_height), (0.08, tick_length, 0.005), ink_dot, 0)

    radius = d["thread_diameter"] / 2
    measured = []
    endpoints = []
    for index, (radii, target, ink) in enumerate(
        zip(d["bends"], d["route_lengths"], (graphite, orange, graphite), strict=True)
    ):
        points = [(origin_x + x, origin_y + y) for x, y in _route(d["endpoint_gap"], radii)]
        strand = _trace("Route thread", points, base + radius, radius, ink)
        control = [tuple(point.co[:3]) for point in strand.data.splines[0].points]
        span = sum(dist(a, b) for a, b in pairwise(control))
        if not isclose(span, target, abs_tol=0.01):
            raise ValueError(f"Route {index} measures {span:g} cm, expected {target:g} cm")
        if span > min(d["thread_length"], ruler_width):
            raise ValueError("The route exceeds the measuring supplies")
        if any(
            abs(x - origin_x) + radius >= width / 2 or abs(y - origin_y) + radius >= length / 2 for x, y, _ in control
        ):
            raise ValueError("The thread crosses a paper edge")
        measured.append(span)
        endpoints.append((control[0], control[-1]))
        bpy.data.objects.remove(strand, do_unlink=True)
        if index == 1:
            # The whole thread lies on the large bend and its spare end runs on past the finish.
            tail = _tail(d["endpoint_gap"], d["tail"], d["thread_length"] - span)
            points += [(origin_x + x, origin_y + y) for x, y in tail]
            if any(abs(x - origin_x) + radius >= width / 2 for x, _ in points):
                raise ValueError("The spare thread leaves the paper")
            _trace("Laid thread", points, base + radius, radius, ink)
        else:
            _trace("Drawn route", points, base + 0.02, 0.09, ink)
    if any(pair != endpoints[0] for pair in endpoints):
        raise ValueError("All three routes need common endpoints")
    for x, y, _ in endpoints[0]:
        _disc("Dark endpoint dot", (x, y, base + 0.15), 0.30, 0.3, ink_dot)

    box("Studio table", (0, 0, -0.5), (150, 100, 1), surface, 0.2)
    light((-20, -14, 33), (0, 0, 0), 9500, 25)
    light((24, 7, 25), (0, 0, 0), 2000, 23)
    ground = [span * d["ground_cm_per_map_cm"] / 100 for span in measured]
    print(
        f"Trail fit verified: {[round(v, 1) for v in measured]} cm on paper, {[round(v) for v in ground]} m on the ground, common endpoints and ruler fit"
    )
