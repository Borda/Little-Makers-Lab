"""Model the hand-guided two-wheel comparison cart.

Purpose: Check the wheel spacing and readable separation of ideal turn counts.
Scope: Centimetres on a level floor and a half-circle test path.
Usage: Run make model cornering-wheels.
Outputs: Static Blender scene and geometric results for the free and linked settings.
Failure: Raise if the cart cannot fit the axle, the wheels rub or the two test paths coincide.
Used by: The lab's studio model and render workflow.
"""

from math import cos, pi, sin

import bpy
from geometry import cardboard_ring, check_length, flat_disc, mesh_extent, mesh_object, plan_stroke
from mathutils import Vector
from studio import box, dimensions, light, material


def _ring(
    name: str, position: tuple, outer: float, inner: float, depth: float, surface: bpy.types.Material
) -> bpy.types.Object:
    """Place a ring on its side with a measured axial opening."""
    ring = cardboard_ring(name, (0, 0, 0), outer, outer - inner, depth, surface)
    ring.rotation_euler.x = -pi / 2
    ring.location = position
    return ring


def _cross(side: int, face: float, end: float, height: float, tape: bpy.types.Material) -> None:
    """Stretch two tape strips from the wheel over the end of the skewer."""
    for turn in (pi / 4, 3 * pi / 4):
        rows = [(-2.7, face), (-0.42, end), (0.42, end), (2.7, face)]
        points = [
            (along * cos(turn) - across * sin(turn), side * y, height + along * sin(turn) + across * cos(turn))
            for along, y in rows
            for across in (-0.42, 0.42)
        ]
        strip = mesh_object("Tape cross", points, [(i, i + 1, i + 3, i + 2) for i in (0, 2, 4)], tape)
        strip.modifiers.new("Tape thickness", "SOLIDIFY").thickness = 0.015


def _check(d: dict) -> None:
    """Check clearances, then report the turns of both wheels on the half circle."""
    radius, track, thickness = d["wheel_radius"], d["track"], d["wheel_thickness"]
    width, sleeve = d["chassis"][1], d["sleeve_length"]
    if not width < sleeve < track - thickness < track + thickness < d["axle_length"]:
        raise ValueError("Both wheels need room between the sleeve and their end stops")
    if not d["axle_radius"] < d["sleeve_inner"] < d["sleeve_outer"]:
        raise ValueError("The axle must turn inside the straw")
    lane = d["lane_radius"]
    if lane <= track / 2:
        raise ValueError("The bend must have distinct positive inside and outside radii")
    inside, outside = ((lane + side * track / 2) / (2 * radius) for side in (-1, 1))
    print(f"Free wheels: ideal inside {inside:g} turns, outside {outside:g} turns; linked turns must match.")
    to_box, to_straw = ((track - thickness - part) / 2 for part in (width, sleeve))
    print(f"Clearance: wheel to box {to_box:g} cm, wheel to straw {to_straw:g} cm.")


def _lane(d: dict, tape: bpy.types.Material) -> None:
    """Lay the pieces of tape along the half circle with the cart over its middle piece."""
    lane, count = d["lane_radius"], d["lane_marks"]
    for index in range(count):
        middle = -pi / 2 + pi * index / (count - 1)
        start, end = ((lane * sin(a), lane * (1 - cos(a))) for a in (middle - 0.05, middle + 0.05))
        plan_stroke("Bend tape", start, end, 0.012, tape, width=1.2)


def assemble() -> None:
    """Check that the left wheel turns freely and the right one is taped to the axle."""
    d = dimensions()
    _check(d)
    radius, track, thickness, sleeve = d["wheel_radius"], d["track"], d["wheel_thickness"], d["sleeve_length"]
    length, width, height = d["chassis"]
    kraft = material("Boxboard", (0.50, 0.30, 0.13), (6, 14, 14), 0.014)
    paper = material("Blue printed paper", (0.30, 0.58, 0.80), (9, 9, 22), 0.003)
    red = material("Red printed paper", (0.70, 0.045, 0.03), (9, 9, 22), 0.002)
    tape = material("Yellow tape", (0.83, 0.57, 0.035), (12, 12, 12), 0.003)
    wood = material("Bamboo axle", (0.65, 0.43, 0.22), (21, 1, 21), 0.005)
    green = material("Green straw", (0.09, 0.43, 0.25), (9, 9, 9), 0.006)
    dark = material("Pencil mark", (0.02, 0.02, 0.03), (9, 9, 9), 0)
    bottom = radius + d["sleeve_outer"]
    top = bottom + height
    box("Box body", (0, 0, bottom + height / 2), (length, width, height), kraft, 0.025)
    reach, breadth, card = d["handle"]
    box("Cardboard handle", (1 + reach / 2, 0, top + card / 2), (reach, breadth, card), kraft, 0.03)
    box("Handle tape", (2, 0, top + card + 0.01), (1, breadth, 0.02), tape, 0)
    flat_disc("Centre dot", (0, 0, top + 0.01), 0.3, 0.02, dark)
    axle = flat_disc("Skewer", (0, 0, radius), d["axle_radius"], d["axle_length"], wood)
    axle.rotation_euler.x = -pi / 2
    _ring("Straw sleeve", (0, -sleeve / 2, radius), d["sleeve_outer"], d["sleeve_inner"], sleeve, green)
    face = track / 2 + thickness / 2
    for side in (-1, 1):
        name = "Free wheel" if side == 1 else "Fixed wheel"
        start = side * track / 2 - thickness / 2
        wheel = _ring(name, (0, start, radius), radius, d["sleeve_inner"], thickness, kraft)
        check_length("Wheel contact", mesh_extent(wheel, 2)[0], 0)
        cover = flat_disc("Printed wheel face", (0, side * (face + 0.01), radius), radius - 0.02, 0.02, paper)
        cover.rotation_euler.x = -pi / 2
        box("Counting stripe", (0, side * (face + 0.025), radius * 1.55), (0.6, 0.012, radius * 0.86), red, 0)
        stop = flat_disc("Tape stop", (0, side * (track / 2 + 0.61), radius), d["stop_radius"], 0.58, tape)
        stop.rotation_euler.x = -pi / 2
    _cross(-1, face + 0.04, d["axle_length"] / 2 + 0.03, radius, tape)
    floor = material("Grey floor", (0.62, 0.68, 0.74), (8, 8, 12), 0.008)
    box("Floor", (0, 0, -1), (140, 140, 2), floor, 0.08)
    _lane(d, tape)
    for position, power in [((-20, -14, 31), 4800), ((15, 17, 26), 2400)]:
        light(position, Vector((0, 0, 3)), power, 22)
