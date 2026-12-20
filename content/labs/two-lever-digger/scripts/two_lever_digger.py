"""Check the cardboard digger's joint ranges and assemble its opening scene.

Purpose: Check the fixed-axis control range and side target offset.
Scope: Swept rigid geometry with zero lateral play.
Usage: Run make model two-lever-digger or make render two-lever-digger.
Outputs: Log heights, centreline offset and minimum lever separation.
Failure: Raise ValueError if the bucket hits the table or if the levers clash.
Used by: The shared Blender studio.
"""

from math import cos, radians, sin

from geometry import smooth_cylinder
from mathutils import Vector
from studio import box, dimensions, light, material


def _local(point, angle):
    """Rotate a local side-view point around the parallel pin axes."""
    x, y, z = point
    a = radians(angle)
    return Vector((x * cos(a) - z * sin(a), y, x * sin(a) + z * cos(a)))


def assemble() -> None:
    """Check all allowed poses and draw the fixed base and the two controls."""
    d = dimensions()
    hinge = Vector((0, -6.0, d["base"][2]))
    depth, width, wall = d["bucket"]
    boom_length = d["boom"]
    a0, _, a2 = d["boom_angles"]
    b0, _, b2 = d["bucket_angles"]
    lever_a, lever_b = d["lever_lengths"]
    target_y = hinge.y - 0.8 - width / 2

    def links(a, b):
        """Locate the tips and bucket lip in one pair of settings."""
        joint = hinge + _local((boom_length, 0, 0), a)
        lip = joint + _local((-depth, 0, 0), a + b)
        a_tip = hinge + _local((0, 0, lever_a), a)
        b_tip = joint + _local((0, -0.5, lever_b), a + b)
        return joint, lip, a_tip, b_tip

    if d["side_mark"] <= width / 2:
        raise ValueError("The side target overlaps the bucket centreline.")
    floor = float("inf")
    gap = float("inf")
    for a in range(a0, a2 + 1):
        for b in range(b0, b2 + 1):
            joint, lip, a_tip, b_tip = links(a, b)
            floor = min(floor, joint.z, lip.z)
            # If the horizontal envelopes are separate, the levers cannot collide.
            gap = min(gap, min(joint.x, b_tip.x) - max(hinge.x, a_tip.x))
    if floor <= 0.20 or gap <= 1.5:
        raise ValueError("The bucket or levers hit another part within the controls' range.")
    print(f"Lowest bucket floor: {floor:.2f} cm; lever horizontal axis gap: {gap:.2f} cm.")
    print(f"Bucket centreline y={target_y:.2f} cm; side target is {d['side_mark']:.2f} cm away.")

    card = material("Kraft", (0.63, 0.35, 0.15), (10, 10, 10), 0.018)
    amber = material("Gold", (0.86, 0.58, 0.16), (12, 12, 12), 0.013)
    blue = material("Lever A", (0.05, 0.38, 0.65), (1, 1, 1), 0)
    orange = material("Lever B", (0.82, 0.25, 0.08), (1, 1, 1), 0)
    grey = material("Pin", (0.25, 0.31, 0.32), (1, 1, 1), 0)
    light_card = material("Paper targets", (0.88, 0.88, 0.72), (1, 1, 1), 0)
    tabletop = material("Wooden table", (0.62, 0.52, 0.43), (18, 18, 18), 0.02)

    def bar(name, start, end, size, finish):
        """Place a rectangular strip between its pin and outer tip."""
        part = box(name, (start + end) / 2, (size, 0.45, (end - start).length + 0.5), finish, 0.035)
        part.rotation_euler = (end - start).to_track_quat("Z", "Y").to_euler()

    a, b = a0, 0
    joint, lip, a_tip, b_tip = links(a, b)
    box("Table", (0, 0, -0.8), (140, 110, 1.55), tabletop, 0.05)
    box("Card mat", (0, -3, 0.01), (35, 29, 0.15), card, 0.02)
    box("Box", (-7, 0, 4.5), d["base"], card, 0.08)
    box("Cab", (-5.8, 0, 10.1), (4.8, 5.7, 2.2), amber, 0.06)
    bar("Boom", hinge, joint, 1.3, amber)
    bar("A lever", hinge, a_tip, 1.05, blue)
    bar("B lever", joint + Vector((0, -0.5, 0)), b_tip, 1.05, orange)
    local_parts = [
        ("Floor", (-depth / 2, -width / 2 - 0.8, 0), (depth, width, 0.17), card),
        ("Back", (0, -width / 2 - 0.8, wall / 2), (0.17, width, wall), amber),
    ]
    for y in (-0.8, -width - 0.8):
        local_parts.append(("Side", (-depth / 2, y, wall / 2), (depth, 0.17, wall), card))
    for label, centre, size, finish in local_parts:
        part = box(label, joint + _local(centre, a + b), size, finish, 0.02)
        part.rotation_euler.y = -radians(a + b)
    dot = smooth_cylinder(
        "Bucket centre dot", joint + _local((-depth / 2, -width / 2 - 0.8, 0.10), a + b), 0.2, 0.025, orange, sides=20
    )
    dot.rotation_euler.y = -radians(a + b)
    for pin in (hinge, joint):
        shaft = smooth_cylinder("Split pin", pin, 0.19, 1.35, grey, sides=24)
        shaft.rotation_euler.x = radians(90)
    for y in (target_y, target_y - d["side_mark"]):
        x = (joint.x + lip.x) / 2
        smooth_cylinder("Paper target", (x, y, 0.12), 1.25, 0.05, light_card, sides=40)
        smooth_cylinder("Target dot", (x, y, 0.16), 0.20, 0.025, orange, sides=20)
    light((-20, -20, 35), (0, 0, 5), 11000, 25)
    light((22, 12, 30), (0, 0, 5), 8000, 18)
