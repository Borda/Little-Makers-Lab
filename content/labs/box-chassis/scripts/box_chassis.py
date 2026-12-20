"""Model the cardboard chassis on a level test lane.

Purpose: Check the fixed rear and rocking front axle clearances.
Scope: Static wheel contacts, dimensions in centimetres.
Usage: Run make model box-chassis.
Outputs: Blender scene and geometric values for each wheel setting.
Failure: Raise if the rear wheels cannot fit or the front cannot clear the box.
Used by: The model and render workflow for the lab.
"""

from math import atan, cos, pi, sin

import bpy
from geometry import check_length, flat_disc, mesh_extent, plan_stroke
from mathutils import Vector
from studio import box, dimensions, light, material


def _axial(
    name: str, loc: tuple, radius: float, length: float, roll: float, finish: bpy.types.Material
) -> bpy.types.Object:
    """Place a wheel, sleeve or axle parallel to its working axle line."""
    part = flat_disc(name, loc, radius, length, finish)
    part.rotation_euler.x = pi / 2 + roll
    return part


def assemble() -> None:
    """Check all three rear wheel sets and render one mismatched setting."""
    d = dimensions()
    length, width, height = d["box"]
    track, sleeve = d["track"], d["sleeve_length"]
    radius, small = d["wheel_radius"], d["small_radius"]
    if not 0 < small < radius:
        raise ValueError("Supply both a large and a slightly smaller rear wheel")
    if not (width < sleeve < track - d["wheel_thickness"] < d["axle_length"]):
        raise ValueError("Wheels must clear the chassis and bearings")
    if not d["axle_radius"] < d["straw_inner"] < d["straw_radius"]:
        raise ValueError("The axle must turn freely inside the straw")
    separation = d["axle_separation"]
    if not 2 * radius < separation < length:
        raise ValueError("The axle spacing must leave clear space between wheels")
    for left, right in ((radius, radius), (radius, small), (small, radius)):
        roll = atan((left - right) / track)
        check_length("Rear contact span", track * sin(roll), (left - right) * cos(roll))
        print(f"Rear radii {left:g}/{right:g} cm; roll {roll * 180 / pi:+.2f}°")
    roll = atan((radius - small) / track)
    rear_height = (radius + small) / 2 * cos(roll)
    kraft = material("Kraft chassis", (0.50, 0.30, 0.13), (6, 14, 14), 0.014)
    blue = material("Blue cardboard wheels", (0.036, 0.28, 0.63), (9, 9, 22), 0.009)
    tape = material("Yellow tape", (0.83, 0.57, 0.035), (12, 12, 12), 0.003)
    wood = material("Bamboo axles", (0.65, 0.43, 0.22), (21, 1, 21), 0.005)
    green = material("Green straw", (0.09, 0.43, 0.25), (9, 9, 9), 0.006)
    front_x = separation / 2
    pivot_x = front_x - 2
    pivot_height = radius + d["straw_radius"] + d["axle_radius"]
    rear_bottom = rear_height + d["straw_radius"]
    front_bottom = pivot_height + d["straw_radius"]
    pitch = atan((front_bottom - rear_bottom) / (pivot_x + front_x))
    deck_bottom = rear_bottom + front_x * (front_bottom - rear_bottom) / (pivot_x + front_x)
    body = box("Box chassis", (0, 0, deck_bottom + height / 2), (length, width, height), kraft, 0.025)
    body.rotation_euler = (roll, -pitch, 0)
    for axle_x, axle_height, tilt, sides in [
        (-front_x, rear_height, roll, (small, radius)),
        (front_x, radius, 0, (radius, radius)),
    ]:
        _axial("Skewer axle", (axle_x, 0, axle_height), d["axle_radius"], d["axle_length"], tilt, wood)
        _axial("Straw bearing", (axle_x, 0, axle_height), d["straw_radius"], sleeve, tilt, green)
        for side, wheel_radius in zip((-1, 1), sides, strict=True):
            y = side * track / 2
            wheel = _axial(
                "Card wheel",
                (axle_x, y * cos(tilt), axle_height + y * sin(tilt)),
                wheel_radius,
                d["wheel_thickness"],
                tilt,
                blue,
            )
            # A flat cylindrical wheel tilted with its axle can touch on a rim edge.
            measured = mesh_extent(wheel, 2)[0]
            check_length("Wheel contact", measured, -d["wheel_thickness"] / 2 * abs(sin(tilt)))
            _axial(
                "Tape collar", (axle_x, side * (track / 2 + 0.35), axle_height + y * sin(tilt)), 0.24, 0.35, tilt, tape
            )
    pivot = flat_disc("Front roll pin", (pivot_x, 0, pivot_height), d["axle_radius"], 4, wood)
    pivot.rotation_euler.y = pi / 2
    short_straw = flat_disc(
        "Short pivot straw", (pivot_x, 0, pivot_height), d["straw_radius"], d["pivot_lat_span"], green
    )
    short_straw.rotation_euler.y = pi / 2
    box("Nose mark", (length / 2 - 0.4, 0, deck_bottom + height + length / 2 * sin(pitch)), (0.35, 0.17, 0.04), tape, 0)
    floor = material("Grey floor", (0.62, 0.68, 0.74), (8, 8, 12), 0.008)
    box("Floor", (0, 0, -1), (100, 84, 2), floor, 0.08)
    plan_stroke("Lane centre", (-30, 0), (30, 0), 0.012, tape, width=0.25)
    plan_stroke("Reading line", (d["floor_mark"] - 19, -7), (d["floor_mark"] - 19, 7), 0.012, tape, width=0.25)
    for position, power in [((-20, -14, 31), 4800), ((15, 17, 26), 2400)]:
        light(position, Vector((0, 0, 3)), power, 22)
