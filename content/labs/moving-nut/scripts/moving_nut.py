"""Assemble the tabletop bolt and travelling nut for the opening illustration.

Purpose: Show a stationary bolt and a nut with a visible mark that counts full turns.
Scope: Use nominal M10 dimensions in centimetres and check the available axial travel against the rendered thread.
    The nut bore uses a reference envelope. The mesh does not reproduce manufactured internal thread tolerances.
Usage: Run make model moving-nut or make render moving-nut from the repository root.
Outputs: Populate the shared Blender scene with the marked fastener, clay stand and paper with the start line.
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
    """Show the nut at the start, before the child has turned it."""
    d = dimensions()
    length, pitch, axis = d["thread_length"], d["pitch"], d["axis_height"]
    left = -length / 2
    head_left = left + length
    root, crest = d["root_radius"], d["crest_radius"]
    steel = material("Galvanised steel", (0.50, 0.56, 0.61), (32, 32, 32), 0.006, 0.30)
    steel.metallic = 0.7
    red = material("Red pencil and washable ink", (0.62, 0.05, 0.02), (1, 1, 1), 0)
    clay = material("Turquoise modelling clay", (0.015, 0.31, 0.30), (8, 8, 8), 0.01)
    paper = material("White scrap paper", (0.93, 0.92, 0.86), (15, 15, 15), 0.004)
    clay_length, _, clay_height = d["clay"]
    clay_left = head_left + d["clay_gap"]
    box("Clay stand", (clay_left + clay_length / 2, 0, clay_height / 2), tuple(d["clay"]), clay, 0.45)
    head = _axial_hardware("Bolt head", head_left, d["head_depth"], d["head_width"], 0, axis, steel)
    shaft, ridge = _bolt_thread(left, axis, length, pitch, root, crest, steel)
    nut_left = left + d["start"]
    bore = crest * 2 / sqrt(3)
    nut = _axial_hardware("Travelling nut", nut_left, d["nut_depth"], d["nut_width"], bore, axis, steel)
    bpy.ops.mesh.primitive_uv_sphere_add(
        radius=1, location=(nut_left + d["nut_depth"] / 2, 0, axis + d["nut_width"] / 2)
    )
    dot = bpy.context.object
    dot.name = "Turn-count dot"
    dot.scale = (0.2, 0.2, 0.028)
    dot.data.materials.append(red)
    paper_length, paper_width = d["paper"]
    box("Paper under the stand", (0.6, -0.8, 0.014), (paper_length, paper_width, 0.028), paper, 0.01)
    # A pencil standing against the nut draws half its width beside the face, the same at every reading.
    box("Start line", (nut_left - d["pencil_radius"], -1.40, 0.032), (0.07, 0.9, 0.006), red, 0)

    # Compare axial mesh limits and the clearance envelope at every whole-turn reading.
    bpy.context.view_layer.update()
    start, end = (min(v.co.x for v in ridge.data.vertices), max(v.co.x for v in ridge.data.vertices))
    nut_width = max(v.co.x for v in nut.data.vertices) - min(v.co.x for v in nut.data.vertices)
    nut_bottom = min(v.co.z for v in nut.data.vertices)
    head_bottom = min(v.co.z for v in head.data.vertices)
    bore_flat = bore * cos(pi / 6)
    shaft_x = [(shaft.matrix_world @ vertex.co).x for vertex in shaft.data.vertices]
    if not (root < bore_flat < d["nut_width"] / 2 and isclose(max(shaft_x) - min(shaft_x), length, abs_tol=0.00001)):
        raise ValueError("The chosen nut envelope or shank does not match the bolt")
    if not head_bottom < axis - crest < clay_height <= axis:
        raise ValueError("Clay must hold the lower half of the head")
    # A corner points down halfway between two dot returns, so the clearance uses the widest radius.
    corner_gap = axis - d["nut_width"] / sqrt(3)
    if corner_gap <= 0.1 or axis - crest < d["finger"]:
        raise ValueError("The nut needs room to turn and a finger must fit under the thread")
    for turns in (0, *d["turns"]):
        position = left + d["start"] + turns * pitch
        if not start < position < position + nut_width < end - (length - d["shortest_thread"]):
            raise ValueError(f"Nut leaves the thread at {turns} turns")
        if position + nut_width >= clay_left:
            raise ValueError(f"Nut meets the clay at {turns} turns")
        print(f"Nut fit verified: {turns} turns, {10 * turns * pitch:g} mm travel within {end - start:g} cm thread")
    print(f"Clearance: nut flat {nut_bottom:.2f} cm, corner {corner_gap:.2f} cm, thread {axis - crest:.2f} cm")

    surface = material("Muted aubergine worktop", (0.28, 0.21, 0.34), (11, 11, 11), 0.008)
    box("Table", (0, 0, -0.5), (80, 60, 1), surface, 0.04)
    light((-5, -4, 9), (0, 0, 1), 1120, 7)
    light((4, 4, 6), (0, 0, 1), 650, 6)
