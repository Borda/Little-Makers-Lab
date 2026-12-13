"""Build and measure a small woven fabric square and an illustrative sheared pose.

Purpose: Show the change in angle between two sets of woven threads when a square is tugged across its diagonal.
Scope: Read centimetres from out/geometry.json and place three pairs of measurement marks on the cloth. The geometry
    preserves the length along both thread directions as the angle changes. There is no physical stretch simulation.
Usage: Run make model diagonal-fabric or make render diagonal-fabric from the repository root.
Outputs: Add the model cloth, measurement dots, tabletop, and lighting to the shared Blender scene.
Failure: Raise an error when the mark positions or the thread lengths disagree with the geometric setup.
Used by: The local Blender workflow for the fabric-on-the-bias lab.
"""

from math import cos, isclose, radians, sin, sqrt

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _weave(side, count, width, cross, colors):
    """Make alternating raised and lowered ribbons in each yarn direction."""
    spacing = side / count
    for axis, cloth in enumerate(colors):
        along, across = (Vector((1, 0, 0)), cross) if axis == 0 else (cross, Vector((1, 0, 0)))
        vertices = []
        faces = []
        for string in range(count):
            yarn_pos = spacing * (string + 0.5) - side / 2
            start = len(vertices)
            for cell in range(count + 2):
                run = max(-side / 2, min(side / 2, spacing * (cell - 0.5) - side / 2))
                high = (axis + string + cell) % 2
                centre = along * run + across * yarn_pos
                centre.z = 0.10 + 0.063 * high
                vertices.extend(centre + across * (edge * width / 2) for edge in (-1, 1))
            faces.extend((i, i + 1, i + 3, i + 2) for i in range(start, len(vertices) - 2, 2))
        mesh = bpy.data.meshes.new("Woven ribbons")
        mesh.from_pydata(vertices, [], faces)
        mesh.update()
        obj = bpy.data.objects.new("Lengthwise threads" if axis == 0 else "Crosswise threads", mesh)
        bpy.context.collection.objects.link(obj)
        obj.data.materials.append(cloth)
        thickness = obj.modifiers.new("Thread thickness", "SOLIDIFY")
        thickness.thickness = 0.040
        thickness.offset = 0


def _marks(side, gauge, angle, ink=None):
    """Check all six points on the fabric and attach the visible black dots."""
    cross = Vector((cos(angle), sin(angle), 0))
    along = Vector((1, 0, 0))
    diagonal = gauge / (2 * sqrt(2))
    basis = [(gauge / 2, 0), (0, gauge / 2), (diagonal, diagonal)]
    distances = []
    for u, v in basis:
        if max(abs(u), abs(v)) + 0.15 >= side / 2:
            raise ValueError("Both marks must fit on the sample with room around them")
        point = along * u + cross * v
        distances.append(2 * point.length)
        if ink is not None:
            for sign in (-1, 1):
                bpy.ops.mesh.primitive_cylinder_add(radius=0.15, depth=0.016, location=(*((point * sign).xy), 0.19))
                dot = bpy.context.object
                dot.name = "Ink dot"
                dot.data.materials.append(ink)
    return distances


def assemble() -> None:
    """Check reference distances and light the illustrative sheared pose."""
    d = dimensions()
    side, gauge = d["side"], d["gauge"]
    start = _marks(side, gauge, radians(90))
    if not all(isclose(distance, gauge, abs_tol=0.00001) for distance in start):
        raise ValueError("All three initial gauge lengths must match")
    angle = radians(d["illustrated_angle"])
    cross = Vector((cos(angle), sin(angle), 0))
    ink = material("Dark blue textile ink", (0.015, 0.029, 0.080), (6, 6, 6), 0)
    changed = _marks(side, gauge, angle, ink)
    if not all(isclose(distance, gauge, abs_tol=0.00001) for distance in changed[:2]) or changed[2] <= gauge:
        raise ValueError("Shearing must preserve both thread directions and extend the chosen diagonal")
    print(
        f"Fabric fit verified: {side:g} cm side, 3 × {gauge:g} cm marks at rest, {changed[2]:.2f} cm diagonal in pose"
    )

    cream = material("Pale flax", (0.86, 0.69, 0.35), (17, 18, 19), 0.027)
    gold = material("Gold flax", (0.66, 0.33, 0.07), (16, 20, 19), 0.030)
    _weave(side, d["yarn_count"], d["yarn_width"], cross, (cream, gold))
    surface = material("Teal tabletop", (0.085, 0.29, 0.30), (10, 11, 10), 0.008)
    box("Table", (0, 0, -0.5), (70, 60, 1), surface, 0.08)
    target = Vector((0, 0, 0))
    light((-10, -8, 17), target, 3500, 10)
    light((10, 6, 13), target, 2000, 9)
