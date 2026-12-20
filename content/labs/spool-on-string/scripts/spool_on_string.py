"""Model a cardboard spool and its short cord.

Purpose: Check the assembled spool and the geometry of the two pull angles.
Scope: Dimensions are centimetres and pull angles are degrees from the table.
Usage: Run make model spool-on-string.
Outputs: Blender scene and geometric reversal angle.
Failure: Raise if the cord, parts or pulling guides do not fit.
Used by: The lab's studio model and render workflow.
"""

from math import acos, cos, degrees, pi, radians, sin

import bpy
from geometry import cardboard_ring, check_length, flat_disc, mesh_extent
from mathutils import Vector
from studio import box, dimensions, light, material


def _cord(points: list, radius: float, surface: bpy.types.Material) -> None:
    """Follow the wrap with a thin curve and a straight tangent exit."""
    curve = bpy.data.curves.new("Cotton cord", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 3
    spline = curve.splines.new("POLY")
    spline.points.add(len(points) - 1)
    for vertex, point in zip(spline.points, points, strict=True):
        vertex.co = (*point, 1)
    curve.materials.append(surface)
    bpy.context.collection.objects.link(bpy.data.objects.new("Cotton cord", curve))


def assemble() -> None:
    """Fit the tube between the flanges and check both pull directions."""
    d = dimensions()
    rim, hub = d["flange_radius"], d["hub_radius"]
    width, thickness = d["hub_width"], d["flange_thickness"]
    cord_radius = d["cord_radius"]
    wrap_radius = hub + cord_radius
    if not 0 < d["tube_wall"] < hub < rim:
        raise ValueError("The tube wall must fit inside the hub")
    if rim <= wrap_radius + cord_radius or width <= 6 * cord_radius:
        raise ValueError("The cord needs clearance above the table and between the flanges")
    shallow, steep = d["pull_angles"]
    critical = degrees(acos(wrap_radius / rim))
    if not 0 <= shallow < critical < steep <= 90:
        raise ValueError("Pull angles must straddle the geometric reversal angle")

    blue = material("Blue cardboard", (0.03, 0.30, 0.53), (8, 8, 22), 0.012)
    kraft = material("Paper tube", (0.54, 0.33, 0.14), (4, 12, 12), 0.015)
    yellow = material("Yellow marker and tape", (0.90, 0.57, 0.05), (16, 16, 14), 0.006)
    red = material("Red cotton", (0.65, 0.036, 0.07), (30, 30, 30), 0.009)
    tube = cardboard_ring("Paper tube", (0, 0, 0), hub, d["tube_wall"], width, kraft)
    tube.rotation_euler.x = -pi / 2
    tube.location = (0, -width / 2, rim)
    for side in (-1, 1):
        centre = side * (width + thickness) / 2
        flange = flat_disc("Cardboard flange", (0, centre, rim), rim, thickness, blue)
        flange.rotation_euler.x = pi / 2
        check_length("Flange touches table", mesh_extent(flange, 2)[0], 0)
    check_length("Tube width", mesh_extent(tube, 1)[1] - mesh_extent(tube, 1)[0], width)
    box("Rim mark", (0, -width / 2 - thickness - 0.005, rim * 1.52), (0.18, 0.01, rim * 0.94), yellow, 0)
    box("Start tape", (0, -width / 2 - thickness - 1, 0.015), (1.1, 0.6, 0.03), yellow, 0)

    wraps = d["wraps"]
    winding = 2 * pi * wraps
    pitch = 3 * cord_radius
    points = []
    for index in range(129):
        fraction = index / 128
        angle = -pi / 2 - winding * (1 - fraction)
        points.append((wrap_radius * cos(angle), pitch * wraps * (fraction - 1), rim + wrap_radius * sin(angle)))
    tail = d["cord_length"] - (winding * wrap_radius)
    if pitch * wraps + cord_radius >= width / 2 or tail < 8:
        raise ValueError("Leave a usable pull tail outside two non-overlapping wraps")
    points.append((tail, 0, rim - wrap_radius))
    _cord(points, cord_radius, red)
    print(f"Spool fit: {2 * rim:g} cm flanges, {width:g} cm hub, reversal near {critical:.1f}°")
    for pull in d["pull_angles"]:
        print(f"Pull {pull}°: signed geometric moment arm {rim * cos(radians(pull)) - wrap_radius:.2f} cm")
    table = material("Pale tabletop", (0.67, 0.72, 0.76), (8, 8, 12), 0.008)
    box("Tabletop", (0, 0, -1), (100, 84, 2), table, 0.08)
    for position, power in [((-20, -14, 31), 4800), ((15, 17, 26), 2400)]:
        light(position, Vector((0, 0, 5)), power, 22)
