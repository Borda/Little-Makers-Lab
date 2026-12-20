"""Check the punched-strip card excavator and assemble its opening scene.

Purpose: Check the strip reader, bucket positions and actuator stroke limits.
Scope: Swept rigid geometry and ideal liquid displacement, without dynamics.
Usage: Run make model replaying-excavator or make render replaying-excavator.
Outputs: Log clearances and mark positions, then show the reader beside the model.
Failure: Raise ValueError on a blocked bucket or an actuator outside its live stroke.
Used by: The shared Blender studio.
"""

from math import cos, pi, radians, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _xy(x, z):
    return Vector((x, 0, z))


def _rotate(point, angle):
    return _xy(point.x * cos(angle) - point.z * sin(angle), point.x * sin(angle) + point.z * cos(angle))


def _rod(name, start, end, radius, finish):
    delta = end - start
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=radius, depth=delta.length, location=(end + start) / 2)
    obj = bpy.context.object
    obj.name = name
    obj.rotation_euler = delta.to_track_quat("Z", "Y").to_euler()
    obj.data.materials.append(finish)


def _actuator(start, end, colour, plastic):
    axis = (end - start).normalized()
    nozzle = start - axis * 1.45
    flange = start + axis * 5.65
    _rod("Nozzle", nozzle, nozzle + axis * 0.9, 0.24, plastic)
    _rod("Syringe barrel", nozzle + axis * 0.9, flange, 0.84, plastic)
    _rod("Plunger shaft", flange, end, 0.24, colour)
    _rod("Thumb pad", end - axis * 0.18, end, 0.95, colour)
    return nozzle


def assemble() -> None:
    """Check all allowed joint settings and show both actuators at the start."""
    d = dimensions()
    hinge = _xy(0, d["base"][2])
    pin = _xy(*d["boom_fixed"])
    lower, _, upper = d["boom_angles"]
    depth, width, wall = d["bucket"]
    open_angle, curl_angle = d["bucket_open"], d["bucket_curl"]
    stroke_volume = pi * (d["bore"] / 2) ** 2

    def pose(b, c):
        boom, relative = radians(b), radians(c)
        joint = hinge + _rotate(_xy(d["boom"], 0), boom)
        a = hinge + _rotate(_xy(d["boom_pin"], 0), boom)
        bt = hinge + _rotate(_xy(d["bucket_fixed"], 0), boom)
        bp = joint + _rotate(_xy(0, d["bucket_crank"]), boom + relative)
        lip = joint + _rotate(_xy(-depth, 0), boom + relative)
        return joint, a, bt, bp, lip

    for b in range(lower, upper + 1):
        for c in range(curl_angle, open_angle + 1):
            joint, a, bt, bp, lip = pose(b, c)
            for path in ((a - pin).length, (bp - bt).length):
                volume = (path - d["pin_minimum"]) * stroke_volume
                if not 0 < volume < 10:
                    raise ValueError(f"Plunger outside barrel at {b}°, {c}°: {path:.2f} cm")
            if min(joint.z, lip.z) < 0:
                raise ValueError(f"Bucket floor hits tray at {b}°, {c}°")
    for b in d["boom_angles"]:
        joint, a, bt, bp, lip = pose(b, open_angle)
        _, _, _, curl_pin, _ = pose(b, curl_angle)
        print(
            f"Boom {b:+}°: cylinder A {(a - pin).length:.2f} cm, open lip x={lip.x:.2f}, z={lip.z:.2f} cm; "
            f"cylinder B {(bp - bt).length:.2f}–{(curl_pin - bt).length:.2f} cm."
        )
    joint, a, bt, bp, _ = pose(lower, open_angle)
    strip_width, strip_length, row_pitch, hole_diameter = d["strip"]
    channel_width, window_height = d["reader"]
    if not strip_width < channel_width < strip_width + 0.3 or not hole_diameter < window_height < row_pitch:
        raise ValueError("The sleeve must pass the strip and reveal just one row.")
    if strip_length < 6 * row_pitch:
        raise ValueError("The strip needs room for four rows and two ends.")
    print(f"Reader side play {channel_width - strip_width:.2f} cm; window {window_height:.2f} cm high.")
    required = max(
        (pose(upper, open_angle)[1] - pin).length - (a - pin).length,
        (pose(lower, curl_angle)[3] - bt).length - (bp - bt).length,
    )
    if required * stroke_volume >= d["control_water"]:
        raise ValueError("Control water runs out before the last mark.")

    cardboard = material("Corrugated kraft", (0.62, 0.34, 0.14), (12, 12, 12), 0.013)
    amber = material("Golden card boom", (0.88, 0.57, 0.13), (12, 12, 12), 0.013)
    grey = material("Slate tray", (0.15, 0.24, 0.29), (1, 1, 1), 0, 0.3)
    blue = material("Blue A", (0.04, 0.34, 0.66), (1, 1, 1), 0, 0.3)
    coral = material("Orange B", (0.82, 0.25, 0.07), (1, 1, 1), 0, 0.3)
    plastic = material("Milky plastic", (0.66, 0.82, 0.86), (1, 1, 1), 0, 0.3)
    paper = material("Crumpled paper", (0.94, 0.90, 0.72), (12, 12, 12), 0.03)
    bench = material("Limestone tabletop", (0.69, 0.64, 0.53), (12, 12, 12), 0.01)
    box("Table", (0, 0, -0.75), (155, 140, 1.5), bench, 0.05)
    box("Spill tray", (0, 0, 0.08), (39, 26, 0.16), grey, 0.08)
    box("Box base", (-7, 0, 4.5), d["base"], cardboard, 0.1)
    box("Cab", (-5.8, 0.9, 10.1), (4.8, 6, 2.2), amber, 0.07)
    for y in (-5.6, 5.6):
        box("Card track silhouette", (-7, y, 1.65), (13, 0.22, 2.8), grey, 0.1)
    boom = box("Card boom", (hinge + joint) / 2, (d["boom"] + 0.7, 0.48, 1.25), amber, 0.04)
    boom.rotation_euler.y = -radians(lower)
    box("Bucket floor", (joint.x - depth / 2, 0, joint.z), (depth, width, 0.18), cardboard, 0.02)
    for y in (-width / 2, width / 2):
        box("Bucket side", (joint.x - depth / 2, y, joint.z + wall / 2), (depth, 0.17, wall), amber, 0.025)
    box("Bucket back", (joint.x, 0, joint.z + wall / 2), (0.18, width, wall), cardboard, 0.02)
    _rod("Bucket crank", joint, bp, 0.20, amber)
    for mark, y, pair, finish in (("A", -2.0, (pin, a), blue), ("B", 2.0, (bt, bp), coral)):
        mount, tip = [p + Vector((0, y, 0)) for p in pair]
        for joint_pin in (mount, tip):
            _rod("Paper pin spacer", joint_pin, joint_pin - Vector((0, y, 0)), 0.18, cardboard)
        nozzle = _actuator(mount, tip, finish, plastic)
        control = Vector((-6, -8 if mark == "A" else 8, 1.2))
        _actuator(control, control + Vector((9, 0, 0)), finish, plastic)
        route = bpy.data.curves.new("Water tube " + mark, "CURVE")
        route.dimensions = "3D"
        route.bevel_depth = 0.26
        spline = route.splines.new("BEZIER")
        end = control - Vector((1.45, 0, 0))
        points = [nozzle, nozzle - Vector((1, 0, 0)), Vector((-10, control.y * 0.7, 0.7)), end - Vector((2, 0, 0)), end]
        spline.bezier_points.add(len(points) - 1)
        for point, position in zip(spline.bezier_points, points):
            point.co = position
            point.handle_left_type = point.handle_right_type = "AUTO"
        route.materials.append(finish)
        bpy.context.collection.objects.link(bpy.data.objects.new("Hose " + mark, route))
    for p, r in ((hinge, 0.3), (joint, 0.26)):
        _rod("Split pin", p - Vector((0, 0.5, 0)), p + Vector((0, 0.5, 0)), r, grey)
    box("Reader backing", (-5, -12, 0.25), (channel_width + 2, 5, 0.18), cardboard, 0.02)
    box("Punched card strip", (-5, -12, 0.40), (strip_width, strip_length, 0.12), paper, 0.02)
    for x in (-5 - channel_width / 2 - 0.3, -5 + channel_width / 2 + 0.3):
        box("Reader side guide", (x, -12, 0.42), (0.6, 5, 0.22), blue, 0.02)
    for y in (-12 - (2.5 + window_height / 2) / 2, -12 + (2.5 + window_height / 2) / 2):
        box("Reader window mask", (-5, y, 0.56), (channel_width + 1.2, 2.5 - window_height / 2, 0.16), blue, 0.02)
    # Dark recessed marks convey the hole pattern in the finished viewing scene.
    for track, row in ((0, 2), (0, 3), (1, 2)):
        x = -7 + 4 * track
        y = -16 + row_pitch * row
        if abs(y + 12) < window_height / 2 or abs(y + 12) > 2.5:
            _rod("Visible card hole", Vector((x, y, 0.45)), Vector((x, y, 0.47)), hole_diameter / 2, grey)
    bpy.ops.mesh.primitive_ico_sphere_add(
        subdivisions=2, radius=d["ball_diameter"] / 2, location=(joint.x - 2, 0, joint.z + 1)
    )
    bpy.context.object.data.materials.append(paper)
    box("Catch dish bottom", (11.8, 0, 0.28), (5.0, 6.2, 0.26), grey, 0.03)
    for y in (-3.05, 3.05):
        box("Catch dish side", (11.8, y, 0.6), (5.0, 0.18, 0.75), plastic, 0.025)
    light((-20, -15, 39), (0, 0, 4), 13000, 25)
    light((20, 12, 33), (0, 0, 6), 8600, 21)
