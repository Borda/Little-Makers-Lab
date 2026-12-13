"""Assemble the tabletop bolt and travelling nut for the opening illustration.

Purpose: Show a stationary bolt and a nut with a visible mark that counts full turns.
Scope: Use nominal M10 dimensions in centimetres and check the available axial travel against the rendered thread.
    The nut bore uses a reference envelope. The mesh does not reproduce manufactured internal thread tolerances.
Usage: Run make model moving-nut or make render moving-nut from the repository root.
Outputs: Populate the shared Blender scene with the marked fastener, clay support and ruled measurement strip.
Failure: Input geometry outside the thread, mismatched radii or invalid mesh setup stops generation before saving.
Used by: The publication builder when creating or refreshing the standalone lab artwork.
"""

from math import cos, isclose, pi, sin, sqrt

import bpy
from studio import box, dimensions, light, material


def _axial_hardware(name, left, depth, width, bore, axis, finish):
    """Build a closed hexagonal prism, hollow when a shaft passes through it."""
    radius = width / sqrt(3)
    rings = [(left, radius), (left + depth, radius)]
    if bore:
        rings.extend([(left + depth, bore), (left, bore)])
    vertices = [
        (x, sin(i * pi / 3 + pi / 6) * r, axis + cos(i * pi / 3 + pi / 6) * r) for x, r in rings for i in range(6)
    ]
    faces = [
        (
            ring * 6 + i,
            ((ring + 1) % len(rings)) * 6 + i,
            ((ring + 1) % len(rings)) * 6 + (i + 1) % 6,
            ring * 6 + (i + 1) % 6,
        )
        for ring in range(len(rings) if bore else 1)
        for i in range(6)
    ]
    if not bore:
        faces.extend([tuple(range(6)), tuple(reversed(range(6, 12)))])
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    part.data.materials.append(finish)
    bevel = part.modifiers.new("Soft galvanised edges", "BEVEL")
    bevel.width = 0.035
    bevel.segments = 3
    return part


def _bolt_thread(left, axis, length, pitch, root, crest, finish):
    """Sweep a single triangular ridge along the cylindrical bolt shank."""
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=80, radius=root, depth=length, location=(left + length / 2, 0, axis), rotation=(0, pi / 2, 0)
    )
    shaft = bpy.context.object
    shaft.name = "Bolt shank"
    shaft.data.materials.append(finish)
    ridge_length = length - pitch
    count = round(ridge_length / pitch * 36)
    vertices = []
    for i in range(count + 1):
        advance = ridge_length * i / count
        angle = 2 * pi * advance / pitch
        for offset, radius in ((0, root), (pitch / 2, crest), (pitch, root)):
            vertices.append((left + advance + offset, cos(angle) * radius, axis + sin(angle) * radius))
    faces = [(3 * i + j, 3 * (i + 1) + j, 3 * (i + 1) + j + 1, 3 * i + j + 1) for i in range(count) for j in (0, 1)]
    mesh = bpy.data.meshes.new("Helical ridge")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    ridge = bpy.data.objects.new("Helical ridge", mesh)
    bpy.context.collection.objects.link(ridge)
    ridge.data.materials.append(finish)
    return shaft, ridge


def assemble() -> None:
    """Place the zero mark and show the nut after five turns."""
    d = dimensions()
    length, pitch, axis = d["thread_length"], d["pitch"], d["axis_height"]
    left = -length / 2
    root, crest = d["root_radius"], d["crest_radius"]
    steel = material("Galvanised steel", (0.50, 0.56, 0.61), (32, 32, 32), 0.006, 0.30)
    steel.metallic = 0.7
    blue = material("Washable blue ink", (0.02, 0.26, 0.8), (1, 1, 1), 0)
    clay = material("Turquoise modelling clay", (0.015, 0.31, 0.30), (8, 8, 8), 0.01)
    paper = material("Ivory scrap paper", (0.96, 0.85, 0.59), (15, 15, 15), 0.004)
    head_centre = left - d["head_depth"] / 2
    holder_height = 0.56
    box("Clay head stop", (head_centre, 0, holder_height / 2), (1.45, 2.25, holder_height), clay, 0.16)
    head = _axial_hardware("Bolt head", left - d["head_depth"], d["head_depth"], d["head_width"], 0, axis, steel)
    shaft, ridge = _bolt_thread(left, axis, length, pitch, root, crest, steel)
    nut_left = left + d["start"] - 5 * pitch
    bore = crest * 2 / sqrt(3)
    nut = _axial_hardware("Travelling nut", nut_left, d["nut_depth"], d["nut_width"], bore, axis, steel)
    bpy.ops.mesh.primitive_uv_sphere_add(
        radius=1, location=(nut_left + d["nut_depth"] / 2, 0, axis + d["nut_width"] / 2)
    )
    dot = bpy.context.object
    dot.name = "Turn-count dot"
    dot.scale = (0.14, 0.14, 0.028)
    dot.data.materials.append(blue)
    box("Paper measurement strip", (0, -1.90, 0.014), (6.2, 1.24, 0.028), paper, 0.01)
    for i in range(57):
        tick = 0.32 if i % 10 == 0 else 0.15
        box("Millimetre tick", (left + i / 10, -2.35 + tick / 2, 0.03), (0.013, tick, 0.005), blue, 0)
    box("Starting witness mark", (left + d["start"], -1.60, 0.032), (0.045, 0.40, 0.006), blue, 0)

    # Compare axial mesh limits and the clearance envelope at every whole-turn reading.
    bpy.context.view_layer.update()
    start, end = (min(v.co.x for v in ridge.data.vertices), max(v.co.x for v in ridge.data.vertices))
    nut_width = max(v.co.x for v in nut.data.vertices) - min(v.co.x for v in nut.data.vertices)
    head_bottom = min(v.co.z for v in head.data.vertices)
    bore_flat = bore * cos(pi / 6)
    shaft_x = [(shaft.matrix_world @ vertex.co).x for vertex in shaft.data.vertices]
    if not (root < bore_flat < d["nut_width"] / 2 and isclose(max(shaft_x) - min(shaft_x), length, abs_tol=0.00001)):
        raise ValueError("The chosen nut envelope or shank does not match the bolt")
    if not head_bottom < holder_height < axis - crest:
        raise ValueError("Clay must grip the head while staying below the shaft")
    for turns in (0, *d["turns"]):
        position = left + d["start"] - turns * pitch
        if not start < position < position + nut_width < end:
            raise ValueError(f"Nut leaves the thread at {turns} turns")
        print(f"Nut fit verified: {turns} turns, {10 * turns * pitch:g} mm travel within {end - start:g} cm thread")

    surface = material("Muted aubergine worktop", (0.28, 0.21, 0.34), (11, 11, 11), 0.008)
    box("Table", (0, 0, -0.5), (80, 60, 1), surface, 0.04)
    light((-5, -4, 9), (0, 0, 1), 1120, 7)
    light((4, 4, 6), (0, 0, 1), 650, 6)
