"""Arrange three homemade cars on the vehicles chapter tabletop.

Purpose: Introduce rubber bands, wind power and wheel diameter in a single view.
Scope: Reuse the assembled car and its studio, adding two illustrative concepts. The extra vehicles suggest future
    activities and do not simulate performance.
Usage: Call compose in Blender after opening the rubber band car model. All lengths are centimetres, with the
    original tabletop defining the rolling surface.
Outputs: Adjust the camera, lighting and objects in memory for the wide opening. The caller controls rendering and
    saving, leaving the lab scene untouched.
Failure: Let missing model parts, materials and Blender errors stop the build.
Used by: The illustrated chapter renderer for vehicles.
"""

from math import atan2, hypot, pi, radians, sin

import bpy
from mathutils import Matrix
from studio import box, frame, light, material


def _round_part(parent, name, center, radius, length, finish, *, upright=False):
    """Turn a skewer or wheel in the vehicle's local frame."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=72, radius=radius, depth=length, location=center)
    part = bpy.context.object
    part.name = name
    part.parent = parent
    if not upright:
        part.rotation_euler.x = pi / 2
    part.data.materials.append(finish)
    bevel = part.modifiers.new("Soft rim", "BEVEL")
    bevel.width = min(0.06, length / 4)
    bevel.segments = 3


def _sail(car, coral, cream, gold):
    """Bend striped paper away from the mast and top it with a pennant."""
    bamboo = bpy.data.materials["Bamboo"]
    _round_part(car, "Mast socket", (-2, 0, 3.1), 0.6, 1.1, bamboo, upright=True)
    _round_part(car, "Mast", (-2, 0, 9.5), 0.12, 13.8, bamboo, upright=True)
    verts, faces = [], []
    # Narrow each successive strip towards the top, folding the free edge back.
    for row in range(13):
        width = 8.3 * (1 - row / 12) + 0.15
        for col in range(13):
            u = col / 12
            verts.append((-1.94 + width * u, -0.07 - width * (0.25 * sin(pi * u) - 0.15 * u), 4 + row * 0.88))
            if row and col:
                i = len(verts) - 1
                faces.append((i - 14, i - 13, i, i - 1))
    verts.extend([(-2, 0, 16.25), (-5.8, -0.6, 15.6), (-2, 0, 14.9)])
    faces.append(tuple(range(len(verts) - 3, len(verts))))
    mesh = bpy.data.meshes.new("Striped paper")
    mesh.from_pydata(verts, [], faces)
    for finish in (coral, cream, gold):
        mesh.materials.append(finish)
    for face in mesh.polygons:
        face.material_index = (face.index // 24) % 2
        face.use_smooth = True
    mesh.polygons[-1].material_index = 2
    sheet = bpy.data.objects.new("Sail and pennant", mesh)
    bpy.context.collection.objects.link(sheet)
    sheet.parent = car
    sheet.modifiers.new("Paper", "SOLIDIFY").thickness = 0.035


def compose(scene: bpy.types.Scene) -> None:
    """Frame the working car between two contrasting ideas from the outline."""
    table = scene.objects["Surface"]
    ground = table.location.z + table.dimensions.z / 2
    pilot = Matrix.Translation((8, -4.1, 0)) @ Matrix.Rotation(radians(-27), 4, "Z") @ Matrix.Translation((-8, 0, 0))
    for obj in scene.objects:
        if obj.type in {"MESH", "CURVE"} and obj != table:
            obj.matrix_world = pilot @ obj.matrix_world
        elif obj.type == "LIGHT":
            obj.hide_render = True

    coral = material("Vermilion", (0.92, 0.075, 0.025), (27, 27, 27), 0.012)
    cream = material("Ivory", (1, 0.91, 0.7), (27, 27, 27), 0.012)
    gold = material("Marigold", (1, 0.53, 0.025), (22, 22, 22), 0.012)
    tyre = material("Tyre", (0.022, 0.039, 0.06), (9, 9, 9), 0.014)
    teal = bpy.data.materials["Paper straw"]
    wood = bpy.data.materials["Bamboo"]
    for name, x, y, angle, rear, front, paint, rim in [
        ("Wind car", -9, 0.6, -22, 1.7, 1.7, teal, coral),
        ("Wheel test", 24.5, 8, 24, 3.65, 1.65, gold, teal),
    ]:
        bpy.ops.object.empty_add(location=(x, y, ground))
        car = bpy.context.object
        car.name = name
        car.rotation_euler.z = radians(angle)
        for axle, radius in [(-5, rear), (5, front)]:
            _round_part(car, "Axle", (axle, 0, radius), 0.15, 9.4, wood)
            _round_part(car, "Sleeve", (axle, 0, radius), 0.3, 6.4, teal)
            for sign in (-1, 1):
                _round_part(car, "Tyre", (axle, sign * 3.95, radius), radius, 1, tyre)
                _round_part(car, "Rim", (axle, sign * 3.95, radius), radius * 0.79, 1.06, rim)
                if radius > 3:
                    _round_part(car, "Gold disc", (axle, sign * 4.5, radius), 2.3, 0.07, gold)
                    _round_part(car, "Inset", (axle, sign * 4.54, radius), 2.06, 0.07, rim)
                    stripe = box("Turn marker", (axle, sign * 4.58, radius + 1.2), (0.32, 0.04, 1.65), cream, 0.01)
                    stripe.parent = car
                _round_part(car, "Hub", (axle, sign * 4.5, radius), 0.53, 0.23, cream)
        # Pitch the board to touch both straw bearings when the wheel sizes differ.
        pitch = atan2(rear - front, 10)
        deck = box("Board", (0, 0, 0), (13.5, 6.4, 0.55), paint, 0.1)
        deck.parent = car
        deck.rotation_euler.y = pitch
        deck.location.z = (rear + front) / 2 + 0.575 * hypot(10, rear - front) / 10
        for side in (-1, 1):
            box("Paper stripe", (0, side * 2.4, 0.28), (13.3, 0.38, 0.02), cream, 0.008).parent = deck
        if name == "Wind car":
            _sail(car, coral, cream, gold)

    light((-13, -17, 33), (6, 0, 0), 15500, 21)
    light((25, 16, 23), (12, 0, 0), 9500, 16)
    frame(scene, (8, -70, 49), (8, 0, 2.7), scale=55)
