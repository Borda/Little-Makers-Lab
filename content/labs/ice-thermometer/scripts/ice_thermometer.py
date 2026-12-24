"""Build the narrow cup and digital probe for an ice-melting observation.

Purpose: Show a floating ice sample with the thermometer and spoon lying ready on a small tray.
Scope: Read dimensions in centimetres, water in millilitres and ice in grams. Check the original water and the
    final melted sample at the same probe position, then lay the thermometer down. Show visible floating pieces for one intermediate observation.
Usage: Run make model ice-thermometer or make render ice-thermometer from the repository root.
Outputs: Save the assembled Blender scene and report the two fill depths, probe submersion and cup headroom.
Failure: Raise ValueError if either fill cannot clear the rim, if the probe touches the cup or if chunks collide with it.
Used by: Standalone crushed ice card and its chapter artwork.
"""

from math import cos, isclose, sin, tau

import bpy
from geometry import smooth_cylinder
from mathutils import Vector
from studio import box, dimensions, light, material

SIDES = 96


def _cup(centre, rings, finish):
    """Sweep a straight, transparent cup with a closed base and an open rim."""
    vertices = [(r * cos(tau * i / SIDES), r * sin(tau * i / SIDES), z) for r, z in rings for i in range(SIDES)]
    faces = [tuple(reversed(range(SIDES))), tuple(range(3 * SIDES, 4 * SIDES))]
    for start in range(0, 3 * SIDES, SIDES):
        for i in range(SIDES):
            a, b = start + i, start + (i + 1) % SIDES
            faces.append((a, b, b + SIDES, a + SIDES))
    mesh = bpy.data.meshes.new("Cup wall")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    cup = bpy.data.objects.new("Clear plastic cup", mesh)
    bpy.context.collection.objects.link(cup)
    cup.location = centre
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = len(face.vertices) == 4
    return cup


def assemble() -> None:
    """Check both fill limits and show a centred reading while pieces remain visible."""
    d = dimensions()
    cup_finish = material("Clear reusable plastic", (0.92, 0.96, 0.96), (3, 3, 3), 0, 0.055)
    water = material("Cold water", (0.87, 0.95, 0.97), (1, 1, 1), 0, 0.028)
    ice = material("Cloudy ice chips", (0.77, 0.87, 0.95), (6, 8, 9), 0.008, 0.22)
    for finish, index, transmission in ((cup_finish, 1.47, 0.94), (water, 1.33, 0.95), (ice, 1.31, 0.32)):
        shader = finish.node_tree.nodes.get("Principled BSDF")
        shader.inputs["Transmission Weight"].default_value = transmission
        shader.inputs["IOR"].default_value = index

    # Thin clear plastic preserves a readable view of the probe and ice through the curved side.
    tree = cup_finish.node_tree
    output = tree.nodes.get("Material Output")
    plastic_surface = tree.nodes.get("Principled BSDF")
    clear_surface = tree.nodes.new("ShaderNodeBsdfTransparent")
    visibility = tree.nodes.new("ShaderNodeMixShader")
    visibility.inputs[0].default_value = 0.74
    tree.links.new(plastic_surface.outputs[0], visibility.inputs[1])
    tree.links.new(clear_surface.outputs[0], visibility.inputs[2])
    tree.links.new(visibility.outputs[0], output.inputs["Surface"])
    steel = material("Brushed steel", (0.65, 0.71, 0.73), (22, 16, 8), 0.002, 0.24)
    steel.node_tree.nodes.get("Principled BSDF").inputs["Metallic"].default_value = 0.75
    coral = material("Coral thermometer handle", (0.89, 0.24, 0.14), (9, 9, 12), 0.003, 0.42)
    ink = material("LCD display and buttons", (0.15, 0.22, 0.24), (5, 5, 6), 0.002, 0.32)

    floor, rim = d["cup_floor"], d["cup_height"]
    radius, wall = d["inner_radius"], d["cup_wall"]
    x, y = -4.6, 1.7
    cup = _cup((x, y, 0), [(radius + wall, 0), (radius + wall, rim), (radius, rim), (radius, floor)], cup_finish)
    tip = floor + d["probe_above_floor"]
    length, probe_radius = d["probe_length"], d["probe_radius"]
    probe = smooth_cylinder("Digital probe tip", (x, y, tip + length / 2), probe_radius, length, steel, sides=32)
    fill_radius = radius - 0.008
    sample_area = SIDES * fill_radius**2 * sin(tau / SIDES) / 2
    for name, millilitres in (("Initial water", d["water_ml"]), ("Water and melted ice", d["water_ml"] + d["ice_g"])):
        # In this straight cup floating ice displaces its water-equivalent volume, ignoring density changes.
        depth = millilitres / sample_area
        fill = smooth_cylinder(name, (x, y, floor + depth / 2), fill_radius, depth, water, sides=SIDES)
        bpy.context.view_layer.update()
        fill_vertices = [fill.matrix_world @ vertex.co for vertex in fill.data.vertices]
        surface = max(v.z for v in fill_vertices)
        volume = sample_area * (surface - min(v.z for v in fill_vertices))
        probe_point = min((probe.matrix_world @ vertex.co).z for vertex in probe.data.vertices)
        cup_top = max((cup.matrix_world @ vertex.co).z for vertex in cup.data.vertices)
        if (
            not isclose(volume, millilitres, abs_tol=0.001)
            or not floor < probe_point < surface < cup_top < tip + length
        ):
            raise ValueError(f"{name} must cover the probe tip and leave room below the rim")
        print(
            f"{name}: {volume:.2f} mL, {depth:.2f} cm fill depth, "
            f"{surface - probe_point:.2f} cm immersion and {cup_top - surface:.2f} cm headroom"
        )
        if name == "Initial water":
            bpy.data.objects.remove(fill, do_unlink=True)

    # A child holds the thermometer only while reading it, so it lies in front of the cup between readings.
    handle_l, handle_w, handle_h = d["handle"]
    start, front = -5.8, -2.7
    probe.rotation_euler.y = tau / 4
    probe.location = (start + length / 2, front, handle_h / 2)
    grip_x = start + length + handle_l / 2
    if grip_x + handle_l / 2 >= d["tray"][0] / 2 or front + handle_w / 2 >= y - radius - wall:
        raise ValueError("The resting thermometer must fit on the tray in front of the cup")
    box("Thermometer handle", (grip_x, front, handle_h / 2), (handle_l, handle_w, handle_h), coral, 0.25)
    box("LCD", (grip_x - 0.9, front, handle_h + 0.01), (2.1, 1.2, 0.035), ink, 0.08)

    for i, size in enumerate(
        ((1.04, 0.83, 1.15), (0.84, 0.82, 0.97), (1.1, 0.95, 0.96), (0.98, 1.04, 0.97), (1.12, 0.91, 1.18))
    ):
        angle = tau * i / 5 + 0.18
        # The illustrated pieces have partly melted and float with only their tips above the surface.
        centre = (x + 1.37 * cos(angle), y + 1.37 * sin(angle), surface + 0.12 - size[2] / 2)
        chip = box("Floating ice fragment", centre, size, ice, 0.16)
        chip.rotation_euler.z = angle + 0.26
        bpy.context.view_layer.update()
        vertices = [chip.matrix_world @ vertex.co for vertex in chip.data.vertices]
        radial = [(v - cup.location).xy.length for v in vertices]
        if max(radial) >= radius or max(v.z for v in vertices) <= surface:
            raise ValueError("The ice pieces must fit, show above water and stay inside the cup")

    spoon = material("Brushed silver spoon", (0.67, 0.71, 0.74), (13, 14, 11), 0.002, 0.33)
    spoon.node_tree.nodes.get("Principled BSDF").inputs["Metallic"].default_value = 0.8
    box("Spoon handle", (5.0, 1.9, 0.10), (6.1, 0.67, 0.20), spoon, 0.09)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=1, location=(1.87, 1.9, 0.21))
    scoop = bpy.context.object
    scoop.name = "Teaspoon bowl"
    scoop.scale = (1.35, 0.90, 0.15)
    scoop.data.materials.append(spoon)
    for face in scoop.data.polygons:
        face.use_smooth = True

    tray = material("Blue-green tray", (0.21, 0.52, 0.49), (18, 18, 19), 0.005, 0.55)
    tray_w, tray_l = d["tray"]
    box("Tray base", (0, 0, -0.18), (tray_w, tray_l, 0.36), tray, 0.17)
    for sign in (-1, 1):
        box("Tray long lip", (0, sign * (tray_l / 2 - 0.18), 0.12), (tray_w, 0.36, 0.24), tray, 0.10)
        box("Tray short lip", (sign * (tray_w / 2 - 0.18), 0, 0.12), (0.36, tray_l, 0.24), tray, 0.10)
    table = material("Soft mauve worktop", (0.53, 0.43, 0.52), (8, 8, 6), 0.004, 0.65)
    box("Table", (0, 0, -1.05), (90, 90, 1.35), table, 0.05)
    light((-8, -12, 20), Vector((0, 0, 4)), 9700, 13)
    light((10, 9, 14), Vector((0, 0, 5)), 5800, 10)
