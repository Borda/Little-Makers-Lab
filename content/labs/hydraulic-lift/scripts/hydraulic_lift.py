"""Build the water-filled lift and measure the coupled piston positions.

Purpose: Model a lift with either a matching dispenser or a wider 20 ml output on the same support.
Scope: Read centimetres and millilitres from out/geometry.json. Check the ideal travel for the three transferred
    volumes and the fit of the tubing and platform. Air, deformation, friction and seal quality need a bench trial.
Usage: Run make model hydraulic-lift or make render hydraulic-lift from the project root.
Outputs: Show the matching pair at 2 ml and keep the alternate pair in a hidden collection. Log both sets of rises.
Failure: Raise ValueError before export on an invalid bend, blocked outlet, insufficient travel or part collision.
Used by: The shared Blender studio for model checks and illustrated editions.
"""

from itertools import pairwise
from math import cos, hypot, isclose, pi, sin, tau
from xml.etree import ElementTree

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
    obj = bpy.data.objects.new(f"{d['capacity_ml']} ml barrel", mesh)
    bpy.context.collection.objects.link(obj)
    bore = max(mesh.vertices[i].co.x - x for i in range(6 * n, 7 * n))
    if not isclose(bore, r, abs_tol=0.00001):
        raise ValueError("The mesh radius must match this barrel's bore")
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


def _hose(d, second, y_a, y_b, clear, water):
    """Route the U in the vertical plane through the two tip centres."""
    dx, dy = d["barrel_spacing"] / 2, (y_b - y_a) / 2
    radius = hypot(dx, dy)
    mouths = [barrel["tip_end"] + d["tip_insertion"] for barrel in (d, second)]
    tangent = (sum(mouths) + pi * radius - d["tube_length"]) / 2
    for barrel, mouth in zip((d, second), mouths, strict=True):
        if not d["tube_id"] < barrel["tip_od"] < d["tube_od"]:
            raise ValueError("The nominal flexible tube must sleeve tightly over each tip")
        if not tangent < barrel["tip_end"] < mouth < barrel["barrel_base"]:
            raise ValueError("Both hose ends must overlap the tip without meeting the barrel shoulder")
    arc = [
        (dx * cos(a), (y_a + y_b) / 2 + dy * cos(a), tangent - radius * sin(a))
        for a in (i * pi / 80 for i in range(80, -1, -1))
    ]
    path = [(-dx, y_a, mouths[0]), *arc, (dx, y_b, mouths[1])]
    _hose_curve("Flexible hose", path, d["tube_od"] / 2, clear, wall=(d["tube_od"] - d["tube_id"]) / 2)
    _hose_curve("Water inside hose", path, d["tube_id"] / 2 - 0.006, water)
    centres = [Vector(point) for point in path]
    length = sum((a - b).length for a, b in pairwise(centres))
    clearance = min(v.z for v in centres) - d["tube_od"] / 2
    if not isclose(length, d["tube_length"], abs_tol=0.01) or clearance < 0.25:
        raise ValueError("The hose must reach both tips without touching the tray")
    print(f"Hose {length:.2f} cm; insertion {d['tip_insertion']:.2f} cm; tray clearance {clearance:.2f} cm.")


def _check_travel(d, second, area_a, area_b):
    """Compare swept volumes and the measured platform rise at each setting."""
    shaft = second["shaft_length"]
    output_ml = d["primed_ml"] - d["start_ml"]
    left_start = d["barrel_zero"] + d["start_ml"] / area_a
    right_start = second["barrel_zero"] + output_ml / area_b
    platform_offset = shaft + 0.16 + d["platform"][2]
    initial_height = right_start + platform_offset
    if not 0 <= d["start_ml"] <= d["primed_ml"] <= d["capacity_ml"]:
        raise ValueError("Check the priming and starting marks on A")
    for displaced in [0, *d["trials_ml"]]:
        left = d["barrel_zero"] + (d["start_ml"] - displaced) / area_a
        right = second["barrel_zero"] + (output_ml + displaced) / area_b
        platform_top = right + platform_offset
        if not (
            d["barrel_zero"] <= left < d["barrel_top"] - 0.28
            and second["barrel_zero"] <= right < second["barrel_top"] - 0.28
            and output_ml + displaced <= second["capacity_ml"]
            and d["barrel_top"] < left + d["shaft_length"]
            and second["barrel_top"] < right + shaft
            and platform_top < d["ruler"]
            and right + shaft > d["support"][2]
        ):
            raise ValueError("The seals must stay in the barrels and the platform within ruler travel")
        pushed = (left_start - left) * area_a
        rise = platform_top - initial_height
        if not isclose(pushed, displaced, abs_tol=1e-6) or not isclose(rise * area_b, pushed, abs_tol=1e-6):
            raise ValueError("B must receive exactly the volume pushed from A")
        print(f"{displaced} ml pose: rise {rise * 10:.2f} mm, platform at {platform_top:.2f} cm.")
    if second is not d:
        # The answer lives on the picture guide so the child can guess on the card first.
        picture = ElementTree.parse("drawings/build-4.svg")
        volume = picture.findtext(".//*[@id='challenge-volume']")
        answer = picture.findtext(".//*[@id='challenge-rise']")
        if second["capacity_ml"] != 20 or volume != f"{displaced} ml ↑" or answer != f"≈ {round(rise * 10)} mm":
            raise ValueError("Check the printed 3 ml prediction against the 20 ml bore")


def _pair(d, second, scale_y):
    """Fit the selected outlet to the box and assemble both pistons at the middle trial."""
    support_w, support_d, support_h = d["support"]
    tray_w, tray_d = d["tray"]
    half_spacing, y_front = d["barrel_spacing"] / 2, -support_d / 2
    y_a = y_front - d["bore"] / 2 - d["barrel_wall"]
    y_b = y_front - second["bore"] / 2 - second["barrel_wall"]
    platform_w, platform_d, platform_h = d["platform"]
    if half_spacing + 1.65 >= support_w / 2:
        raise ValueError("Leave sufficient box surface for the tape on both barrels")
    if half_spacing + platform_w / 2 >= tray_w / 2 - 0.36 or y_b - platform_d / 2 <= -1 - tray_d / 2 + 0.36:
        raise ValueError("The platform must fit over the tray")
    if y_b + platform_d / 2 >= scale_y - 0.1:
        raise ValueError("Keep the vertical ruler out of the platform path")

    print(f"Output B: {second['capacity_ml']} ml")
    clear = material("Clear dispenser plastic", (0.63, 0.90, 0.98), (1, 1, 1), 0, 0.14)
    clear_wall(clear)
    water = material("Water in the lift", (0.035, 0.32, 0.70), (1, 1, 1), 0, 0.19)
    liquid(water, (0.48, 0.82, 0.98), ripple=0)
    _hose(d, second, y_a, y_b, clear, water)
    r_a = _barrel(-half_spacing, y_a, d, clear)
    r_b = _barrel(half_spacing, y_b, second, clear)
    _check_travel(d, second, pi * r_a**2, pi * r_b**2)

    tape = material("Yellow masking tape", (0.98, 0.73, 0.24), (12, 12, 12), 0.002)
    shaft_mat = material("Onyx plunger", (0.032, 0.055, 0.07), (1, 1, 1), 0, 0.37)
    gasket = material("Dark rubber seal", (0.03, 0.034, 0.038), (2, 2, 2), 0.002)
    ink = material("Graduation ink", (0.022, 0.032, 0.038), (1, 1, 1), 0)
    board = material("Orange card platform", (0.87, 0.40, 0.12), (13, 7, 3), 0.006)
    displayed = d["trials_ml"][1]
    output_ml = d["primed_ml"] - d["start_ml"]
    for x, y, barrel, r, volume in (
        (-half_spacing, y_a, d, r_a, d["start_ml"] - displayed),
        (half_spacing, y_b, second, r_b, output_ml + displayed),
    ):
        wall, zero, shaft = barrel["barrel_wall"], barrel["barrel_zero"], barrel["shaft_length"]
        area = pi * r**2
        level = zero + volume / area
        if not barrel["barrel_base"] < zero < zero + barrel["capacity_ml"] / area < barrel["barrel_top"] - 0.28:
            raise ValueError("The graduated stroke must fit below the flange with room for the seal")
        if barrel["barrel_top"] - 0.19 < support_h or zero + shaft <= barrel["barrel_top"]:
            raise ValueError("Keep the flange above the box and the fully seated thumb pad clear")
        _cylinder("Water column", x, y, zero, level - zero, r - 0.015, water)
        _cylinder("Syringe seal", x, y, level, 0.28, r, gasket)
        box("Plunger rod", (x, y, level + shaft / 2), (0.55, 0.55, shaft), shaft_mat, 0.045)
        _cylinder("Thumb pad", x, y, level + shaft, 0.16, 0.92, shaft_mat)
        for z in barrel["tape_heights"]:
            if z - 0.39 < barrel["barrel_base"] or z + 0.39 > support_h or r + wall >= 1.65:
                raise ValueError("Each tape strip must span the barrel and land on the box")
            _tape(x, y, z, r + wall, y_front, tape)
        for ml in range(1, barrel["capacity_ml"] + 1):
            box("Syringe mark", (x, y - r - wall, zero + ml / area), (0.60, 0.025, 0.035), ink, 0.008)
        if x > 0:
            box("Moving platform", (x, y, level + shaft + 0.16 + platform_h / 2), d["platform"], board, 0.04)


def assemble() -> None:
    """Check both assemblies and leave the matching pair visible for the opening."""
    d = dimensions()
    support_w, support_d, support_h = d["support"]
    tray_w, tray_d = d["tray"]
    ruler, scale_y = d["ruler"], -2.3
    ruler_x = support_w / 2 + 1.1
    if tray_w < support_w + 2 or tray_d < support_d + 6 or ruler_x + 0.85 >= tray_w / 2 - 0.36:
        raise ValueError("The tray must hold the box, dispensers and ruler")

    # Keep the challenge inspectable in Blender without superimposing the two assemblies.
    layer = bpy.context.view_layer
    original = layer.active_layer_collection
    for second in (d, d["second_20ml"]):
        pair = bpy.data.collections.new(f"{second['capacity_ml']} ml outlet")
        bpy.context.scene.collection.children.link(pair)
        layer.active_layer_collection = layer.layer_collection.children[pair.name]
        _pair(d, second, scale_y)
        layer.active_layer_collection = original
        pair.hide_render = pair.hide_viewport = second is not d

    teal = material("Dark teal box", (0.062, 0.27, 0.24), (5, 5, 5), 0.004)
    box("Support box", (0, 0, support_h / 2), d["support"], teal, 0.15)
    edge = material("Teal box lid", (0.11, 0.40, 0.33), (4, 4, 4), 0.002)
    box("Support lid", (0, 0, support_h - 0.28), (support_w + 0.05, support_d, 0.42), edge, 0.07)
    rule = material("Maple ruler", (0.90, 0.71, 0.37), (8, 24, 6), 0.008)
    ink = material("Ruler ink", (0.022, 0.032, 0.038), (1, 1, 1), 0)
    box("Ruler", (ruler_x, scale_y, ruler / 2), (1.7, 0.16, ruler), rule, 0.03)
    for cm in range(int(ruler) + 1):
        box("Centimetre mark", (ruler_x - 0.35, scale_y - 0.085, max(0.02, cm - 0.02)), (0.81, 0.02, 0.038), ink, 0.005)

    tray = material("Blue-grey molded plastic", (0.15, 0.26, 0.35), (3, 3, 3), 0, 0.23)
    spill_tray = molded_basin(tray_w, tray_d, 0.44, 0.22, 0.78, 1.8, tray)
    spill_tray.location = (0, -1, -0.44)
    table = material("Warm grey tabletop", (0.69, 0.58, 0.50), (4, 8, 4), 0.006)
    box("Table", (0, 0, -0.94), (300, 300, 1), table, 0)
    light((-20, -32, 39), (0, 0, 9), 13000, 25)
    light((25, -10, 31), (0, 0, 9), 7100, 19)
