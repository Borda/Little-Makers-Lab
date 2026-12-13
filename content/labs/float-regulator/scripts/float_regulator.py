"""Build and measure a rocking channel with two bowls and a bottle float.

Purpose: Give the card an editable view of the shallow tray, support, bowls,
    folded carton channel and float as the water level changes.
Scope: Read centimetres from the lab geometry file. Static poses assume that
    the bottle follows the water level. They establish fit and reachable
    slopes. Real flotation, tape-hinge friction and diversion need testing.
Usage: Run make model float-regulator or make render float-regulator from the root.
Outputs: Populate the Blender scene and report outlet, floor and wall clearances.
Failure: Raise ValueError before export on interference or loss of catch span.
Used by: The shared studio for the model check and illustrated opening.
"""

from math import asin, degrees, pi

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
    """Create a round axle or a simplified part of the sealed bottle."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=radius, depth=length, location=location)
    part = bpy.context.object
    part.name = name
    part.data.materials.append(finish)
    for face in part.data.polygons:
        face.use_smooth = len(face.vertices) == 4
    return part


def assemble() -> None:
    """Verify low, high and restored levels, leaving the high position on display."""
    d = dimensions()
    length, blank, fold, stock = d["trough_length"], d["blank_width"], d["fold"], d["thickness"]
    span, distance, depth, wall, floor = d["bowl_inside"], d["bowl_center"], d["bowl_depth"], d["wall"], d["floor"]
    axle, offset, height, radius = d["pencil_radius"], d["float_offset"], d["float_height"], d["float_radius"]
    cap_height, level = d["cap_height"], d["level_depth"]
    pivot = floor + d["pivot"]
    channel = blank - 2 * fold
    if not 0 < offset < length / 2 or not 0 < cap_height < height or channel <= 0:
        raise ValueError("The folded channel must hold the bottle beneath its left end")

    carton = material("Waxed cream carton", (0.87, 0.82, 0.65), (7, 7, 9), 0.013, 0.4)
    blue = material("Carton blue band", (0.04, 0.28, 0.58), (13, 13, 13), 0.008)
    ivory = material("Bottle white", (0.95, 0.91, 0.78), (7, 7, 7), 0.016, 0.29)
    amber = material("Tangerine cap", (0.95, 0.27, 0.02), (12, 12, 12), 0.026, 0.37)
    hull = material("Translucent reusable tub", (0.50, 0.73, 0.75), (8, 8, 8), 0.01, 0.3)
    hull.node_tree.nodes.get("Principled BSDF").inputs["Transmission Weight"].default_value = 0.72
    water = material("Water", (0.32, 0.69, 0.85), (8, 8, 8), 0, 0.12)
    shader = water.node_tree.nodes.get("Principled BSDF")
    shader.inputs["IOR"].default_value = 1.33
    shader.inputs["Transmission Weight"].default_value = 0.42
    kraft = material("Cardboard support", (0.48, 0.27, 0.12), (4, 17, 7), 0.02)
    tray = material("Deep teal tray", (0.08, 0.26, 0.29), (10, 10, 10), 0.014)
    surface = material("Pale sage tabletop", (0.57, 0.62, 0.46), (9, 9, 9), 0.009)

    for x in (-distance, distance):
        _bowl(x, span, wall, floor, depth, hull)
    support = pivot - 2 * axle
    gap = 2 * distance - span - 2 * wall
    if gap < 5:
        raise ValueError("The support must fit between both tubs")
    box("Shimming box", (0, 0, support / 2), (5, 6, support), kraft, 0.12)
    pencil = _cylinder("Round pencil", (0, 0, pivot - axle), axle, 10, amber)
    pencil.rotation_euler.x = pi / 2

    # These are rigid local positions at the horizontal calibration height.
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
        _cylinder("Bottle cap taped to floor", (-offset, 0, -cap_height / 2), radius * 0.53, cap_height, amber),
    ]
    bottle = parts[2]
    for side in (-1, 1):
        y = side * (channel - stock) / 2
        parts.append(box("Folded lip", (0, y, fold / 2), (length, stock, fold), carton, 0.01))
        parts.append(box("Blue stripe on carton", (0, y + side * stock / 2, 0.67), (length, 0.019, 0.27), blue, 0.008))
    parts.append(box("Loose tape over centre", (0, 0, stock * 1.58), (0.8, channel, 0.025), amber, 0.005))
    local = [part.location.copy() for part in parts]
    for trial in (d["trial_depths"][0], d["trial_depths"][2], d["trial_depths"][1]):
        angle = asin((trial - level) / offset)
        rotation = Matrix.Rotation(angle, 3, "Y")
        for part, position in zip(parts, local, strict=True):
            part.rotation_euler.y = angle
            part.location = rotation @ position + Vector((0, 0, pivot))
        bpy.context.view_layer.update()
        corners = [bottle.matrix_world @ Vector(vertex) for vertex in bottle.bound_box]
        waterline = floor + trial
        left_edge, right_edge = min(p.x for p in corners), max(p.x for p in corners)
        clearance = min(p.z for p in corners) - floor
        wall_gap = min(left_edge + distance + span / 2, -distance + span / 2 - right_edge)
        outlet = rotation @ Vector((length / 2 if angle > 0 else -length / 2, 0, 0))
        catcher = distance if angle > 0 else -distance
        if (
            not clearance > 0
            or not wall_gap > 0
            or not min(p.z for p in corners) < waterline < max(p.z for p in corners)
        ):
            raise ValueError("The bottle must clear the floor and wall and intersect the water surface")
        if not 0 < trial < depth or abs(outlet.x - catcher) >= span / 2 or pivot + outlet.z <= floor + depth:
            raise ValueError("The lower outlet must clear the rim and drain above the correct bowl")
        print(
            f"{trial:g} cm water: {degrees(angle):+.2f}°; outlet over {'right' if angle > 0 else 'left'}; "
            f"{clearance:.2f} cm floor, {wall_gap:.2f} cm side clearance, {depth - trial:.2f} cm freeboard"
        )
    box("Left bowl water", (-distance, 0, floor + trial / 2), (span - 0.04, span - 0.04, trial), water, 0.03)
    # A thin stripe locates the illustrative flow on the sloping deck.
    stream = box(
        "Water in channel",
        rotation @ Vector((length / 4, 0, stock + 0.027)) + Vector((0, 0, pivot)),
        (length / 2, 0.36, 0.045),
        water,
        0.015,
    )
    stream.rotation_euler.y = angle
    box("Tray floor", (0, 0, -0.22), (35.2, 16, 0.44), tray, 0.14)
    for side in (-1, 1):
        box("Tray long rim", (0, side * 7.87, 0.45), (35.2, 0.26, 0.91), tray, 0.1)
        box("Tray short rim", (side * 17.47, 0, 0.45), (0.26, 15.48, 0.91), tray, 0.1)
    box("Table", (0, 0, -1.44), (125, 110, 2), surface, 0.1)
    light((-20, -17, 27), (0, 0, 4), 9600, 22)
    light((17, 16, 24), (0, 0, 4), 7400, 19)
