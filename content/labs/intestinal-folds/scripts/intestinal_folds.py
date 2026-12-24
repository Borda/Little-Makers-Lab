"""Build the folded lining of a paper intestine tube.

Purpose: Check how the same circumference encloses different lengths of liner.
Scope: Read centimetres from the prepared out/geometry.json and model the paper wall, the folded section
    up to the mark, its paper clips and two loose strips. The folded cross section is geometric.
Usage: Run make model intestinal-folds or make render intestinal-folds at the repository root.
Outputs: Populate the shared Blender scene with the tube, its two-fold lining and the other two strips. Print all three fitted
    liner widths and verify the inward folds stay inside the tube.
Failure: Raise ValueError for non-fitting dimensions or when a completed mesh disagrees with the fit calculation.
Used by: Standalone model verification and illustration through the shared studio.
"""

from itertools import pairwise
from math import cos, hypot, isclose, radians, sin, tau

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _sleeve(name, profile, half_length, center, finish):
    """Extrude a closed two-dimensional paper profile along the upright tube axis."""
    count = len(profile)
    vertices = [(center[0] + x, center[1] + y, center[2] + z) for z in (-half_length, half_length) for x, y in profile]
    faces = [(i, (i + 1) % count, (i + 1) % count + count, i + count) for i in range(count)]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    part.data.materials.append(finish)
    return part


def _clip(name, edge, across, along, finish):
    """Slide a wire clip over a fold, with one loop on each face of the paper."""
    normal = across.cross(along).normalized() * 0.07
    front = [(0.08, 0.7), (0.08, 2.4), (0.0, 2.6), (-0.12, 2.68), (-0.24, 2.6), (-0.32, 2.4), (-0.32, 0.0)]
    bend = [(-0.24, -0.2), (0.0, -0.3), (0.24, -0.2)]
    back = [(0.32, 0.0), (0.32, 2.0), (0.24, 2.2), (0.08, 2.28), (-0.08, 2.2), (-0.16, 2.0), (-0.16, 0.7)]
    points = [(u, v, side) for part, side in ((front, 1), (bend, 0), (back, -1)) for u, v in part]
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = 0.045
    line = curve.splines.new("POLY")
    line.points.add(len(points) - 1)
    for point, (u, v, side) in zip(line.points, points, strict=True):
        point.co = (*(edge + across * u + along * v + normal * side), 1)
    part = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(part)
    part.data.materials.append(finish)


def assemble() -> None:
    """Check all three liners against one wall, then keep the two-fold example visible."""
    d = dimensions()
    circumference = d["tube_sheet_width"] - d["overlap"]
    radius, wall, depth = circumference / tau, d["paper_wall"], d["fold_depth"]
    if not 0 < wall < depth < radius or not 0 < d["tube_length"] < d["strip_height"]:
        raise ValueError("The folds must fit inside the opening and the strip must stand out above the tube")
    tail = d["strip_width"] - circumference - 2 * depth
    if tail >= d["first_fold"]:
        raise ValueError("The tail of the one-fold strip must end before its fold")
    if d["fold_counts"] != [0, 1, 2] or d["strip_width"] <= circumference + 4 * depth:
        raise ValueError("Allow three profiles and enough width to mark the longest one")

    kraft = material("Terracotta cardstock", (0.72, 0.23, 0.07), (19, 18, 19), 0.025)
    violet = material("Lavender paper liner", (0.56, 0.38, 0.80), (27, 24, 21), 0.014)
    teal = material("Matte light table", (0.30, 0.42, 0.44), (9, 9, 9), 0.013)
    tape = material("Wheat tape", (0.95, 0.72, 0.41), (16, 16, 19), 0.016)
    center = (-9, 0, d["tube_length"] / 2)
    sides = 144
    rim = [Vector((cos(tau * i / sides), sin(tau * i / sides))) for i in range(sides)]
    wall_mesh = _sleeve("Rolled paper tube", [p * radius for p in rim], d["tube_length"] / 2, center, kraft)
    shell = wall_mesh.modifiers.new("Cardstock thickness", "SOLIDIFY")
    shell.thickness = wall
    steel = material("Paper clip steel", (0.60, 0.64, 0.67), (30, 30, 30), 0.0)
    ink = material("Dark pencil", (0.11, 0.07, 0.18), (6, 6, 6), 0.003)
    star = material("Yellow star", (0.90, 0.36, 0.01), (16, 16, 19), 0.0)
    # Tape covers the outer seam. A pencil line at the rim marks the start of one turn.
    for name, angle, width, height, finish in (("Tape", 250, 0.7, 4.9, tape), ("Rim line", 281, 0.1, 1, ink)):
        turn = radians(angle)
        out = radius + wall + 0.01
        spot = (center[0] + out * cos(turn), out * sin(turn), d["tube_length"] - 0.03 - height / 2)
        box(name, spot, (0.03, width, height), finish, 0).rotation_euler.z = turn

    # For one fold, replace a chord by two inward legs and a short crease tip.
    lining_radius = radius - wall / 2
    tip_radius = lining_radius - depth
    half_step = tau / (2 * sides)
    chord = 2 * lining_radius * sin(half_step)
    return_leg = hypot(depth * cos(half_step), lining_radius * sin(half_step))
    extra = depth + tip_radius * sin(half_step) + return_leg - chord
    for folds in d["fold_counts"]:
        radial_folds = set([28, 76][:folds])
        # Two nearly touching faces model a pinched fold without coplanar faces.
        profile = []
        for i, unit in enumerate(rim):
            profile.append(unit * (radius - wall / 2))
            if i in radial_folds:
                profile.extend(
                    (unit * (radius - wall / 2 - depth), (unit + rim[i + 1]) / 2 * (radius - wall / 2 - depth))
                )
        lining = _sleeve("Folded lining", profile, d["strip_height"] / 2, (*center[:2], d["strip_height"] / 2), violet)
        solid = lining.modifiers.new("Thin liner", "SOLIDIFY")
        solid.thickness = wall / 3
        ring = [Vector((v.co.x, v.co.y)) - Vector(center[:2]) for v in lining.data.vertices[: len(profile)]]
        developed = sum((b - a).length for a, b in pairwise([*ring, ring[0]]))
        expected_width = sides * chord + folds * extra
        if not isclose(developed, expected_width, abs_tol=0.00005):
            raise ValueError(f"Measured liner width {developed:g} cm differs from {expected_width:g} cm")
        if not isclose(max(p.length for p in ring), radius - wall / 2, abs_tol=0.00001):
            raise ValueError("The liner must fit against the wall of the tube")
        if not isclose(min(p.length for p in ring), radius - wall / 2 - (depth if folds else 0), abs_tol=0.001):
            raise ValueError("The fold tip must project the same distance inside the tube")
        fit = max(v.co.z for v in lining.data.vertices) - max(v.co.z for v in wall_mesh.data.vertices)
        if not isclose(fit, d["strip_height"] - d["tube_length"], abs_tol=0.00001):
            raise ValueError("The strip should stand on the table and rise above the rim")
        print(f"{folds} folds: developed width {developed:.2f} cm; {fit:g} cm above the rim; tube {circumference:g} cm")
        if folds != d["fold_counts"][-1]:
            bpy.data.objects.remove(lining, do_unlink=True)

    down = Vector((0, 0, -1))
    for i in (28, 76):
        unit = Vector((*rim[i], 0))
        edge = Vector((center[0], center[1], d["strip_height"])) + unit * (lining_radius - depth / 2)
        _clip("Clip on a lining fold", edge, unit, down, steel)

    # Lay the other two strips of the trial beside the tube.
    left, first, tall = -5.6, d["first_fold"], d["strip_height"]
    flat = d["strip_width"]
    for name, y, start, end in (
        ("Smooth strip", 3.9, 0, flat),
        ("Strip before the fold", -3.9, 0, first),
        ("Strip after the fold", -3.9, first, flat - 2 * depth),
    ):
        box(name, (left + (start + end) / 2, y, wall / 2), (end - start, tall, wall), violet, 0)
    box("Raised fold", (left + first, -3.9, depth / 2), (wall * 2, tall, depth), violet, 0)
    line = (left + first - 0.09, -3.9, wall + 0.004)
    box("Fold line", line, (0.07, tall - 0.2, 0.006), ink, 0)
    fold_edge = Vector((left + first, -3.9 - tall / 2, depth / 2))
    _clip("Clip on the flat strip", fold_edge, Vector((0, 0, 1)), Vector((0, 1, 0)), steel)
    for y in (3.9, -3.9):
        points = [(0.5 if i % 2 == 0 else 0.21, i * tau / 10) for i in range(10)]
        outline = [(r * sin(a), r * cos(a)) for r, a in points][::-1]
        mesh = bpy.data.meshes.new("Star")
        mesh.from_pydata([(left + 0.9 + x, y + 1.3 + dy, wall + 0.01) for x, dy in outline], [], [tuple(range(10))])
        shape = bpy.data.objects.new("Star at the start", mesh)
        bpy.context.collection.objects.link(shape)
        shape.data.materials.append(star)

    box("Desk", (0, 0, -0.5), (85, 72, 1), teal, 0)
    light((-8, -12, 15), (0, 0, 0), 3000, 12)
    light((10, 5, 12), (0, 0, 0), 1120, 8)
