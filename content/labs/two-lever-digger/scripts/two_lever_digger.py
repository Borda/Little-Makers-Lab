"""Check the cardboard digger's joint ranges and assemble its opening scene.

Purpose: Check the start pose, the lift, the bucket range and the side target.
Scope: Swept rigid geometry with zero lateral play.
Usage: Run make model two-lever-digger or make render two-lever-digger.
Outputs: Log the start angle, heights, sideways gap and lever separation.
Failure: Raise ValueError if a part hits the box or table or a target is misplaced.
Used by: The shared Blender studio.
"""

from math import asin, atan2, cos, degrees, hypot, radians, sin

import bpy
from geometry import smooth_cylinder
from mathutils import Vector
from studio import box, dimensions, light, material


def _local(point, angle):
    """Rotate a local side-view point around the parallel pin axes."""
    x, y, z = point
    a = radians(angle)
    return Vector((x * cos(a) - z * sin(a), y, x * sin(a) + z * cos(a)))


def _start_angle(arm, inset, height):
    """Find the arm angle at which the back corner of the bucket touches the table."""
    reach = arm + inset
    return degrees(atan2(inset, reach) - asin(height / hypot(reach, inset)))


def _number(text: str, place: tuple[float, float, float], ink: bpy.types.Material) -> None:
    """Write the number of a target flat on the paper."""
    curve = bpy.data.curves.new(f"Target {text}", "FONT")
    curve.body = text
    curve.size = 3.4
    curve.align_x = curve.align_y = "CENTER"
    curve.materials.append(ink)
    label = bpy.data.objects.new(f"Target {text}", curve)
    bpy.context.collection.objects.link(label)
    label.location = place


def assemble() -> None:
    """Check all allowed poses and draw the digger resting at its start."""
    d = dimensions()
    depth, width, wall = d["bucket"]
    inset, arm, strip = d["pin_inset"], d["arm"], d["strip"]
    lever_a, lever_b = d["levers"]
    face = -d["base"][1] / 2
    hinge = Vector((-d["hinge"][0], face - 0.15, d["hinge"][1]))
    start = _start_angle(arm, inset, hinge.z)
    level = d["arm_level"]
    b0, b2 = d["bucket_angles"]

    def corners(a, b):
        """Locate the bucket's side corners and both lever tips."""
        joint = hinge + _local((arm, 0, 0), a)
        side = [(inset - depth, -inset), (inset, -inset), (inset, wall - inset), (inset - depth, wall - inset)]
        points = [joint + _local((x, 0, z), a + b) for x, z in side]
        a_tip = hinge + _local((0, 0, lever_a), a)
        b_tip = joint + _local((inset, 0, lever_b - inset), a + b)
        return joint, points, a_tip, b_tip

    floor = box_gap = lever_gap = float("inf")
    steps = 40
    for i in range(steps + 1):
        a = start + (level - start) * i / steps
        for b in range(b0, b2 + 1):
            _, points, a_tip, b_tip = corners(a, b)
            floor = min(floor, *(p.z for p in points))
            box_gap = min(box_gap, *(p.x for p in points))
            lever_gap = min(lever_gap, b_tip.x - max(a_tip.x, hinge.x))
    if floor < -0.1 or box_gap < 1 or lever_gap < 3:
        raise ValueError("The bucket or levers hit another part within the controls' range.")
    lift = corners(level, 0)[1][1].z
    side_gap = d["target_gap"]
    if side_gap <= strip:
        raise ValueError("The side target touches the first target or the arm covers the gap.")
    print(f"Start angle {start:.1f} deg; lifted bucket floor {lift:.2f} cm above the table.")
    print(f"Lowest corner {floor:.2f} cm; gap to box {box_gap:.2f} cm; lever gap {lever_gap:.2f} cm.")
    print(f"The bucket stays {side_gap:.2f} cm from the side target in every pose.")

    kraft = material("Kraft", (0.63, 0.35, 0.15), (10, 10, 10), 0.018)
    amber = material("Card arm", (0.90, 0.60, 0.12), (12, 12, 12), 0.013)
    pale = material("Card bucket", (0.80, 0.58, 0.32), (12, 12, 12), 0.013)
    blue = material("Lever A", (0.05, 0.25, 0.65), (1, 1, 1), 0)
    red = material("Lever B", (0.75, 0.10, 0.05), (1, 1, 1), 0)
    grey = material("Pin", (0.45, 0.50, 0.52), (1, 1, 1), 0)
    dark = material("Drawn track", (0.10, 0.14, 0.17), (1, 1, 1), 0)
    sky = material("Drawn window", (0.55, 0.78, 0.90), (1, 1, 1), 0)
    white = material("Paper targets", (0.92, 0.92, 0.88), (1, 1, 1), 0)
    yellow = material("Tape", (0.90, 0.62, 0.10), (1, 1, 1), 0)
    tabletop = material("Table", (0.42, 0.55, 0.58), (18, 18, 18), 0.01)

    base_x, _, base_z = d["base"]
    box("Table", (0, 0, -0.8), (140, 110, 1.55), tabletop, 0.05)
    box("Box", (-base_x / 2, 0, base_z / 2), d["base"], kraft, 0.08)
    box("Window", (-10.3, face, 6.2), (4.6, 0.06, 3.4), sky, 0.02)
    box("Track", (-7.2, face, 1.85), (8.7, 0.06, 2.5), dark, 0.02)
    for x in (-11.55, -2.85):
        end = smooth_cylinder("Track end", (x, face, 1.85), 1.25, 0.06, dark, sides=40)
        end.rotation_euler.x = radians(90)
    for i in range(4):
        wheel = smooth_cylinder("Wheel", (-11.5 + 2.85 * i, face - 0.03, 1.85), 0.72, 0.06, grey, sides=32)
        wheel.rotation_euler.x = radians(90)
    for x in (-base_x, 0.0):
        side = -1 if x else 1
        box("Tape up", (x + side * 0.03, face + 2, 0.75), (0.05, 3.0, 1.5), yellow, 0.01)
        box("Tape flat", (x + side * 0.6, face + 2, 0.02), (1.2, 3.0, 0.05), yellow, 0.01)

    joint, _, _, _ = corners(start, 0)

    def placed(name, pivot, centre, size, finish):
        """Place a card part that turns with the arm at the start."""
        part = box(name, pivot + _local(centre, start), size, finish, 0.03)
        part.rotation_euler.y = -radians(start)

    placed("Arm", hinge, (arm / 2, -0.05, 0), (arm + strip, 0.16, strip), amber)
    placed("Lever A", hinge, (0, -0.05, (lever_a + strip / 2) / 2), (strip, 0.17, lever_a - strip / 2), blue)
    inner = 0.15
    middle = inset - depth / 2
    half = wall / 2 - inset
    placed("Floor", joint, (middle, inner + width / 2, -inset), (depth, width, 0.08), pale)
    placed("Back", joint, (inset, inner + width / 2, half), (0.08, width, wall), pale)
    for y in (inner, inner + width):
        placed("Side", joint, (middle, y, half), (depth, 0.08, wall), pale)
    free = lever_b - wall
    placed("Lever B", joint, (inset, inner + width / 2, wall - inset + free / 2), (0.1, d["lever_b_width"], free), red)
    for pin in (hinge, joint):
        shaft = smooth_cylinder("Split pin", pin + Vector((0, -0.18, 0)), 0.42, 0.10, grey, sides=24)
        shaft.rotation_euler.x = radians(90)
    size = d["target"]
    first = joint.y + inner + size / 2
    x = joint.x - 1.6
    for y in (first, first - size - side_gap):
        box("Paper target", (x, y, 0.03), (size, size, 0.03), white, 0.0)
    _number("2", (x - 0.6, first - size - side_gap, 0.05), dark)
    light((-20, -20, 35), (0, 0, 5), 11000, 25)
    light((22, 12, 30), (0, 0, 5), 8000, 18)
