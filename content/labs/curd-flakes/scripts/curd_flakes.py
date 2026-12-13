"""Build the milk curds strainer and check seating and receiving volume.

Purpose: Show the supported sieve, its mesh and the visible milk curds at the observation stage
    of the illustrated opening. The bowl and sieve are drawn as separate parts.
Scope: Dimensions are in centimetres and doses in millilitres. The milk-coloured volume represents
    the full sample before draining and the curds illustrate the appearance of captured flakes.
Usage: Run make model curd-flakes or make lab curd-flakes from the repository root.
Outputs: Add the bowl, sieve, sample reference, worktop and lights to the current Blender scene.
Failure: Raise ValueError if the sieve is unsupported or the sample intersects the mesh or vessel.
Used by: tools/studio.py during model preparation and the illustrated Czech lab build.
"""

from math import cos, isclose, pi, sin, sqrt, tau

import bmesh
import bpy
from studio import box, dimensions, light, material


def _bowl(profile, glaze):
    """Revolve the bowl wall and seal only the inner and outer floor surfaces."""
    sides = 96
    angles = [tau * index / sides for index in range(sides)]
    points = [(r * cos(a), r * sin(a), z) for r, z in profile for a in angles]
    faces = [tuple(reversed(range(sides))), tuple(range(len(points) - sides, len(points)))]
    for start in range(0, len(points) - sides, sides):
        for index in range(sides):
            a = start + index
            b = start + (index + 1) % sides
            faces.append((a, b, b + sides, a + sides))
    mesh = bpy.data.meshes.new("Receiving bowl")
    mesh.from_pydata(points, [], faces)
    mesh.update()
    mesh.materials.append(glaze)
    for face in mesh.polygons:
        face.use_smooth = len(face.vertices) == 4
    obj = bpy.data.objects.new(mesh.name, mesh)
    bpy.context.collection.objects.link(obj)
    return obj


def _basket(radius, seat, depth, wire_radius, finish):
    """Form a shallow parabolic fine wire mesh with both sets reaching the rim."""
    curves = bpy.data.curves.new("Crossed wires", "CURVE")
    curves.dimensions = "3D"
    curves.bevel_depth = wire_radius
    curves.bevel_resolution = 2
    for reverse in (False, True):
        for index in range(-19, 20):
            fixed = radius * index / 20
            reach = sqrt(radius**2 - fixed**2)
            line = curves.splines.new("POLY")
            line.points.add(24)
            for segment, point in enumerate(line.points):
                free = -reach + 2 * reach * segment / 24
                x, y = (free, fixed) if reverse else (fixed, free)
                z = seat - depth * (1 - (x**2 + y**2) / radius**2)
                point.co = (x, y, z, 1)
    curves.materials.append(finish)
    basket = bpy.data.objects.new(curves.name, curves)
    bpy.context.collection.objects.link(basket)
    return basket


def assemble() -> None:
    """Check strainer support, mesh clearance and the largest trial's liquid volume."""
    d = dimensions()
    inner, outer = d["rim_radius"], d["rim_radius"] + d["wall"]
    floor, rim, base = d["floor"], d["bowl_height"], d["floor_radius"]
    sieve_r, rim_wire, depth = d["sieve_radius"], d["rim_wire_radius"], d["sieve_depth"]
    glaze = material("Teal ceramic", (0.055, 0.40, 0.45), (8, 8, 10), 0.007, 0.26)
    orange = material("Burnt orange grip", (0.63, 0.24, 0.09), (13, 13, 13), 0.01, 0.28)
    steel = material("Stainless sieve", (0.60, 0.66, 0.68), (7, 7, 7), 0.008, 0.33)
    steel.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value = 0.71
    white = material("Curd flakes", (0.97, 0.89, 0.69), (28, 28, 28), 0.03, 0.55)
    whey = material("Cloudy drained sample", (0.69, 0.67, 0.34), (11, 11, 11), 0.005, 0.23)
    bowl = _bowl([(base + d["wall"], 0), (outer, rim - 0.28), (outer, rim), (inner, rim), (base, floor)], glaze)
    seat = rim + rim_wire
    bpy.ops.mesh.primitive_torus_add(
        major_segments=96, minor_segments=16, location=(0, 0, seat), major_radius=sieve_r, minor_radius=rim_wire
    )
    ring = bpy.context.object
    ring.name = "Sieve rim"
    ring.data.materials.append(orange)
    for face in ring.data.polygons:
        face.use_smooth = True

    # End the wire basket just inside the rim and seat the ring directly on the bowl lip.
    basket = _basket(sieve_r - 0.08, seat, depth, d["wire_radius"], steel)
    box("Sieve handle", (sieve_r + 2.55, 0, seat), (5.4, 1.25, 0.38), orange, 0.17)
    volume = d["milk_ml"] + d["additions_ml"]
    radius = base - 0.03
    liquid_depth = volume / (pi * radius**2)
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=96, radius=radius, depth=liquid_depth, location=(0, 0, floor + liquid_depth / 2)
    )
    liquid = bpy.context.object
    liquid.name = "Maximum received sample"
    liquid.data.materials.append(whey)
    bpy.context.view_layer.update()
    mesh = bmesh.new()
    mesh.from_mesh(liquid.data)
    actual_volume = mesh.calc_volume()
    mesh.free()
    top = liquid.location.z + liquid.dimensions.z / 2
    rim_contact = ring.location.z + min(v.co.z for v in ring.data.vertices)
    bowl_rim = max(v.co.z for v in bowl.data.vertices)
    if not (inner < sieve_r < outer and isclose(rim_contact, bowl_rim, abs_tol=0.00001)):
        raise ValueError("The sieve rim must seat on the annular lip of the bowl.")
    evaluated = basket.evaluated_get(bpy.context.evaluated_depsgraph_get())
    mesh = evaluated.to_mesh()
    clearance = min(v.co.z for v in mesh.vertices) - top
    evaluated.to_mesh_clear()
    if clearance <= 0 or liquid.dimensions.x / 2 >= base or not isclose(actual_volume, volume, abs_tol=0.04):
        raise ValueError("The largest sample must fit underneath the basket without touching the bowl walls.")
    print(
        f"Sieve diameter {ring.dimensions.x:.2f} cm, receiving mesh {actual_volume:.2f} ml, clearance {clearance:.2f} cm"
    )

    # Curds have irregular shapes and collect at the low point of the basket.
    for index in range(25):
        a = index * 2.39996
        r = 0.28 * sqrt(index)
        size = 0.17 + 0.17 * (index % 7) / 6
        z = seat - depth * (1 - (r / (sieve_r - 0.08)) ** 2)
        bpy.ops.mesh.primitive_ico_sphere_add(
            subdivisions=2, radius=size, location=(r * cos(a), r * sin(a), z + size / 3)
        )
        obj = bpy.context.object
        obj.name = "Curd flake"
        obj.scale = (1.45, 0.78, 0.71)
        obj.rotation_euler.z = a
        obj.data.materials.append(white)

    table = material("Slate blue countertop", (0.23, 0.33, 0.44), (6, 6, 7), 0.008)
    box("Countertop", (0, 0, -0.5), (110, 110, 1), table, 0.04)
    light((-12, -9, 20), (0, 0, 2), 4300, 11)
    light((10, 9, 18), (0, 0, 3), 4900, 10)
