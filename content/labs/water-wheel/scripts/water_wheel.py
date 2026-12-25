"""Build a tabletop watermill from one drink carton with a reversible wheel.

Purpose: Show the carton that frames the wheel, catches the water and folds into a mill house.
Scope: Read centimetres from out/geometry.json and show the mill on a kitchen worktop between pours.
Usage: Run make model water-wheel or make render water-wheel from the project root.
Outputs: Build the studio scene and print the wheel radius, waterline gap, cork core, side play and roof fit.
Failure: Raise ValueError when moving parts interfere, the caught water reaches the wheel, or a side stream misses.
Used by: The shared Blender studio for geometric checks and the illustrated edition.
"""

from math import atan2, cos, pi, sin, sqrt

import bpy
from liquids import liquid
from mathutils import Matrix, Vector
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
    """Cut a part to the shape of the mating part."""
    modifier = part.modifiers.new("Seat", "BOOLEAN")
    modifier.object = cutter
    bpy.context.view_layer.objects.active = part
    bpy.ops.object.modifier_apply(modifier=modifier.name)
    bpy.data.objects.remove(cutter, do_unlink=True)


def _check(d: dict) -> dict:
    """Return the derived measurements after every fit check passes."""
    long, high, deep = d["carton"]
    wall = d["wall"]
    start, opening, window_w = d["window"]
    slope, tab, tab_notch = d["roof"]
    slit_x, slit_w = d["slit"]
    hub_d, hub_length = d["cork"]
    width, length, thick = d["paddle"]
    slot, (axle_d, axle_length) = d["slot_depth"], d["axle"]
    bore, straw_wall, spacer = d["spacer"]
    hub_r = hub_d / 2
    tip_r = hub_r - slot + width
    sweep = sqrt(tip_r**2 + (thick / 2) ** 2)
    axle_z = high - d["axle_drop"]
    inside = deep - 2 * wall

    core = (hub_r - slot) - axle_d / 2
    if core < 0.3 or slot < hub_r / 2:
        raise ValueError("The slots must hold more than half the cork radius and leave a firm core round the axle")
    # The band lies on the cork, inside the notch at each end of every blade.
    near, wide, notch_deep = d["notch"]
    tip = near + wide / 2
    # The sloping sides leave less depth away from the tip of the V.
    seat = notch_deep * (1 - max(tip - slot, slot + d["band"] - tip) / (wide / 2))
    if seat < d["band"]:
        raise ValueError("The band must lie in the notches while it presses on the cork")
    side_play = inside - length - 2 * spacer
    if not 0.1 <= side_play <= 0.6 or spacer - side_play <= 0 or bore <= axle_d or bore + 2 * straw_wall >= hub_d:
        raise ValueError("The loose spacers must centre the wheel without squeezing it")
    if axle_length < deep + 4 or d["hole"] <= axle_d or d["hole"] / 2 >= d["axle_drop"]:
        raise ValueError("The axle must reach past both walls and turn freely in its holes")
    if start + opening >= long or window_w >= deep or hub_length + 2 * d["band"] >= window_w:
        raise ValueError("The window must leave a rim on every side and let the wheel through")
    end_gap = opening / 2 - sweep
    if end_gap < 0.6:
        raise ValueError("The wheel must clear both ends of the window")
    fill = 3 * d["pour_volume_ml"] / ((long - 2 * wall) * inside)
    water_gap = axle_z - sweep - wall - fill
    if water_gap <= 1:
        raise ValueError("The wheel must stay above the water of three pours")
    offset, height = d["pour_offset"], d["pour_height"]
    if not hub_r < offset < tip_r / sqrt(2) or height <= sweep:
        raise ValueError("The two side streams must hit a diagonal paddle below the spout")
    if 2 * slope + tab != opening:
        raise ValueError("The window flap must give both roof slopes and the tab")
    run = (start - slit_x) / 2
    if slope <= run:
        raise ValueError("The two slopes must meet above the house")
    rise = sqrt(slope**2 - run**2)
    if not window_w - 2 * tab_notch < slit_w < window_w or slit_x - tab * run / slope <= wall:
        raise ValueError("The tab must pass the slit, lock behind it and stay clear of the end wall")
    if start - opening / 2 + offset <= -opening or opening / 2 - offset <= 1:
        raise ValueError("The left stream must fall clear of the roof")
    return {
        "sweep": sweep,
        "axle_z": axle_z,
        "inside": inside,
        "core": core,
        "side_play": side_play,
        "fill": fill,
        "water_gap": water_gap,
        "end_gap": end_gap,
        "run": run,
        "rise": rise,
    }


def _carton(d: dict, m: dict, left: float, card, foil, ink, cap) -> None:
    """Fold the carton body, its window rim and the roof from the window flap."""
    long, high, deep = d["carton"]
    wall = 0.09  # Slightly thicker than the real board, so the cut edges stay visible in the render.
    start, opening, window_w = d["window"]
    slope, tab, _ = d["roof"]
    middle = left + long / 2
    box("Carton floor", (middle, 0, wall / 2), (long, deep, wall), card, 0.03)
    for side in (-1, 1):
        panel = box("Carton side", (middle, side * (deep - wall) / 2, high / 2), (long, wall, high), card, 0)
        _cut(panel, _axial_cylinder("Axle hole", (0, side * deep / 2, m["axle_z"]), d["hole"], 1, None))
        origin = Vector((0, -2, m["axle_z"] - high / 2))
        if panel.ray_cast(origin + Vector((-middle, 0, 0)), Vector((0, 1, 0)))[0]:
            raise ValueError("The axle must pass through both carton walls")
    for x in (left + wall / 2, left + long - wall / 2):
        box("Carton end", (x, 0, high / 2), (wall, deep, high), card, 0.02)
    lid = box("Carton top", (middle, 0, high - wall / 2), (long, deep, wall), card, 0)
    _cut(lid, box("Window", (left + start + opening / 2, 0, high), (opening, window_w, 1), card, 0))
    _cut(lid, box("Slit", (left + d["slit"][0], 0, high), (0.12, d["slit"][1], 1), card, 0))
    angle = atan2(m["rise"], m["run"])
    ridge = left + d["slit"][0] + m["run"]
    for side in (-1, 1):
        flap = box(
            "Roof from the window flap",
            (ridge + side * m["run"] / 2, 0, high + m["rise"] / 2),
            (slope, window_w, wall),
            foil,
            0,
        )
        flap.rotation_euler.y = side * angle
        # The child's marker rows of tiles.
        for row in range(1, 5):
            share = row / 5
            for column in range(6):
                shift = (column + (row % 2) / 2) * window_w / 6 - window_w / 2 + 0.2
                if abs(shift) + 0.35 > window_w / 2:
                    continue
                tile = box(
                    "Marker tile",
                    (
                        ridge + side * (m["run"] * share + 0.06 * sin(angle)),
                        shift,
                        high + m["rise"] * (1 - share) + 0.06 * cos(angle),
                    ),
                    (0.07, 0.62, 0.02),
                    ink,
                    0,
                )
                tile.rotation_euler.y = side * angle
    neck = box(
        "Tab through the slit",
        (left + d["slit"][0] - tab * m["run"] / slope / 2, 0, high - tab * m["rise"] / slope / 2),
        (tab, d["slit"][1] - 0.1, 0.05),
        foil,
        0,
    )
    neck.rotation_euler.y = -angle
    # The screw cap sits in the upper half of the end, above the caught water.
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=48, radius=1.45, depth=1.1, location=(left - 0.55, 0, high - 2.4), rotation=(0, pi / 2, 0)
    )
    bpy.context.object.name = "Screw cap"
    bpy.context.object.data.materials.append(cap)


def _wheel(d: dict, m: dict, sand, bamboo, red, ink, blue, rubber) -> None:
    """Seat the marked blades in the cork, clamp them with bands and hang the wheel on its axle."""
    axle_z = m["axle_z"]
    hub_d, hub_length = d["cork"]
    hub_r = hub_d / 2
    width, length, thick = d["paddle"]
    slot, (axle_d, axle_length) = d["slot_depth"], d["axle"]
    near, wide, _ = d["notch"]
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
        paddle = box("Flat paddle", center, (width, length, thick), red, 0)
        paddle.rotation_euler.y = angle
        for side in (-1, 1):
            spot = Vector((0, side * length / 2, axle_z)) + ray * (hub_r - slot + near + wide / 2)
            bite = box("Notch", spot, (wide / sqrt(2), wide / sqrt(2), 1), red, 0)
            bite.rotation_euler = (Matrix.Rotation(angle, 3, "Y") @ Matrix.Rotation(pi / 4, 3, "Z")).to_euler()
            _cut(paddle, bite)
        if index == 3:
            # The stripe wraps round both faces and both ends, so it shows from the pouring side.
            mark = box("Tracking stripe", center + ray * 1.2, (0.5, length + 0.02, thick + 0.016), ink, 0)
            mark.rotation_euler.y = angle
    bore, straw_wall, spacer = d["spacer"]
    for side in (-1, 1):
        bpy.ops.mesh.primitive_torus_add(
            major_radius=hub_r + d["band"] / 2,
            minor_radius=d["band"] / 2,
            major_segments=64,
            location=(0, side * (hub_length / 2 - d["band"]), axle_z),
            rotation=(pi / 2, 0, 0),
        )
        bpy.context.object.name = "Rubber band in the notches"
        bpy.context.object.data.materials.append(rubber)
        y = side * (hub_length + spacer + m["side_play"] / 2) / 2
        piece = _axial_cylinder("Loose straw spacer", (0, y, axle_z), bore + 2 * straw_wall, spacer, blue)
        _cut(piece, _axial_cylinder("Straw bore", (0, y, axle_z), bore, spacer + 0.2, None))


def assemble() -> None:
    """Check the wheel in its carton, then stage the mill for a pour."""
    d = dimensions()
    m = _check(d)
    long, _, deep = d["carton"]
    # The axle stands at the origin and the house lies on its left.
    left = -(d["window"][0] + d["window"][1] / 2)

    teal = material("Dark teal plastic tray", (0.028, 0.26, 0.25), (7, 7, 7), 0.002, 0.26)
    card = material("Cream printed carton", (0.94, 0.87, 0.67), (9, 9, 9), 0.003, 0.32)
    foil = material("Silver carton lining", (0.62, 0.70, 0.75), (9, 9, 9), 0.003, 0.31)
    sand = material("Cork", (0.63, 0.39, 0.19), (9, 8, 11), 0.06)
    bamboo = material("Bamboo skewer", (0.73, 0.50, 0.29), (14, 1, 13), 0.012)
    red = material("Coral plastic paddles", (0.84, 0.20, 0.095), (8, 8, 8), 0.004, 0.3)
    blue = material("Blue straw", (0.12, 0.58, 0.84), (9, 6, 9), 0.005)
    rubber = material("Gold rubber band", (0.96, 0.66, 0.12), (9, 9, 9), 0.004)
    ink = material("Deep blue marker", (0.025, 0.12, 0.18), (8, 8, 8), 0.002)
    glass = material("Blue window marker", (0.22, 0.58, 0.64), (8, 8, 8), 0.002)

    _carton(d, m, left, card, foil, ink, blue)
    _wheel(d, m, sand, bamboo, red, ink, blue, rubber)

    # The child's marker drawings: a door and windows on the wall in view, a window beside the cap.
    front = -deep / 2 - 0.012
    door = left + 1.9
    box("Painted door", (door, front, 1.9), (1.9, 0.04, 3.5), ink, 0)
    box("Painted door panel", (door, front - 0.018, 1.9), (1.6, 0.015, 3.2), sand, 0)
    box("Painted door knob", (door + 0.5, front - 0.028, 1.9), (0.2, 0.015, 0.2), rubber, 0)
    for x, z in ((left + 4.5, 2.9), (left + 1.6, 6.7), (left + 4.5, 6.7)):
        box("Painted window frame", (x, front, z), (1.5, 0.04, 1.7), ink, 0)
        for side in (-1, 1):
            box("Painted window pane", (x + side * 0.33, front - 0.018, z), (0.54, 0.015, 1.4), glass, 0)

    water = material("Caught water", (0.10, 0.36, 0.36), (1, 1, 2), 0.001, 0.12)
    liquid(water)
    first_pour = m["fill"] / 3
    box(
        "Water after one pour",
        (left + long / 2, 0, 0.09 + first_pour / 2),
        (long - 0.24, deep - 0.24, first_pour),
        water,
        0.04,
    )
    tray_x, tray_y, tray_z = d["tray"]
    middle = left + long / 2
    box("Drip tray", (middle, 0, -0.1), (tray_x, tray_y, 0.2), teal, 0.05)
    for side in (-1, 1):
        box("Tray rim", (middle, side * tray_y / 2, tray_z / 2 - 0.2), (tray_x + 0.3, 0.3, tray_z), teal, 0.12)
        box("Tray rim", (middle + side * tray_x / 2, 0, tray_z / 2 - 0.2), (0.3, tray_y + 0.3, tray_z), teal, 0.12)
    porcelain = material("Ceramic measuring jug", (0.53, 0.72, 0.77), (8, 8, 8), 0.002, 0.23)
    jug_x, jug_y = 14.2, -4.5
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
    box("Countertop", (0, -7, -0.9), (150, 47, 1.4), table, 0.13)
    box("Tiled wall grout", (0, 16, 13), (150, 0.4, 26), grout, 0)
    for row in range(3):
        for column in range(-4, 5):
            x = 10.2 * (column + (row % 2) / 2)
            box("Ceramic backsplash tile", (x, 15.72, 3.38 + row * 6.8), (10.02, 0.28, 6.63), tile, 0.07)
    light((-20, -30, 40), (0, 0, 5), 10200, 25)
    light((17, 15, 25), (0, 0, 5), 5600, 17)
    print(
        f"Slots {d['slot_depth']:g} cm deep, {m['core']:.2f} cm of cork left at the axle. "
        f"Wheel radius {m['sweep']:.2f} cm, {m['end_gap']:.2f} cm to each end of the window. "
        f"Water {m['fill']:.2f} cm deep after three pours, {m['water_gap']:.2f} cm below the wheel. "
        f"Side play {m['side_play']:.2f} cm. Axle play in the holes {d['hole'] - d['axle'][0]:.2f} cm. "
        f"Roof {m['rise']:.2f} cm high from two {d['roof'][0]:g} cm slopes."
    )
