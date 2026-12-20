"""Check the actuator travel and render the stationary hydraulic tipper.

Purpose: Check the unloaded tipper at every marked control stroke.
Scope: Model rigid attachment dimensions and equal-bore ideal water displacement.
Usage: Run make model hydraulic-dump-truck or make render hydraulic-dump-truck.
Outputs: Log each predicted angle and assemble a Blender scene at an intermediate stroke.
Failure: Raise ValueError when water volume, ridge contact or clearance fails.
Used by: The shared Blender studio.
"""

from math import atan, cos, degrees, pi, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _cylinder(name, start, end, radius, finish):
    delta = Vector(end) - Vector(start)
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=32, radius=radius, depth=delta.length, location=Vector(start) + delta / 2
    )
    obj = bpy.context.object
    obj.name = name
    obj.rotation_euler = delta.to_track_quat("Z", "Y").to_euler()
    obj.data.materials.append(finish)


def assemble() -> None:
    """Check all four marks and show the roof contact at the middle of the range."""
    d = dimensions()
    hinge, _, height = d["axle"]
    contact_x = hinge + d["lift_offset"]
    cap_x, cap_y, cap_z = d["cap"]
    volume_per_cm = pi * (d["bore"] / 2) ** 2
    tip_z = height - cap_z - d["tip_to_pad"]
    last_stroke = max(d["strokes"])
    if not (
        0 < d["water_ml"] - last_stroke * volume_per_cm
        and d["water_ml"] < 10
        and last_stroke / d["lift_offset"] < cap_z / (cap_x / 2)
        and abs(d["barrel_y"]) - d["barrel_radius"] > d["base"][1] / 2
        and abs(d["barrel_y"]) + d["pad_radius"] < d["bed"][1] / 2
        and tip_z > 2
    ):
        raise ValueError("Check reservoir, roof contact, plunger side clearance or hose exit.")
    for stroke in d["strokes"]:
        print(
            f"Stroke {stroke:.0f} cm: angle {degrees(atan(stroke / d['lift_offset'])):.2f}°, "
            f"transfer {stroke * volume_per_cm:.2f} ml."
        )

    amber = material("Brown corrugated card", (0.61, 0.34, 0.15), (10, 14, 14), 0.012)
    lime = material("Green cab", (0.23, 0.44, 0.16), (12, 12, 12), 0.012)
    grey = material("Charcoal card", (0.09, 0.12, 0.12), (10, 10, 10), 0.010)
    yellow = material("Masking tape", (0.89, 0.69, 0.22), (12, 12, 12), 0.007)
    water = material("Blue hose", (0.14, 0.50, 0.71), (1, 1, 1), 0, 0.24)
    plastic = material("Milky plastic", (0.69, 0.85, 0.91), (1, 1, 1), 0, 0.24)
    table = material("Limestone tabletop", (0.72, 0.68, 0.58), (8, 8, 10), 0.008)
    box("Table", (0, 0, -0.75), (155, 140, 1.5), table, 0.05)
    box("Spill tray", (-0.5, -2.5, 0.1), (29, 22, 0.2), grey, 0.1)
    box("Box chassis", (0, 0, height / 2 + 0.2), d["base"], amber, 0.08)
    box("Cab", (7.5, 0, height + 1.7), (4.8, 7.8, 3), lime, 0.1)
    box("Cab window", (7.5, -3.92, height + 2.2), (3.4, 0.09, 1.25), grey, 0.03)
    for x in (-7.5, 7.5):
        for y in (-1, 1):
            _cylinder("Fixed card wheel", (x, y * 4, 2.1), (x, y * 4.12, 2.1), 1.7, grey)
    stroke = d["strokes"][2]
    angle = atan(stroke / d["lift_offset"])
    half, width, thickness = d["bed"][0] / 2, d["bed"][1], d["bed"][2]
    bed = box(
        "Card load bed",
        (hinge + half * cos(angle), 0, height + 0.2 + half * sin(angle) + thickness / 2),
        (2 * half, width, thickness),
        amber,
        0.025,
    )
    bed.rotation_euler.y = -angle
    _cylinder("Tape hinge crease", (hinge, -6.5, height + 0.2), (hinge, 6.5, height + 0.2), 0.13, yellow)

    y = d["barrel_y"]
    tip = (contact_x, y, tip_z + 0.2)
    pad_z = height + 0.2 + stroke - cap_z
    barrel_lo = tip_z + 1.0
    barrel_hi = barrel_lo + d["barrel_length"]
    _cylinder("Output nozzle", tip, (contact_x, y, barrel_lo), 0.22, plastic)
    _cylinder("Output barrel", (contact_x, y, barrel_lo), (contact_x, y, barrel_hi), d["barrel_radius"], plastic)
    _cylinder("Output shaft", (contact_x, y, barrel_hi), (contact_x, y, pad_z), 0.25, water)
    _cylinder("Output pad", (contact_x, y, pad_z - 0.15), (contact_x, y, pad_z), d["pad_radius"], plastic)
    box("Body tape", (contact_x, -4.9, barrel_lo + 2.2), (2.7, 1.65, 0.75), yellow, 0.03)
    vertices = [
        (contact_x + x, y + side, pad_z + z)
        for side in (-cap_y / 2, cap_y / 2)
        for x, z in ((-cap_x / 2, 0), (cap_x / 2, 0), (0, cap_z))
    ]
    mesh = bpy.data.meshes.new("Folded roof")
    mesh.from_pydata(vertices, [], [(0, 2, 1), (3, 4, 5), (0, 1, 4, 3), (0, 3, 5, 2), (1, 2, 5, 4)])
    mesh.update()
    mesh.materials.append(yellow)
    roof = bpy.data.objects.new("Plunger roof ridge", mesh)
    bpy.context.collection.objects.link(roof)

    ax, ay, az = -3.0, -10.0, 1.2
    _cylinder("Control nozzle", (ax, ay, az), (ax + 0.9, ay, az), 0.22, plastic)
    _cylinder("Control barrel", (ax + 0.9, ay, az), (ax + 7.1, ay, az), 0.85, plastic)
    _cylinder("Control shaft", (ax + 7.1, ay, az), (ax + 9.6, ay, az), 0.25, water)
    _cylinder("Control pad", (ax + 9.6, ay, az), (ax + 9.8, ay, az), 1.08, plastic)
    route = bpy.data.curves.new("Water hose", "CURVE")
    route.dimensions = "3D"
    route.bevel_depth = 0.29
    route.bevel_resolution = 4
    spline = route.splines.new("BEZIER")
    points = [
        tip,
        (contact_x, y, 1.5),
        (-10, -5.5, 0.7),
        (-11.5, -9, 0.6),
        (-8, -11.2, 0.7),
        (ax - 1, ay, az),
        (ax, ay, az),
    ]
    spline.bezier_points.add(len(points) - 1)
    for point, position in zip(spline.bezier_points, points):
        point.co = position
        point.handle_left_type = point.handle_right_type = "AUTO"
    route.materials.append(water)
    bpy.context.collection.objects.link(bpy.data.objects.new("Flexible water tubing", route))
    box("Stroke ruler", (3, -11.75, 0.27), (10, 1.15, 0.12), yellow, 0.04)
    for tick in range(10):
        box("Ruler tick", (tick - 1.5, -11.7, 0.34), (0.05, 0.48, 0.02), grey, 0.01)
    light((-20, -15, 38), (0, 0, 4), 11500, 25)
    light((15, 14, 32), (0, 0, 5), 8300, 22)
