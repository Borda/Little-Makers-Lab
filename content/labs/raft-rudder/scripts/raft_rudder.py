"""Build the foam cabin boat and check its rotating rudder.

Purpose: Check the rudder fit at three settings and show the finished toy at the surface of a shallow household basin.
Scope: Read centimetres from out/geometry.json. Check the centred shaft, hull and cabin, blade clearances and dry stand on a cup.
    The waterline is an illustrative draft. The model does not predict actual trim, wet adhesive grip or turning.
Usage: Run make model raft-rudder or make render raft-rudder from the root of the project.
Outputs: Add the basin, water, tile floor and fitted cabin boat to the shared Blender scene and log clearances.
Failure: Raise ValueError before saving if the parts or any rudder setting do not fit.
Used by: tools/studio.py during model preparation and local rendering for the boat with a rudder card.
"""

from math import cos, isclose, radians, sin

import bpy
from liquids import liquid
from mathutils import Vector
from studio import box, dimensions, light, material


def _subtract(part, cutter):
    """Apply a cut so the shell and drilled hull contain their actual openings."""
    bpy.context.view_layer.objects.active = part
    modifier = part.modifiers.new("Opening", "BOOLEAN")
    modifier.object = cutter
    bpy.ops.object.modifier_apply(modifier=modifier.name)
    bpy.data.objects.remove(cutter, do_unlink=True)


def _foam_hull(length, span, cut, bottom, deck, color):
    """Extrude the straight sides and two matching oblique bow cuts."""
    bow, edge = length / 2, span / 2
    outline = [(-bow, -edge), (bow - cut, -edge), (bow, cut - edge), (bow, edge - cut), (bow - cut, edge), (-bow, edge)]
    vertices = [(x, y, z) for z in (bottom, deck) for x, y in outline]
    faces = [(5, 4, 3, 2, 1, 0), (6, 7, 8, 9, 10, 11)]
    faces.extend((i, (i + 1) % 6, (i + 1) % 6 + 6, i + 6) for i in range(6))
    mesh = bpy.data.meshes.new("Cut foam")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    part = bpy.data.objects.new("Pointed foam hull", mesh)
    bpy.context.collection.objects.link(part)
    part.data.materials.append(color)
    return part


def _basin(d):
    """Show the rounded basin rim and shallow water on a tiled bathroom floor."""
    length, width, height = d["basin"]
    level = d["water_depth"]
    plastic = material("Moulded sage plastic", (0.25, 0.52, 0.48), (4, 4, 4), 0.003, 0.29)
    basin = box("Rounded plastic basin", (0, 0, (height - 1) / 2), (length + 2, width + 2, height + 1), plastic, 0)
    opening = box("Basin cavity", (0, 0, (height + 5) / 2), (length, width, height + 5), plastic, 0)
    _subtract(basin, opening)
    rim = basin.modifiers.new("Soft rounded rim", "BEVEL")
    rim.width = 0.55
    rim.segments = 5
    bpy.context.view_layer.update()
    probe = basin.matrix_world.inverted() @ Vector((0, 0, height + 1))
    hit, floor, _, _ = basin.ray_cast(probe, Vector((0, 0, -1)))
    if not hit or not isclose((basin.matrix_world @ floor).z, 0, abs_tol=0.001):
        raise ValueError("The basin must have a clear cavity above its floor")
    water = material("Shallow water", (0.12, 0.38, 0.48), (0.5, 0.5, 1), 0.022, 0.15)
    liquid(water, ripple=0.024)
    box("Shallow water", (0, 0, (level + 0.02) / 2), (length - 0.18, width - 0.18, level - 0.02), water, 0.12)
    grout = material("Grout", (0.40, 0.39, 0.36), (5, 5, 5), 0.012)
    tile = material("Warm ceramic tile", (0.78, 0.73, 0.64), (1, 1, 1), 0.005, 0.35)
    box("Grout bed", (0, 0, -1.6), (145, 145, 1), grout, 0)
    for x in (-40, -20, 0, 20, 40):
        for y in (-40, -20, 0, 20, 40):
            box("Bathroom tile", (x, y, -1.15), (19.8, 19.8, 0.3), tile, 0.07)


def _cabin(d, deck, foam):
    """Add the centred foam cabin and the child's marker decoration."""
    span, width, height = d["cabin"]
    cabin = box("Low foam cabin", (0, 0, deck + height / 2), (span, width, height), foam, 0.15)
    marker = material("Navy marker", (0.028, 0.075, 0.12), (16, 16, 16), 0, 0.6)
    for side in (-1, 1):
        for x in (-0.85, 0.85):
            box("Drawn cabin window", (x, side * width / 2, deck + height * 0.6), (1.25, 0.016, 0.92), marker, 0.008)
    box("Drawn bow window", (span / 2, 0, deck + height * 0.6), (0.016, 2.2, 0.92), marker, 0.008)
    for y in (-0.76, 0, 0.76):
        box("Owner's roof stripe", (0, y, deck + height), (2.9, 0.26, 0.02), marker, 0.009)
    return cabin, marker


def _rudder(d, axis, bottom, deck, shelf_gap, marker):
    """Fit one taped blade under the hull and align its three settings to the pointer above."""
    chord, gauge, tall = d["blade"]
    gap, angle = d["blade_gap"], d["turn_degrees"]
    diameter, shaft_height = d["shaft"]
    above = d["shaft_above_deck"]
    flag_length, flag_height = d["flag"]
    wood = material("Bamboo", (0.56, 0.33, 0.13), (12, 12, 1), 0.008)
    tape = material("Yellow waterproof tape", (0.86, 0.5, 0.03), (18, 18, 18), 0.018, 0.44)
    plastic = material("Red plastic lid", (0.78, 0.052, 0.025), (18, 18, 18), 0.005, 0.27)
    bpy.ops.mesh.primitive_cylinder_add(
        radius=diameter / 2, depth=shaft_height, location=(axis, 0, deck + above - shaft_height / 2)
    )
    shaft = bpy.context.object
    shaft.name = "Blunt skewer axle"
    shaft.data.materials.append(wood)

    blade_top = bottom - gap
    blade_tip = blade_top - tall
    if not 0 < blade_tip < blade_top < d["water_depth"] < deck:
        raise ValueError("The blade needs water above it and clearance above the basin floor")
    if not isclose(deck + above - shaft_height, blade_tip, abs_tol=0.001):
        raise ValueError("The blade must end level with the lower end of the shaft")
    if not 0 < angle < 45 or shelf_gap <= 0:
        raise ValueError("Use modest symmetric settings with positive shelf clearance")

    blade = box("Lid rudder", (0, 0, 0), (chord, gauge, tall), plastic, 0.025)
    pointer = box("Tape flag", (0, 0, 0), (flag_length, 0.08, flag_height), tape, 0.035)
    joint = box("Waterproof tape at the axle", (0, 0, 0), (1.1, 0.34, 1.6), tape, 0.11)
    for degrees in (0, angle, -angle):
        turn = radians(degrees)
        aft = Vector((-cos(turn), sin(turn), 0))
        blade.location = Vector((axis, 0, blade_top - tall / 2)) + aft * (chord / 2 - diameter / 3)
        pointer.location = Vector((axis, 0, deck + above - 0.1 - flag_height / 2)) + aft * (
            flag_length / 2 - diameter / 2
        )
        joint.location = Vector((axis, 0, blade_top - tall / 2)) + aft * 0.35
        for part in (blade, pointer, joint):
            part.rotation_euler.z = -turn
        bpy.context.view_layer.update()
        mesh = blade.evaluated_get(bpy.context.evaluated_depsgraph_get())
        vertices = [mesh.matrix_world @ vertex.co for vertex in mesh.data.vertices]
        lowest = min(vertex.z for vertex in vertices)
        highest = max(vertex.z for vertex in vertices)
        aft_tip = Vector((axis, 0, blade_tip)) + aft * (chord - diameter / 3)
        if not 0 < lowest < highest < bottom or min(vertex.x for vertex in vertices) >= -d["hull"][0] / 2:
            raise ValueError("The blade mesh must stay below the hull, off the basin floor and extend past the stern")
        if abs(aft_tip.y) >= d["basin"][1] / 2:
            raise ValueError("The blade should sweep behind the stern within the basin")
        print(
            f"Rudder {degrees:+g}°: sideways offset {aft_tip.y:+.2f} cm, hull gap {gap:.2f} cm, "
            f"bottom gap {lowest:.2f} cm, shelf gap {shelf_gap:.2f} cm"
        )
    for degrees in (0, angle, -angle):
        turn = radians(degrees)
        reach = d["shaft_from_stern"] / cos(turn)
        line = box("Rudder line", (0, 0, 0), (reach - 0.3, 0.09, 0.02), marker, 0.008)
        line.location = Vector((axis, 0, deck)) + Vector((-cos(turn), sin(turn), 0)) * (reach / 2 + 0.1)
        line.rotation_euler.z = -turn
    box("Centred push mark", (-d["hull"][0] / 2, 0, deck - 0.46), (0.02, 0.55, 0.35), marker, 0.008)
    return shaft


def assemble() -> None:
    """Check stock, deck symmetry, shaft fit and the cup support before saving the basin scene."""
    d = dimensions()
    length, span, thick = d["hull"]
    cabin_l, cabin_w, cabin_h = d["cabin"]
    stand_width, stand_height = d["stand"]
    stock_l, stock_w, stock_h = d["foam_blank"]
    cut = d["bow_cut"]
    if not 0 < cut < span / 2 or not (cabin_l / 2 < length / 2 - cut and cabin_w < span):
        raise ValueError("The symmetric bow cuts must leave a flat, full-width deck under the cabin")
    if not (stock_l >= length + cabin_w and stock_w >= max(span, cabin_l) and stock_h >= max(thick, cabin_h)):
        raise ValueError("The hull and cabin must fit the stock offcut")
    if not 0 < stand_width < min(span, length - 2 * d["shaft_from_stern"]):
        raise ValueError("The upturned cup must fit under the middle of the hull, clear of the rudder")
    diameter = d["shaft"][0]
    axis = -length / 2 + d["shaft_from_stern"]
    if not -length / 2 + diameter / 2 < axis < -cabin_l / 2 - diameter / 2:
        raise ValueError("The hole must fit between the stern and cabin")
    shelf_gap = stand_height - d["blade_gap"] - d["blade"][2]
    bottom = d["water_depth"] - d["draft"]
    deck = bottom + thick
    if not 0 < d["draft"] < thick or not d["water_depth"] < d["basin"][2]:
        raise ValueError("The modeled waterline must cross the hull below the deck and basin rim")

    _basin(d)
    hull_color = material("White closed-cell foam", (0.86, 0.87, 0.86), (27, 27, 27), 0.068)
    cabin_color = material("White closed-cell cabin foam", (0.84, 0.85, 0.84), (25, 25, 25), 0.055)
    hull = _foam_hull(length, span, cut, bottom, deck, hull_color)
    cabin, marker = _cabin(d, deck, cabin_color)
    bpy.ops.mesh.primitive_cylinder_add(radius=diameter / 2, depth=thick + 0.5, location=(axis, 0, (bottom + deck) / 2))
    _subtract(hull, bpy.context.object)
    corners = hull.modifiers.new("Soft foam corners", "BEVEL")
    corners.width = 0.14
    corners.segments = 4
    bpy.context.view_layer.update()
    pierced = hull.ray_cast(Vector((axis, 0, deck + 1)), Vector((0, 0, -1)))[0]
    solid = hull.ray_cast(Vector((axis, diameter, deck + 1)), Vector((0, 0, -1)))[0]
    if pierced or not solid:
        raise ValueError("The centred skewer bore must pass through sound foam")
    shaft = _rudder(d, axis, bottom, deck, shelf_gap, marker)
    if not isclose(cabin.location.y, shaft.location.y, abs_tol=0.001):
        raise ValueError("The cabin and rudder must share the centreline")
    print(
        f"Centred cabin on {span:g} cm hull, axle {d['shaft_from_stern']:g} cm ahead of stern, assumed draft {d['draft']:g} cm"
    )

    target = Vector((0, 0, deck))
    light((-8, -8, 23), target, 5400, 13)
    light((10, 5, 20), target, 3900, 12)
