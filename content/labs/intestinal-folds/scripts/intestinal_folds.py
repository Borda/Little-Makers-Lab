"""Build the folded lining of a paper intestine tube.

Purpose: Check how the same circumference encloses different lengths of liner.
Scope: Read centimetres from the prepared out/geometry.json and model the paper wall, the folded section
    up to the overlap mark and an unfolded strip. The folded cross section is geometric.
Usage: Run make model intestinal-folds or make render intestinal-folds at the repository root.
Outputs: Populate the shared Blender scene with the tube, strip and two-fold lining. Print all three fitted
    liner widths and verify the inward ridges stay inside the tube.
Failure: Raise ValueError for non-fitting dimensions or when a completed mesh disagrees with the fit calculation.
Used by: Standalone model verification and illustration through the shared studio.
"""

from itertools import pairwise
from math import cos, hypot, isclose, sin, tau

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _sleeve(name, profile, half_length, center, finish):
    """Extrude a closed two-dimensional paper profile along the tube axis."""
    count = len(profile)
    vertices = [(center[0] + x, y, center[1] + z) for y in (-half_length, half_length) for x, z in profile]
    faces = [(i, (i + 1) % count, (i + 1) % count + count, i + count) for i in range(count)]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    part.data.materials.append(finish)
    return part


def assemble() -> None:
    """Check all three liners against one wall, then keep the two-fold example visible."""
    d = dimensions()
    circumference = d["tube_sheet_width"] - d["overlap"]
    radius, wall, depth = circumference / tau, d["paper_wall"], d["fold_depth"]
    if not 0 < wall < depth < radius or not 0 < d["strip_height"] < d["tube_length"]:
        raise ValueError("The pleats must fit inside the opening and the ledge must enclose the liner")
    if d["fold_counts"] != [0, 1, 2] or d["strip_width"] <= circumference + 4 * depth:
        raise ValueError("Allow three profiles and enough width to mark the longest one")

    kraft = material("Terracotta cardstock", (0.72, 0.23, 0.07), (19, 18, 19), 0.025)
    violet = material("Lavender paper liner", (0.56, 0.38, 0.80), (27, 24, 21), 0.014)
    teal = material("Matte slate table", (0.040, 0.13, 0.17), (9, 9, 9), 0.013)
    tape = material("Wheat tape", (0.95, 0.72, 0.41), (16, 16, 19), 0.016)
    center = (-8, radius + wall)
    sides = 144
    rim = [Vector((cos(tau * i / sides), sin(tau * i / sides))) for i in range(sides)]
    wall_mesh = _sleeve("Rolled paper tube", [p * radius for p in rim], d["tube_length"] / 2, center, kraft)
    shell = wall_mesh.modifiers.new("Cardstock thickness", "SOLIDIFY")
    shell.thickness = wall
    # Position the outer tape stripe tangentially at the top seam.
    box(
        "Tape across the seam",
        (center[0], 0, center[1] + radius + wall),
        (0.64, d["tube_length"] - 0.12, 0.04),
        tape,
        0.018,
    )

    # For one pleat, replace a chord by two inward legs and a short crease tip.
    lining_radius = radius - wall / 2
    tip_radius = lining_radius - depth
    half_step = tau / (2 * sides)
    chord = 2 * lining_radius * sin(half_step)
    return_leg = hypot(depth * cos(half_step), lining_radius * sin(half_step))
    extra = depth + tip_radius * sin(half_step) + return_leg - chord
    for folds in d["fold_counts"]:
        radial_folds = {22} if folds == 1 else {22, 111} if folds == 2 else set()
        # Two nearly touching faces model a pinched fold without coplanar faces.
        profile = []
        for i, unit in enumerate(rim):
            profile.append(unit * (radius - wall / 2))
            if i in radial_folds:
                profile.extend(
                    (unit * (radius - wall / 2 - depth), (unit + rim[i + 1]) / 2 * (radius - wall / 2 - depth))
                )
        lining = _sleeve("Folded lining", profile, d["strip_height"] / 2, center, violet)
        solid = lining.modifiers.new("Thin liner", "SOLIDIFY")
        solid.thickness = wall / 3
        ring = [Vector((v.co.x, v.co.z)) - Vector(center) for v in lining.data.vertices[: len(profile)]]
        developed = sum((b - a).length for a, b in pairwise([*ring, ring[0]]))
        expected_width = sides * chord + folds * extra
        if not isclose(developed, expected_width, abs_tol=0.00005):
            raise ValueError(f"Measured liner width {developed:g} cm differs from {expected_width:g} cm")
        if not isclose(max(p.length for p in ring), radius - wall / 2, abs_tol=0.00001):
            raise ValueError("The liner must fit against the wall of the tube")
        if not isclose(min(p.length for p in ring), radius - wall / 2 - (depth if folds else 0), abs_tol=0.001):
            raise ValueError("The fold tip must project the same distance inside the tube")
        fit = min(v.co.y for v in lining.data.vertices) - min(v.co.y for v in wall_mesh.data.vertices)
        if not isclose(fit, (d["tube_length"] - d["strip_height"]) / 2, abs_tol=0.00001):
            raise ValueError("The strip should fit inside both ends of the sleeve")
        print(f"{folds} folds: developed width {developed:.2f} cm; {fit:g} cm end margin; tube {circumference:g} cm")
        if folds != d["fold_counts"][-1]:
            bpy.data.objects.remove(lining, do_unlink=True)

    # Show the marked strip lying flat next to the finished two-fold example.
    strip_x, strip_y = 3.6, -2.0
    strip = box(
        "Unfolded thin paper", (strip_x, strip_y, wall / 4), (d["strip_width"], d["strip_height"], wall / 2), violet, 0
    )
    strip.rotation_euler.z = 0.13
    ink = material("Dark pencil", (0.11, 0.07, 0.18), (6, 6, 6), 0.003)
    bpy.context.view_layer.update()
    for distance in (3, 5, 11, 13, developed):
        location = strip.matrix_world @ Vector((distance - d["strip_width"] / 2, 0, wall / 4))
        mark = box("Crease or overlap mark", tuple(location), (0.035, d["strip_height"] - 0.16, 0.004), ink, 0)
        mark.rotation_euler.z = strip.rotation_euler.z

    box("Desk", (0, 0, -0.5), (85, 72, 1), teal, 0)
    light((-8, -12, 15), (0, 0, 0), 3000, 12)
    light((10, 5, 12), (0, 0, 0), 1120, 8)
