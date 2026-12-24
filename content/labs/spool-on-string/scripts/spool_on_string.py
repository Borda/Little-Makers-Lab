"""Model a cardboard spool and its short cord.

Purpose: Check the assembled spool and the geometry of the three pull angles.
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


def _line(name: str, points: list, radius: float, surface: bpy.types.Material) -> None:
    """Follow the points with a thin round curve."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 3
    spline = curve.splines.new("POLY")
    spline.points.add(len(points) - 1)
    for vertex, point in zip(spline.points, points, strict=True):
        vertex.co = (*point, 1)
    curve.materials.append(surface)
    bpy.context.collection.objects.link(bpy.data.objects.new(name, curve))


def _slack_tail(length: float, height: float, radius: float) -> list:
    """Let the free end sink from the tube to the table and lie there without a hand."""
    reach = 3 * height
    points = [(0.0, 0.0, height)]
    used = 0.0
    while used < length:
        x = points[-1][0] + 0.25
        fall = min(x / reach, 1)
        side = 0.7 * sin(max(0, x - reach) / 4)
        points.append((x, side, height - (height - radius) * fall * fall * (3 - 2 * fall)))
        used += (Vector(points[-1]) - Vector(points[-2])).length
    return points[1:]


def _face(rim: float, front: float, surface: bpy.types.Material) -> None:
    """Draw the child's face on the bare outer side."""
    for side in (-1, 1):
        eye = flat_disc("Pencil eye", (1.7 * side, front, rim + 1.4), 0.6, 0.02, surface)
        eye.rotation_euler.x = pi / 2
    smile = [(2.9 * cos(radians(a)), front, rim - 0.3 + 2.7 * sin(radians(a))) for a in range(200, 341, 5)]
    _line("Pencil smile", smile, 0.12, surface)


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
    level, slanted, steep = d["pull_angles"]
    critical = degrees(acos(wrap_radius / rim))
    if not 0 <= level < slanted < critical < steep <= 90:
        raise ValueError("The two lower and the steep pull must straddle the geometric reversal angle")

    blue = material("Blue paper on cardboard", (0.35, 0.62, 0.80), (8, 8, 22), 0.012)
    board = material("Bare cardboard", (0.62, 0.42, 0.22), (8, 8, 22), 0.012)
    pencil = material("Dark pencil", (0.02, 0.04, 0.07), (16, 16, 14), 0.004)
    kraft = material("Paper tube", (0.54, 0.33, 0.14), (4, 12, 12), 0.015)
    yellow = material("Yellow tape", (0.90, 0.57, 0.05), (16, 16, 14), 0.006)
    red = material("Red cotton", (0.65, 0.036, 0.07), (30, 30, 30), 0.009)
    tube = cardboard_ring("Paper tube", (0, 0, 0), hub, d["tube_wall"], width, kraft)
    tube.rotation_euler.x = -pi / 2
    tube.location = (0, -width / 2, rim)
    for side in (-1, 1):
        centre = side * (width + thickness) / 2
        flange = flat_disc("Cardboard flange", (0, centre, rim), rim, thickness, board)
        flange.rotation_euler.x = pi / 2
        check_length("Flange touches table", mesh_extent(flange, 2)[0], 0)
        paper = flat_disc("Glued paper", (0, side * (width / 2 - 0.01), rim), rim - 0.02, 0.02, blue)
        paper.rotation_euler.x = pi / 2
    check_length("Tube width", mesh_extent(tube, 1)[1] - mesh_extent(tube, 1)[0], width)
    _face(rim, -width / 2 - thickness - 0.01, pencil)
    box("Start tape", (0, -width / 2 - 2.25, 0.015), (1.1, 3.5, 0.03), yellow, 0)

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
    points += _slack_tail(tail, rim - wrap_radius, cord_radius)
    _line("Cotton cord", points, cord_radius, red)
    print(f"Spool fit: {2 * rim:g} cm flanges, {width:g} cm hub, reversal near {critical:.1f}°")
    for pull in d["pull_angles"]:
        print(f"Pull {pull}°: signed geometric moment arm {rim * cos(radians(pull)) - wrap_radius:.2f} cm")
    table = material("Pale tabletop", (0.67, 0.72, 0.76), (8, 8, 12), 0.008)
    box("Tabletop", (0, 0, -1), (100, 84, 2), table, 0.08)
    for position, power in [((-20, -14, 31), 4800), ((15, 17, 26), 2400)]:
        light(position, Vector((0, 0, 5)), power, 22)
