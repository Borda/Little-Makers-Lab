"""Check the two-joint card excavator and assemble its opening scene.

Purpose: Check the feed lip, bucket positions and actuator length limits.
Scope: Swept rigid geometry and ideal liquid displacement, without dynamics.
Usage: Run make model two-joint-excavator or make render two-joint-excavator.
Outputs: Log endpoint and swept clearances, then place the model at pickup.
Failure: Raise ValueError on a blocked bucket or an actuator outside its live stroke.
Used by: The shared Blender studio.
"""

from math import cos, pi, radians, sin, sqrt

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
    joint, a, bt, bp, lip = pose(lower, open_angle)
    ramp_x, ramp_z = d["ramp_edge"]
    ramp_length, ramp_width, ramp_thickness = d["ramp_size"]
    straw_length, straw_diameter = d["gate_straw"]
    dish_length, dish_width, dish_height = d["dish_size"]
    ball_diameter = d["ball_diameter"]
    if not (0 < lip.x - ramp_x < 0.25 and 0 < ramp_z - lip.z < 0.25 and width >= ramp_width > ball_diameter):
        raise ValueError("The feed edge must sit just above the open mouth.")
    if not (straw_length > ramp_width and 0 < straw_diameter < ball_diameter):
        raise ValueError("The straw must span the ramp and leave a grip at both ends.")
    dish_near = ramp_x + 0.1
    _, _, _, _, unload_lip = pose(upper, open_angle)
    if not (dish_near < unload_lip.x < dish_near + dish_length and dish_height < lip.z and dish_width > width):
        raise ValueError("The shallow dish must clear the ramp and catch beneath the raised mouth.")
    required = max(
        (pose(upper, open_angle)[1] - pin).length - (a - pin).length,
        (pose(lower, curl_angle)[3] - bt).length - (bp - bt).length,
    )
    if required * stroke_volume >= d["control_water"]:
        raise ValueError("Control water runs out before the last mark.")
    print(f"Pickup gap {lip.x - ramp_x:.2f} cm horizontally, {ramp_z - lip.z:.2f} cm vertically.")

    cardboard = material("Corrugated kraft", (0.62, 0.34, 0.14), (12, 12, 12), 0.013)
    amber = material("Golden card boom", (0.88, 0.57, 0.13), (12, 12, 12), 0.013)
    grey = material("Slate tray", (0.15, 0.24, 0.29), (1, 1, 1), 0, 0.3)
    blue = material("Blue A", (0.04, 0.34, 0.66), (1, 1, 1), 0, 0.3)
    coral = material("Orange B", (0.82, 0.25, 0.07), (1, 1, 1), 0, 0.3)
    plastic = material("Milky plastic", (0.66, 0.82, 0.86), (1, 1, 1), 0, 0.3)
    paper = material("Crumpled paper", (0.94, 0.90, 0.72), (12, 12, 12), 0.03)
    bench = material("Limestone tabletop", (0.69, 0.64, 0.53), (12, 12, 12), 0.01)
    box("Table", (0, 0, -0.91), (155, 140, 1.5), bench, 0.05)
    box("Spill tray", (0, 0, -0.08), (39, 26, 0.16), grey, 0.08)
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
    # Place the upper feed surface at the measured lip, including the card thickness.
    pitch = radians(d["ramp_pitch"])
    edge = _xy(ramp_x, ramp_z)
    ramp_center = edge + _rotate(_xy(-ramp_length / 2, -ramp_thickness / 2), -pitch)
    ramp = box("Card feed ramp", tuple(ramp_center), tuple(d["ramp_size"]), cardboard, 0.02)
    ramp.rotation_euler.y = pitch
    support = edge + _rotate(_xy(-ramp_length + 0.8, -ramp_thickness), -pitch)
    box("Ramp block", (support.x - 0.65, 0, support.z / 2), (1.3, ramp_width, support.z), cardboard, 0.02)
    straw_radius = straw_diameter / 2
    ball_radius = ball_diameter / 2
    setback = 0.9
    straw = edge + _rotate(_xy(-setback, straw_radius), -pitch)
    straw_half = Vector((0, straw_length / 2, 0))
    _rod("Lift-out straw", straw - straw_half, straw + straw_half, straw_radius, blue)
    stop = edge + _rotate(_xy(-setback + straw_radius + 0.1, 0.35), -pitch)
    for y in (-(ramp_width / 2 - 0.25), ramp_width / 2 - 0.25):
        tab = box("Straw stop tab", (stop.x, y, stop.z), (0.2, 0.5, 0.7), cardboard, 0.015)
        tab.rotation_euler.y = pitch
    ball = edge + _rotate(_xy(-setback - 2 * sqrt(straw_radius * ball_radius), ball_radius), -pitch)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=ball_radius, location=ball)
    bpy.context.object.data.materials.append(paper)
    dish_center = dish_near + dish_length / 2
    box("Catch dish bottom", (dish_center, 0, 0.13), (dish_length, dish_width, 0.26), grey, 0.03)
    for y in (-(dish_width - 0.18) / 2, (dish_width - 0.18) / 2):
        box("Catch dish side", (dish_center, y, dish_height / 2), (dish_length, 0.18, dish_height), plastic, 0.025)
    for x in (dish_near + 0.09, dish_near + dish_length - 0.09):
        box("Catch dish end", (x, 0, dish_height / 2), (0.18, dish_width - 0.36, dish_height), plastic, 0.025)
    print(f"Ramp {ramp_length:.1f} × {ramp_width:.1f} cm; straw grip {(straw_length - ramp_width) / 2:.2f} cm per end.")
    print(f"Dish rim {dish_height:.1f} cm high; lip at A2 x={unload_lip.x:.2f} cm inside dish.")
    light((-20, -15, 39), (0, 0, 4), 13000, 25)
    light((20, 12, 33), (0, 0, 6), 8600, 21)
