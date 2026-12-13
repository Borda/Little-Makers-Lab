"""Build a compass beneath the test lead of a preassembled circuit kit.

Purpose: Give the lab opening an editable compass, insulated supports, visible insulated loop and control box.
Scope: Read representative centimetre dimensions. Compare three poses of the needle and measure the gap to the wire above it.
    The illustrated deflection is a sample observation. This scene does not calculate the magnetic field or prescribe wiring.
Usage: Run make model current-compass or make render current-compass from the repository root.
Outputs: Populate the shared Blender studio and print the verified dimensions and needle angles.
Failure: Raise an error if the support, compass, test lead or needle geometry misses its intended location.
Used by: The lab builder via tools/studio.py.
"""

from math import atan2, cos, degrees, isclose, radians, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _wire(name, points, radius, colour):
    """Follow an insulated lead through fixed points in the kit."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 4
    path = curve.splines.new("POLY")
    path.points.add(len(points) - 1)
    for vertex, point in zip(path.points, points):
        vertex.co = (*point, 1)
    obj = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(obj)
    curve.materials.append(colour)
    return path


def _disc(name, center, radius, height, colour):
    """Place a smooth circular compass part."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=radius, depth=height, location=center)
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(colour)
    for face in obj.data.polygons:
        face.use_smooth = len(face.vertices) == 4
    return obj


def _needle(name, center, length, angle, red, ivory):
    """Show two colours on the rotation axis of one pivoted needle."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(
        [(0, length / 2, 0), (-0.25, 0, 0), (0, -length / 2, 0), (0.25, 0, 0)],
        [],
        [(0, 1, 3), (2, 3, 1)],
    )
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.location = center
    obj.rotation_euler.z = -radians(angle)
    mesh.materials.append(red)
    mesh.materials.append(ivory)
    mesh.polygons[1].material_index = 1
    return obj


def assemble() -> None:
    """Check that the lead passes above the pivot while the three needles turn freely."""
    d = dimensions()
    blue = material("Compass bezel", (0.032, 0.33, 0.47), (6, 6, 15), 0.004)
    ivory = material("Compass dial", (0.94, 0.90, 0.74), (13, 13, 13), 0.002)
    red = material("Vermilion", (0.85, 0.07, 0.035), (12, 12, 12), 0.003)
    ink = material("Case and insulation", (0.036, 0.09, 0.11), (12, 12, 12), 0.005)
    frame = material("Pale blue bridge", (0.22, 0.64, 0.80), (7, 7, 18), 0.004)
    gold = material("Control box", (0.88, 0.47, 0.07), (6, 6, 13), 0.003)
    x, y = d["compass_center"]
    radius, height = d["compass_diameter"] / 2, d["compass_height"]
    before, after = d["bridge_y"]
    wire_z, wire_r = d["wire_z"], d["wire_radius"]

    _disc("Compass base", (x, y, height / 2), radius, height, blue)
    _disc("Dial face", (x, y, height), radius - 0.21, 0.04, ivory)
    needle_z = height + 0.07
    for i in range(24):
        angle = radians(i * 15)
        offset = radius - 0.38

        tick = box(
            "Tick", (x - offset * sin(angle), y + offset * cos(angle), height + 0.025), (0.045, 0.24, 0.012), ink, 0.003
        )
        tick.rotation_euler.z = angle
    _disc("Pivot cap", (x, y, needle_z + 0.02), 0.12, 0.06, gold)
    box("Enclosed kit", (-3.5, 1.6, 0.78), (7.4, 4.7, 1.56), gold, 0.32)
    box("Switch surround", (-3.65, 1.74, 1.58), (2.1, 1.45, 0.14), ink, 0.13)
    rocker = box("Rocker", (-3.65, 1.74, 1.73), (1.75, 1.1, 0.25), frame, 0.10)
    rocker.rotation_euler.x = radians(9)

    for post_y in (before, after):
        box("Support", (x, post_y, (wire_z - wire_r) / 2), (0.8, 0.55, wire_z - wire_r), frame, 0.08)
    lead = _wire(
        "Insulated test loop",
        [
            (0.05, 2.85, 0.78),
            (0.85, 4.10, 0.9),
            (2.38, 4.28, 1.4),
            (x, 3.95, wire_z),
            (x, after, wire_z),
            (x, before, wire_z),
            (x, -4.95, 1.4),
            (2.4, -5.6, 0.4),
            (0.7, -5.7, wire_r),
            (-6.7, -5.7, wire_r),
            (d["return_x"], -5.0, wire_r),
            (d["return_x"], y, wire_r),
            (d["return_x"], 0.65, wire_r),
            (-7.15, 0.65, 0.78),
        ],
        wire_r,
        ink,
    )

    # The supported straight segment crosses the rotation axis. Its lower edge must pass above the needle.
    start, end = [point.co for point in lead.points[4:6]]
    lower_gap = float(start.z) - wire_r - needle_z
    post_gap = min(y - end.y, start.y - y) - radius - 0.55 / 2
    if not (isclose(start.x, x, abs_tol=0.00001) and start.x == end.x and lower_gap > 0 and post_gap > 0):
        raise ValueError("The measuring lead must pass above the pivot with supports outside the compass")
    for index, angle in enumerate(d["needle_angles"]):
        needle = _needle(f"Needle {index + 1}", (x, y, needle_z), d["needle_length"], angle, red, ivory)
        bpy.context.view_layer.update()
        tip = needle.matrix_world @ needle.data.vertices[0].co - Vector((x, y, needle_z))
        measured_angle = degrees(atan2(tip.x, tip.y))
        if not isclose(measured_angle, angle, abs_tol=0.0001) or tip.length >= radius - 0.21:
            raise ValueError("Needle must turn around the compass centre and fit on the dial")
        needle.hide_render = index != 1
        needle.hide_set(needle.hide_render)
        print(f"Trial {index + 1}: dial angle {measured_angle:.0f}°, wire {lower_gap:.2f} cm above needle")

    table = material("Warm grey tabletop", (0.72, 0.68, 0.61), (6, 6, 14), 0.009)
    box("Table", (0, 0, -1), (100, 100, 2), table, 0.12)
    light((-9, -9, 20), (0, 0, 0.5), 5000, 11)
    light((10, 4, 16), (0, 0, 0.5), 2500, 9)
