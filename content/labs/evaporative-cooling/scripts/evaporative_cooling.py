"""Show the paired dry and damp thermometer probes with the sensors clear of the table.

Purpose: Model the contact positions and illustrate a family evaporation comparison.
Scope: Place matching thermometer housings on equal blocks, fit matching cuffs with elastic bands at the tips
    and show a cardboard fan ready to use. Dimensions represent one household setup.
Usage: Run make model evaporative-cooling or make render evaporative-cooling from the root.
Outputs: Populate the Blender scene for both opening views and log cuff and probe clearances.
Failure: Raise ValueError if either probe is obstructed, sits off its support or lacks cuff contact.
Used by: The shared studio for geometric proof and the Czech and English illustrated publications.
"""

from math import isclose, pi

import bpy
from studio import box, dimensions, light, material


def _cylinder(name, location, radius, length, finish):
    """Place a rounded horizontal probe or its wrapped cloth in the scene."""
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=48, radius=radius, depth=length, location=location, rotation=(pi / 2, 0, 0)
    )
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(finish)
    for face in obj.data.polygons:
        face.use_smooth = len(face.vertices) == 4
    return obj


def _bounds(obj):
    """Measure finished mesh bounds in centimetres in the shared scene."""
    graph = bpy.context.evaluated_depsgraph_get()
    mesh = obj.evaluated_get(graph)
    points = [mesh.matrix_world @ vertex.co for vertex in mesh.data.vertices]
    return tuple((min(axis), max(axis)) for axis in zip(*points))


def assemble() -> None:
    """Place and check the same support, probe reach and cuff contact on both sides."""
    d = dimensions()
    block_width, _, block_height = d["block"]
    body_width, body_depth, body_height = d["body"]
    probe_length, probe_radius = d["probe_length"], d["probe_radius"]
    wrap_length, wrap_radius = d["wrap_length"], d["wrap_radius"]
    wood = material("Beech", (0.61, 0.3, 0.098), (5, 0.25, 4), 0.027)
    white = material("Warm white plastic", (0.9, 0.92, 0.84), (5, 5, 5), 0.004)
    steel = material("Steel probes", (0.5, 0.55, 0.59), (1, 1, 1), 0.002, 0.25)
    steel.node_tree.nodes.get("Principled BSDF").inputs["Metallic"].default_value = 0.82
    screen = material("Dark display", (0.045, 0.12, 0.14), (3, 3, 3), 0.006, 0.3)
    tape = material("Green masking tape", (0.30, 0.59, 0.32), (7, 7, 7), 0.009)
    cloths = (
        material("Dry cotton", (0.91, 0.81, 0.63), (35, 40, 35), 0.026),
        material("Damp cotton", (0.065, 0.44, 0.63), (35, 40, 35), 0.023),
    )
    z = block_height + body_height / 2
    front = -body_depth / 2
    tip = front - probe_length
    band = material("Red elastic", (0.62, 0.09, 0.05), (6, 6, 6), 0.01)
    for side, cloth in zip((-1, 1), cloths, strict=True):
        x = side * d["spacing"] / 2
        support = box("Support", (x, 0, block_height / 2), d["block"], wood, 0.16)
        body = box("Thermometer", (x, 0, z), d["body"], white, 0.12)
        box("Display", (x, 1.65, z + body_height / 2), (body_width * 0.72, 1.55, 0.05), screen, 0.10)
        box("Tape across body", (x, -0.5, z + body_height / 2), (block_width, 1.5, 0.045), tape, 0.017)
        for edge in (-1, 1):
            box(
                "Tape over shoulder",
                (x + edge * (body_width / 2 + 0.35), -0.5, block_height + 0.39),
                (0.3, 1.5, 1.2),
                tape,
                0.018,
            ).rotation_euler.y = edge * 0.71
        probe = _cylinder("Probe", (x, (front + tip) / 2, z), probe_radius, probe_length, steel)
        cuff = _cylinder("Cotton wrap", (x, tip + wrap_length / 2 - 0.1, z), wrap_radius, wrap_length, cloth)
        _cylinder("Elastic band", (x, tip + wrap_length / 2 - 0.1, z), wrap_radius + 0.07, 0.32, band)
        body_limits, support_limits, probe_limits, cuff_limits = map(_bounds, (body, support, probe, cuff))
        if not isclose(body_limits[2][0], support_limits[2][1], abs_tol=0.00001):
            raise ValueError("The thermometer body must rest on its block")
        if not support_limits[0][0] < body_limits[0][0] < body_limits[0][1] < support_limits[0][1]:
            raise ValueError("The thermometer body must fit across its block")
        if not isclose(probe_limits[1][1], body_limits[1][0], abs_tol=0.00001):
            raise ValueError("The probe must start at the front of the thermometer")
        if (
            not cuff_limits[1][0] < probe_limits[1][0] < cuff_limits[1][1] < support_limits[1][0]
            or cuff_limits[2][0] <= 0
            or not cuff_limits[0][0] < probe_limits[0][0] < probe_limits[0][1] < cuff_limits[0][1]
            or not cuff_limits[2][0] < probe_limits[2][0] < probe_limits[2][1] < cuff_limits[2][1]
        ):
            raise ValueError("The wrap must fully cover the tip and clear the block and table")
        clearance = support_limits[1][0] - cuff_limits[1][1]
        print(
            f"{cuff.name}: {probe_length:g} cm probe, {wrap_length:g} cm wrap, "
            f"{clearance:g} cm beyond block, {cuff_limits[2][0]:.2f} cm above table"
        )
    card = material("Reused cardboard", (0.66, 0.40, 0.18), (0.8, 8, 7), 0.024)
    fan_width, fan_depth, fan_height = d["fan"]
    # The card lies beside the thermometers with its short edge forward, clear of both blocks.
    fan_x = d["spacing"] / 2 + block_width / 2 + 2 + fan_depth / 2
    box("Cardboard fan", (fan_x, -4.5, fan_height / 2), (fan_depth, fan_width, fan_height), card, 0.08)
    counter = material("Pale lavender table", (0.25, 0.25, 0.37), (11, 11, 11), 0.006)
    box("Table", (0, 0, -1), (160, 160, 2), counter, 0)
    light((-12, -3, 19), (0, -3, 1), 4800, 13)
    light((10, 11, 16), (0, -3, 1), 3600, 13)
