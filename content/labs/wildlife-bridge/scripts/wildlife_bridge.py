"""Assemble the tabletop wildlife-crossing map and check trail continuity.

Purpose: Measure how many paired trail entries a paper crossing can join at each of three sites.
Scope: Read centimetres from the prepared geometry. Draw the visible ends of each trail on the two sides of the
    paper motorway and keep the crossing fixed in size. The paper pieces signify separation and connectivity.
Usage: Run make model wildlife-bridge or make render wildlife-bridge from the repository root.
Outputs: Populate the Blender studio scene with the map stack, labels and bridge, and print counts for A, B and C and for the bridge cut into two.
Failure: Raise an error if the road does not span the map, if the bridge overhangs or if trail counts change.
Used by: The shared Blender studio when building the wildlife crossing lab.
"""

from math import isclose

import bpy
from studio import box, dimensions, light, material


def _stroke(name, points, ink):
    """Draw a connected coloured-pencil line over one paper surface."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = 0.085
    curve.bevel_resolution = 2
    spline = curve.splines.new("POLY")
    spline.points.add(len(points) - 1)
    for vertex, point in zip(spline.points, points):
        vertex.co = (*point, 1)
    obj = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(obj)
    curve.materials.append(ink)


def assemble() -> None:
    """Check all sites against the same drawn trails and display the bridge waiting beside the map."""
    d = dimensions()
    width, depth, paper, road_width, bridge_width, bridge_length = (
        d[key]
        for key in ("sheet_width", "sheet_depth", "paper_thickness", "road_width", "bridge_width", "bridge_length")
    )
    sheet = material("Green paper", (0.36, 0.62, 0.17), (5, 5, 17), 0.006)
    plain = material("White paper", (0.95, 0.95, 0.93), (10, 10, 19), 0.004)
    yellow = material("Yellow pencil on paper", (0.92, 0.55, 0.07), (4, 4, 12), 0.007)
    ink = material("Forest pencil", (0.02, 0.12, 0.03), (3, 5, 10), 0.005)
    graphite = material("Pencil line", (0.05, 0.07, 0.10), (4, 4, 9), 0.004)
    base = box("Map sheet", (0, 0, paper / 2), (width, depth, paper), sheet, 0)
    road = box("Motorway", (0, 0, 1.5 * paper), (width, road_width, paper), plain, 0)
    bridge = box("Moveable crossing", (20.5, -4, paper / 2), (bridge_width, bridge_length, paper), yellow, 0)
    if not isclose(base.dimensions.x, road.dimensions.x, abs_tol=1e-5) or road.dimensions.y >= base.dimensions.y:
        raise ValueError("The paper motorway must span the whole map across its middle")
    overlap = (bridge.dimensions.y - road.dimensions.y) / 2
    if not 0 < overlap < depth / 2 - road_width / 2:
        raise ValueError("The crossing must meet both sides of the road on the map")
    for x in range(-13, 15, 2):
        if min(abs(x - site) for site in (-d["site_offset"], 0, d["site_offset"])) < 1.45:
            continue
        _stroke("Road marking", ((x - 0.45, 0, 2 * paper), (x + 0.45, 0, 2 * paper)), graphite)
    trails = d["trail_reaches"]
    for front, back in trails:
        for x, side in ((front, -1), (back, 1)):
            if abs(x) > width / 2 - 1:
                raise ValueError("Trail needs room inside the side of the map")
            _stroke(
                "Animal trail",
                (
                    (x, side * road_width / 2, paper),
                    (x, side * 4.2, paper),
                    (x + 0.6, side * 6.1, paper),
                    (x + 0.3, side * 8.6, paper),
                ),
                ink,
            )
    for site, centre, expected in zip("ABC", (-d["site_offset"], 0, d["site_offset"]), (1, 3, 2)):
        left_edge = centre - bridge.dimensions.x / 2
        right_edge = centre + bridge.dimensions.x / 2
        if not -width / 2 <= left_edge < right_edge <= width / 2:
            raise ValueError(f"{site}: crossing extends beyond the paper")
        connected = [(a, b) for a, b in trails if left_edge <= min(a, b) and max(a, b) <= right_edge]
        if len(connected) != expected:
            raise ValueError(f"{site}: expected {expected} connected trails, found {len(connected)}")
        print(f"{site}: {len(connected)} connected trails, {overlap:g} cm overlap on each side")
        bpy.ops.object.text_add(location=(centre, 0, 2 * paper + 0.008))
        label = bpy.context.object
        label.name = f"Position {site}"
        label.data.body = site
        label.data.size = 2.4
        label.data.align_x = "CENTER"
        label.data.align_y = "CENTER"
        label.data.materials.append(graphite)
    half = bridge_width / 2
    joined = sorted(
        (sum(start <= min(t) and max(t) <= start + half for t in trails) for start in (-half, 0, 7.7)), reverse=True
    )
    if joined[0] + joined[1] != 4:
        raise ValueError("Two half-width bridges should be able to join four trails")
    print(f"Two {half:g} cm bridges: {joined[0] + joined[1]} connected trails")
    surface = material("Pale wooden table", (0.62, 0.47, 0.34), (2, 12, 14), 0.007)
    box("Table", (0, 0, -0.5), (140, 140, 1), surface, 0.05)
    light((-20, -14, 30), (0, 0, 0), 11000, 20)
    light((17, 18, 30), (0, 0, 0), 6500, 20)
