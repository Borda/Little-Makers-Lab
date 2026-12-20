"""Build the open cardboard periscope and check its folded line of sight.

Purpose: Check that the barrier hides the message from a fixed eye position and that two mirrors provide a view.
Scope: Read centimetres from out/geometry.json and model the rails, acrylic mirrors, message and barrier. A single
    chief ray establishes the route through the assembled model. A prototype is needed to check the practical
    field of view, alignment tolerances, taping strength and legibility when a child holds the body.
Usage: Run make model box-periscope or make render box-periscope at the repository root.
Outputs: Add the table scene and report the barrier clearances and mirror spacing for the message.
Failure: Raise ValueError if the mirrors miss their marked guides or the test does not distinguish the cases.
Used by: tools/studio.py in an isolated copy of the lab.
"""

from math import isclose, radians

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _mirror(name, z, d, mirror_material):
    """Orient one planar mirror on the rising diagonal of the end square."""
    part = box(name, (0, 0, z), (d["mirror_length"], d["mirror_width"], d["mirror_thickness"]), mirror_material, 0.02)
    part.rotation_euler.y = -radians(d["tilt"])

    # Snap the reflective face to the guide-line centre and turn the two faces towards each other.
    normal = part.rotation_euler.to_matrix() @ Vector((0, 0, 1))
    if z > d["rail_height"] / 2:
        normal = -normal
    part.location -= d["mirror_thickness"] / 2 * normal
    surface = part.location + d["mirror_thickness"] / 2 * normal
    return part, surface, normal


def assemble() -> None:
    """Check the viewing path without the device, with both mirrors and with the upper mirror covered."""
    d = dimensions()
    height, depth, width = d["rail_height"], d["rail_depth"], d["mirror_width"]
    # The foil turns over the back of the same flat panel on all four sides.
    margin = (d["foil_side"] - max(width, d["mirror_length"])) / 2
    if margin < 1:
        raise ValueError("Leave at least 1 cm of foil on each edge for fastening")
    print(f"Minimum foil wrap on each edge: {margin:.2f} cm")
    kraft = material("Brown box board", (0.65, 0.35, 0.133), (7, 42, 42), 0.035)
    tape = material("Ochre paper tape", (0.91, 0.53, 0.08), (19, 19, 19), 0.015)
    mirror_material = material("Acrylic mirror", (0.64, 0.8, 0.88), (14, 14, 14), 0, 0.18)
    mirror_material.node_tree.nodes.get("Principled BSDF").inputs["Metallic"].default_value = 1
    lower, lower_point, lower_normal = _mirror("Lower mirror", depth / 2, d, mirror_material)
    upper, upper_point, upper_normal = _mirror("Upper mirror", height - depth / 2, d, mirror_material)
    rail_width = 0.25
    for side in (-1, 1):
        rail = box(
            "Cardboard rail",
            (0, side * (width + rail_width) / 2, height / 2),
            (depth, rail_width, height),
            kraft,
            0.035,
        )
        for part in (lower, upper):
            fitted = box(
                "Tape at mirror",
                (0, rail.location.y + side * rail_width / 2, part.location.z),
                (d["mirror_length"], 0.08, 0.9),
                tape,
                0.02,
            )
            fitted.rotation_euler.y = part.rotation_euler.y
    eye = Vector((d["eye_x"], 0, lower_point.z))
    message = Vector((d["message_x"], 0, upper_point.z))
    barrier = box(
        "Opaque box",
        (d["obstacle_x"], 0, d["obstacle_height"] / 2),
        (d["obstacle_depth"], 21, d["obstacle_height"]),
        kraft,
        0.18,
    )
    bpy.context.view_layer.update()
    top = max((barrier.matrix_world @ vertex.co).z for vertex in barrier.data.vertices)
    front = min((barrier.matrix_world @ vertex.co).x for vertex in barrier.data.vertices)
    direct = eye.lerp(message, (front - eye.x) / (message.x - eye.x))
    drop = (lower_point - upper_point).normalized()
    incoming = (upper_point - message).normalized()
    light_path = incoming.reflect(upper_normal)
    view_path = drop.reflect(lower_normal)
    if not (light_path.dot(drop) > 0.99999 and view_path.dot((eye - lower_point).normalized()) > 0.99999):
        raise ValueError("Both mirror faces must redirect the same ray into the eye")
    for mirror in (lower, upper):
        vertices = [mirror.matrix_world @ v.co for v in mirror.data.vertices]
        x_span = max(v.x for v in vertices) - min(v.x for v in vertices)
        if not (isclose(x_span, depth, abs_tol=0.15) and isclose(mirror.dimensions.y, width, abs_tol=1e-5)):
            raise ValueError("Mirror edges must lie against both rails along the marked diagonal")
    if not direct.z < top < upper_point.z:
        raise ValueError("The direct view must hit the box while the reflected view clears it")
    cover = box(
        "Upper mirror paper cover", upper_point + upper_normal * 0.1, (d["mirror_length"], width, 0.12), kraft, 0
    )
    cover.rotation_euler = upper.rotation_euler
    bpy.context.view_layer.update()
    # Test the paper at the centre-ray crossing, then leave both mirrors exposed for the illustration.
    offset = (cover.location - upper_point).dot(upper_normal) / incoming.dot(upper_normal)
    blocked = upper_point + incoming * offset
    local = cover.matrix_world.inverted() @ blocked
    if not all(abs(local[i]) < cover.dimensions[i] / 2 for i in range(3)):
        raise ValueError("The cover must intercept the ray at the upper mirror")
    bpy.data.objects.remove(cover, do_unlink=True)
    print(f"Mirrors: {d['tilt']} degrees, {upper_point.z - lower_point.z:.2f} cm apart")
    print(f"Box blocks direct view by {top - direct.z:.2f} cm; upper mirror clears it by {upper_point.z - top:.2f} cm")

    # A small section of wall supports the target without hiding the optical path.
    cream = material("Message card", (0.94, 0.92, 0.81), (24, 24, 24), 0.008)
    ink = material("Turquoise ink", (0.016, 0.33, 0.42), (22, 22, 22), 0.003)
    box("Wall behind arrow", (message.x + 0.4, 0, 17), (0.6, 20, 34), kraft, 0.02)
    box("Target card", (message.x, 0, message.z), (0.12, 12, 6), cream, 0.03)
    face = message.x - 0.07
    box("Arrow shaft", (face, 0, message.z), (0.02, 6, 0.65), ink, 0.003)
    for side in (-1, 1):
        wing = box("Arrow head", (face, 1.95, message.z + side), (0.02, 3.2, 0.65), ink, 0.003)
        wing.rotation_euler.x = -side * radians(45)
    teal = material("Blue tabletop", (0.13, 0.31, 0.37), (5, 18, 8), 0.021)
    box("Table", (12, 0, -0.7), (250, 250, 1.4), teal, 0.14)
    light((-21, -32, 54), (12, 0, 11), 3600, 32)
    light((36, 22, 53), (12, 0, 13), 3500, 23)
