"""Model the hand-guided two-wheel comparison cart.

Purpose: Check the wheel spacing and readable separation of ideal turn counts.
Scope: Centimetres on a level floor and a quarter-circle test path.
Usage: Run make model cornering-wheels.
Outputs: Static Blender scene and geometric results for the free setting.
Failure: Raise if the cart cannot fit the axles or the two test paths.
Used by: The lab's studio model and render workflow.
"""

from itertools import pairwise
from math import cos, pi, sin

import bpy
from geometry import cardboard_ring, check_length, flat_disc, mesh_extent, plan_stroke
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


def assemble() -> None:
    """Check that the right wheel turns freely and can be taped to its stop."""
    d = dimensions()
    radius, track, thickness = d["wheel_radius"], d["track"], d["wheel_thickness"]
    sleeve = d["sleeve_length"]
    body_length, width, body_height = d["chassis"]
    if not width < sleeve < track - thickness < track + thickness < d["axle_length"]:
        raise ValueError("Both wheels need room between the sleeve and their end stops")
    if not d["axle_radius"] < d["sleeve_inner"] < d["sleeve_outer"]:
        raise ValueError("The axle must turn inside the straw")
    lane = d["lane_radius"]
    if lane <= track / 2:
        raise ValueError("The bend must have distinct positive inside and outside radii")
    inside, outside = ((lane + side * track / 2) / (4 * radius) for side in (-1, 1))
    print(f"Free wheels: ideal inside {inside:g} turns, outside {outside:g} turns; locked turns must match.")

    kraft = material("Boxboard", (0.50, 0.30, 0.13), (6, 14, 14), 0.014)
    blue = material("Blue cardboard", (0.036, 0.28, 0.63), (9, 9, 22), 0.009)
    tape = material("Yellow rim marks and stops", (0.83, 0.57, 0.035), (12, 12, 12), 0.003)
    wood = material("Bamboo axle", (0.65, 0.43, 0.22), (21, 1, 21), 0.005)
    green = material("Green straw", (0.09, 0.43, 0.25), (9, 9, 9), 0.006)
    deck_bottom = radius + d["sleeve_outer"]
    body_top = deck_bottom + body_height
    box("Box body", (0, 0, deck_bottom + body_height / 2), (body_length, width, body_height), kraft, 0.025)
    box("Cardboard handle", (body_length / 2 + 2.8, 0, body_top - 0.14), (6, 1.8, 0.28), kraft, 0.03)
    box("Centre mark", (0, 0, body_top + 0.015), (0.34, 0.28, 0.03), tape, 0)
    axle = flat_disc("Skewer", (0, 0, radius), d["axle_radius"], d["axle_length"], wood)
    axle.rotation_euler.x = -pi / 2
    _ring("Straw sleeve", (0, -sleeve / 2, radius), d["sleeve_outer"], d["sleeve_inner"], sleeve, green)
    for side in (-1, 1):
        y = side * track / 2
        wheel_inner = d["sleeve_inner"] if side == 1 else d["axle_radius"]
        wheel = _ring(
            "Free wheel" if side == 1 else "Fixed wheel",
            (0, y - thickness / 2, radius),
            radius,
            wheel_inner,
            thickness,
            blue,
        )
        check_length("Wheel contact", mesh_extent(wheel, 2)[0], 0)
        box("Rim counting mark", (0, y, 2 * radius + 0.013), (0.24, thickness + 0.02, 0.025), tape, 0)
        stop = flat_disc("Tape stop", (0, side * (track / 2 + 0.34), radius), 0.29, 0.25, tape)
        stop.rotation_euler.x = -pi / 2
        if side == -1:
            box("Fixed wheel tape bridge", (0.22, y - 0.23, radius), (0.14, 0.37, 0.22), tape, 0.02)
    floor = material("Grey floor", (0.62, 0.68, 0.74), (8, 8, 12), 0.008)
    box("Floor", (0, 0, -1), (100, 84, 2), floor, 0.08)
    angles = [-0.5 + index / 30 for index in range(31)]
    points = [(lane * sin(a), lane * (1 - cos(a))) for a in angles]
    for start, end in pairwise(points):
        plan_stroke("Arc tape", start, end, 0.012, tape, width=0.25)
    for position, power in [((-20, -14, 31), 4800), ((15, 17, 26), 2400)]:
        light(position, Vector((0, 0, 3)), power, 22)
