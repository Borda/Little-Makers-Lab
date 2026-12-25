"""Model a card wheel of fortune on a box lid with a paper clip pointer that turns on a push pin.

Purpose: Show how a pointer turns over two unequal sectors of the same circle.
Scope: Dimensions in centimetres define a lid, a glued card disc, a round-ended clip holding a card arrow,
    and a push pin that passes through the wheel and the lid into a lump of clay. A tally scrap lies beside it.
Usage: Run make model fortune-wheel for dimensional checks or make render fortune-wheel for artwork.
Outputs: Populate the Blender scene for the shared studio and print the sector sizes and fit measurements.
Failure: Raise ValueError if the pointer cannot turn freely, can leave the pin or if the pin point is not covered.
Used by: Standalone lab, chapter and book artwork generation through the shared studio.
"""

from math import cos, degrees, hypot, isclose, pi, radians, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material

#: Direction of the arrow in the opening picture, in degrees from the lower edge of the narrow sector.
POINTER_TURN = 160


def _patch(name, outline, height, ink, thickness=0.0):
    """Lay a closed flat outline at the given height, as ink or as a card of the given thickness."""
    count = len(outline)
    points = [(x, y, height) for x, y in outline]
    faces = [tuple(range(count))]
    if thickness:
        points += [(x, y, height + thickness) for x, y in outline]
        faces = [tuple(reversed(range(count))), tuple(range(count, 2 * count))]
        faces += [(i, (i + 1) % count, (i + 1) % count + count, i + count) for i in range(count)]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.update()
    shape = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(shape)
    shape.data.materials.append(ink)
    return shape


def _arc(radius, first, last, count, center=(0, 0)):
    """Sample a planar circular arc including its defining endpoints."""
    return [
        (
            center[0] + radius * cos(first + i * (last - first) / count),
            center[1] + radius * sin(first + i * (last - first) / count),
        )
        for i in range(count + 1)
    ]


def _lid(d, card):
    """Build the hollow lid from a top and four side walls standing on the table."""
    width, height, wall = d["lid_width"], d["lid_height"], d["lid_card"]
    parts = [box("Lid top", (0, 0, height - wall / 2), (width, width, wall), card, 0.04)]
    middle, side = (width - wall) / 2, height - wall
    for sign in (-1, 1):
        parts.append(box("Lid side", (sign * middle, 0, side / 2), (wall, width, side), card, 0.04))
        parts.append(box("Lid side", (0, sign * middle, side / 2), (width - 2 * wall, wall, side), card, 0.04))
    return parts


def _clip_path(d, base):
    """Follow the wire of a round-ended clip from its outer free end to its inner one.

    The axis stands in the single round end. The two nested bends hold the arrow, the inner one below the card.
    """
    wire = d["wire_diameter"]
    outer = (d["clip_width"] - wire) / 2
    single, inner = 0.27, 0.19
    low = base + wire / 2
    high = low + wire + d["wheel_thickness"]
    far = d["clip_length"] - wire - single - outer
    outer_y = single - outer
    above = [(0.75, outer_y - outer), *_arc(outer, -pi / 2, pi / 2, 24, (far, outer_y))]
    bend = _arc(single, pi / 2, 3 * pi / 2, 24)
    below = [*_arc(inner, -pi / 2, pi / 2, 24, (far - 0.2, inner - single)), (1.0, 2 * inner - single)]
    path = [(x, y, high) for x, y in above]
    path += [(x, y, high + (low - high) * i / (len(bend) - 1)) for i, (x, y) in enumerate(bend)]
    return path + [(x, y, low) for x, y in below]


def _clip(d, path, steel):
    """Sweep the round wire along the clip."""
    curve = bpy.data.curves.new("Round paper clip wire", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = d["wire_diameter"] / 2
    curve.bevel_resolution = 4
    curve.use_fill_caps = True
    spline = curve.splines.new("POLY")
    spline.points.add(len(path) - 1)
    for point, place in zip(spline.points, path):
        point.co = (*place, 1)
    clip = bpy.data.objects.new("Unbent paper clip", curve)
    bpy.context.collection.objects.link(clip)
    clip.data.materials.append(steel)
    return clip


def _arrow_outline(d):
    """Outline the strip with its two cut corners, starting beside the pin."""
    start, half = d["arrow_start"], d["arrow_width"] / 2
    tip = start + d["arrow_length"]
    neck = tip - d["arrow_point"]
    return [(start, -half), (neck, -half), (tip, 0), (neck, half), (start, half)]


def _round(name, radius, bottom, height, surface, top_radius=None):
    """Stand a round part of the pin or clay on the given height, on the pivot axis."""
    top = radius if top_radius is None else top_radius
    bpy.ops.mesh.primitive_cone_add(
        vertices=64, radius1=radius, radius2=top, depth=height, location=(0, 0, bottom + height / 2)
    )
    part = bpy.context.object
    part.name = name
    part.data.materials.append(surface)
    bevel = part.modifiers.new("Moulded edge", "BEVEL")
    bevel.width = min(0.04, radius / 4, height / 4)
    bevel.segments = 3
    return part


def _pin(d, collar_base):
    """Stand the push pin with its collar above the clip and its steel point below."""
    red = material("Red plastic", (0.62, 0.05, 0.035), (6, 6, 6), 0.001)
    steel = material("Steel wire", (0.62, 0.68, 0.73), (8, 8, 8), 0.001, 0.27)
    collar = d["pin_collar_diameter"] / 2
    _round("Pin collar", collar, collar_base, 0.22, red)
    _round("Pin waist", collar * 0.68, collar_base + 0.2, 0.75, red, collar * 0.52)
    _round("Pin head", collar * 0.86, collar_base + 0.93, 0.22, red)
    length = d["pin_shaft_length"]
    _round("Pin shaft", d["pin_shaft_diameter"] / 8, collar_base - length, length, steel, d["pin_shaft_diameter"] / 2)


def _tally(d, at, ink, pencil_marks):
    """Lay the scrap with its two empty columns beside the lid."""
    side, (x, y) = d["scrap_side"], at
    box("Tally paper", (x, y, 0.01), (side, side, 0.02), ink, 0)
    for size, place in (((0.05, side, 0.004), (x, y, 0.022)), ((side, 0.05, 0.004), (x, y + side / 5, 0.022))):
        box("Ruled line", place, size, pencil_marks, 0)
    top = y + side * 0.35
    _patch("Tally triangle", [(x - 1.5, top + 0.5), (x - 2, top - 0.4), (x - 1, top - 0.4)], 0.026, pencil_marks)
    _patch("Tally circle", _arc(0.46, 0, 2 * pi, 40, (x + 1.5, top))[:-1], 0.026, pencil_marks)


def _pencil(d, at):
    """Lay the pencil on the table beside the scrap, resting on one flat side."""
    tip_height = 0.72
    radius = d["pencil_diameter"] / 2
    shaft = d["pencil_length"] - tip_height
    x, y = at
    height = radius * cos(pi / 6)
    paint = material("Yellow pencil paint", (0.95, 0.5, 0.05), (6, 6, 6), 0.002)
    wood = material("Pencil cedar", (0.63, 0.35, 0.13), (15, 15, 5), 0.008)
    # A quarter turn about X lays the axis along Y and keeps a flat side of the hexagon below.
    lying = (-pi / 2, 0, 0)
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=6, radius=radius, depth=shaft, location=(x, y - tip_height / 2, height), rotation=lying
    )
    bpy.context.object.data.materials.append(paint)
    bpy.ops.mesh.primitive_cone_add(
        vertices=6, radius1=radius, radius2=0.07, depth=tip_height, location=(x, y + shaft / 2, height), rotation=lying
    )
    bpy.context.object.data.materials.append(wood)


def _check_wheel(d, sectors):
    """Check that the wheel fits the lid, the arrow fits the offcut and the sectors form the marked angle."""
    dial = d["dial_diameter"]
    offcut = (d["card_width"] - dial) / 2
    if (
        min(d["card_width"], d["card_length"]) < dial
        or offcut < d["arrow_width"]
        or d["card_length"] < d["arrow_length"]
    ):
        raise ValueError("The card must hold the wheel and the arrow beside it")
    border = (d["lid_width"] - dial) / 2
    if border < 1:
        raise ValueError("The lid needs at least 1 cm around the wheel for the holding hand")
    first, last = (sectors[0].data.vertices[i].co.copy() for i in (1, -1))
    first.z = last.z = 0
    angle = degrees(first.angle(last))
    if not isclose(angle, d["narrow_angle"], abs_tol=0.01):
        raise ValueError("Sector edges must form the marked angle")
    print(f"Wheel {dial:g} cm; sectors {angle:.0f}° and {360 - angle:.0f}°; lid border {border:.1f} cm.")


def _check_pointer(d, path, wheel_top, collar_base):
    """Check the clearance of the turning clip and arrow and that the pin collar keeps the clip on."""
    wire, shaft = d["wire_diameter"] / 2, d["pin_shaft_diameter"] / 2
    collar = d["pin_collar_diameter"] / 2
    sweep = max(d["arrow_start"] + d["arrow_length"], max(hypot(x, y) for x, y, _ in path) + wire)
    closest = sweep
    for start, end in zip((Vector(p[:2]) for p in path), (Vector(p[:2]) for p in path[1:])):
        segment = end - start
        fraction = max(0, min(1, -start.dot(segment) / segment.length_squared))
        closest = min(closest, (start + fraction * segment).length)
    play = closest - wire - shaft
    headroom = collar_base - max(z for _, _, z in path) - wire
    overlap = collar - max(abs(y) for x, y, _ in path if x <= 0) - wire
    # The card lies on the lower wire, so nothing but that wire touches the wheel.
    lift = min(z for _, _, z in path) + wire - wheel_top
    if sweep >= d["dial_diameter"] / 2 or min(play, headroom, overlap, lift) <= 0:
        raise ValueError(f"The pointer binds or slips off: {play:.2f}, {headroom:.2f}, {overlap:.2f}, {lift:.2f} cm")
    print(f"Arrow tip {sweep:.2f} cm from the pin; play around the shaft {play:.2f} cm.")
    print(f"Free height under the collar {headroom:.2f} cm; collar covers the clip end by {overlap:.2f} cm.")
    print(f"Arrow rides {lift:.2f} cm above the wheel.")


def _check_base(d, collar_base):
    """Check that the clay covers the pin point and stays clear of the table."""
    underside = d["lid_height"] - d["lid_card"]
    point = collar_base - d["pin_shaft_length"]
    depth = underside - point
    cover = d["clay_height"] - depth
    clearance = underside - d["clay_height"]
    if depth < 0.4 or cover < 0.3 or clearance < 0.3:
        raise ValueError(f"Pin depth {depth:.2f}, clay cover {cover:.2f} and table gap {clearance:.2f} cm do not fit")
    print(f"Pin enters the clay by {depth:.2f} cm; clay covers its point by {cover:.2f} cm.")
    print(f"Clay hangs {clearance:.2f} cm above the table.")


def assemble() -> None:
    """Glue the wheel to the lid, pin the pointer over its centre and lay the tally scrap beside it."""
    d = dimensions()
    if not 0 < d["narrow_angle"] < 180:
        raise ValueError("The narrow sector must be smaller than half a turn")
    radius, narrow = d["dial_diameter"] / 2, radians(d["narrow_angle"])
    top = d["lid_height"] + d["wheel_thickness"]
    _lid(d, material("Teal cardboard", (0.035, 0.33, 0.3), (9, 9, 9), 0.003))
    _patch(
        "Wheel card",
        _arc(radius, 0, 2 * pi, 128)[:-1],
        d["lid_height"],
        material("Grey cardboard", (0.56, 0.45, 0.32), (12, 12, 12), 0.002),
        d["wheel_thickness"],
    )
    colors = [
        material("Gold ink", (0.98, 0.48, 0.07), (12, 12, 12), 0.002),
        material("Blue ink", (0.1, 0.45, 0.75), (12, 12, 12), 0.002),
    ]
    mark = material("Deep blue ink", (0.018, 0.048, 0.09), (13, 13, 13), 0.001)
    coloured = radius - 0.08
    sectors = [
        _patch(name, [(0, 0), *_arc(coloured, first, last, count)], top + 0.002, color)
        for name, first, last, count, color in zip(
            ("Narrow sector", "Wide sector"), (0, narrow), (narrow, 2 * pi), (32, 96), colors
        )
    ]
    _patch("Triangle symbol", [(2.6, 3.12), (2, 2.08), (3.2, 2.08)], top + 0.004, mark)
    _patch("Circle symbol", _arc(0.52, 0, 2 * pi, 40, (-2.4, -2.4))[:-1], top + 0.004, mark)
    steel = material("Steel wire", (0.62, 0.68, 0.73), (8, 8, 8), 0.001, 0.27)
    path = _clip_path(d, top)
    clip = _clip(d, path, steel)
    red = material("Red cardboard", (0.7, 0.07, 0.04), (12, 12, 12), 0.001)
    arrow = _patch("Card arrow", _arrow_outline(d), top + d["wire_diameter"], red, d["wheel_thickness"])
    for part in (clip, arrow):
        part.rotation_euler.z = radians(POINTER_TURN)
    collar_base = top + d["pin_gap"]
    _pin(d, collar_base)
    clay = material("Brown clay", (0.45, 0.2, 0.1), (5, 5, 5), 0.01)
    underside = d["lid_height"] - d["lid_card"]
    _round("Clay under the lid", d["clay_diameter"] / 2, underside - d["clay_height"], d["clay_height"], clay)
    _check_wheel(d, sectors)
    _check_pointer(d, path, top, collar_base)
    _check_base(d, collar_base)
    _tally(d, (12.6, -0.5), material("White paper", (0.88, 0.86, 0.83), (19, 19, 19), 0.003), mark)
    _pencil(d, (17, -0.5))
    tabletop = material("Pale birch worktop", (0.62, 0.46, 0.3), (4, 17, 18), 0.014)
    box("Table", (0, 0, -0.6), (160, 160, 1.2), tabletop, 0.08)
    light((-12, -9, 24), (0, 0, 0), 7200, 14)
    light((10, 11, 18), (0, 0, 0), 2600, 12)
