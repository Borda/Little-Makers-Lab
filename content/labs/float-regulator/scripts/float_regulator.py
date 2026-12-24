"""Build and measure a rocking channel with two bowls and a bottle float.

Purpose: Give the card an editable view of the shallow tray, support, bowls,
    folded carton channel and float as the water level changes.
Scope: Read centimetres from the lab geometry file. Static poses assume that
    the bottle follows the water level. They establish fit and reachable
    slopes. Real flotation, friction in the straw and diversion need testing.
Usage: Run make model float-regulator or make render float-regulator from the root.
Outputs: Populate the Blender scene and report outlet, floor and wall clearances.
Failure: Raise ValueError before export on interference or loss of catch span.
Used by: The shared studio for the model check and illustrated opening.
"""

from math import asin, cos, degrees, pi, sin

import bpy
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material


def _bowl(x, span, wall, floor, depth, finish):
    """Build an open rectangular food tub from joined flat panels."""
    outside = span + 2 * wall
    box("Bowl floor", (x, 0, floor / 2), (outside, outside, floor), finish, 0.05)
    for side in (-1, 1):
        offset = side * (span + wall) / 2
        box("Bowl end", (x + offset, 0, floor + depth / 2), (wall, outside, depth), finish, 0.05)
        box("Bowl side", (x, offset, floor + depth / 2), (span, wall, depth), finish, 0.05)


def _cylinder(name, location, radius, length, finish):
    """Create the straw, the skewer or a simplified part of the sealed bottle."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=radius, depth=length, location=location)
    part = bpy.context.object
    part.name = name
    part.data.materials.append(finish)
    for face in part.data.polygons:
        face.use_smooth = len(face.vertices) == 4
    return part


def assemble() -> None:
    """Verify low, high and restored levels, then display the level position at the balance depth."""
    d = dimensions()
    length, blank, fold, stock = d["trough_length"], d["blank_width"], d["fold"], d["thickness"]
    span, distance, depth, wall, floor = d["bowl_inside"], d["bowl_center"], d["bowl_depth"], d["wall"], d["floor"]
    straw, offset, height, radius = d["straw_radius"], d["float_offset"], d["float_height"], d["float_radius"]
    cap_height, level = d["cap_height"], d["level_depth"]
    box_height, box_width, box_depth = d["box_height"], d["box_width"], d["box_depth"]
    skewer = d["skewer_radius"]
    axis = box_height + straw
    channel = blank - 2 * fold
    if not 0 < offset < length / 2 or not 0 < cap_height < height or channel <= d["straw_length"]:
        raise ValueError("The folded channel must cover the straw and hold the bottle beneath its left end")

    carton = material("Waxed cream carton", (0.87, 0.82, 0.65), (7, 7, 9), 0.013, 0.4)
    blue = material("Carton blue band", (0.04, 0.28, 0.58), (13, 13, 13), 0.008)
    ivory = material("Bottle white", (0.95, 0.91, 0.78), (7, 7, 7), 0.016, 0.29)
    amber = material("Tangerine cap", (0.95, 0.27, 0.02), (12, 12, 12), 0.026, 0.37)
    hull = material("Translucent reusable tub", (0.50, 0.73, 0.75), (8, 8, 8), 0.01, 0.3)
    hull.node_tree.nodes.get("Principled BSDF").inputs["Transmission Weight"].default_value = 0.72
    water = material("Water", (0.12, 0.50, 0.82), (8, 8, 8), 0, 0.12)
    shader = water.node_tree.nodes.get("Principled BSDF")
    shader.inputs["IOR"].default_value = 1.33
    shader.inputs["Transmission Weight"].default_value = 0.2
    red = material("Coral straw", (0.85, 0.22, 0.16), (12, 12, 12), 0.01, 0.35)
    wood = material("Skewer wood", (0.72, 0.48, 0.22), (4, 17, 7), 0.02)
    kraft = material("Cardboard support", (0.48, 0.27, 0.12), (4, 17, 7), 0.02)
    tray = material("Deep teal tray", (0.08, 0.26, 0.29), (10, 10, 10), 0.014)
    surface = material("Pale birch tabletop", (0.86, 0.80, 0.68), (9, 9, 9), 0.009)

    for x in (-distance, distance):
        _bowl(x, span, wall, floor, depth, hull)
    gap = 2 * distance - span - 2 * wall
    if gap < box_width:
        raise ValueError("The support must fit between both tubs")
    if (box_depth - channel) / 2 < 1 or d["skewer_length"] > box_depth:
        raise ValueError("The box must leave room to tape both skewer ends beside the channel")
    box("Support box", (0, 0, box_height / 2), (box_width, box_depth, box_height), kraft, 0.12)
    for name, bar, reach, finish in (
        ("Straw bearing", straw, d["straw_length"], red),
        ("Skewer axle", skewer, d["skewer_length"], wood),
    ):
        part = _cylinder(name, (0, 0, axis), bar, reach, finish)
        part.rotation_euler.x = pi / 2
    for side in (-1, 1):
        box("Tape over skewer end", (0, side * (box_depth / 2 - 0.65), axis + skewer), (3, 0.9, 0.05), amber, 0.01)

    # These are rigid positions above the skewer axis at the balance depth.
    parts = [
        box("Channel floor", (0, 0, stock / 2), (length, channel, stock), carton, 0.012),
        _cylinder("Bottle shoulder", (-offset, 0, -cap_height - 0.3), radius * 0.67, 0.6, ivory),
        _cylinder(
            "Sealed float bottle",
            (-offset, 0, -(height + cap_height + 0.45) / 2),
            radius,
            height - cap_height - 0.45,
            ivory,
        ),
        _cylinder("Bottle cap taped to floor", (-offset, 0, -cap_height / 2), radius * 0.53, cap_height, red),
    ]
    bottle = parts[2]
    parts.append(_cylinder("Bottle label", (-offset, 0, -height * 0.56), radius * 1.01, 2, blue))
    for side in (-1, 1):
        y = side * (channel - stock) / 2
        parts.append(box("Folded lip", (0, y, fold / 2), (length, stock, fold), carton, 0.01))
        parts.append(box("Blue stripe on carton", (0, y + side * stock / 2, 0.67), (length, 0.019, 0.27), blue, 0.008))
    local = [part.location + Vector((0, 0, straw)) for part in parts]
    for trial in (*d["trial_depths"], level):
        angle = asin((trial - level) / offset)
        rotation = Matrix.Rotation(angle, 3, "Y")
        for part, position in zip(parts, local, strict=True):
            part.rotation_euler.y = angle
            part.location = rotation @ position + Vector((0, 0, axis))
        bpy.context.view_layer.update()
        corners = [bottle.matrix_world @ Vector(vertex) for vertex in bottle.bound_box]
        waterline = floor + trial
        left_edge, right_edge = min(p.x for p in corners), max(p.x for p in corners)
        clearance = min(p.z for p in corners) - floor
        wall_gap = min(left_edge + distance + span / 2, -distance + span / 2 - right_edge)
        outlets = [(rotation @ Vector((end * length / 2, 0, straw)), end * distance) for end in (-1, 1)]
        if (
            not clearance > 0
            or not wall_gap > 0
            or not min(p.z for p in corners) < waterline < max(p.z for p in corners)
        ):
            raise ValueError("The bottle must clear the floor and wall and intersect the water surface")
        if not 0 < trial < depth or any(
            abs(outlet.x - catcher) >= span / 2 or axis + outlet.z <= floor + depth for outlet, catcher in outlets
        ):
            raise ValueError("Both outlets must clear the rim and end above their own bowl")
        roof_gap = straw * cos(angle) + axis - box_height - box_width / 2 * abs(sin(angle))
        if roof_gap <= 0:
            raise ValueError("The rocking channel must clear the top of the box")
        lower = "level" if angle == 0 else "right end lower" if angle > 0 else "left end lower"
        print(
            f"{trial:g} cm water: {degrees(angle):+.2f}°; {lower}; {roof_gap:.2f} cm above the box; "
            f"{clearance:.2f} cm floor, {wall_gap:.2f} cm side clearance, {depth - trial:.2f} cm freeboard"
        )
    box("Left bowl water", (-distance, 0, floor + trial / 2), (span - 0.04, span - 0.04, trial), water, 0.03)
    box("Tray floor", (0, 0, -0.22), (35.2, 16, 0.44), tray, 0.14)
    for side in (-1, 1):
        box("Tray long rim", (0, side * 7.87, 0.45), (35.2, 0.26, 0.91), tray, 0.1)
        box("Tray short rim", (side * 17.47, 0, 0.45), (0.26, 15.48, 0.91), tray, 0.1)
    box("Table", (0, 0, -1.44), (125, 110, 2), surface, 0.1)
    light((-20, -17, 27), (0, 0, 4), 9600, 22)
    light((17, 16, 24), (0, 0, 4), 7400, 19)
