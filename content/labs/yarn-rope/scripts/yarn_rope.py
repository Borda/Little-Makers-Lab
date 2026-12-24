"""Assemble three equally long yarn strands between two tape tabs.

Purpose: Give the lab opening a recognisable three-colour rope and check that all turn settings fit the same strands.
Scope: Read centimetres from out/geometry.json and model the working length between the inner tape edges. Colour
    distinguishes the three paths. The helix represents an idealised even twist of yarn held straight on the table.
Usage: Run make model yarn-rope or make render yarn-rope from the repository root.
Outputs: Add the middle trial, tape tabs, tabletop, and lighting to the shared Blender scene.
Failure: Invalid dimensions or disagreement between tab positions and sampled strand centres raises an error.
Used by: The local Blender workflow for the yarn rope lab.
"""

from math import cos, isclose, pi, sin, sqrt

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _strands(length, radius, turns, materials, name):
    """Build the three centre lines and return their axial span and endpoints."""
    helix_radius = 2 * radius / sqrt(3)
    span = sqrt(length**2 - (2 * pi * turns * helix_radius) ** 2)
    height = radius + helix_radius
    divisions = max(30, turns * 80)
    ends = []
    for index, yarn in enumerate(materials):
        phase = pi / 6 + index * 2 * pi / 3
        curve = bpy.data.curves.new(f"Strand {index + 1}", "CURVE")
        curve.dimensions = "3D"
        curve.bevel_depth = radius
        curve.bevel_resolution = 4
        curve.materials.append(yarn)
        spline = curve.splines.new("POLY")
        spline.points.add(divisions)
        for step, point in enumerate(spline.points):
            ratio = step / divisions
            angle = phase + 2 * pi * turns * ratio
            y = helix_radius * cos(angle)
            z = height + helix_radius * sin(angle)
            if turns == 0:
                y, z = (index - 1) * 2 * radius, height
            point.co = (span * (ratio - 0.5), y, z, 1)
        measured = sum((b.co.xyz - a.co.xyz).length for a, b in zip(spline.points, spline.points[1:]))
        if not isclose(measured, length, abs_tol=0.005):
            raise ValueError(f"{turns} turns: strand length {measured:g} cm differs from {length:g} cm")
        ends.extend((spline.points[0].co.xyz, spline.points[-1].co.xyz))
        obj = bpy.data.objects.new(f"{name} strand {index + 1}", curve)
        bpy.context.collection.objects.link(obj)
    return span, ends, height


def assemble() -> None:
    """Check all spans against the tape and light the middle trial."""
    d = dimensions()
    length, radius = d["strand_length"], d["strand_radius"]
    tape_width, tape_depth, thickness = d["tape_width"], d["tape_depth"], d["tape_thickness"]
    materials = [
        material("Turquoise wool", (0.024, 0.52, 0.58), (18, 19, 21), 0.03),
        material("Coral wool", (0.89, 0.19, 0.075), (19, 19, 20), 0.03),
        material("Ivory wool", (0.88, 0.78, 0.58), (19, 20, 20), 0.03),
    ]
    tape = material("Masking tape", (0.78, 0.55, 0.22), (15, 15, 15), 0.011)
    ink = material("Ruler marks", (0.06, 0.04, 0.02), (1, 1, 1), 0)
    spans = []
    for turns in d["turns"]:
        visible = turns == d["turns"][1]
        name = f"{turns} turns"
        span, ends, height = _strands(length, radius, turns, materials, name)
        spans.append(span)
        # Match the visible tape inner edges to the checked endpoints.
        for endpoint in ends:
            if not isclose(abs(endpoint.x), span / 2, abs_tol=0.00001) or abs(endpoint.y) + radius >= tape_depth / 2:
                raise ValueError(f"{name}: strand misses its tape tab")
        print(f"Yarn fit verified: {name}, {length:g} cm per strand, tab span {span:.2f} cm")
        if visible:
            tab_height = height + radius + thickness
            for side in (-1, 1):
                x = side * (span + tape_width) / 2
                box("Tape over the strands", (x, 0, tab_height / 2), (tape_width, tape_depth, tab_height), tape, 0.02)
            # The fixed tape continues flat on the table on both sides of the strands.
            left = -(span + tape_width) / 2
            box("Tape on the table", (left, 0, thickness / 2), (tape_width, d["tape_length"], thickness), tape, 0.01)
            box("Dot", (span / 2 + 1.4, 0, tab_height + 0.005), (0.45, 0.45, 0.01), ink, 0)
            wood = material("Beech ruler", (0.66, 0.43, 0.20), (1, 15, 15), 0.02)
            # The ruler lies aside, so the opening does not give the result away.
            zero = -7.5
            box("Ruler", (zero + 10, -5.4, 0.13), (21, 2.4, 0.26), wood, 0.04)
            for mark in range(21):
                depth = 1.0 if mark % 5 == 0 else 0.5
                box("Centimetre mark", (zero + mark, -4.3 - depth / 2, 0.265), (0.045, depth, 0.01), ink, 0)
        else:
            for obj in tuple(bpy.context.collection.objects):
                if obj.name.startswith(f"{name} strand"):
                    bpy.data.objects.remove(obj, do_unlink=True)
    if not isclose(spans[0], length) or not spans[0] > spans[1] > spans[2]:
        raise ValueError("The three turn counts must shorten the axial span in sequence")
    surface = material("Blue slate", (0.09, 0.14, 0.22), (6, 6, 8), 0.008)
    box("Table", (0, 0, -1), (80, 65, 2), surface, 0.1)
    target = Vector((0, 0, 0))
    light((-12, -9, 24), target, 5600, 16)
    light((10, 4, 17), target, 3300, 12)
