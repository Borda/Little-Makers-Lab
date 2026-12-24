"""Lay out a squared sheet with a route map, a time line and a movable passenger.

Purpose: Model a stop on each side and a third where the passenger changes buses.
Scope: Dimensions in centimetres define the sheet, map, time line and marker. Timetable values are whole minutes
    after 9.00 and one square stands for one minute. The activity varies the connecting departure with ride times held fixed.
Usage: Run make model transfer-timetable from the repository root, or build the lab to render it.
Outputs: Add the paper scene and report marker fit, route and time line lengths and arrivals.
Failure: Raise ValueError if the marker overlaps another stop or leaves the sheet, the route
    through B is longer, the time line misses the squares or runs too short, or the three departure times fail to distinguish the arrival outcomes.
Used by: tools/studio.py for standalone and collected editions.
"""

from itertools import combinations, pairwise
from math import dist, isclose

import bpy
from geometry import flat_disc
from studio import box, dimensions, light, material


def _route(name, points, z, finish):
    """Draw a connected colour line across the page."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = 0.16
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


def _squares(paper, step, deck, finish):
    """Print the pale squares of an exercise book across the sheet."""
    w, h, _ = paper
    for i in range(-int(w / 2 / step), int(w / 2 / step) + 1):
        box("Grid column", (i * step, 0, deck + 0.002), (0.03, h - 0.1, 0.004), finish, 0)
    for i in range(-int(h / 2 / step), int(h / 2 / step) + 1):
        box("Grid row", (0, i * step, deck + 0.002), (w - 0.1, 0.03, 0.004), finish, 0)


def _time_line(d, deck, finish):
    """Draw the time line with a labelled mark at every tenth square and return its length."""
    (x, y), minutes, step = d["time_line"]["start"], d["time_line"]["minutes"], d["square"]
    length = minutes * step
    line = box("Time line", (x + length / 2, y, deck + 0.01), (length, 0.14, 0.02), finish, 0)
    for minute in range(0, minutes + 1, 10):
        mark = x + minute * step
        box("Time mark", (mark, y, deck + 0.01), (0.14, 0.6, 0.02), finish, 0)
        _label(f"9.{minute:02d}", (mark, y + 1.05, deck + 0.009), 1.6, finish)
    return line


def _check_time(line, d):
    """Keep the time line on the squares, on the sheet and long enough for the latest arrival."""
    bpy.context.view_layer.update()
    (x, y), step = d["time_line"]["start"], d["square"]
    latest = max(d["connections"]) + d["rides"]["second"]
    if any(not isclose(v / step, round(v / step), abs_tol=0.0001) for v in (x, y)):
        raise ValueError("Start the time line where two printed lines cross")
    if x + line.dimensions.x > d["paper"][0] / 2 or d["time_line"]["minutes"] < latest:
        raise ValueError("The time line must stay on the sheet and reach the latest arrival")
    # One row holds the direct ride and every other row below it holds one trip through B.
    rows = int((y + d["paper"][1] / 2 - step) / (2 * step))
    if rows < 6:
        raise ValueError("Leave rows for the four rides and both challenges")
    print(f"Time line {line.dimensions.x:.2f} cm for {d['time_line']['minutes']} min; {rows} ride rows below it")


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
    ivory = material("Off-white map paper", (0.93, 0.92, 0.87), (20, 20, 20), 0.008)
    slate = material("Ink", (0.025, 0.046, 0.071), (20, 20, 20), 0.002)
    teal = material("Direct route", (0.0, 0.2, 0.22), (8, 8, 8), 0.003)
    orange = material("First bus", (0.8, 0.13, 0.01), (10, 10, 10), 0.004)
    violet = material("Second bus", (0.2, 0.05, 0.42), (10, 10, 10), 0.004)
    pale = material("Printed squares", (0.52, 0.68, 0.76), (20, 20, 20), 0)
    yellow = material("Yellow bottle lid", (0.95, 0.36, 0.01), (7, 7, 7), 0.008, 0.41)
    w, h, t = d["paper"]
    paper = box("Map", (0, 0, t / 2), (w, h, t), ivory, 0.015)
    _squares(d["paper"], d["square"], t, pale)
    line = _time_line(d, t, slate)
    # Keep the ink strokes shallow above the paper so the route retains colour at a low angle.
    _route("Direct route", direct, t - 0.1, teal)
    _route("First bus", transfer[:2], t - 0.1, orange)
    _route("Second bus", transfer[1:], t - 0.1, violet)
    for stop, (x, y) in stops.items():
        flat_disc(f"Stop {stop}", (x, y, t + 0.013), d["stop_radius"], 0.025, slate)
        flat_disc(f"Stop {stop} centre", (x, y, t + 0.03), d["stop_radius"] - 0.16, 0.012, ivory)
        label_x = x - 2.9 if stop == "A" else x + 1.6 if stop == "C" else x
        label_y = y - 1.6 if stop == "B" else y
        _label(stop, (label_x, label_y, t + 0.009), 1.65, slate)
    for key, (x, y), colour in zip(
        ("direct", "first", "second"), ((0, 6.9), (-6.2, 1.8), (6.2, 1.8)), (teal, orange, violet)
    ):
        _label(f"{d['rides'][key]} min", (x, y, t + 0.01), 1.72, colour)
    depth = d["marker_height"]
    marker = flat_disc("Passenger lid", (*start, t + depth / 2), d["marker_radius"], depth, yellow)
    _check_routes(paper, marker, stops, transfer, direct, d)
    _check_time(line, d)
    flat_disc("Lid inset", (*start, t + depth), d["marker_radius"] - 0.19, 0.035, yellow)
    table = material("Forest-green tabletop", (0.04, 0.17, 0.14), (3, 10, 10), 0.015)
    box("Table", (0, 0, -0.5), (130, 130, 1), table, 0.08)
    light((-17, -12, 21), (0, 0, 0), 4600, 17)
    light((15, 11, 23), (0, 0, 0), 2700, 18)
