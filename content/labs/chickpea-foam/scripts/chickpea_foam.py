"""Build the chickpea foam measurement setup and check the cup and hand whisk.

Purpose: Give the illustrated opening a dimensioned view of the clear cup, ruler and hand whisk.
Scope: Use centimetres and millilitres from local dimensions.yaml through the shared studio. The
    cream-coloured layer stands in for foam and illustrates where to measure. Its shape and height
    are design props and do not estimate the volume or the lifetime of real chickpea foam.
Usage: Run make model chickpea-foam or make lab chickpea-foam from the repository root.
Outputs: Add the checked assembly, tabletop and lamps to the current Blender scene.
Failure: Raise ValueError if the dose, cup and whisk dimensions are inconsistent.
Used by: tools/studio.py during model preparation and the illustrated Czech lab build.
"""

from math import asin, cos, isclose, pi, sin, tau

import bmesh
import bpy
from liquids import clear_wall
from mathutils import Matrix
from studio import box, dimensions, light, material


def _cup(x, radius, wall, floor, height, finish):
    """Build the open, straight-walled vessel and enclose its flat base."""
    count = 96
    angles = [tau * index / count for index in range(count)]
    profile = [(radius + wall, 0), (radius + wall, height), (radius, height), (radius, floor)]
    points = [(r * cos(a), r * sin(a), z) for r, z in profile for a in angles]
    faces = [tuple(reversed(range(count))), tuple(range(len(points) - count, len(points)))]
    for start in range(0, len(points) - count, count):
        for index in range(count):
            a = start + index
            b = start + (index + 1) % count
            faces.append((a, b, b + count, a + count))
    mesh = bpy.data.meshes.new("Straight cup")
    mesh.from_pydata(points, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = abs(face.normal.z) < 0.99
    obj = bpy.data.objects.new("Clear cup", mesh)
    obj.location.x = x
    bpy.context.collection.objects.link(obj)
    return obj


def _layer(name, x, bottom, depth, radius, finish):
    """Place a cylindrical layer inside the clear cup."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=radius, depth=depth, location=(x, 0, bottom + depth / 2))
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(finish)
    for face in obj.data.polygons:
        face.use_smooth = abs(face.normal.z) < 0.99
    return obj


def _whisk(d, metal, handle):
    """Put the curved wire loops next to the cup so the foam edge remains visible."""
    tip, y = -4.6, -2.9
    radius = d["whisk_width"] / 2
    wire = d["wire_radius"]
    length = d["whisk_length"]
    z = radius + wire
    rotor = bpy.data.curves.new("Whisk loops", "CURVE")
    rotor.dimensions = "3D"
    rotor.bevel_depth = wire
    rotor.bevel_resolution = 2
    for plane in range(4):
        roll = plane * pi / 4
        loop = rotor.splines.new("POLY")
        loop.points.add(63)
        for index, point in enumerate(loop.points):
            angle = tau * index / len(loop.points)
            reach = radius * sin(angle)
            point.co = (tip + length * (1 - cos(angle)) / 2, y + reach * sin(roll), z + reach * cos(roll), 1)
        loop.use_cyclic_u = True
    rotor.materials.append(metal)
    head = bpy.data.objects.new(rotor.name, rotor)
    bpy.context.collection.objects.link(head)
    ferrule = box("Whisk ferrule", (tip + length, y, z), (1.25, 1.0, 1.0), metal, 0.22)
    grip = d["grip_length"]
    shaft = box("Whisk grip", (tip + length + 0.6 + grip / 2, y, z), (grip, 1.2, 1.2), handle, 0.45)
    # Lower the handle about the widest part of the loops until its end rests on the table.
    bpy.context.view_layer.update()
    pivot = Matrix.Translation((tip + length / 2, y, z))
    lean = asin((z - 0.6) / (length / 2 + 0.6 + grip))
    for part in (head, ferrule, shaft):
        part.matrix_world = pivot @ Matrix.Rotation(lean, 4, "Y") @ pivot.inverted() @ part.matrix_world
    return head


def assemble() -> None:
    """Check liquid volume, wall fit, space above the foam and whisk clearance."""
    d = dimensions()
    r, floor, rim = d["cup_radius"], d["cup_base"], d["cup_height"]
    if not 0 < d["cup_wall"] < r or not 0 < floor < rim:
        raise ValueError("The cup must have an open top and a solid floor")
    clear = material("Clear plastic", (0.90, 0.97, 0.99), (1, 1, 1), 0, 0.11)
    clear_wall(clear)
    # A weaker mirror keeps the far wall from repeating the foam above its real top.
    for node in clear.node_tree.nodes:
        if node.type == "BSDF_PRINCIPLED":
            node.inputs["IOR"].default_value = 1.12
    amber = material("Chickpea liquid", (0.59, 0.31, 0.11), (4, 4, 4), 0.004, 0.16)
    cream = material("Chickpea foam", (0.96, 0.82, 0.55), (25, 25, 25), 0.065, 0.52)
    metal = material("Stainless whisk wires", (0.66, 0.70, 0.75), (5, 5, 5), 0.005, 0.26)
    metal.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value = 0.82
    teal = material("Teal handle", (0.036, 0.35, 0.38), (8, 8, 8), 0.01)
    x = -8.4
    cup = _cup(x, r, d["cup_wall"], floor, rim, clear)
    dose = d["dose_ml"]
    # Part of the dose is held in the foam, so the layer below it is shallower than the poured dose.
    left = d["illustrated_liquid_ml"]
    if not 0 < left < dose:
        raise ValueError("Whisking cannot add liquid under the foam")
    depth = left / (pi * r**2)
    poured = 10 * dose / (pi * r**2)
    liquid = _layer("Liquid under the foam", x, floor, depth, r - 0.001, amber)
    top = liquid.location.z + liquid.dimensions.z / 2
    layer = _layer("Illustrative foam", x, top, d["illustrated_foam_depth"], r - 0.002, cream)
    foam_top = layer.location.z + layer.dimensions.z / 2

    # Use the actual dose mesh and the cup's inner floor ring for the fit check.
    mesh = bmesh.new()
    mesh.from_mesh(liquid.data)
    volume = mesh.calc_volume()
    mesh.free()
    inside = max(v.co.xy.length for v in cup.data.vertices if isclose(v.co.z, floor, abs_tol=0.00001))
    floor_gap = liquid.location.z - liquid.dimensions.z / 2 - floor
    if not isclose(volume, left, abs_tol=0.08) or not isclose(floor_gap, 0, abs_tol=0.00001):
        raise ValueError("The liquid mesh must meet the cup floor and enclose the illustrated volume")

    head = _whisk(d, metal, teal)
    bpy.context.view_layer.update()
    wire = head.evaluated_get(bpy.context.evaluated_depsgraph_get())
    profile = wire.to_mesh()
    head_height = max(v.co.z for v in profile.vertices) - min(v.co.z for v in profile.vertices)
    wire.to_mesh_clear()
    rim_gap = cup.dimensions.z - foam_top
    whisk_gap = 2 * inside - head_height
    if min(rim_gap, whisk_gap) <= 0 or layer.dimensions.x / 2 >= inside:
        raise ValueError("The foam or whisk exceeds the usable space of the cup")
    print(
        f"Poured dose {poured:.1f} mm deep, liquid mesh {volume:.2f} ml, foam {rim_gap:.2f} cm below rim, "
        f"whisk {whisk_gap:.2f} cm narrower than opening"
    )

    # Raised foam bubbles make the cream layer readable from the opening view.
    for index in range(110):
        angle = index * 2.39996
        radial = r * 0.87 * (index / 110) ** 0.5
        size = 0.12 + 0.28 * (index * 5 % 11 / 10) ** 2
        bpy.ops.mesh.primitive_ico_sphere_add(
            subdivisions=3,
            radius=size,
            location=(
                x + radial * cos(angle),
                radial * sin(angle),
                foam_top - 0.3 * size,
            ),
        )
        bubble = bpy.context.object
        bubble.name = "Foam bubble"
        bubble.data.materials.append(cream)
        for face in bubble.data.polygons:
            face.use_smooth = True

    ruler = material("Warm maple wood ruler", (0.82, 0.53, 0.24), (10, 8, 13), 0.015)
    graphite = material("Ruler ticks", (0.077, 0.069, 0.051), (8, 8, 8), 0.003)
    box("Wooden ruler", (3.4, 3.2, 0.095), (11.4, 1.65, 0.19), ruler, 0.055)
    for index in range(106):
        length = 0.7 if index % 10 == 0 else 0.37 if index % 5 == 0 else 0.24
        box("Graduation", (index * 0.10 - 1.85, 2.50 + length / 2, 0.193), (0.022, length, 0.006), graphite, 0)
    table = material("Muted aubergine worktop", (0.31, 0.23, 0.38), (6, 6, 6), 0.008)
    box("Tabletop", (0, 0, -0.5), (140, 125, 1), table, 0.07)
    light((-16, -11, 23), (0, 0, 2), 5000, 13)
    light((10, 8, 18), (0, 0, 2), 6100, 13)
