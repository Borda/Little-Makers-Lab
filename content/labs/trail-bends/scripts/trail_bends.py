"""Build the sketch map, ruler and thread used to measure winding routes.

Purpose: Check the distance traced by thread on each route and give the illustrator a realistic tabletop view.
Scope: Record centimetres and corresponding ground lengths at the chosen plan scale. The thread centreline is
    built from straight segments, with its stops at the endpoints shared by all three routes.
Usage: Run make model trail-bends or make render trail-bends at the repository root.
Outputs: Populate the shared Blender studio with a sheet, three traced paths, ruler and reel of thread.
Failure: Insufficient thread or ruler, misplaced points or incorrect lengths stop the build.
Used by: The workspace model and PDF builders. Physical measurements can vary with string placement.
"""

from itertools import pairwise
from math import dist, isclose

import bpy
from studio import box, dimensions, light, material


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
    """Model the circular reel flanges and the paper endpoint marks."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=radius, depth=depth, location=at)
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(finish)


def assemble() -> None:
    """Place the sketch and verify the three paths against the ruler and available thread."""
    d = dimensions()
    paper = material("Cream drawing paper", (0.82, 0.74, 0.55), (20, 20, 20), 0.006)
    wood = material("Beech ruler", (0.72, 0.46, 0.22), (2, 15, 15), 0.014)
    blue = material("Blue pencil", (0.04, 0.22, 0.40), (15, 15, 15), 0.005)
    green = material("Green pencil", (0.09, 0.34, 0.20), (15, 15, 15), 0.005)
    orange = material("Orange cotton thread", (0.91, 0.24, 0.035), (36, 36, 36), 0.018)
    surface = material("Pale blue desk", (0.11, 0.25, 0.37), (8, 8, 8), 0.014)
    origin_x, origin_y = d["sheet_center"]
    width, length, base = d["sheet"]
    ruler_width, _, ruler_height = d["ruler"]
    box("Sketch paper", (origin_x, origin_y, base / 2), d["sheet"], paper, 0)
    box("30 cm ruler", (origin_x, -7.5, base + ruler_height / 2), d["ruler"], wood, 0.055)
    for mark in range(int(ruler_width) + 1):
        tick_length = 1.10 if mark % 5 == 0 else 0.65
        x = origin_x - ruler_width / 2 + mark
        box("Ruler tick", (x, -6.60 - tick_length / 2, base + ruler_height), (0.035, tick_length, 0.005), blue, 0)

    radius = d["thread_diameter"] / 2
    measured = []
    endpoints = []
    for index, (route, target, ink) in enumerate(
        zip(d["routes"], d["route_lengths"], (blue, orange, green), strict=True)
    ):
        points = [(origin_x + x, origin_y + y) for x, y in route]
        strand = _trace("Route thread", points, base + radius, radius, ink)
        control = [tuple(point.co[:3]) for point in strand.data.splines[0].points]
        span = sum(dist(a, b) for a, b in pairwise(control))
        if not isclose(span, target, abs_tol=0.00001):
            raise ValueError(f"Route {index} measures {span:g} cm, expected {target:g} cm")
        if span > min(d["thread_length"], ruler_width):
            raise ValueError("The route exceeds the measuring supplies")
        if any(
            abs(x - origin_x) + radius >= width / 2 or abs(y - origin_y) + radius >= length / 2 for x, y, _ in control
        ):
            raise ValueError("The thread crosses a paper edge")
        measured.append(span)
        endpoints.append((control[0], control[-1]))
        # Keep the orange thread laid on its selected route. Show the other paths as thin pencil lines.
        if index != 1:
            bpy.data.objects.remove(strand, do_unlink=True)
            _trace("Drawn route", points, base + 0.02, 0.065, ink)
    if any(pair != endpoints[0] for pair in endpoints):
        raise ValueError("All three routes need common endpoints")
    for x, y, _ in endpoints[0]:
        _disc("Dark endpoint dot", (x, y, base), 0.16, 0.025, blue)

    for z in (0.16, 2.48):
        _disc("Wooden spool flange", (14.4, 2.2, z), 2.0, 0.32, wood)
    _disc("Wound thread", (14.4, 2.2, 1.3), 1.55, 2.1, orange)
    _disc("Reel core", (14.4, 2.2, 2.65), 0.40, 0.08, blue)
    box("Studio table", (0, 0, -0.5), (150, 100, 1), surface, 0.2)
    light((-20, -14, 33), (0, 0, 0), 8700, 25)
    light((24, 7, 25), (0, 0, 0), 2800, 23)
    ground = [span * d["ground_cm_per_map_cm"] / 100 for span in measured]
    print(f"Trail fit verified: {measured} cm on paper, {ground} m on the ground, common endpoints and ruler fit")
