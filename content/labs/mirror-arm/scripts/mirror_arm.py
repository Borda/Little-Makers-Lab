"""Check and render two mechanically matched hydraulic arms.

Purpose: Model how matched cylinders move corresponding joints through shared water circuits.
Scope: Swept rigid geometry and volume displacement without friction or leakage.
Usage: Run make model mirror-arm or make render mirror-arm.
Outputs: Log predicted follower angles and render the two start positions.
Failure: Raise ValueError when the follower's motion would exceed its cylinder envelope.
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
    """Check that each recorded master angle has a corresponding follower pose."""
    d = dimensions()
    hinge = _xy(0, d["base"][2])
    fixed = _xy(*d["base_pin"])
    master = tuple(d["master_start"])
    follower = tuple(d["follower_start"])
    half_gap = d["gap"] / 2

    def pose(b, c):
        base_angle, relative = radians(b), radians(c)
        joint = hinge + _rotate(_xy(d["boom"], 0), base_angle)
        tip = joint + _rotate(_xy(d["end_link"], 0), base_angle + relative)
        lower = hinge + _rotate(_xy(d["boom_pin"], 0), base_angle)
        upper = hinge + _rotate(_xy(d["elbow_pin"], 0), base_angle)
        crank = joint + _rotate(_xy(0, d["crank"]), base_angle + relative)
        return joint, tip, lower, upper, crank

    def lengths(angles):
        _, _, lower, upper, crank = pose(*angles)
        return (lower - fixed).length, (crank - upper).length

    total = [a + b for a, b in zip(lengths(master), lengths(follower))]
    for joint_index, tested in enumerate(d["master_trials"]):
        set_a = list(master)
        set_a[joint_index] = tested
        required = total[joint_index] - lengths(set_a)[joint_index]
        lo, hi = sorted((master[joint_index], follower[joint_index]))
        set_b = list(follower)
        set_b[joint_index] = lo
        low_length = lengths(set_b)[joint_index]
        set_b[joint_index] = hi
        high_length = lengths(set_b)[joint_index]
        if not min(low_length, high_length) <= required <= max(low_length, high_length):
            raise ValueError(f"No follower angle for master joint {joint_index + 1}")
        for _ in range(25):
            guess = (lo + hi) / 2
            set_b[joint_index] = guess
            if (lengths(set_b)[joint_index] < required) == (low_length < high_length):
                lo = guess
            else:
                hi = guess
        print(
            f"Joint {joint_index + 1}: master {master[joint_index]:+.1f}° → {tested:+.1f}°, "
            f"follower {follower[joint_index]:+.1f}° → {set_b[joint_index]:+.2f}°."
        )
        for angle_pair in (set_a, set_b, master, follower):
            for length in lengths(angle_pair):
                ml = (length - d["collapsed_pins"]) * pi * (d["bore"] / 2) ** 2
                if not 0 < ml < 10:
                    raise ValueError(f"Pin spacing {length:.2f} cm exceeds live cylinder travel")

    kraft = material("Brown card", (0.63, 0.37, 0.17), (10, 12, 12), 0.012)
    amber = material("Golden links", (0.82, 0.52, 0.13), (12, 12, 12), 0.013)
    grey = material("Slate tray", (0.19, 0.28, 0.31), (1, 1, 1), 0, 0.32)
    blue = material("Lower circuit", (0.07, 0.39, 0.63), (1, 1, 1), 0, 0.31)
    coral = material("Upper circuit", (0.84, 0.26, 0.08), (1, 1, 1), 0, 0.29)
    plastic = material("Milky plastic", (0.67, 0.83, 0.86), (1, 1, 1), 0, 0.26)
    table = material("Pale limestone", (0.71, 0.66, 0.58), (9, 10, 10), 0.01)
    box("Table", (0, 0, -0.75), (155, 140, 1.5), table, 0.07)
    box("Spill tray", (0, 0, 0.1), (44, 32, 0.2), grey, 0.1)
    nozzles: list[list[Vector]] = [[], []]
    for mark, y, angles in (("A", -half_gap, master), ("B", half_gap, follower)):
        box(f"Box {mark}", (-6, y, 4.5), d["base"], kraft, 0.08)
        offset = Vector((0, y, 0))
        joint, tip, lower, upper, crank = [p + offset for p in pose(*angles)]
        links = (
            (hinge + offset, joint, radians(angles[0]), d["boom"]),
            (joint, tip, radians(sum(angles)), d["end_link"]),
        )
        for first, last, angle, length in links:
            part = box(f"Card link {mark}", (first + last) / 2, (length + 0.5, 0.58, 1.3), amber, 0.045)
            part.rotation_euler.y = -angle
            _rod("Joint pin", first - Vector((0, 0.47, 0)), first + Vector((0, 0.47, 0)), 0.23, grey)
        _rod("Elbow tab", joint, crank, 0.21, kraft)
        pair = ((fixed + offset, lower, blue, -1.9), (upper, crank, coral, 1.9))
        for index, (first, last, colour, side) in enumerate(pair):
            spacing = Vector((0, side, 0))
            _rod("Pivot spacer", first, first + spacing, 0.17, kraft)
            _rod("Pivot spacer", last, last + spacing, 0.17, kraft)
            nozzles[index].append(_actuator(first + spacing, last + spacing, colour, plastic))
        bpy.ops.object.text_add(location=(-10, y - 1.1, 9.02))
        bpy.context.object.data.body = mark
        bpy.context.object.data.size = 2
        bpy.context.object.data.materials.append(grey)
    for index, colour in enumerate((blue, coral)):
        start, end = nozzles[index]
        side = -15 if index == 0 else -2
        points = [
            start,
            start + Vector((-1.4, 0, -0.4)),
            Vector((side, start.y, 0.6)),
            Vector((side, end.y, 0.6)),
            end + Vector((-1.4, 0, -0.4)),
            end,
        ]
        hose = bpy.data.curves.new("Circuit tube", "CURVE")
        hose.dimensions = "3D"
        hose.bevel_depth = 0.27
        spline = hose.splines.new("BEZIER")
        spline.bezier_points.add(len(points) - 1)
        for node, position in zip(spline.bezier_points, points):
            node.co = position
            node.handle_left_type = node.handle_right_type = "AUTO"
        hose.materials.append(colour)
        bpy.context.collection.objects.link(bpy.data.objects.new("Flexible connector", hose))
    light((-20, -15, 41), (0, 0, 4), 13000, 25)
    light((20, 12, 34), (0, 0, 5), 8900, 24)
