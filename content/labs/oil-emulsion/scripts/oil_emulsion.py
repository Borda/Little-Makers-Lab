"""Assemble three filled cups and the hand whisk for the oil-emulsion trial.

Purpose: Give the illustrated opening the three equal samples before whisking and the tool at the correct scale.
Scope: Read centimetres and millilitres from out/geometry.json in the isolated lab directory. Model the two
    flat liquid layers in every cup and the whisk laid on the tray in front of them. The scene provides dimensions for setup and fit.
Usage: Run make model oil-emulsion or make render oil-emulsion from the project root.
Outputs: Add the cups, layers, whisk, tray and table to the shared studio and print the verified measurements.
Failure: Raise ValueError if the layers miss their target volumes or the whisk cannot reach into the sample.
Used by: tools/studio.py during Blender model checks and preparation of the two opening views.
"""

from math import asin, cos, isclose, pi, sin, tau

import bmesh
import bpy
from liquids import clear_wall, liquid
from mathutils import Matrix, Vector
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
    if not isclose(volume, amount, rel_tol=0.001):
        raise ValueError(f"{finish.name} volume is {volume:.3f} ml, expected {amount} ml")
    print(f"{finish.name}: mesh {volume:.3f} ml, depth {liquid.dimensions.z:.3f} cm")
    return liquid


def _whisk(data, metal, grip):
    """Shape wire loops around a handle axis and rest the head and the handle end on the tray."""
    handle_length = data["handle_length"]
    wire_radius = data["wire_radius"]
    head_length = data["whisk_length"]
    head_radius = data["whisk_width"] / 2
    z = head_radius + wire_radius
    y = data["whisk_position"][1]
    tip = data["whisk_position"][0]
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
    ferrule = box("Whisk ferrule", (root + 0.13, y, z), (0.7, 1.15, 1.15), metal, 0.18)
    handle = box("Whisk handle", (root + handle_length / 2, y, z), (handle_length, 1.35, 1.35), grip, 0.6)
    # Tip the whisk about the middle of its head until the end of the handle rests on the tray too.
    middle = Vector((tip + head_length / 2, y, z))
    tilt = asin((z - 0.675) / (head_length / 2 + handle_length - 0.6))
    turn = Matrix.Translation(middle) @ Matrix.Rotation(tilt, 4, "Y") @ Matrix.Translation(-middle)
    bpy.context.view_layer.update()
    for part in (head, ferrule, handle):
        part.matrix_world = turn @ part.matrix_world
    bpy.context.view_layer.update()
    end = min((handle.matrix_world @ vertex.co).z for vertex in handle.data.vertices)
    if not isclose(end, 0, abs_tol=0.06):
        raise ValueError(f"The handle must rest on the tray, its lowest point is at {end:.3f} cm")
    return head


def _sample(data, x, plastic, water, oil):
    """Fill one cup, check the contact of its layers and return the cup, the oil surface and the floor height."""
    radius, height, base = (data[key] for key in ("inner_radius", "cup_height", "base"))
    cup = _cup(radius, data["wall"], height, base, x, plastic)
    cup.location.y = data["cup_row"]
    floor = max(face.center.z for face in cup.data.polygons if face.normal.z > 0.99 and len(face.vertices) > 4)
    water_layer = _layer(radius, floor, data["water_volume"], x, water)
    water_top = water_layer.location.z + water_layer.dimensions.z / 2
    oil_layer = _layer(radius, water_top, data["oil_volume"], x, oil)
    for layer in (water_layer, oil_layer):
        layer.location.y = data["cup_row"]
        if not isclose(layer.dimensions.x / 2, radius, abs_tol=0.00001):
            raise ValueError("Both layers must meet the side of the cup")
    top = oil_layer.location.z + oil_layer.dimensions.z / 2
    if height - top < 2:
        raise ValueError("Leave at least 2 cm below the rim for whisking")
    return cup, top, floor


def _tray(size):
    """Set a shallow lipped tray on the table to catch splashes."""
    width, depth = size
    finish = material("Teal tray", (0.018, 0.25, 0.24), (4, 4, 4), 0.003, 0.4)
    box("Tray", (0, 0, -0.23), (width, depth, 0.46), finish, 0.14)
    for sign in (-1, 1):
        box("Tray lip", (sign * (width / 2 - 0.18), 0, 0.25), (0.36, depth, 0.5), finish, 0.12)
        box("Tray lip", (0, sign * (depth / 2 - 0.18), 0.25), (width - 0.72, 0.36, 0.5), finish, 0.12)


def assemble() -> None:
    """Check that the three equal samples and the whisk fit together on the tray."""
    data = dimensions()
    plastic = material("Clear reusable plastic", (0.91, 0.97, 0.99), (1, 1, 1), 0, 0.12)
    water = material("Water", (0.055, 0.42, 0.64), (1, 1, 1), 0, 0.06)
    oil = material("Golden oil", (0.98, 0.72, 0.27), (1, 1, 1), 0, 0.09)
    clear_wall(plastic)
    # A stronger tint than real water keeps the boundary between the layers legible.
    liquid(water, (0.5, 0.8, 0.94), transmission=0.92)
    liquid(oil, (1.0, 0.66, 0.06), index=1.46, transmission=0.68)
    spacing, row = data["cup_spacing"], data["cup_row"]
    outer = data["inner_radius"] + data["wall"]
    for index in (-1, 0, 1):
        cup, top, floor = _sample(data, index * spacing, plastic, water, oil)
    gap = spacing - 2 * outer
    tray_width, tray_depth = data["tray"]
    if gap < 1 or spacing + outer > tray_width / 2 - 0.5 or row + outer > tray_depth / 2 - 0.5:
        raise ValueError("The three cups must stand apart and inside the tray")
    print(f"Gap between cups: {gap:.2f} cm. Rim gap above oil: {cup.dimensions.z - top:.3f} cm")

    metal = material("Stainless steel", (0.73, 0.78, 0.80), (1, 1, 1), 0, 0.24)
    metal.node_tree.nodes.get("Principled BSDF").inputs["Metallic"].default_value = 0.9
    grip = material("Terracotta handle", (0.61, 0.18, 0.085), (7, 7, 7), 0.009)
    head = _whisk(data, metal, grip)
    bpy.context.view_layer.update()
    blade = head.evaluated_get(bpy.context.evaluated_depsgraph_get())
    # Curve bounding boxes include padding. Measure the evaluated wire mesh itself.
    mesh = blade.to_mesh()
    axes = tuple(zip(*(tuple(vertex.co) for vertex in mesh.vertices), strict=True))
    head_length, *widths = (max(axis) - min(axis) for axis in axes)
    left, front, foot = (min(axis) for axis in axes)
    back = max(axes[1])
    blade.to_mesh_clear()
    head_width = max(widths)
    if head_width >= 2 * data["inner_radius"] - 2 or head_length >= cup.dimensions.z - floor:
        raise ValueError(f"Whisk head {head_length:.3f} by {head_width:.3f} cm cannot swing inside the cup")
    right = data["whisk_position"][0] + data["whisk_length"] + data["handle_length"]
    if left < 0.5 - tray_width / 2 or right > tray_width / 2 - 0.5 or front < 0.5 - tray_depth / 2:
        raise ValueError("The whisk must lie inside the tray")
    if back > row - outer - 0.3 or not isclose(foot, 0, abs_tol=0.025):
        raise ValueError("The whisk must rest on the tray clear of the cups")
    depth = min(top - floor, head_length)
    print(
        f"Whisk head: {head_width:.3f} cm wide, {depth:.3f} of {head_length:.3f} cm covered when it stands on the floor"
    )

    _tray(data["tray"])
    table = material("Warm tabletop", (0.65, 0.47, 0.32), (3, 10, 4), 0.009)
    box("Table", (0, 0, -0.97), (300, 300, 1), table, 0)
    light((-20, -27, 38), (0, 0, 3), 10500, 27)
    light((24, 19, 28), (0, 0, 3), 6800, 23)
