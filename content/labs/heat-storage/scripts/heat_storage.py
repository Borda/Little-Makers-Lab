"""Build the paired water and sand samples in the shared Blender studio.

Purpose: Give the illustrator matching lidded cups, equal nominal masses and realistic differences in fill depth.
Scope: Read centimetres and nominal densities via out/geometry.json. The method checks the sample meshes, probe
    placement, cup position in a shallow bath and lid seating. Keep both samples on the tray in the saved view.
Usage: Run make model heat-storage or make render heat-storage from the repository root.
Outputs: Populate the tabletop scene and print sample depths, probe submersion and bath clearances.
Failure: Raise ValueError if either filled cup cannot fit the bath, lid or temperature measurement geometry.
Used by: Standalone proof and illustrated opening rendering for the heat storage comparison.
"""

from math import cos, isclose, sin, tau

import bmesh
import bpy
from mathutils import Vector
from studio import box, dimensions, light, material

SIDES = 96


def _cup(name, x, y, d, plastic):
    """Sweep matching inside and outside walls around a flat cup base."""
    inner = d["cup_radius"]
    outer = inner + d["cup_wall"]
    height, floor = d["cup_height"], d["cup_floor"]
    rings = [(outer, 0), (outer, height), (inner, height), (inner, floor)]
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
    cup.location = (x, y, 0)
    mesh.materials.append(plastic)
    for face in mesh.polygons:
        face.use_smooth = abs(face.normal.z) < 0.01
    return cup


def _cylinder(name, location, radius, depth, finish, *, sides=SIDES):
    """Build a centred circular fill, lid or thermometer stem."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=sides, radius=radius, depth=depth, location=location)
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(finish)
    for face in obj.data.polygons:
        face.use_smooth = abs(face.normal.z) < 0.01
    return obj


def _check_sample(cup, fill, probe, lid, density, d):
    """Measure water or sand mass, probe submersion and a matching lid on the evaluated setup."""
    bpy.context.view_layer.update()
    mesh = bmesh.new()
    mesh.from_mesh(fill.data)
    mass = mesh.calc_volume() * density
    mesh.free()
    if not isclose(mass, d["sample_mass"], abs_tol=0.005):
        raise ValueError(f"{fill.name} measures {mass:g} g at the assumed density")
    floor = max(face.center.z for face in cup.data.polygons if face.normal.z > 0.99 and len(face.vertices) > 4)
    rim = max(v.co.z for v in cup.data.vertices)
    fill_vertices = [fill.matrix_world @ v.co for v in fill.data.vertices]
    surface = max(v.z for v in fill_vertices)
    inner = min(v.co.xy.length for v in cup.data.vertices)
    if (
        not isclose(min(v.z for v in fill_vertices), floor, abs_tol=0.00001)
        or max((v - cup.location).xy.length for v in fill_vertices) > inner
    ):
        raise ValueError(f"{fill.name} must sit on the floor and fit inside the cup")
    bottom = min((probe.matrix_world @ v.co).z for v in probe.data.vertices)
    end = max((probe.matrix_world @ v.co).z for v in probe.data.vertices)
    outer = max(v.co.xy.length for v in cup.data.vertices)
    lid_radius = max(v.co.xy.length for v in lid.data.vertices)
    lid_underside = min((lid.matrix_world @ v.co).z for v in lid.data.vertices)
    if not floor < bottom < surface < rim < end or min(surface - bottom, bottom - floor) < 1:
        raise ValueError(f"The thermometer in {cup.name} needs a centred, submerged tip and a clear handle")
    if lid_radius < outer or not isclose(lid_underside, rim, abs_tol=0.00001):
        raise ValueError(f"The lid must cover the rim of {cup.name}")
    print(
        f"{fill.name}: {mass:.2f} g nominal, {surface - floor:.2f} cm fill depth, "
        f"{surface - bottom:.2f} cm probe depth, {rim - surface:.2f} cm headroom"
    )


def assemble() -> None:
    """Check both measurement positions and show the closed samples, the bath and the resting probe."""
    d = dimensions()
    plastic = material("Clear cups", (0.84, 0.94, 0.97), (1, 1, 1), 0.003, 0.16)
    water = material("Water", (0.62, 0.82, 0.98), (1, 1, 1), 0, 0.09)
    for finish, index, transparency in ((plastic, 1.47, 0.92), (water, 1.33, 0.86)):
        shader = finish.node_tree.nodes.get("Principled BSDF")
        shader.inputs["Transmission Weight"].default_value = transparency
        shader.inputs["IOR"].default_value = index
    sand = material("Dry sand", (0.78, 0.51, 0.24), (40, 45, 37), 0.092, 0.83)
    lids = material("Muted aubergine lids", (0.33, 0.15, 0.40), (13, 13, 13), 0.009, 0.43)
    steel = material("Stainless steel", (0.74, 0.79, 0.82), (16, 16, 4), 0.002, 0.22)
    steel.node_tree.nodes.get("Principled BSDF").inputs["Metallic"].default_value = 0.8
    yellow = material("Thermometer handle", (0.93, 0.57, 0.07), (10, 10, 10), 0.002, 0.30)
    ink = material("Thermometer screen", (0.03, 0.08, 0.10), (1, 1, 1), 0, 0.35)

    radius = d["cup_radius"] - 0.00001
    area = SIDES * radius**2 * sin(tau / SIDES) / 2
    floor, rim = d["cup_floor"], d["cup_height"]
    probe_length = d["probe_length"]
    for name, x, density, finish in (
        ("Water", 4.5, d["water_density"], water),
        ("Sand", 13.5, d["sand_density"], sand),
    ):
        y = 0.5
        cup = _cup(f"{name} cup", x, y, d, plastic)
        depth = d["sample_mass"] / (density * area)
        middle = floor + depth / 2
        fill = _cylinder(name, (x, y, middle), radius, depth, finish)
        lid = _cylinder(f"{name} lid", (x, y, rim + d["lid_depth"] / 2), d["lid_radius"], d["lid_depth"], lids)
        probe = _cylinder(
            f"{name} probe", (x, y, middle + probe_length / 2), d["probe_radius"], probe_length, steel, sides=32
        )
        _check_sample(cup, fill, probe, lid, density, d)
        if name == "Water":
            rest_x, rest_y = -8.0, -8.2
            probe.rotation_euler = (0, tau / 4, 0)
            probe.location = (rest_x, rest_y, d["probe_radius"])
            handle_x = rest_x + probe_length / 2 + 2.4
            box("Thermometer handle", (handle_x, rest_y, 0.35), (5.0, 1.4, 0.7), yellow, 0.25)
            box("Screen", (handle_x + 0.48, rest_y, 0.72), (2.45, 0.82, 0.04), ink, 0.075)
        else:
            bpy.data.objects.remove(probe, do_unlink=True)

    bath_x, bath_y = -10.5, 1.6
    w, length = d["bath"]
    wall, base, height, depth = d["bath_wall"], d["bath_floor"], d["bath_height"], d["bath_depth"]
    outer = d["cup_radius"] + d["cup_wall"]
    pitch = 2 * outer + 1.1
    end_clear = (w - 2 * wall - pitch - 2 * outer) / 2
    side_clear = (length - 2 * wall) / 2 - outer
    displaced = SIDES * outer**2 * sin(tau / SIDES) / 2 * depth
    if min(end_clear, side_clear, height - base - depth, rim - depth) <= 0 or displaced >= d["sample_mass"]:
        raise ValueError("Both cups must fit the bath without floating or taking on water")
    print(
        f"Bath depth {depth:g} cm; pair has {end_clear:.2f} cm end and {side_clear:.2f} cm side clearance; "
        f"displacement {displaced:.1f} mL per cup, {rim - depth:.2f} cm below cup rims"
    )
    bath = material("Sage basin", (0.24, 0.54, 0.47), (10, 10, 10), 0.007, 0.45)
    box("Bath base", (bath_x, bath_y, base / 2), (w, length, base), bath, 0.14)
    for sign in (-1, 1):
        box("Bath long wall", (bath_x, bath_y + sign * (length - wall) / 2, height / 2), (w, wall, height), bath, 0.13)
        box("Bath short wall", (bath_x + sign * (w - wall) / 2, bath_y, height / 2), (wall, length, height), bath, 0.13)
    box(
        "Lukewarm water bath",
        (bath_x, bath_y, base + depth / 2),
        (w - 2 * wall - 0.01, length - 2 * wall - 0.01, depth),
        water,
        0.01,
    )

    tray_w, tray_l = d["tray"]
    tray = material("Off-white tray", (0.84, 0.81, 0.66), (15, 15, 15), 0.008, 0.68)
    box("Tray", (0, 0, -0.22), (tray_w, tray_l, 0.44), tray, 0.21)
    table = material("Muted lavender worktop", (0.48, 0.42, 0.57), (7, 7, 7), 0.004, 0.56)
    box("Table", (0, 0, -1.44), (175, 150, 2), table, 0.2)
    focus = Vector((0, 0, 4))
    light((-17, -11, 34), focus, 18000, 22)
    light((17, 15, 28), focus, 14000, 18)
