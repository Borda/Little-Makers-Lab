"""Lay out a paper route map and a movable passenger for a connection puzzle.

Purpose: Model a stop on each side and a third where the passenger changes buses.
Scope: Dimensions in centimetres define the map and marker. Timetable values are whole minutes
    after 9.00. The activity varies the connecting departure with ride times held fixed.
Usage: Run make model transfer-timetable from the repository root, or build the lab to render it.
Outputs: Add the paper scene and report marker fit, drawn route lengths and arrival comparisons.
Failure: Raise ValueError if the marker overlaps another stop or leaves the sheet, the route
    through B is longer, or the three departure times fail to distinguish the arrival outcomes.
Used by: tools/studio.py for standalone and collected editions.
"""

from itertools import combinations, pairwise
from math import dist, isclose

import bpy
from studio import box, dimensions, light, material


def _disc(name, center, radius, depth, finish):
    """Make a short cylinder for an ink stop or the plastic marker."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=radius, depth=depth, location=center)
    disc = bpy.context.object
    disc.name = name
    disc.data.materials.append(finish)
    return disc


def _route(name, points, z, finish):
    """Draw a connected colour line across the page."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = 0.125
    curve.bevel_resolution = 4
    path = curve.splines.new("POLY")
    path.points.add(len(points) - 1)
    for vertex, (x, y) in zip(path.points, points):
        vertex.co = (x, y, z, 1)
    line = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(line)
    line.data.materials.append(finish)


def _label(text, location, size, finish):
    """Print a stop label or ride time on the map."""
    bpy.ops.object.text_add(location=location)
    data = bpy.context.object.data
    data.body, data.align_x, data.align_y, data.size = text, "CENTER", "CENTER", size
    data.materials.append(finish)


def _check_routes(paper, marker, stops, transfer, direct, d):
    """Check fit at all stops and confirm the three distinct timetable outcomes."""
    bpy.context.view_layer.update()
    w, h, deck = paper.dimensions
    radius = marker.dimensions.x / 2
    if not isclose(marker.location.z - marker.dimensions.z / 2, deck, abs_tol=0.0001):
        raise ValueError("The passenger marker must rest on the paper")
    margin = min(min(w / 2 - abs(x), h / 2 - abs(y)) - radius for x, y in stops.values())
    if margin <= 0 or any(dist(a, b) < radius + d["stop_radius"] for a, b in combinations(stops.values(), 2)):
        raise ValueError("Keep the full passenger marker inside the sheet and clear of other stops")
    lengths = [sum(dist(a, b) for a, b in pairwise(points)) for points in (transfer, direct)]
    if not lengths[0] < lengths[1] or any(abs(x) >= w / 2 or abs(y) >= h / 2 for x, y in direct):
        raise ValueError("The direct line must stay on the map and be longer than the line through B")
    print(f"Marker radius {radius:.2f} cm; map margin at every stop at least {margin:.2f} cm")
    print(f"Map path through B {lengths[0]:.2f} cm; direct path {lengths[1]:.2f} cm")
    rides = d["rides"]
    arrivals = []
    for leaves_b in d["connections"]:
        wait = leaves_b - rides["first"]
        if wait < 0:
            raise ValueError("The first bus must reach B before the comparison departure")
        arrival = leaves_b + rides["second"]
        arrivals.append(arrival)
        print(f"Departure 9.{leaves_b:02d}: wait {wait} min, arrive 9.{arrival:02d}")
    if len(arrivals) != 3 or not arrivals[0] < arrivals[1] == rides["direct"] < arrivals[2]:
        raise ValueError("Show an earlier arrival, a tie and a later arrival")


def assemble() -> None:
    """Draw both routes and leave the passenger at A."""
    d = dimensions()
    stops = d["stops"]
    start, middle, end = [stops[key] for key in "ABC"]
    transfer, direct = [start, middle, end], [start, *d["direct_bends"], end]
    ivory = material("Off-white map paper", (0.91, 0.87, 0.75), (20, 20, 20), 0.008)
    slate = material("Ink", (0.025, 0.046, 0.071), (20, 20, 20), 0.002)
    teal = material("Direct route", (0.05, 0.36, 0.44), (8, 8, 8), 0.003)
    orange = material("First bus", (0.85, 0.28, 0.058), (10, 10, 10), 0.004)
    violet = material("Second bus", (0.37, 0.16, 0.53), (10, 10, 10), 0.004)
    yellow = material("Yellow bottle lid", (0.95, 0.53, 0.074), (7, 7, 7), 0.008, 0.41)
    w, h, t = d["paper"]
    paper = box("Map", (0, 0, t / 2), (w, h, t), ivory, 0.015)
    # Keep the ink strokes shallow above the paper so the route retains colour at a low angle.
    _route("Direct route", direct, t - 0.07, teal)
    _route("First bus", transfer[:2], t - 0.07, orange)
    _route("Second bus", transfer[1:], t - 0.07, violet)
    for stop, (x, y) in stops.items():
        _disc(f"Stop {stop}", (x, y, t + 0.013), d["stop_radius"], 0.025, slate)
        _disc(f"Stop {stop} centre", (x, y, t + 0.03), d["stop_radius"] - 0.16, 0.012, ivory)
        label_x = x - 1.7 if stop == "A" else x + 1.4 if stop == "C" else x
        label_y = y + 1.85 if stop == "A" else y - 1.65 if stop == "B" else y
        _label(stop, (label_x, label_y, t + 0.009), 1.65, slate)
    for key, (x, y), colour in zip(
        ("direct", "first", "second"), ((0, 1.95), (-4.65, -2.88), (4.65, -2.88)), (teal, orange, violet)
    ):
        _label(f"{d['rides'][key]} min", (x, y, t + 0.01), 1.72, colour)
    depth = d["marker_height"]
    marker = _disc("Passenger lid", (*start, t + depth / 2), d["marker_radius"], depth, yellow)
    _check_routes(paper, marker, stops, transfer, direct, d)
    _disc("Lid inset", (*start, t + depth), d["marker_radius"] - 0.19, 0.035, yellow)
    table = material("Forest-green tabletop", (0.04, 0.17, 0.14), (3, 10, 10), 0.015)
    box("Table", (0, 0, -0.5), (130, 130, 1), table, 0.08)
    light((-17, -12, 21), (0, 0, 0), 4700, 17)
    light((15, 11, 23), (0, 0, 0), 2800, 18)
