"""Model the row of two jugs and three cups for mixing water at the table.

Purpose: Give the illustrator a consistent view of the empty jugs and three equal mixtures.
Scope: Read centimetres and millilitres from out/geometry.json. Match the marked portions, total volume, available
    headroom and the placement of the thermometer tip. Treat the vessels as straight cylinders and the probe's submerged
    volume as negligible. The model describes placement only and does not calculate the mixture temperature.
Usage: Run make model mixing-water or make render mixing-water from the repository root.
Outputs: Populate the shared Blender studio and print the modelled fill and probe clearances for each trial.
Failure: Raise ValueError for a vessel, fill or thermometer position outside the design bounds.
Used by: Standalone model checks and the illustrated openings for the water mixing activity.
"""

from itertools import combinations
from math import cos, dist, hypot, isclose, sin, tau

import bmesh
import bpy
from mathutils import Vector
from studio import box, dimensions, light, material

SIDES = 96


def _cup(name, centre, d, plastic):
    """Sweep the outside, rim and inside of a flat-bottomed plastic cup."""
    radius, height, base = d["inner_radius"], d["height"], d["base"]
    outer = radius + d["wall"]
    rings = [(outer, 0), (outer, height), (radius, height), (radius, base)]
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
    cup.location = (*centre, 0)
    mesh.materials.append(plastic)
    for face in mesh.polygons:
        face.use_smooth = abs(face.normal.z) < 0.01
    return cup


def _fill(cup, d, amount, water):
    """Measure a portion in its cup using the exact area of the model's circular mesh."""
    radius = d["inner_radius"]
    depth = amount / (SIDES * radius**2 * sin(tau / SIDES) / 2)
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=SIDES, radius=radius, depth=depth, location=(*cup.location.xy, d["base"] + depth / 2)
    )
    fill = bpy.context.object
    fill.name = "Water"
    fill.data.materials.append(water)
    for face in fill.data.polygons:
        face.use_smooth = abs(face.normal.z) < 0.01
    return fill


def _check_fill(cup, fill, amount):
    """Check the measured mesh volume and identify its margins inside the vessel."""
    inner_wall = cup.data.vertices[2 * SIDES : 3 * SIDES]
    radius = min(v.co.xy.length for v in inner_wall)
    rim = max(v.co.z for v in inner_wall)
    floor = max(face.center.z for face in cup.data.polygons if face.normal.z > 0.99 and len(face.vertices) > 4)
    bpy.context.view_layer.update()
    vertices = [fill.matrix_world @ vertex.co for vertex in fill.data.vertices]
    bottom = min(v.z for v in vertices)
    surface = max(v.z for v in vertices)
    widest = max(hypot(v.x - cup.location.x, v.y - cup.location.y) for v in vertices)
    if not isclose(bottom, floor, abs_tol=0.00001) or widest > radius + 0.00001 or surface >= rim:
        raise ValueError(f"{amount} mL extends past the wall, floor or rim of {cup.name}")
    mesh = bmesh.new()
    mesh.from_mesh(fill.data)
    volume = mesh.calc_volume()
    mesh.free()
    if not isclose(volume, amount, abs_tol=0.001):
        raise ValueError(f"Measured {volume} mL, expected {amount} mL")
    return bottom, surface, rim


def _label(cup, value, d, tape, ink, graduated):
    """Mark one vessel and show the three clear fill graduations on a jug."""
    x, y = cup.location.xy
    radius = d["inner_radius"] + d["wall"]
    house = box(
        f"Tape {value}", (x - (1.15 if graduated else 0), y - radius + 0.031, 5.2), (1.7, 0.09, 1.9), tape, 0.08
    )
    bpy.ops.object.text_add(location=(house.location.x, house.location.y - 0.048, 5.2), rotation=(tau / 4, 0, 0))
    number = bpy.context.object
    number.data.body = str(value)
    number.data.size = 1.7
    number.data.align_x = "CENTER"
    number.data.align_y = "CENTER"
    number.data.materials.append(ink)
    if not graduated:
        return
    inner_area = SIDES * d["inner_radius"] ** 2 * sin(tau / SIDES) / 2
    for amount in (50, 100, 150):
        z = d["base"] + amount / inner_area
        box("50 mL graduation interval", (x + 0.9, y - radius, z), (1.4, 0.09, 0.14), ink, 0.015)


def assemble() -> None:
    """Measure each volume pair and keep the three finished mixtures in the opening view."""
    d = dimensions()
    plastic = material("Clear polypropylene", (0.95, 0.99, 1.0), (1, 1, 1), 0, 0.1)
    water = material("Water", (0.62, 0.86, 1.0), (1, 1, 1), 0, 0.055)
    for finish, index in ((plastic, 1.47), (water, 1.33)):
        shader = finish.node_tree.nodes.get("Principled BSDF")
        shader.inputs["Transmission Weight"].default_value = 1
        shader.inputs["IOR"].default_value = index
    centres = [(x, d["row_depth"]) for x in d["row"]]
    outer = d["inner_radius"] + d["wall"]
    w, depth = d["tray"]
    if min(dist(a, b) for a, b in combinations(centres, 2)) <= 2 * outer:
        raise ValueError("Leave enough room between the cups")
    if any(abs(cx) + outer >= w / 2 - 0.4 or abs(cy) + outer >= depth / 2 - 0.4 for cx, cy in centres):
        raise ValueError("Keep the cups inside the tray lip")
    cups = [
        _cup(name, centre, d, plastic) for name, centre in zip(("Jug 1", "Jug 2", "Cup A", "Cup B", "Cup C"), centres)
    ]
    steel = material("Stainless steel", (0.65, 0.70, 0.74), (13, 2, 13), 0.004, 0.19)
    steel.node_tree.nodes.get("Principled BSDF").inputs["Metallic"].default_value = 0.8
    ink = material("Slate markings", (0.025, 0.065, 0.08), (1, 1, 1), 0, 0.4)
    warm = material("Peach tape", (0.95, 0.46, 0.21), (16, 16, 16), 0.008)
    cool = material("Blue tape", (0.23, 0.67, 0.96), (16, 16, 16), 0.008)
    plain = material("Yellow tape", (0.98, 0.78, 0.22), (16, 16, 16), 0.008)
    for cup, mark, tape in zip(cups, "12ABC", (warm, cool, plain, plain, plain)):
        _label(cup, mark, d, tape, ink, mark in "12")

    length = d["probe_length"]
    height = d["height"]
    mix_x, mix_y = centres[3]
    if d["housing"][0] / 2 + outer >= d["row"][4] - d["row"][3]:
        raise ValueError("Leave room for the thermometer between the cups")
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=32, radius=d["probe_radius"], depth=length, location=(mix_x, mix_y, height - length / 2)
    )
    probe = bpy.context.object
    probe.name = "Immersion probe"
    probe.data.materials.append(steel)
    width, thickness, case_height = d["housing"]
    case = material("Ochre thermometer shell", (0.98, 0.58, 0.055), (2, 2, 2), 0.001, 0.31)
    box("Thermometer body", (mix_x, mix_y, height + case_height / 2), (width, thickness, case_height), case, 0.23)
    box("Screen", (mix_x - 0.55, mix_y, height + case_height), (3.4, 1.15, 0.07), ink, 0.13)
    box("Read button", (mix_x + 2.4, mix_y, height + case_height), (0.85, 0.85, 0.13), steel, 0.14)

    for mixing, (warm_ml, cool_ml) in zip(cups[2:], d["trials"]):
        total = warm_ml + cool_ml
        if total != 200 or min(warm_ml, cool_ml) <= 0:
            raise ValueError("Each trial needs two positive portions totalling 200 mL")
        for jug, amount in zip(cups[:2], (warm_ml, cool_ml)):
            portion = _fill(jug, d, amount, water)
            _check_fill(jug, portion, amount)
            bpy.data.objects.remove(portion, do_unlink=True)
        bottom, surface, rim = _check_fill(mixing, _fill(mixing, d, total, water), total)
        point = min((probe.matrix_world @ v.co).z for v in probe.data.vertices)
        if min(point - bottom, surface - point) < 1:
            raise ValueError("Keep the probe submerged and clear of the cup floor")
        print(
            f"{warm_ml} + {cool_ml} = {total} mL: headroom {rim - surface:.2f} cm, "
            f"tip {surface - point:.2f} cm below water and {point - bottom:.2f} cm above floor"
        )

    tray = material("Pale turquoise tray", (0.42, 0.74, 0.72), (5, 5, 5), 0.008, 0.39)
    box("Tray", (0, 0, -0.3), (w, depth, 0.6), tray, 0.22)
    for sign in (-1, 1):
        box("Lip", (0, sign * (depth / 2 - 0.2), 0.42), (w, 0.4, 0.85), tray, 0.18)
        box("Lip", (sign * (w / 2 - 0.2), 0, 0.42), (0.4, depth, 0.85), tray, 0.18)
    box("Spoon handle", (-1.0, -6.0, 0.14), (8.0, 0.7, 0.28), steel, 0.13)
    bpy.ops.mesh.primitive_uv_sphere_add(location=(-5.6, -6.0, 0.22))
    spoon = bpy.context.object
    spoon.name = "Teaspoon bowl"
    spoon.scale = (1.6, 1.03, 0.23)
    spoon.data.materials.append(steel)
    for face in spoon.data.polygons:
        face.use_smooth = True

    table = material("Pale birch worktop", (0.74, 0.53, 0.30), (0.18, 9.0, 4.0), 0.014, 0.62)
    box("Table", (0, 0, -1.6), (160, 160, 2), table, 0.22)
    for position, power, size in [((-20, -8, 30), 14500, 19), ((16, 11, 34), 17000, 16)]:
        light(position, Vector((0, 0, 3)), power, size)
