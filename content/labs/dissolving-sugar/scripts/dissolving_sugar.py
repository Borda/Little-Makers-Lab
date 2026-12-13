"""Model two matching cups and the sugar ready for a paired dissolving test.

Purpose: Let a reader compare an intact cube and a crushed portion next to equal starting water levels.
Scope: Read centimetres from the isolated lab's out/geometry.json. The two dry portions are ideal solids with
    matching volumes. The pieces illustrate breaking a cube apart, without modelling pores or dissolving.
Usage: Run make model dissolving-sugar or make render dissolving-sugar from the project root.
Outputs: Add the cups, water, paper and sugar to the Blender studio and print the measurements before export.
Failure: Raise ValueError if either portion fails to fit, the sugar volumes differ or a fill misses its target.
Used by: tools/studio.py for standalone model checks and the illustrated opening views.
"""

from math import cos, isclose, sin, tau
from random import Random

import bmesh
import bpy
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material


def _cup(d, x, plastic, water):
    """Turn a continuous section around the cup axis, leaving the top open."""
    radius, height, base = d["cup_radius"], d["cup_height"], d["base"]
    outer = radius + d["wall"]
    rings = [(outer, 0), (outer, height), (radius, height), (radius, base)]
    n = 96
    verts = [(r * cos(tau * i / n), r * sin(tau * i / n), z) for r, z in rings for i in range(n)]
    faces = [tuple(reversed(range(n))), tuple(range(3 * n, 4 * n))]
    for start in range(0, 3 * n, n):
        for i in range(n):
            a, b = start + i, start + (i + 1) % n
            faces.append((a, b, b + n, a + n))
    mesh = bpy.data.meshes.new("Open cup")
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    cup = bpy.data.objects.new("Cup", mesh)
    bpy.context.collection.objects.link(cup)
    cup.location.x = x
    mesh.materials.append(plastic)
    for face in mesh.polygons:
        face.use_smooth = abs(face.normal.z) < 0.01
    depth = d["depth"]
    bpy.ops.mesh.primitive_cylinder_add(vertices=n, radius=radius, depth=depth, location=(x, 0, base + depth / 2))
    fill = bpy.context.object
    fill.name = "Water"
    fill.data.materials.append(water)
    for face in fill.data.polygons:
        face.use_smooth = abs(face.normal.z) < 0.01
    return cup, fill


def _crushed(edge, x, y, z, sugar):
    """Arrange 125 small pieces in four layers, preserving the original solid volume."""
    mesh = bpy.data.meshes.new("Crushed sugar")
    pieces = bmesh.new()
    rng = Random(15)
    step = edge / 5
    for layer, count in enumerate((8, 6, 4, 3)):
        for i in range(count):
            for j in range(count):
                # The pitch clears rotated corners even at the largest offset.
                offset = [(index - (count - 1) / 2) * 1.55 + rng.uniform(-0.06, 0.06) for index in (i, j)]
                transform = Matrix.Translation(Vector((*offset, layer + 0.5)) * step)
                transform @= Matrix.Rotation(rng.uniform(0, tau), 4, "Z")
                bmesh.ops.create_cube(pieces, size=step, matrix=transform)
    pieces.to_mesh(mesh)
    pieces.free()
    obj = bpy.data.objects.new("Crushed portion", mesh)
    bpy.context.collection.objects.link(obj)
    obj.location = (x, y, z)
    mesh.materials.append(sugar)
    return obj


def _measure(d, cup, fill, paper, portion):
    """Check actual mesh bounds and measure the dry volume, before cosmetic edge rounding."""
    base = max(face.center.z for face in cup.data.polygons if face.normal.z > 0.99 and len(face.vertices) > 4)
    gap = cup.dimensions.z - base - fill.dimensions.z
    if gap <= 0 or abs(cup.location.x) <= cup.dimensions.x / 2:
        raise ValueError("The cups must be separate and the water below the rims")
    if abs(paper.location.x - cup.location.x) <= (cup.dimensions.x + paper.dimensions.x) / 2:
        raise ValueError("Keep the dry portion clear of the cup")
    bottom = min((portion.matrix_world @ v.co).z for v in portion.data.vertices)
    for axis in (0, 1):
        reach = max(abs((portion.matrix_world @ v.co)[axis] - paper.location[axis]) for v in portion.data.vertices)
        if reach > paper.dimensions[axis] / 2:
            raise ValueError("Sugar extends beyond the paper")
    for measured, expected in (
        (fill.location.z - fill.dimensions.z / 2, base),
        (fill.dimensions.z, d["depth"]),
        (fill.dimensions.x, 2 * d["cup_radius"]),
        (bottom, paper.location.z + paper.dimensions.z / 2),
    ):
        if not isclose(measured, expected, abs_tol=0.00001):
            raise ValueError(f"Measured {measured} cm, expected {expected} cm")
    mesh = bmesh.new()
    mesh.from_mesh(portion.data)
    volume = mesh.calc_volume()
    mesh.free()
    if not isclose(volume, d["cube"] ** 3, abs_tol=0.00001):
        raise ValueError(f"Wrong sugar volume: {volume} cm³")
    print(f"{portion.name}: {volume:.3f} cm³, water {fill.dimensions.z:g} cm deep, {gap:g} cm to rim")


def assemble() -> None:
    """Set out each dry dose beside its cup before either timer starts."""
    d = dimensions()
    plastic = material("Clear plastic", (0.66, 0.88, 0.95), (1, 1, 1), 0, 0.11)
    water = material("Water", (0.39, 0.81, 0.95), (1, 1, 1), 0, 0.05)
    for finish, index in ((plastic, 1.47), (water, 1.33)):
        shader = finish.node_tree.nodes.get("Principled BSDF")
        shader.inputs["Transmission Weight"].default_value = 1
        shader.inputs["IOR"].default_value = index
    sugar = material("Sugar crystals", (0.94, 0.93, 0.91), (16, 16, 16), 0.065)
    teal = material("Teal paper", (0.005, 0.17, 0.2), (6, 6, 6), 0.012)
    width, length, thickness = d["paper"]
    edge = d["cube"]
    for side in (-1, 1):
        centre = side * d["spacing"] / 2
        cup, fill = _cup(d, centre, plastic, water)
        x = centre + side * (d["cup_radius"] + width / 2 + 0.6)
        y = -1.5
        paper = box("Paper", (x, y, thickness / 2), (width, length, thickness), teal, 0)
        if side < 0:
            portion = box("Whole cube", (x, y, thickness + edge / 2), (edge,) * 3, sugar, 0)
            portion.rotation_euler.z = 0.34
        else:
            portion = _crushed(edge, x, y, thickness, sugar)
        bpy.context.view_layer.update()
        _measure(d, cup, fill, paper, portion)
        bevel = portion.modifiers.new("Sugar edges", "BEVEL")
        bevel.width = 0.035 if side < 0 else 0.018
        bevel.segments = 3

    oak = material("Honey oak", (0.74, 0.43, 0.18), (0.32, 8, 4), 0.009)
    box("Table", (0, 0, -1), (250, 250, 2), oak, 0)
    for pos, power, size in [((-12, 12, 21), 6800, 12), ((15, -16, 18), 4100, 15)]:
        light(pos, Vector((0, 0, 2)), power, size)
