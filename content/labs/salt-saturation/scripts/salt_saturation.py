"""Assemble the three cups used to compare salt saturation.

Purpose: Give the illustrated opening the same unequal water volumes shown in the card.
Scope: Read centimetres and millilitres from out/geometry.json in the isolated lab directory. The cups have
    equal straight sides and the water surfaces are flat. The scene represents the setup before salt is added.
Usage: Run make model salt-saturation or make render salt-saturation from the project root.
Outputs: Add the cups, water, work surface and lights to the shared studio and print the verified fill data.
Failure: Raise ValueError if mesh volumes, seating or separation disagree with the experiment dimensions.
Used by: tools/studio.py during Blender model checks and preparation of the two opening views.
"""

from itertools import pairwise
from math import cos, isclose, pi, sin, tau

import bmesh
import bpy
from playroom import kitchen_table
from studio import dimensions, light, material


def _cup(radius, wall, height, base, x, plastic):
    """Turn a straight-sided cup profile into an open, closed-surface mesh."""
    segments = 96
    outer = radius + wall
    rings = [(outer, 0), (outer, height), (radius, height), (radius, base)]
    angles = [tau * index / segments for index in range(segments)]
    vertices = [(r * cos(angle), r * sin(angle), z) for r, z in rings for angle in angles]
    faces = [tuple(reversed(range(segments))), tuple(range(3 * segments, 4 * segments))]
    for start in range(0, 3 * segments, segments):
        for index in range(segments):
            a = start + index
            b = start + (index + 1) % segments
            faces.append((a, b, b + segments, a + segments))
    mesh = bpy.data.meshes.new("Straight-sided clear cup")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    cup = bpy.data.objects.new("Cup", mesh)
    bpy.context.collection.objects.link(cup)
    cup.location.x = x
    mesh.materials.append(plastic)
    for face in mesh.polygons:
        face.use_smooth = abs(face.normal.z) < 0.01
    return cup


def _measure(cup, fill, target_volume):
    """Measure the water solid and confirm that it fits flush inside the cup."""
    floor = max(face.center.z for face in cup.data.polygons if face.normal.z > 0.99 and len(face.vertices) > 4)
    lowest_ring = [vertex for vertex in cup.data.vertices if isclose(vertex.co.z, floor, abs_tol=0.00001)]
    radius = max(vertex.co.xy.length for vertex in lowest_ring)
    bottom = fill.location.z - fill.dimensions.z / 2
    headroom = cup.dimensions.z - bottom - fill.dimensions.z
    if not (isclose(bottom, floor, abs_tol=0.00001) and headroom > 0):
        raise ValueError("Water must sit on the inner floor and below the rim")
    if not isclose(fill.dimensions.x / 2, radius, abs_tol=0.00001):
        raise ValueError("Water must meet the side of the cup")
    mesh = bmesh.new()
    mesh.from_mesh(fill.data)
    volume = mesh.calc_volume()
    mesh.free()
    # The 96-sided mesh approximates a round cylinder to within 0.05 ml.
    if not isclose(volume, target_volume, abs_tol=0.05):
        raise ValueError(f"Water measures {volume:.3f} ml, expected {target_volume} ml")
    print(
        f"{target_volume:g} ml cup: mesh {volume:.3f} ml, depth {fill.dimensions.z:.3f} cm, rim gap {headroom:.3f} cm"
    )


def assemble() -> None:
    """Place equal cups side by side and fit a different amount of water into each."""
    data = dimensions()
    radius, wall, height, base = (data[key] for key in ("inner_radius", "wall", "height", "base"))
    plastic = material("Clear reusable plastic", (0.91, 0.97, 0.99), (1, 1, 1), 0, 0.12)
    water = material("Water", (0.82, 0.92, 0.99), (1, 1, 1), 0, 0.05)
    for finish, index in ((plastic, 1.47), (water, 1.33)):
        shader = finish.node_tree.nodes.get("Principled BSDF")
        shader.inputs["Transmission Weight"].default_value = 1
        shader.inputs["IOR"].default_value = index
    cups = []
    for side, volume in zip((-1, 0, 1), data["fill_volumes"], strict=True):
        x = side * data["pitch"]
        cup = _cup(radius, wall, height, base, x, plastic)
        depth = volume / (pi * radius**2)
        bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=radius, depth=depth, location=(x, 0, base + depth / 2))
        fill = bpy.context.object
        fill.name = f"{volume:g} ml water"
        fill.data.materials.append(water)
        for face in fill.data.polygons:
            face.use_smooth = abs(face.normal.z) < 0.01
        bpy.context.view_layer.update()
        _measure(cup, fill, volume)
        cups.append(cup)
    separation = min(
        right.location.x - right.dimensions.x / 2 - left.location.x - left.dimensions.x / 2
        for left, right in pairwise(cups)
    )
    if separation <= 0:
        raise ValueError("The cups must stand separately")
    print(f"Clear gap between adjacent cups: {separation:.3f} cm")

    slate = material("Sage worktop", (0.17, 0.32, 0.29), (4, 4, 4), 0.009)
    kitchen_table(21, 15, slate)
    for position, power, size in [((-12, 8, 24), 8300, 14), ((13, -16, 20), 4600, 20), ((0, 12, 9), 2100, 13)]:
        light(position, (0, 0, 2), power, size)
