"""Assemble the cup and hand whisk for the oil-emulsion trial.

Purpose: Give the illustrated opening a separated sample and its mixing tool at the correct scale.
Scope: Read centimetres and millilitres from out/geometry.json in the isolated lab directory. Model the two
    flat liquid layers and the utensil laid next to the cup. The scene provides dimensions for setup and fit.
Usage: Run make model oil-emulsion or make render oil-emulsion from the project root.
Outputs: Add the cup, layers, whisk and worktop to the shared studio and print the verified measurements.
Failure: Raise ValueError if the layers miss their target volumes or the whisk cannot reach into the sample.
Used by: tools/studio.py during Blender model checks and preparation of the two opening views.
"""

from math import cos, isclose, pi, sin, tau

import bmesh
import bpy
from liquids import clear_wall, liquid
from playroom import kitchen_table
from studio import box, dimensions, light, material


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


def _layer(radius, bottom, amount, x, finish):
    """Build and measure a cylindrical layer that meets the inner wall."""
    depth = amount / (pi * radius**2)
    bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=radius, depth=depth, location=(x, 0, bottom + depth / 2))
    liquid = bpy.context.object
    liquid.name = finish.name
    liquid.data.materials.append(finish)
    for face in liquid.data.polygons:
        face.use_smooth = abs(face.normal.z) < 0.01
    mesh = bmesh.new()
    mesh.from_mesh(liquid.data)
    volume = mesh.calc_volume()
    mesh.free()
    # A polygonal cylinder slightly underestimates the volume of a circular one.
    if not isclose(volume, amount, abs_tol=0.07):
        raise ValueError(f"{finish.name} volume is {volume:.3f} ml, expected {amount} ml")
    print(f"{finish.name}: mesh {volume:.3f} ml, depth {liquid.dimensions.z:.3f} cm")
    return liquid


def _whisk(data, metal, grip):
    """Shape wire loops around a handle axis and rest the head on the table."""
    handle_length = data["handle_length"]
    wire_radius = data["wire_radius"]
    head_length = data["whisk_length"]
    head_radius = data["whisk_width"] / 2
    z = head_radius + wire_radius
    y = -3.4
    tip = -1.6
    root = tip + head_length
    curve = bpy.data.curves.new("Whisk wire loops", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = wire_radius
    curve.bevel_resolution = 3
    for plane in range(3):
        roll = plane * pi / 3
        loop = curve.splines.new("POLY")
        loop.points.add(63)
        for index, point in enumerate(loop.points):
            angle = tau * index / len(loop.points)
            reach = head_radius * sin(angle)
            point.co = (tip + head_length * (1 - cos(angle)) / 2, y + reach * sin(roll), z + reach * cos(roll), 1)
        loop.use_cyclic_u = True
    head = bpy.data.objects.new("Wire balloon", curve)
    bpy.context.collection.objects.link(head)
    curve.materials.append(metal)
    box("Whisk ferrule", (root + 0.13, y, z), (0.7, 1.15, 1.15), metal, 0.18)
    box("Whisk handle", (root + handle_length / 2, y, z), (handle_length, 1.35, 1.35), grip, 0.6)
    return head


def assemble() -> None:
    """Check that the measured layers leave room for the whisk to work."""
    data = dimensions()
    radius, height, base = (data[key] for key in ("inner_radius", "cup_height", "base"))
    x = -6
    plastic = material("Clear reusable plastic", (0.91, 0.97, 0.99), (1, 1, 1), 0, 0.12)
    water = material("Water", (0.83, 0.94, 0.99), (1, 1, 1), 0, 0.06)
    oil = material("Golden oil", (0.98, 0.72, 0.27), (1, 1, 1), 0, 0.09)
    clear_wall(plastic)
    liquid(water)
    liquid(oil, (1.0, 0.66, 0.06), index=1.46, transmission=0.68)
    cup = _cup(radius, data["wall"], height, base, x, plastic)
    floor = max(face.center.z for face in cup.data.polygons if face.normal.z > 0.99 and len(face.vertices) > 4)
    floor_vertices = [vertex for vertex in cup.data.vertices if isclose(vertex.co.z, floor, abs_tol=0.00001)]
    inside_radius = max(vertex.co.xy.length for vertex in floor_vertices)
    water_layer = _layer(radius, floor, data["water_volume"], x, water)
    water_top = water_layer.location.z + water_layer.dimensions.z / 2
    oil_layer = _layer(radius, water_top, data["oil_volume"], x, oil)
    top = oil_layer.location.z + oil_layer.dimensions.z / 2
    clearance = cup.dimensions.z - top
    if clearance <= 0 or any(
        not isclose(layer.dimensions.x / 2, inside_radius, abs_tol=0.00001) for layer in (water_layer, oil_layer)
    ):
        raise ValueError("Both layers must meet the side of the cup and leave room below the rim")
    if not isclose(oil_layer.location.z - oil_layer.dimensions.z / 2, water_top, abs_tol=0.00001):
        raise ValueError("The water and oil layers must meet")

    metal = material("Stainless steel", (0.73, 0.78, 0.80), (1, 1, 1), 0, 0.24)
    metal.node_tree.nodes.get("Principled BSDF").inputs["Metallic"].default_value = 0.9
    grip = material("Terracotta handle", (0.61, 0.18, 0.085), (7, 7, 7), 0.009)
    head = _whisk(data, metal, grip)
    bpy.context.view_layer.update()
    blade = head.evaluated_get(bpy.context.evaluated_depsgraph_get())
    # Curve bounding boxes include padding. Measure the evaluated wire mesh itself.
    mesh = blade.to_mesh()
    axes = tuple(zip(*(tuple(vertex.co) for vertex in mesh.vertices), strict=True))
    lengths = [max(axis) - min(axis) for axis in axes]
    foot = min(axes[2])
    if min(axes[0]) <= cup.location.x + cup.dimensions.x / 2:
        raise ValueError("The whisk and cup must stand separately in the opening view")
    blade.to_mesh_clear()
    # With the head upright, its transverse width must clear the cup mouth.
    head_length, *widths = lengths
    head_width = max(widths)
    if head_width >= 2 * inside_radius or head_length >= cup.dimensions.z - floor:
        raise ValueError(f"Whisk head {head_length:.3f} by {head_width:.3f} cm does not fit the cup")
    penetration = min(top - floor, head_length)
    if penetration <= head_width:
        raise ValueError("The tip of the whisk must reach both layers with room to stir")
    if not isclose(foot, 0, abs_tol=0.025):
        raise ValueError("The whisk head must rest on the work surface")
    print(f"Whisk head: {head_width:.3f} cm wide, {penetration:.3f} cm of the tip can dip into the sample")
    print(f"Rim gap above oil: {clearance:.3f} cm")

    stone = material("Storm-blue worktop", (0.15, 0.25, 0.32), (4, 4, 4), 0.008)
    kitchen_table(25, 15, stone)
    for position, power, size in [((-12, 8, 24), 8300, 14), ((13, -16, 20), 4600, 20), ((0, 12, 9), 2100, 13)]:
        light(position, (0, 0, 2), power, size)
