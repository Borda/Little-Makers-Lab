"""Build a tabletop watermill with a slide-out basin and a reversible wheel.

Purpose: Show the marked paddle, cork wheel, roofed mill house and separate water basin at assembled scale.
Scope: Read centimetres from out/geometry.json and show the mill on a kitchen worktop between pours.
Usage: Run make model water-wheel or make render water-wheel from the project root.
Outputs: Build the studio scene and print the fitted paddle radius, support gaps, basin capacity and removal clearances.
Failure: Raise ValueError when moving parts interfere, the basin cannot slide out, or a side stream misses its paddle.
Used by: The shared Blender studio for geometric checks and the illustrated edition.
"""

from math import atan2, cos, hypot, pi, sin, sqrt

import bpy
from liquids import liquid
from mathutils import Vector
from studio import box, dimensions, light, material


def _axial_cylinder(name, center, diameter, length, finish):
    """Make a solid cylinder along the skewer's axis, applying the rotation for mesh checks."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=diameter / 2, depth=length, location=center)
    obj = bpy.context.object
    obj.name = name
    obj.rotation_euler.x = pi / 2
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)
    if finish is not None:
        obj.data.materials.append(finish)
    return obj


def _cut(part, cutter):
    """Cut the cork or straw to the shape of the mating part."""
    modifier = part.modifiers.new("Seat", "BOOLEAN")
    modifier.object = cutter
    bpy.context.view_layer.objects.active = part
    bpy.ops.object.modifier_apply(modifier=modifier.name)
    bpy.data.objects.remove(cutter, do_unlink=True)


def assemble() -> None:
    """Check the wheel and removable basin, then stage the mill for a pour."""
    d = dimensions()
    base_x, base_y, base_z = d["base"]
    tray_x, tray_y, tray_z = d["tray"]
    stand_x, stand_y, stand_h = d["stands"]
    wall, support_y = d["wall"], d["stand_offset"]
    bore, straw_wall, straw_length = d["bearing"]
    hub_d, hub_length = d["cork"]
    width, length, thick = d["paddle"]
    slot, (axle_d, axle_length) = d["slot_depth"], d["axle"]
    hub_r, outer_r = hub_d / 2, bore / 2 + straw_wall
    axle_z = base_z + stand_h + outer_r
    tip_r = hub_r - slot + width
    sweep = sqrt(tip_r**2 + (thick / 2) ** 2)
    rim_clearance = axle_z - sweep - base_z - tray_z
    sliding_gap = support_y - (tray_y + stand_y) / 2
    side_gap = support_y - stand_y / 2 - max(hub_length, length) / 2
    collar_d, collar_length, collar_gap = d["collar"]
    if min(rim_clearance, sliding_gap, side_gap - collar_gap, (bore - axle_d) / 2) <= 0:
        raise ValueError("The wheel must spin freely as the basin slides straight out between the supports")
    # Each straw ends flush with the outer wall, so the tape stops turn in free air beside the tub.
    bearing_y = support_y + (stand_y - straw_length) / 2
    bearing_end = bearing_y + straw_length / 2
    if not 2 * (bearing_end + collar_gap + collar_length) <= axle_length <= base_y:
        raise ValueError("The axle must hold both end stops and stay within the base")
    if not 2 * outer_r < collar_d or collar_gap <= 0:
        raise ValueError("The stops must retain the axle without binding in the bearings")
    if max(tray_x, stand_x) > base_x or 2 * support_y + stand_y > base_y:
        raise ValueError("The basin and supports must sit on the base")
    offset, height = d["pour_offset"], d["pour_height"]
    if not hub_r < offset < tip_r / sqrt(2) or max(offset, hub_r) >= height:
        raise ValueError("The two side streams must hit a diagonal paddle below the spout")
    if 2 * sweep >= tray_x - 2 * wall or max(hub_length, length) >= tray_y - 2 * wall:
        raise ValueError("The basin must cover the whole wheel footprint")
    roof_sheet, roof_length, roof_thick = d["roof"]
    roof_run = stand_x / 2
    slope = roof_sheet / 2
    if slope <= roof_run or not stand_y <= roof_length <= base_y - 2 * support_y:
        raise ValueError("The folded roof must span the tub and stay within the board")
    roof_rise = sqrt(slope**2 - roof_run**2)
    roof_axle_gap = (roof_rise - outer_r) * roof_run / slope - max(collar_d / 2, outer_r) - roof_thick / 2
    roof_wheel_gap = support_y - (roof_length + max(hub_length, length)) / 2
    if min(roof_axle_gap, roof_wheel_gap) <= 0:
        raise ValueError("The roof must sit clear of the wheel, axle and tape stops")
    basin_area = (tray_x - 2 * wall) * (tray_y - 2 * wall)
    capacity = basin_area * (tray_z - wall)
    fill_height = 3 * d["pour_volume_ml"] / basin_area
    if fill_height + 0.5 > tray_z - wall:
        raise ValueError("The basin must catch three pours with headroom")

    teal = material("Dark teal plastic basin", (0.028, 0.26, 0.25), (7, 7, 7), 0.002, 0.26)
    ivory = material("Cream plastic tubs", (0.94, 0.87, 0.67), (9, 9, 9), 0.003, 0.32)
    sand = material("Cork", (0.63, 0.39, 0.19), (9, 8, 11), 0.06)
    bamboo = material("Bamboo skewer", (0.73, 0.50, 0.29), (14, 1, 13), 0.012)
    red = material("Coral plastic paddles", (0.84, 0.20, 0.095), (8, 8, 8), 0.004, 0.3)
    blue = material("Blue straw", (0.12, 0.58, 0.84), (9, 6, 9), 0.005)
    tape = material("Gold waterproof tape", (0.96, 0.76, 0.22), (9, 9, 9), 0.004)
    wood = material("Oiled bamboo board", (0.60, 0.38, 0.19), (9, 0.8, 12), 0.026)
    ink = material("Deep blue marker", (0.025, 0.12, 0.18), (8, 8, 8), 0.002)
    glass = material("Blue window marker", (0.22, 0.58, 0.64), (8, 8, 8), 0.002)
    roof_plastic = material("Terracotta food-container plastic", (0.53, 0.13, 0.072), (9, 9, 9), 0.003, 0.31)

    box("Mill base", (0, 0, base_z / 2), (base_x, base_y, base_z), wood, 0.20)
    basin = box("One-piece basin", (0, 0, base_z + tray_z / 2), (tray_x, tray_y, tray_z), teal, 0)
    _cut(
        basin,
        box(
            "Basin interior",
            (0, 0, base_z + (tray_z + wall) / 2 + 0.1),
            (tray_x - 2 * wall, tray_y - 2 * wall, tray_z - wall + 0.2),
            teal,
            0,
        ),
    )
    rim = basin.modifiers.new("Rounded plastic rim", "BEVEL")
    rim.width = 0.13
    rim.segments = 4
    for sign in (-1, 1):
        y = sign * support_y
        box("Upturned tub", (0, y, base_z + stand_h / 2), (stand_x, stand_y, stand_h), ivory, 0.14)
        # The tape joins each tub to the board on the outside of the basin's path.
        box("Tape foot", (0, y + sign * (stand_y / 2 + 0.34), base_z + 0.025), (4.4, 0.72, 0.05), tape, 0.02)
        box("Tape folded up tub", (0, y + sign * stand_y / 2, base_z + 0.36), (4.4, 0.06, 0.72), tape, 0.02)
        straw_y = sign * bearing_y
        bearing = _axial_cylinder("Straw bearing", (0, straw_y, axle_z), 2 * outer_r, straw_length, blue)
        _cut(bearing, _axial_cylinder("Straw bore", (0, straw_y, axle_z), bore, straw_length + 0.2, None))
        if bearing.ray_cast(Vector((0, -straw_length, 0)), Vector((0, 1, 0)))[0]:
            raise ValueError("The skewer must pass through each straw mesh")
        # A strip bridges the straw and touches down on each side, clear of the bore.
        box("Tape across straw crown", (0, straw_y, axle_z + outer_r), (0.25, 0.85, 0.05), tape, 0.01)
        run = 0.65
        rise = 2 * outer_r
        for side in (-1, 1):
            angle = side * atan2(rise, run)
            fold = box(
                "Sloped tape bridge",
                (side * (run / 2 + 0.12), straw_y, axle_z),
                (hypot(run, rise), 0.85, 0.05),
                tape,
                0.01,
            )
            fold.rotation_euler.y = angle
            box("Tape tail", (side * (run + 0.29), straw_y, axle_z - outer_r + 0.02), (0.37, 0.85, 0.045), tape, 0.01)
        collar_y = sign * (bearing_end + collar_gap + collar_length / 2)
        _axial_cylinder("Tape axle stop", (0, collar_y, axle_z), collar_d, collar_length, tape)

        if sign < 0:
            continue
        # The fold follows the axle. Its two eaves sit on the tub edges and are taped to the walls.
        roof_angle = atan2(roof_rise, roof_run)
        for side in (-1, 1):
            eave = box(
                "Folded roof slope",
                (side * roof_run / 2, y, base_z + stand_h + roof_rise / 2 + roof_thick / 2),
                (slope, roof_length, roof_thick),
                roof_plastic,
                0.025,
            )
            eave.rotation_euler.y = side * roof_angle
            box(
                "Tape holding roof to wall",
                (side * (roof_run + 0.015), y, base_z + stand_h - 0.28),
                (0.045, 1.04, 0.67),
                tape,
                0.009,
            )
            tab = box(
                "Tape folded onto roof",
                (side * (roof_run - 0.25), y, base_z + stand_h + 0.20),
                (0.60, 1.04, 0.05),
                tape,
                0.009,
            )
            tab.rotation_euler.y = side * roof_angle

        # The child's marker drawings sit on the wall in view and on the gable end above the basin.
        front = -stand_x / 2 - 0.012
        box("Painted door", (front, y, base_z + 1.4), (0.04, 1.35, 2.45), ink, 0)
        box("Painted door panel", (front - 0.018, y, base_z + 1.42), (0.015, 1.06, 2.14), sand, 0)
        box("Painted door knob", (front - 0.028, y + 0.33, base_z + 1.4), (0.015, 0.16, 0.16), tape, 0)
        box("Painted attic window", (front, y, base_z + 5.03), (0.04, 1.25, 1.05), ink, 0)
        for side in (-1, 1):
            box("Painted window pane", (front - 0.018, y + side * 0.27, base_z + 5.03), (0.015, 0.45, 0.82), glass, 0)
            box("Painted side window", (front, y + side * 1.37, base_z + 3.15), (0.04, 0.82, 0.85), ink, 0)
        for x in (-1.68, 1.68):
            box("Gable-end window", (x, y - stand_y / 2 - 0.012, base_z + 4.68), (0.94, 0.035, 1.22), ink, 0.035)
            box("Gable-end pane", (x, y - stand_y / 2 - 0.034, base_z + 4.68), (0.74, 0.015, 1.01), glass, 0.02)

    _axial_cylinder("Skewer", (0, 0, axle_z), axle_d, axle_length, bamboo)
    hub = _axial_cylinder("Cork hub", (0, 0, axle_z), hub_d, hub_length, sand)
    _cut(hub, _axial_cylinder("Axle hole", (0, 0, axle_z), axle_d, hub_length + 0.2, None))
    # Cut the slots at 45 degrees so the left and right targets are comparable.
    for index in range(4):
        angle = pi / 4 + index * pi / 2
        ray = Vector((cos(angle), 0, -sin(angle)))
        center = Vector((0, 0, axle_z)) + ray * (hub_r - slot + width / 2)
        cutter = box("Slot", center, (width + 0.015, length + 0.02, thick + 0.01), sand, 0)
        cutter.rotation_euler.y = angle
        _cut(hub, cutter)
        hit, bottom, _, _ = hub.ray_cast(ray * (hub_r + 0.04), -ray)
        if not hit or abs(bottom.length - (hub_r - slot)) > 0.02:
            raise ValueError("The mesh slot must accept the paddle to its specified depth")
        paddle = box("Flat paddle", center, (width, length, thick), red, 0.025)
        paddle.rotation_euler.y = angle
        if index == 3:
            # The stripe wraps round both faces and both ends, so it shows from the pouring side.
            mark = box("Tracking stripe", center + ray * 0.35, (0.5, length + 0.02, thick + 0.016), ink, 0)
            mark.rotation_euler.y = angle

    water = material("Caught water", (0.10, 0.36, 0.36), (1, 1, 2), 0.001, 0.12)
    liquid(water)
    first_pour = d["pour_volume_ml"] / basin_area
    box(
        "Water after one pour",
        (0, 0, base_z + wall + first_pour / 2),
        (tray_x - 2 * wall - 0.04, tray_y - 2 * wall - 0.04, first_pour),
        water,
        0.06,
    )
    porcelain = material("Ceramic measuring jug", (0.53, 0.72, 0.77), (8, 8, 8), 0.002, 0.23)
    jug_x, jug_y = 14.4, -8.5
    jug = _axial_cylinder("Measuring jug", (jug_x, jug_y, 3.2), 5.2, 6.4, porcelain)
    jug.rotation_euler.x = pi / 2
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)
    jug_bore = _axial_cylinder("Jug cavity", (jug_x, jug_y, 3.85), 4.7, 7.1, None)
    jug_bore.rotation_euler.x = pi / 2
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)
    _cut(jug, jug_bore)
    bpy.ops.mesh.primitive_torus_add(
        major_radius=1.6, minor_radius=0.25, location=(jug_x - 2.45, jug_y, 3.0), rotation=(pi / 2, 0, 0)
    )
    bpy.context.object.name = "Measuring jug handle"
    bpy.context.object.data.materials.append(porcelain)
    for level, line_width in ((2.0, 0.43), (3.3, 0.67), (4.6, 0.43)):
        box("Graduation on jug", (jug_x, jug_y - 2.585, level), (line_width, 0.045, 0.055), ink, 0.01)
    table = material("Ivory quartz worktop", (0.77, 0.72, 0.62), (11, 11, 11), 0.023)
    grout = material("Warm grey grout", (0.50, 0.53, 0.51), (8, 8, 8), 0.005)
    tile = material("Sage ceramic tile", (0.33, 0.48, 0.44), (1.3, 5, 6), 0.002, 0.33)
    box("Countertop", (0, -7, -0.7), (150, 47, 1.4), table, 0.13)
    box("Tiled wall grout", (0, 16, 13), (150, 0.4, 26), grout, 0)
    for row in range(3):
        for column in range(-4, 5):
            x = 10.2 * (column + (row % 2) / 2)
            box("Ceramic backsplash tile", (x, 15.72, 3.38 + row * 6.8), (10.02, 0.28, 6.63), tile, 0.07)
    light((-20, -30, 40), (0, 0, 4), 10200, 25)
    light((17, 15, 25), (0, 0, 5), 5600, 17)
    print(
        f"Four {slot:g} cm slots. Paddle radius {sweep:.2f} cm. Basin rim gap {rim_clearance:.2f} cm. "
        f"Sliding gap per side {sliding_gap:.2f} cm. Axle diametral play {bore - axle_d:.2f} cm. "
        f"Basin holds {capacity:.0f} ml, with {tray_z - wall - fill_height:.2f} cm headroom after three pours. "
        f"Roof clearance: {roof_axle_gap:.2f} cm above the axle assembly, {roof_wheel_gap:.2f} cm from the wheel."
    )
