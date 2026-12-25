"""Build the foam cabin boat and check its rotating rudder.

Purpose: Check the rudder fit at three settings and show the finished toy at the surface of a shallow household basin.
Scope: Read centimetres from out/geometry.json. Check the straw rudder with its two equal plates, the pinned cabin, the
    blade clearances and the dry stand on a cup.
    The waterline is an illustrative draft. The model does not predict actual trim, grip in wet foam or turning.
Usage: Run make model raft-rudder or make render raft-rudder from the root of the project.
Outputs: Add the basin, water, tile floor and fitted cabin boat to the shared Blender scene and log clearances.
Failure: Raise ValueError before saving if the parts or any rudder setting do not fit.
Used by: tools/studio.py during model preparation and local rendering for the boat with a rudder card.
"""

from math import cos, isclose, pi, radians, sin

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


def _foam_hull(length, span, point, bottom, deck, color):
    """Extrude the straight sides and the two bow cuts that meet in one tip."""
    bow, edge = length / 2, span / 2
    outline = [(-bow, -edge), (bow - point, -edge), (bow, 0), (bow - point, edge), (-bow, edge)]
    count = len(outline)
    vertices = [(x, y, z) for z in (bottom, deck) for x, y in outline]
    faces = [tuple(reversed(range(count))), tuple(range(count, 2 * count))]
    faces.extend((i, (i + 1) % count, (i + 1) % count + count, i + count) for i in range(count))
    mesh = bpy.data.meshes.new("Cut foam")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    part = bpy.data.objects.new("Pointed foam hull", mesh)
    bpy.context.collection.objects.link(part)
    part.data.materials.append(color)
    return part


def _rod(name, axis, low, high, radius, color):
    """Stand a round part on the centreline between two heights."""
    bpy.ops.mesh.primitive_cylinder_add(
        radius=radius, depth=high - low, location=(axis, 0, (low + high) / 2), vertices=48
    )
    part = bpy.context.object
    part.name = name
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


def _cabin(d, deck, foam, plastic):
    """Pin the foam cabin with a skewer hidden in the chimney and add the child's marker decoration."""
    span, width, height = d["cabin"]
    roof = deck + height
    pin_diameter, pin_length = d["pin"]
    tip = deck - d["pin_in_hull"]
    chimney_low, chimney_high = roof - d["chimney_in_roof"], roof - d["chimney_in_roof"] + d["chimney"]
    if not deck - d["hull"][2] < tip < deck or tip + pin_length <= roof:
        raise ValueError("The skewer must reach the hull, stay inside it and come out of the roof")
    if tip + pin_length > chimney_high + 0.001:
        raise ValueError("The chimney must cover the cut end of the skewer")
    cabin = box("Foam cabin", (0, 0, deck + height / 2), (span, width, height), foam, 0.15)
    wood = material("Bamboo", (0.56, 0.33, 0.13), (12, 12, 1), 0.008)
    _rod("Cabin pin", 0, tip, tip + pin_length - 0.05, pin_diameter / 2, wood)
    _rod("Straw chimney", 0, chimney_low, chimney_high, d["straw"][0] / 2, plastic)
    marker = material("Navy marker", (0.028, 0.075, 0.12), (16, 16, 16), 0, 0.6)
    _rod("Dark chimney opening", 0, chimney_high, chimney_high + 0.01, d["straw"][0] / 2 - 0.06, marker)
    for side in (-1, 1):
        for x in (-0.85, 0.85):
            box("Drawn cabin window", (x, side * width / 2, deck + height * 0.55), (1.15, 0.016, 1.1), marker, 0.008)
    box("Drawn bow window", (span / 2, 0, deck + height * 0.55), (0.016, 2.0, 1.1), marker, 0.008)
    print(
        f"Cabin pin {d['pin_in_hull']:.2f} cm deep in the hull, {tip - deck + d['hull'][2]:.2f} cm of foam below it, "
        f"{tip + pin_length - roof:.2f} cm inside the chimney above the roof"
    )
    return cabin, marker


def _straw_fit(d):
    """Return the play above the deck after the two slits and the lower gap are taken from the straw."""
    chord, _, tall = d["plate"]
    diameter, length = d["straw"]
    middle = length - 2 * d["slit"]
    play = middle - d["hull"][2] - d["blade_gap"]
    if not isclose(d["slit"], tall, abs_tol=0.001):
        raise ValueError("Each slit must end where its plate ends")
    if not 0.1 <= play <= d["blade_gap"]:
        raise ValueError("The uncut middle of the straw must pass the hull and leave a small gap on both sides")
    if d["tape"][1] >= tall or (d["tape"][0] - pi * diameter / 2) / 2 >= chord - diameter / 2:
        raise ValueError("The tape strip must fit on both faces of the plate")
    print(
        f"Straw: {middle:.2f} cm uncut middle through {d['hull'][2]:g} cm foam, gaps {d['blade_gap']:.2f} + {play:.2f} cm"
    )
    return play


def _rudder(d, axis, bottom, deck, shelf_gap, marker, straw_color):
    """Fit two equal plates in one straw and turn them together through the three settings."""
    chord, gauge, tall = d["plate"]
    gap, angle = d["blade_gap"], d["turn_degrees"]
    diameter, length = d["straw"]
    play = _straw_fit(d)
    tape = material("Yellow waterproof tape", (0.86, 0.5, 0.03), (18, 18, 18), 0.018, 0.44)
    plastic = material("Red plastic lid", (0.78, 0.052, 0.025), (18, 18, 18), 0.005, 0.27)
    blade_top = bottom - gap
    blade_tip = blade_top - tall
    straw = _rod("Straw rudder post", axis, blade_tip, blade_tip + length, diameter / 2, straw_color)
    _rod("Dark straw opening", axis, blade_tip + length, blade_tip + length + 0.01, diameter / 2 - 0.06, marker)
    if not 0 < blade_tip < blade_top < d["water_depth"] < deck:
        raise ValueError("The blade needs water above it and clearance above the basin floor")
    if not 0 < angle < 45 or shelf_gap <= 0:
        raise ValueError("Use modest symmetric settings with positive shelf clearance")

    grip = (d["tape"][0] - pi * diameter / 2) / 2
    centres = (blade_top - tall / 2, deck + play + tall / 2)
    plates = [box(name, (0, 0, 0), (chord, gauge, tall), plastic, 0.025) for name in ("Lid rudder", "Lid flag")]
    ends = [box("Tape on both faces", (0, 0, 0), (grip, gauge + 0.05, d["tape"][1]), tape, 0.02) for _ in centres]
    for z in centres:
        _rod("Tape round the straw", axis, z - d["tape"][1] / 2, z + d["tape"][1] / 2, diameter / 2 + 0.02, tape)
    for degrees in (0, angle, -angle):
        turn = radians(degrees)
        aft = Vector((-cos(turn), sin(turn), 0))
        for z, plate, end in zip(centres, plates, ends, strict=True):
            plate.location = Vector((axis, 0, z)) + aft * (chord / 2 - diameter / 2)
            end.location = Vector((axis, 0, z)) + aft * (diameter / 2 + grip / 2)
            plate.rotation_euler.z = end.rotation_euler.z = -turn
        bpy.context.view_layer.update()
        graph = bpy.context.evaluated_depsgraph_get()
        spans = []
        for plate in plates:
            mesh = plate.evaluated_get(graph)
            spans.append([mesh.matrix_world @ vertex.co for vertex in mesh.data.vertices])
        lowest, highest = (pick(vertex.z for vertex in spans[0]) for pick in (min, max))
        if not 0 < lowest < highest < bottom or min(vertex.x for vertex in spans[0]) >= -d["hull"][0] / 2:
            raise ValueError("The blade mesh must stay below the hull, off the basin floor and extend past the stern")
        if min(vertex.z for vertex in spans[1]) <= deck or max(vertex.x for vertex in spans[1]) >= -d["cabin"][0] / 2:
            raise ValueError("The flag must turn above the deck and clear of the cabin")
        aft_tip = aft * (chord - diameter / 2)
        print(
            f"Rudder {degrees:+g}°: sideways offset {aft_tip.y:+.2f} cm, hull gap {bottom - highest:.2f} cm, "
            f"flag gap {min(vertex.z for vertex in spans[1]) - deck:.2f} cm, bottom gap {lowest:.2f} cm, "
            f"shelf gap {shelf_gap:.2f} cm"
        )
    for degrees in (0, angle, -angle):
        turn = radians(degrees)
        reach = d["straw_from_stern"] / cos(turn)
        line = box("Rudder line", (0, 0, 0), (reach - 0.4, 0.09, 0.02), marker, 0.008)
        line.location = Vector((axis, 0, deck)) + Vector((-cos(turn), sin(turn), 0)) * (reach / 2 + 0.15)
        line.rotation_euler.z = -turn
    return straw


def assemble() -> None:
    """Check stock, deck symmetry, rudder fit and the cup support before saving the basin scene."""
    d = dimensions()
    length, span, thick = d["hull"]
    cabin_l, cabin_w, cabin_h = d["cabin"]
    stand_width, stand_height = d["stand"]
    stock_l, stock_w, stock_h = d["foam_blank"]
    if not cabin_l / 2 < length / 2 - d["bow_length"] or not cabin_w < span:
        raise ValueError("The bow cuts must leave a flat, full-width deck under the cabin")
    if not (stock_l >= length + cabin_w and stock_w >= max(span, cabin_l) and stock_h >= max(thick, cabin_h)):
        raise ValueError("The hull and cabin must fit the stock offcut")
    if not 0 < stand_width < min(span, length - 2 * d["straw_from_stern"]):
        raise ValueError("The upturned cup must fit under the middle of the hull, clear of the rudder")
    diameter = d["straw"][0]
    axis = -length / 2 + d["straw_from_stern"]
    if not -length / 2 + diameter / 2 < axis < -cabin_l / 2 - diameter / 2:
        raise ValueError("The hole must fit between the stern and cabin")
    shelf_gap = stand_height - d["blade_gap"] - d["plate"][2]
    bottom = d["water_depth"] - d["draft"]
    deck = bottom + thick
    if not 0 < d["draft"] < thick or not d["water_depth"] < d["basin"][2]:
        raise ValueError("The modeled waterline must cross the hull below the deck and basin rim")

    _basin(d)
    hull_color = material("White closed-cell foam", (0.86, 0.87, 0.86), (27, 27, 27), 0.068)
    cabin_color = material("White closed-cell cabin foam", (0.84, 0.85, 0.84), (25, 25, 25), 0.055)
    straw_color = material("Blue plastic straw", (0.05, 0.27, 0.62), (18, 18, 18), 0.004, 0.3)
    hull = _foam_hull(length, span, d["bow_length"], bottom, deck, hull_color)
    cabin, marker = _cabin(d, deck, cabin_color, straw_color)
    _subtract(hull, _rod("Bore", axis, bottom - 0.25, deck + 0.25, diameter / 2, marker))
    corners = hull.modifiers.new("Soft foam corners", "BEVEL")
    corners.width = 0.14
    corners.segments = 4
    bpy.context.view_layer.update()
    pierced = hull.ray_cast(Vector((axis, 0, deck + 1)), Vector((0, 0, -1)))[0]
    solid = hull.ray_cast(Vector((axis, diameter, deck + 1)), Vector((0, 0, -1)))[0]
    if pierced or not solid:
        raise ValueError("The centred straw bore must pass through sound foam")
    straw = _rudder(d, axis, bottom, deck, shelf_gap, marker, straw_color)
    if not isclose(cabin.location.y, straw.location.y, abs_tol=0.001):
        raise ValueError("The cabin and rudder must share the centreline")
    print(
        f"Centred cabin on {span:g} cm hull, straw {d['straw_from_stern']:g} cm ahead of stern, assumed draft {d['draft']:g} cm"
    )

    target = Vector((0, 0, deck))
    light((-8, -8, 23), target, 5400, 13)
    light((10, 5, 20), target, 3900, 12)
