"""Build the three-cup station for observing the path of melting ice.

Purpose: Give the illustrator matching transparent cups with a measurable water line and blue floating cubes.
Scope: Read centimetres and millilitres via out/geometry.json. Keep cup walls, the rim and the water footprint on
    the same polygonal profile. The scene uses a fixed idealised position for the cubes and illustrative dye trails.
Usage: Run make model water-convection or make render water-convection at the repository root.
Outputs: Populate the shared Blender scene and log cup spacing, geometric capacity, fill depth and ice headroom.
Failure: Raise ValueError when water, ice or cup placement violates the designed geometric clearances.
Used by: Standalone proof and opening rendering for the coloured water currents activity.
"""

from math import cos, isclose, sin, tau

import bmesh
import bpy
from mathutils import Vector
from studio import box, dimensions, light, material

SIDES = 96


def _cup(name, x, d, plastic):
    """Sweep a straight inside and outside wall around a flat translucent base."""
    inner = d["inner_radius"]
    outer = inner + d["wall"]
    rings = [(outer, 0), (outer, d["height"]), (inner, d["height"]), (inner, d["floor"])]
    vertices = [(r * cos(tau * i / SIDES), r * sin(tau * i / SIDES), z) for r, z in rings for i in range(SIDES)]
    faces = [tuple(reversed(range(SIDES))), tuple(range(3 * SIDES, 4 * SIDES))]
    for start in range(0, 3 * SIDES, SIDES):
        for i in range(SIDES):
            a, b = start + i, start + (i + 1) % SIDES
            faces.append((a, b, b + SIDES, a + SIDES))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    cup = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(cup)
    cup.location.x = x
    mesh.materials.append(plastic)
    for face in mesh.polygons:
        face.use_smooth = abs(face.normal.z) < 0.01
    return cup


def _dye(x, surface, depth, blue):
    """Show an illustrative streak inside the water without implying a measured path."""
    path = bpy.data.curves.new("Coloured meltwater", "CURVE")
    path.dimensions = "3D"
    path.bevel_depth = 0.16
    path.bevel_resolution = 4
    spline = path.splines.new("BEZIER")
    spline.bezier_points.add(3)
    for point, position, radius in zip(
        spline.bezier_points,
        [(x, -0.38, surface), (x + 0.3, -0.8, surface - 1), (x - 0.45, -1.1, surface - 2.2), (x - 0.16, -1, depth)],
        [1.4, 1.2, 0.72, 0.1],
    ):
        point.co = position
        point.radius = radius
        point.handle_left_type = "AUTO"
        point.handle_right_type = "AUTO"
    obj = bpy.data.objects.new("Blue dye trail", path)
    bpy.context.collection.objects.link(obj)
    path.materials.append(blue)


def assemble() -> None:
    """Check all three station positions using the cup, water and cube meshes."""
    d = dimensions()
    plastic = material("Clear cups", (0.89, 0.97, 0.99), (1, 1, 1), 0, 0.13)
    water = material("Clear water", (0.9, 0.98, 1), (1, 1, 1), 0, 0.055)
    ice = material("Frozen blue dye", (0.02, 0.29, 0.82), (11, 12, 12), 0.045, 0.19)
    blue = material("Blue food colouring", (0.015, 0.22, 0.72), (1, 1, 1), 0, 0.22)
    for finish, index, transmission in ((plastic, 1.47, 1), (water, 1.33, 1), (ice, 1.31, 0.36)):
        shader = finish.node_tree.nodes.get("Principled BSDF")
        shader.inputs["Transmission Weight"].default_value = transmission
        shader.inputs["IOR"].default_value = index

    inner = d["inner_radius"]
    area = SIDES * inner**2 * sin(tau / SIDES) / 2
    depth = d["water"] / area
    surface = d["floor"] + depth
    outer = inner + d["wall"]
    w, length = d["tray"]
    spacing = d["pitch"] - 2 * outer
    if spacing <= 0 or d["pitch"] + outer >= w / 2 or outer >= length / 2:
        raise ValueError("The three cups must have planning clearance on the tray")

    for number, x in enumerate((-d["pitch"], 0, d["pitch"]), 1):
        cup = _cup(f"Cup {number}", x, d, plastic)
        # Match the wall polygon and keep the two transparent surfaces numerically distinct.
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=SIDES, radius=inner - 0.00001, depth=depth, location=(x, 0, surface - depth / 2)
        )
        fill = bpy.context.object
        fill.name = f"Water {number}"
        fill.data.materials.append(water)
        for face in fill.data.polygons:
            face.use_smooth = abs(face.normal.z) < 0.01

        side = d["ice"]
        cube = box(f"Coloured ice {number}", (x, 0, surface - 0.42 * side), (side, side, side), ice, 0.13)
        bpy.context.view_layer.update()
        inner_wall = cup.data.vertices[2 * SIDES : 3 * SIDES]
        radius = min(v.co.xy.length for v in inner_wall)
        rim = max(v.co.z for v in inner_wall)
        floor = max(face.center.z for face in cup.data.polygons if face.normal.z > 0.99 and len(face.vertices) > 4)
        ice_corners = [cube.matrix_world @ Vector(v) for v in cube.bound_box]
        top = max(v.z for v in ice_corners)
        bottom = min(v.z for v in ice_corners)
        if not floor < bottom < surface < top < rim:
            raise ValueError(f"Ice in cup {number} must cross the surface and stay clear of its floor and rim")
        if max((v - Vector((x, 0, 0))).xy.length for v in ice_corners) >= radius:
            raise ValueError(f"Coloured ice in cup {number} must clear the side walls")
        mesh = bmesh.new()
        mesh.from_mesh(fill.data)
        volume = mesh.calc_volume()
        mesh.free()
        if not isclose(volume, d["water"], abs_tol=0.005):
            raise ValueError(f"Water in cup {number} measures {volume:g} mL")
        print(
            f"Cup {number}: {volume:.2f} mL, {depth:.2f} cm water depth, {top - surface:.2f} cm ice above water, "
            f"{rim - top:.2f} cm to rim, {spacing:.2f} cm between cups"
        )
        _dye(x, surface, 1.1, blue)

    tray = material("Pale sage tray", (0.45, 0.68, 0.61), (13, 13, 13), 0.002, 0.54)
    box("Tray", (0, 0, -0.24), (w, length, 0.48), tray, 0.19)
    for sign in (-1, 1):
        box("Tray long lip", (0, sign * (length / 2 - 0.18), 0.18), (w, 0.36, 0.48), tray, 0.14)
        box("Tray short lip", (sign * (w / 2 - 0.18), 0, 0.18), (0.36, length - 0.3, 0.48), tray, 0.14)
    table = material("Cream worktop", (0.72, 0.58, 0.42), (1.0, 7.0, 3.0), 0.009)
    box("Table", (0, 0, -1.49), (156, 130, 2), table, 0.19)
    light((-23, -12, 30), Vector((0, 0, 4)), 12000, 25)
    light((17, 15, 22), Vector((0, 0, 4)), 11500, 17)
