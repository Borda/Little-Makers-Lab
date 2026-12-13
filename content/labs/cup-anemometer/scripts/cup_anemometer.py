"""Build the four-cup wind rotor and check the cup contacts, pin and turning space.

Purpose: Give the illustrator the taped cups, marked cup, crossed card arms and pencil pivot at working scale.
Scope: Read centimetres from out/geometry.json and place the paper cup mouths along the four tangents of the
    rotor. Verify static fit only. The airflow and the friction of an actual pencil bearing are outside this model.
Usage: Run make model cup-anemometer or make render cup-anemometer from the repository root.
Outputs: Add the model and tabletop to the shared studio and report clearances and measured cup placement.
Failure: Raise ValueError if the cups cannot seat on the arms, could touch each other or the pin fails to fit.
Used by: The shared Blender studio for model checks and both publication view renders.
"""

from itertools import combinations
from math import cos, isclose, pi, sin, tau

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _cylinder(name, location, radius, length, finish):
    """Add a round part or cutter aligned with the vertical pivot."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=radius, depth=length, location=location)
    obj = bpy.context.object
    obj.name = name
    if finish is not None:
        obj.data.materials.append(finish)
    return obj


def _cup(d, side, arm_top, paper, rim_finish, tape, marker):
    """Model an open cup with its broad rim touching the cardboard arm."""
    angle = pi * side / 2
    radial = Vector((cos(angle), sin(angle), 0))
    tangent = Vector((-sin(angle), cos(angle), 0))
    up = Vector((0, 0, 1))
    r, foot, wall = d["cup_radius"], d["cup_foot_radius"], d["cup_wall"]
    depth, seat = d["cup_depth"], d["rim_from_arm_centre"]
    rim = radial * d["cup_offset"] + tangent * seat + up * (arm_top + r)
    profile = [(-depth, foot), (0, r), (0, r - wall), (-depth + wall, foot - wall)]
    n = 64
    vertices = [
        rim + tangent * x + radius * (radial * cos(i * tau / n) + up * sin(i * tau / n))
        for x, radius in profile
        for i in range(n)
    ]
    faces = [tuple(range(n)), tuple(reversed(range(3 * n, 4 * n)))]
    for start in range(0, 3 * n, n):
        for i in range(n):
            a, b = start + i, start + (i + 1) % n
            faces.append((a + n, b + n, b, a))
    mesh = bpy.data.meshes.new("Paper cup")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(paper)
    mesh.materials.append(rim_finish)
    for face in mesh.polygons:
        face.use_smooth = len(face.vertices) == 4
        if n + 2 <= face.index < 2 * n + 2:
            face.material_index = 1
    cup = bpy.data.objects.new("Marked cup" if side == 3 else "Paper cup", mesh)
    bpy.context.collection.objects.link(cup)

    # A thin band crosses the cup just behind its rim and folds onto the arm.
    back = 0.30
    band_radius = r - (r - foot) * back / depth + 0.025
    band = bpy.data.curves.new("Tape loop", "CURVE")
    band.dimensions = "3D"
    band.bevel_depth = 0.065
    route = band.splines.new("POLY")
    route.points.add(32)
    for i, point in enumerate(route.points):
        phase = i * tau / 32
        xyz = rim - back * tangent + band_radius * (cos(phase) * radial + sin(phase) * up)
        point.co = (*xyz, 1)
    tape_loop = bpy.data.objects.new("Tape loop", band)
    bpy.context.collection.objects.link(tape_loop)
    band.materials.append(tape)

    if side == 3:
        # Put the contrasting mark on the top surface where the counter sees it.
        mark = box("Tracking mark", tuple(rim - 1.15 * tangent + (r - 0.13) * up), (0.8, 1.5, 0.08), marker, 0.035)
        mark.rotation_euler.z = angle

    low = min(mesh.vertices[n : 2 * n], key=lambda v: v.co.z).co
    if not isclose(low.z, arm_top, abs_tol=0.001) or abs(low.dot(tangent)) >= d["arm_width"] / 2:
        raise ValueError(f"{cup.name} rim must meet the top of its arm inside the tape joint")
    return cup


def assemble() -> None:
    """Check all four cups and the free sweep around the pencil support."""
    d = dimensions()
    length, width, thickness = d["arm_length"], d["arm_width"], d["arm_thickness"]
    pivot_top, eraser = d["pencil_height"], d["eraser_height"]
    radius, bore = d["pencil_diameter"] / 2, d["pin_bore"]
    pin_top = pivot_top + 2 * thickness + d["head_slack"]
    pin_bottom = pin_top - d["pin_length"]
    if not (0 < d["pin_diameter"] < bore < width < length and pivot_top - eraser < pin_bottom < pivot_top):
        raise ValueError("The pin must turn in the bore and its point must remain inside the eraser")
    if not 0 < d["cup_offset"] < length / 2 or d["head_slack"] <= 0:
        raise ValueError("The cups must seat on the arms and the cross needs clearance below the pin head")

    card = material("Brown corrugated card", (0.52, 0.30, 0.13), (16, 6, 12), 0.024)
    paper = material("Cream paper cup", (0.83, 0.74, 0.55), (13, 13, 13), 0.005)
    rim = material("Cup rolled rim", (0.42, 0.65, 0.69), (10, 10, 10), 0.004)
    tape = material("Amber tape", (0.89, 0.60, 0.17), (8, 8, 8), 0.003)
    marker = material("Dark marker", (0.025, 0.065, 0.08), (4, 4, 4), 0.002)
    parts = []
    for layer, footprint in enumerate(((length, width), (width, length))):
        arm_z = pivot_top + thickness * (layer + 0.5)
        arm = box("Card arm", (0, 0, arm_z), (*footprint, thickness), card, 0)
        cutter = _cylinder("Bore cutter", (0, 0, arm_z), bore / 2, 2 * thickness, None)
        modifier = arm.modifiers.new("Pin hole", "BOOLEAN")
        modifier.object = cutter
        bpy.context.view_layer.objects.active = arm
        bpy.ops.object.modifier_apply(modifier=modifier.name)
        bpy.data.objects.remove(cutter, do_unlink=True)
        for start, should_hit in ((Vector((0, 0, thickness)), False), (Vector((bore, 0, thickness)), True)):
            if arm.ray_cast(start, Vector((0, 0, -1)), distance=2 * thickness)[0] != should_hit:
                raise ValueError("Each arm needs a clear bore and intact support beside it")
        for side in (layer, layer + 2):
            parts.append(_cup(d, side, arm_z + thickness / 2, paper, rim, tape, marker))

    # Bounding rectangles give a conservative separation for each adjacent pair.
    bounds = [
        [(min(v.co[i] for v in obj.data.vertices), max(v.co[i] for v in obj.data.vertices)) for i in range(2)]
        for obj in parts
    ]
    gaps = [max(max(a[0] - b[1], b[0] - a[1]) for a, b in zip(left, right)) for left, right in combinations(bounds, 2)]
    if min(gaps) <= 0 or d["cup_offset"] - d["cup_radius"] <= radius:
        raise ValueError("Cups need space from each other and the pivot throughout the turn")

    lacquer = material("Ochre pencil", (0.91, 0.51, 0.09), (6, 6, 6), 0.006)
    rubber = material("Pink eraser", (0.64, 0.28, 0.23), (7, 7, 7), 0.006)
    steel = material("Steel pin", (0.64, 0.71, 0.75), (1, 1, 1), 0, 0.25)
    steel.node_tree.nodes.get("Principled BSDF").inputs["Metallic"].default_value = 0.7
    wood_top, wood_bottom = pivot_top - eraser, 0.85
    _cylinder("Blunt pencil", (0, 0, (wood_top + wood_bottom) / 2), radius, wood_top - wood_bottom, lacquer)
    _cylinder("Ferrule", (0, 0, wood_top - 0.28), radius + 0.03, 0.57, steel)
    _cylinder("Eraser", (0, 0, pivot_top - eraser / 2), radius, eraser, rubber)
    _cylinder("Pin shaft", (0, 0, (pin_top + pin_bottom) / 2), d["pin_diameter"] / 2, d["pin_length"], steel)
    _cylinder("Pin head", (0, 0, pin_top + 0.045), 0.15, 0.09, steel)
    clay = material("Blue modelling clay", (0.09, 0.25, 0.39), (10, 10, 10), 0.017)
    stand_height = d["stand_size"][2]
    box("Clay stand", (0, 0, stand_height / 2), tuple(d["stand_size"]), clay, 0.95)
    if not wood_bottom < stand_height < pivot_top:
        raise ValueError("The stand must embed the pencil and lie below the rotor")
    print(
        f"Four rim contacts, minimum cup separation {min(gaps):.2f} cm, "
        f"pin embedment {pivot_top - pin_bottom:.2f} cm, head slack {d['head_slack']:.2f} cm."
    )

    table = material("Blue grey laminate", (0.54, 0.65, 0.68), (8, 10, 10), 0.008)
    box("Table", (0, 0, -0.5), (250, 250, 1), table, 0)
    light((-19, -22, 38), (0, 0, 10), 11500, 25)
    light((17, 15, 34), (0, 0, 13), 8500, 20)
