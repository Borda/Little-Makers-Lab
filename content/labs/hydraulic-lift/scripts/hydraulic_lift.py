"""Build the water-filled lift and measure the coupled piston positions.

Purpose: Give the illustrator the matching oral dispensers, routed tube, support and moving platform at scale.
Scope: Read centimetres and millilitres from out/geometry.json. Check the ideal travel for the three transferred
    volumes and the fit of the tubing and platform. Air, deformation, friction and seal quality need a bench trial.
Usage: Run make model hydraulic-lift or make render hydraulic-lift from the project root.
Outputs: Add the assembly at the 2 ml pose to the studio and log the hose clearance, insertion and platform rises.
Failure: Raise ValueError before export on an invalid bend, blocked outlet, insufficient travel or part collision.
Used by: The shared Blender studio for model checks and illustrated editions.
"""

from itertools import pairwise
from math import cos, isclose, pi, sin, tau

import bpy
from basin import molded_basin
from liquids import clear_wall, liquid
from mathutils import Vector
from studio import box, dimensions, light, material


def _barrel(x, y, d, finish):
    """Build the open bore and stepped dosing tip as one ring mesh."""
    r, wall, tip = d["bore"] / 2, d["barrel_wall"], d["tip_od"] / 2
    rings = [
        (tip, d["tip_end"]),
        (tip, d["barrel_base"]),
        (r + wall, d["barrel_base"]),
        (r + wall, d["barrel_top"] - 0.19),
        (r + wall + 0.4, d["barrel_top"] - 0.19),
        (r + wall + 0.4, d["barrel_top"]),
        (r, d["barrel_top"]),
        (r, d["barrel_zero"]),
        (tip - 0.07, d["barrel_zero"]),
        (tip - 0.07, d["tip_end"]),
    ]
    n = 64
    vertices = [
        (x + radius * cos(i * tau / n), y + radius * sin(i * tau / n), z) for radius, z in rings for i in range(n)
    ]
    faces = []
    for start in range(0, len(vertices), n):
        for i in range(n):
            a, b = start + i, start + (i + 1) % n
            faces.append((a, b, (b + n) % len(vertices), (a + n) % len(vertices)))
    mesh = bpy.data.meshes.new("Open dispenser barrel")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = abs(face.normal.z) < 0.01
    obj = bpy.data.objects.new("Oral dosing barrel", mesh)
    bpy.context.collection.objects.link(obj)
    bore = max(mesh.vertices[i].co.x - x for i in range(6 * n, 7 * n))
    if not isclose(bore, r, abs_tol=0.00001):
        raise ValueError("Both barrel bores must match the specified diameter")
    return bore


def _cylinder(name, x, y, bottom, h, radius, finish):
    """Add a round plastic, seal or liquid component to a dispenser."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=radius, depth=h, location=(x, y, bottom + h / 2))
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(finish)
    for face in obj.data.polygons:
        face.use_smooth = len(face.vertices) == 4
    return obj


def _hose_curve(name, path, radius, finish, *, wall=0):
    """Sweep a circular shape along the two straight runs and the U bend."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 4
    curve.use_fill_caps = not wall
    route = curve.splines.new("POLY")
    route.points.add(len(path) - 1)
    for point, position in zip(route.points, path):
        point.co = (*position, 1)
    curve.materials.append(finish)
    shape = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(shape)
    if wall:
        # Keep the tube open around the separately modelled core of water.
        bpy.context.view_layer.update()
        mesh = bpy.data.meshes.new_from_object(shape.evaluated_get(bpy.context.evaluated_depsgraph_get()))
        bpy.data.objects.remove(shape, do_unlink=True)
        shell = bpy.data.objects.new(name, mesh)
        bpy.context.collection.objects.link(shell)
        thickness = shell.modifiers.new("Open tubing wall", "SOLIDIFY")
        thickness.thickness = wall
        thickness.offset = -1


def _tape(x, y, z, radius, front, tape):
    """Follow the front half of each barrel, with the tape ends against the box."""
    wrap = [(x - 1.65, front - 0.015), (x - radius, y)]
    wrap.extend((x + radius * sin(a), y - radius * cos(a)) for a in (i * pi / 24 for i in range(-11, 12)))
    wrap.extend([(x + radius, y), (x + 1.65, front - 0.015)])
    vertices = [(px, py, z + dz) for px, py in wrap for dz in (-0.39, 0.39)]
    faces = [(i, i + 2, i + 3, i + 1) for i in range(0, len(vertices) - 2, 2)]
    mesh = bpy.data.meshes.new("Tape strip")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(tape)
    bpy.context.collection.objects.link(bpy.data.objects.new("Tape strip", mesh))


def assemble() -> None:
    """Check all four volume settings and show the middle test in the opening."""
    d = dimensions()
    support_w, support_d, support_h = d["support"]
    tray_w, tray_d = d["tray"]
    r, wall = d["bore"] / 2, d["barrel_wall"]
    half_spacing, y_front = d["barrel_spacing"] / 2, -support_d / 2
    y = y_front - r - wall
    if half_spacing + 1.65 >= support_w / 2 or d["barrel_top"] - 0.5 > support_h:
        raise ValueError("Leave sufficient box surface for the tape on both barrels")
    if tray_w < support_w + 2 or tray_d < support_d + 6:
        raise ValueError("The tray must hold the box, dispensers and platform")
    if not d["tube_id"] < d["tip_od"] < d["tube_od"]:
        raise ValueError("The nominal flexible tube must sleeve tightly over the tip")

    # The semicircle leaves room for two straight end sections that slide over the tips.
    mouth = d["tip_end"] + d["tip_insertion"]
    tangent = mouth - (d["tube_length"] - pi * half_spacing) / 2
    arc = [
        (half_spacing * cos(a), y, tangent - half_spacing * sin(a)) for a in (i * pi / 80 for i in range(80, -1, -1))
    ]
    path = [(-half_spacing, y, mouth), *arc, (half_spacing, y, mouth)]
    if not d["tip_end"] < mouth < d["barrel_base"] or tangent >= d["tip_end"]:
        raise ValueError("Both hose ends must overlap the tip without meeting the barrel shoulder")

    clear = material("Clear dispenser plastic", (0.63, 0.90, 0.98), (1, 1, 1), 0, 0.14)
    clear_wall(clear)
    water = material("Water in the lift", (0.035, 0.32, 0.70), (1, 1, 1), 0, 0.19)
    liquid(water, (0.48, 0.82, 0.98), ripple=0)
    _hose_curve("Flexible hose", path, d["tube_od"] / 2, clear, wall=(d["tube_od"] - d["tube_id"]) / 2)
    _hose_curve("Water inside hose", path, d["tube_id"] / 2 - 0.006, water)
    centres = [Vector(point) for point in path]
    length = sum((a - b).length for a, b in pairwise(centres))
    clearance = min(v.z for v in centres) - d["tube_od"] / 2
    if not isclose(length, d["tube_length"], abs_tol=0.01) or clearance < 0.25:
        raise ValueError("The hose must reach both tips without touching the tray")
    print(f"Hose {length:.2f} cm; insertion {mouth - d['tip_end']:.2f} cm; tray clearance {clearance:.2f} cm.")

    bore = _barrel(-half_spacing, y, d, clear)
    second_bore = _barrel(half_spacing, y, d, clear)
    area = pi * bore**2
    second_area = pi * second_bore**2
    zero, top, shaft = d["barrel_zero"], d["barrel_top"], d["shaft_length"]
    platform_w, platform_d, platform_h = d["platform"]
    ruler = d["ruler"]
    scale_y = -2.3
    if half_spacing + platform_w / 2 >= tray_w / 2 - 0.36:
        raise ValueError("The platform must fit over the tray")
    if y + platform_d / 2 >= scale_y - 0.08:
        raise ValueError("Keep the vertical ruler out of the platform path")
    output_ml = d["primed_ml"] - d["start_ml"]
    initial_height = zero + output_ml / second_area + shaft + 0.16 + platform_h
    for displaced in [0, *d["trials_ml"]]:
        left = zero + (d["start_ml"] - displaced) / area
        right = zero + (output_ml + displaced) / second_area
        platform_top = right + shaft + 0.16 + platform_h
        if not (
            zero <= left < top - 0.28 and zero <= right < top - 0.28 and top < right + shaft and platform_top < ruler
        ):
            raise ValueError("The seals must stay in the barrels and the platform within ruler travel")
        print(
            f"{displaced} ml pose: rise {(platform_top - initial_height) * 10:.2f} mm, platform at {platform_top:.2f} cm."
        )

    teal = material("Dark teal box", (0.062, 0.27, 0.24), (5, 5, 5), 0.004)
    box("Support box", (0, 0, support_h / 2), d["support"], teal, 0.15)
    edge = material("Teal box lid", (0.11, 0.40, 0.33), (4, 4, 4), 0.002)
    box("Support lid", (0, 0, support_h - 0.28), (support_w + 0.05, support_d + 0.04, 0.42), edge, 0.07)
    tape = material("Yellow masking tape", (0.98, 0.73, 0.24), (12, 12, 12), 0.002)
    shaft_mat = material("Onyx plunger", (0.032, 0.055, 0.07), (1, 1, 1), 0, 0.37)
    gasket = material("Dark rubber seal", (0.03, 0.034, 0.038), (2, 2, 2), 0.002)
    ink = material("Graduation ink", (0.022, 0.032, 0.038), (1, 1, 1), 0)
    board = material("Orange card platform", (0.87, 0.40, 0.12), (13, 7, 3), 0.006)
    displayed = d["trials_ml"][1]
    for x, volume in ((-half_spacing, d["start_ml"] - displayed), (half_spacing, output_ml + displayed)):
        level = zero + volume / area
        _cylinder("Water column", x, y, zero, level - zero, r - 0.015, water)
        _cylinder("Syringe seal", x, y, level, 0.28, r, gasket)
        box("Plunger rod", (x, y, level + shaft / 2), (0.55, 0.55, shaft), shaft_mat, 0.045)
        _cylinder("Thumb pad", x, y, level + shaft, 0.16, 0.92, shaft_mat)
        for z in (10.4, 15.20):
            _tape(x, y, z, r + wall, y_front, tape)
        for ml in range(1, 11):
            box("Syringe mark", (x, y - r - wall, zero + ml / area), (0.60, 0.025, 0.035), ink, 0.008)
        if x > 0:
            box("Moving platform", (x, y, level + shaft + 0.16 + platform_h / 2), d["platform"], board, 0.04)

    rule = material("Maple ruler", (0.90, 0.71, 0.37), (8, 24, 6), 0.008)
    box("Ruler", (8.05, scale_y, ruler / 2), (1.7, 0.16, ruler), rule, 0.03)
    for cm in range(int(ruler) + 1):
        box("Centimetre mark", (7.7, scale_y - 0.085, max(0.02, cm - 0.02)), (0.81, 0.02, 0.038), ink, 0.005)

    tray = material("Blue-grey molded plastic", (0.15, 0.26, 0.35), (3, 3, 3), 0, 0.23)
    spill_tray = molded_basin(tray_w, tray_d, 0.44, 0.22, 0.78, 1.8, tray)
    spill_tray.location = (0, -1, -0.44)
    table = material("Warm grey tabletop", (0.69, 0.58, 0.50), (4, 8, 4), 0.006)
    box("Table", (0, 0, -0.94), (300, 300, 1), table, 0)
    light((-20, -32, 39), (0, 0, 9), 13000, 25)
    light((25, -10, 31), (0, 0, 9), 7100, 19)
