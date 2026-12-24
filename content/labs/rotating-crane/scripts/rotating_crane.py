"""Build the rotating cardboard crane and verify the three landing positions.

Purpose: Model a rotating arm with a folded cab, a freely hanging foam cube and a movable landing tray.
    Also measure the optional tower stacked from a card base, a toilet roll, a card top and a bottle-cap hub.
Scope: Read centimetres from the studio geometry. Check the holes, compare the square openings with the circular
    suspension path and check room for a slow vertical descent at the middle mark. Assume the load hangs straight,
    the arm is rigid and the adult holds the tower still. The scene does not simulate inertia or material strength.
    The roll tower is checked for the narrowest and widest roll and hidden from the opening render.
Usage: Run make model rotating-crane or make lab rotating-crane from the repository root.
Outputs: Add the crane at rest beside the landing line, the tabletop and lighting to the lab and chapter illustration scene.
    Report the roll tower's deck height, clearances and the centring play of a can lid used as its top.
Failure: Raise ValueError when a hole, the sweep or an intended landing position does not fit.
    Raise ValueError when the roll tower moves the measuring edge, crowds a part or leaves too little room.
Used by: tools/studio.py during model preparation and illustration of the rotating crane card.
"""

from math import atan2, cos, hypot, isclose, pi, sin, sqrt

import bpy
from geometry import check_length, mesh_bounds, smooth_cylinder
from mathutils import Matrix
from studio import box, dimensions, light, material

#: Smallest card rim round the widest roll on the top plate, so its tape has card to grip.
MIN_PLATE_RIM = 0.5
#: Smallest height under the cap's top face for the opened split-pin legs.
MIN_LEG_ROOM = 0.3
#: Smallest gap between the raised cube and the landing box rim on the shorter roll tower.
MIN_RIM_GAP = 0.25
#: String held above the arm and kept for tape at the cube, matching the card route's allowance.
LINE_SPARE = 4
#: Assumed vertical slack of a split pin closed by hand, used only to report how far the arm can tip.
PIN_SLACK = 0.1
#: Angle from the landing line at which the crane waits before the test.
START = -40 * pi / 180


def _panel(name, left, right, half, z, thickness, hole_x, radius, finish):
    """Build a flat rectangular piece with a full-depth circular hole."""
    angles = sorted(
        {2 * pi * i / 64 - pi for i in range(64)} | {atan2(y, x - hole_x) for y in (-half, half) for x in (left, right)}
    )
    count = len(angles)
    points = []
    for side in (-1, 1):
        for outside in (False, True):
            for angle in angles:
                ux, uy = cos(angle), sin(angle)
                x_edge = right - hole_x if ux > 0 else hole_x - left
                edge = min(x_edge / max(abs(ux), 1e-8), half / max(abs(uy), 1e-8))
                r = edge if outside else radius
                points.append((hole_x + ux * r, uy * r, z + side * thickness / 2))
    faces = []
    for i in range(count):
        j = (i + 1) % count
        faces.extend(
            [
                (i, j, count + j, count + i),
                (2 * count + j, 2 * count + i, 3 * count + i, 3 * count + j),
                (j, i, 2 * count + i, 2 * count + j),
                (count + i, count + j, 3 * count + j, 3 * count + i),
            ]
        )
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(finish)


def _check_fit(d):
    """Distinguish the reachable opening from the nearer and farther positions."""
    reach = d["reach"]
    tower = d["tower"]
    arm_start = -d["pivot_from_end"]
    arm_end = arm_start + d["arm_length"]
    arm_half_width = d["arm_width"] / 2
    pin_play = d["pivot_hole_radius"] - d["pivot_radius"]
    line_play = d["line_hole_radius"] - d["line_radius"]
    if min(pin_play, line_play) <= 0 or min(-arm_start, arm_half_width) <= d["pivot_hole_radius"]:
        raise ValueError("Both holes need a little play and enough cardboard around the edges")
    if min(arm_end - reach, arm_half_width) <= d["line_hole_radius"]:
        raise ValueError("The cord hole must sit inside the arm")
    cab_start = d["cab_start"]
    cab_end = cab_start + d["cab_length"]
    # Leave room to work the split pin and grip the string with the cab fitted.
    pin_gap = cab_start - 0.36
    cord_gap = reach - cab_end - d["line_hole_radius"]
    tape_room = arm_half_width - d["cab_width"] / 2
    if pin_gap < 1 or cord_gap < 2 or tape_room < 0.8:
        raise ValueError("Keep the cab off the pin and cord and leave both feet room for tape")
    half = d["box_inside"] / 2
    cube_radius = d["cube"] / sqrt(2)
    # A slightly wider box is easier to find, but the cube must still miss it at the outer marks.
    wide = d["box_inside_max"] / 2
    near, _, far = d["targets"]
    if near + wide >= d["reach"] or far - wide <= d["reach"] or near - wide - d["board"] <= tower / 2:
        raise ValueError("The widest box must still miss the cube at the outer marks and clear the tower")
    print(
        f"Widest box {d['box_inside_max']:g} cm: the cube overlaps its opening by at most "
        f"{near + wide - reach + d['cube'] / 2:.2f} cm at the outer marks and it clears the tower by "
        f"{near - wide - d['board'] - tower / 2:.2f} cm."
    )
    if half <= cube_radius:
        raise ValueError("The cube must fit into the centred opening even after turning")
    tower_clearance = reach - cube_radius - tower / sqrt(2)
    bottom = tower - d["hanging_line"] - d["cube"]
    rim_clearance = bottom - d["box_height"]
    descent = bottom - d["board"] - d["marker_height"]
    if min(tower_clearance, rim_clearance) <= 0 or d["line_length"] <= d["hanging_line"] + descent + d["board"] + 4:
        raise ValueError("Give the cube room to sweep and enough string to land")
    middle = d["targets"][1]
    if not near - half - d["board"] > tower / 2:
        raise ValueError("The landing box hits the tower")
    inner_gap = reach - hypot(near + half, half)
    outer_gap = far - half - reach
    if not (inner_gap > 0 and outer_gap > 0 and middle == reach):
        raise ValueError("Place one opening over the reach and the other two clear of the circle")
    print(
        f"Reach {reach:g} cm; gaps from the suspension circle: near opening {inner_gap:.2f} cm, "
        f"far opening {outer_gap:.2f} cm. Centre cube fit: aligned {half - d['cube'] / 2:.2f} cm, "
        f"diagonal {half - cube_radius:.2f} cm per side."
    )
    print(
        f"Clearances: sweep to tower {tower_clearance:.2f} cm, raised load above rim {rim_clearance:.2f} cm. "
        f"Descent to box floor {descent:.2f} cm. Radial play: pin {pin_play:.2f} cm, cord {line_play:.2f} cm."
    )
    print(f"Cab clearances: pin {pin_gap:.2f} cm, cord {cord_gap:.2f} cm, tape {tape_room:.2f} cm per side.")


def _check_roll_footprint(d: dict) -> None:
    """Keep the card's distances valid and every roll-tower part where it can be taped.

    Args:
        d: Lab dimensions in centimetres.

    Raises:
        ValueError: If the base edge moves from the box wall, the near box hits the base,
            the top plate leaves too little rim or the base tape runs off the base.

    Examples:
        >>> _check_roll_footprint(dimensions())  # doctest: +SKIP
    """
    half = d["box_inside"] / 2
    widest = max(d["roll_diameters"])
    _, tape_length, tape_rise = d["roll_tape"]
    if not isclose(d["base"], d["tower"], abs_tol=1e-6):
        raise ValueError("The base must match the box so that 4, 8 and 12 cm from its edge stay 10, 14 and 18 cm")
    if not d["targets"][0] - half - d["board"] > d["base"] / 2:
        raise ValueError("The near landing box hits the roll tower's base")
    if (d["top_plate"] - widest) / 2 < MIN_PLATE_RIM:
        raise ValueError("The top plate must overlap the widest roll with card to spare for tape")
    if (d["base"] - widest) / 2 < tape_length or tape_rise >= d["roll_length"]:
        raise ValueError("Each tape strip must lie on the base and rise a little way up the roll")


def _check_cap_hub(d: dict) -> float:
    """Check that the card route's split pin holds the arm on the cap with room for its legs.

    Args:
        d: Lab dimensions in centimetres.

    Returns:
        Radial play of the pin in its hole in centimetres.

    Raises:
        ValueError: If the pin must pass more material than on the box lid, the legs have no room
            inside the cap, the cap overhangs the top plate or the pin play exceeds the cube's margin.

    Examples:
        >>> round(_check_cap_hub(dimensions()), 2)  # doctest: +SKIP
        0.05
    """
    play = d["pivot_hole_radius"] - d["pivot_radius"]
    margin = d["box_inside"] / 2 - d["cube"] / sqrt(2)
    if d["board"] + d["cap_wall"] > 2 * d["board"]:
        raise ValueError("The split pin must pass no more than the arm and the box lid did")
    if d["cap_height"] - d["cap_wall"] < MIN_LEG_ROOM:
        raise ValueError("Leave room inside the cap to open the split-pin legs")
    if d["cap_diameter"] >= d["top_plate"] or play >= margin:
        raise ValueError("The cap must sit on the plate and the pin must hold the reach within the cube's margin")
    return play


def _roll_tower(d: dict, diameter: float, finishes: tuple) -> dict:
    """Stack the base, roll, top plate and cap for one roll width and hide them from the render.

    Args:
        d: Lab dimensions in centimetres.
        diameter: Outer diameter of the roll.
        finishes: Materials for the card, the roll and the cap.

    Returns:
        The base, roll, plate and cap objects by name.

    Examples:
        >>> parts = _roll_tower(dimensions(), 4, (card, roll, cap))  # doctest: +SKIP
    """
    card, roll, cap = finishes
    board, length, plate = d["board"], d["roll_length"], d["top_plate"]
    top = board + length
    parts = {
        "base": box("Roll tower base", (0, 0, board / 2), (d["base"], d["base"], board), card, 0),
        "roll": smooth_cylinder("Toilet roll", (0, 0, board + length / 2), diameter / 2, length, roll, sides=64),
        "plate": box("Roll tower top", (0, 0, top + board / 2), (plate, plate, board), card, 0),
        "cap": smooth_cylinder(
            "Bottle-cap hub",
            (0, 0, top + board + d["cap_height"] / 2),
            d["cap_diameter"] / 2,
            d["cap_height"],
            cap,
            sides=48,
        ),
    }
    for part in parts.values():
        part.hide_render = True
        part.hide_set(True)
    return parts


def _check_roll_tower(d: dict, parts: dict) -> tuple[float, float, float]:
    """Measure the deck under the arm and the cube's room on one roll tower.

    Args:
        d: Lab dimensions in centimetres.
        parts: The roll tower parts by name.

    Returns:
        Deck height, raised cube gap above the box rim and descent to the box floor, all in centimetres.

    Raises:
        ValueError: If the stack misses its height, the base floats, the raised cube meets the rim
            or the string is too short to land.

    Examples:
        >>> _check_roll_tower(dimensions(), parts)  # doctest: +SKIP
        (11.72, 0.72, 3.42)
    """
    deck = mesh_bounds(parts["cap"])[2][1]
    check_length("Roll tower deck", deck, 2 * d["board"] + d["roll_length"] + d["cap_height"])
    if not isclose(mesh_bounds(parts["base"])[2][0], 0, abs_tol=1e-5):
        raise ValueError("The roll tower's base must rest on the table")
    bottom = deck - d["hanging_line"] - d["cube"]
    rim_gap = bottom - d["box_height"]
    descent = bottom - d["board"] - d["marker_height"]
    if rim_gap < MIN_RIM_GAP or d["line_length"] <= d["hanging_line"] + descent + d["board"] + LINE_SPARE:
        raise ValueError("Raise the cube above the rim and keep enough string to land on the roll tower")
    return deck, rim_gap, descent


def _check_roll_crane(d: dict, finishes: tuple) -> None:
    """Check the optional roll tower for the narrowest and widest roll with the same arm and marks.

    Args:
        d: Lab dimensions in centimetres.
        finishes: Materials for the card, the roll and the cap.

    Raises:
        ValueError: If any roll-tower check fails.

    Examples:
        >>> _check_roll_crane(dimensions(), (card, roll, cap))  # doctest: +SKIP
    """
    _check_roll_footprint(d)
    play = _check_cap_hub(d)
    cube_reach = d["reach"] - d["cube"] / sqrt(2)
    plate_corner = d["top_plate"] / sqrt(2)
    base_corner = d["base"] / sqrt(2)
    if cube_reach <= max(plate_corner, base_corner):
        raise ValueError("The swinging cube must clear the roll tower's corners")
    for diameter in d["roll_diameters"]:
        deck, rim_gap, descent = _check_roll_tower(d, _roll_tower(d, diameter, finishes))
        print(
            f"Roll tower, {diameter} cm roll: deck {deck:.2f} cm, raised cube {rim_gap:.2f} cm above the rim, "
            f"descent {descent:.2f} cm, top plate rim {(d['top_plate'] - diameter) / 2:.2f} cm."
        )
    widest, narrowest = max(d["roll_diameters"]), min(d["roll_diameters"])
    margin = d["box_inside"] / 2 - d["cube"] / sqrt(2)
    print(
        f"Roll tower sweep: cube to plate corner {cube_reach - plate_corner:.2f} cm, to base corner "
        f"{cube_reach - base_corner:.2f} cm. Pin play {play:.2f} cm; cap leg room {d['cap_height'] - d['cap_wall']:.2f} cm."
    )
    print(
        f"Can lid as the top: rim play {(d['lid_inside'] - widest) / 2:.2f} to {(d['lid_inside'] - narrowest) / 2:.2f} cm "
        f"against the {margin:.2f} cm diagonal cube margin."
    )
    # The arm tips about the edge it rests on, so a loose pin lowers the cord hole by slack × reach / seat radius.
    cap_drop = PIN_SLACK * d["reach"] / (d["cap_diameter"] / 2)
    lid_drop = PIN_SLACK * d["reach"] / (d["tower"] / 2)
    print(
        f"Arm tilt with {PIN_SLACK:g} cm of pin slack: cord hole drops {cap_drop:.2f} cm on the cap "
        f"and {lid_drop:.2f} cm on the box lid."
    )


def assemble() -> None:
    """Turn the arm aside and rest the cube on the table, so the picture does not give away the landing mark."""
    d = dimensions()
    _check_fit(d)
    tower, board, reach = d["tower"], d["board"], d["reach"]
    kraft = material("Reused kraft packaging", (0.62, 0.39, 0.22), (15, 15, 27), 0.017)
    uncoated = material("Cardboard landing box", (0.64, 0.40, 0.20), (12, 14, 30), 0.020)
    arm_finish = material("Amber arm", (0.92, 0.48, 0.046), (12, 15, 32), 0.015)
    foam = material("Coral foam cube", (0.81, 0.055, 0.033), (21, 21, 21), 0.035)
    tape = material("Teal tape markers", (0.05, 0.41, 0.33), (17, 18, 19), 0.006)
    line_finish = material("Cream cord", (0.91, 0.83, 0.62), (27, 27, 16), 0.008)
    brass = material("Split pin", (0.48, 0.29, 0.092), (30, 30, 30), 0.004, 0.35)
    wall_height = tower - board
    offset = (tower - board) / 2
    for side in (-1, 1):
        box("Tower side", (side * offset, 0, wall_height / 2), (board, tower, wall_height), kraft, 0.04)
        box("Tower end", (0, side * offset, wall_height / 2), (tower - 2 * board, board, wall_height), kraft, 0.04)
    _panel("Drilled lid", -tower / 2, tower / 2, tower / 2, tower - board / 2, board, 0, d["pivot_hole_radius"], kraft)
    fixed = set(bpy.context.scene.objects)
    left = -d["pivot_from_end"]
    right = left + d["arm_length"]
    arm_z = tower + board / 2
    join = reach / 2
    _panel("Pivot half of arm", left, join, d["arm_width"] / 2, arm_z, board, 0, d["pivot_hole_radius"], arm_finish)
    _panel("Line half of arm", join, right, d["arm_width"] / 2, arm_z, board, reach, d["line_hole_radius"], arm_finish)
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.36, depth=0.12, location=(0, 0, tower + board + 0.06))
    bpy.context.object.name = "Split pin head"
    bpy.context.object.data.materials.append(brass)
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=32, radius=d["pivot_radius"], depth=2 * board + 0.2, location=(0, 0, tower - 0.1)
    )
    bpy.context.object.name = "Pivot shaft"
    bpy.context.object.data.materials.append(brass)
    deck = tower + board
    length, width, height, thickness = (d[key] for key in ("cab_length", "cab_width", "cab_height", "cab_board"))
    cab_x = d["cab_start"] + length / 2
    cab_card = material("Light kraft card", (0.76, 0.54, 0.31), (15, 16, 24), 0.01)
    window = material("Blue marker windows", (0.06, 0.21, 0.28), (12, 14, 14), 0.003)
    box("Folded cab roof", (cab_x, 0, deck + height - thickness / 2), (length, width, thickness), cab_card, 0.023)
    for side in (-1, 1):
        wall_y = side * (width - thickness) / 2
        wall_height = height - thickness
        box("Cab side", (cab_x, wall_y, deck + wall_height / 2), (length, thickness, wall_height), cab_card, 0.019)
        box("Window ink", (cab_x + 0.27, side * width / 2, deck + height * 0.64), (1.65, 0.012, 1.05), window, 0.005)
        box("Tape at cab foot", (cab_x, side * width / 2, deck + 0.014), (length - 0.3, 0.65, 0.028), tape, 0.006)

    top = d["cube"]
    box("Foam load", (reach, 0, top - d["cube"] / 2), (d["cube"],) * 3, foam, 0.15)
    box("Line attachment tape", (reach, 0, top + 0.02), (1.25, 1.65, 0.04), tape, 0.018)

    curve = bpy.data.curves.new("Lift line and grip", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = d["line_radius"]
    curve.bevel_resolution = 4
    curve.use_fill_caps = True
    spline = curve.splines.new("BEZIER")
    # The slack lies on the arm towards the cab and ends in the tape that keeps it from slipping through.
    lie = deck + d["line_radius"]
    path = [
        (reach, 0, top),
        (reach, 0, tower),
        (reach - 0.3, 0.1, lie + 0.25),
        (reach - 1.6, 0.9, lie),
        (reach - 4.2, -0.8, lie),
        (reach - 6.6, 0.7, lie),
        (reach - 8, 0.2, lie),
    ]
    spline.bezier_points.add(len(path) - 1)
    for point, position in zip(spline.bezier_points, path):
        point.co = position
        point.handle_left_type = "AUTO"
        point.handle_right_type = "AUTO"
    line = bpy.data.objects.new("Suspension cord", curve)
    bpy.context.collection.objects.link(line)
    line.data.materials.append(line_finish)
    box("Tape flag", (reach - 8, 0.2, lie), (0.9, 1.2, 0.1), tape, 0.02)
    turn = Matrix.Rotation(START, 4, "Z")
    bpy.context.view_layer.update()
    for part in set(bpy.context.scene.objects) - fixed:
        part.matrix_world = turn @ part.matrix_world

    inner, h = d["box_inside"], d["box_height"]
    outer = inner + 2 * board
    offset = (inner + board) / 2
    place = d["targets"][0]
    box("Landing tray floor", (place, 0, board / 2 + d["marker_height"]), (outer, outer, board), uncoated, 0.02)
    for side in (-1, 1):
        box("Tray end", (place + side * offset, 0, (h + board) / 2), (board, outer, h - board), uncoated, 0.025)
        box("Tray side", (place, side * offset, (h + board) / 2), (inner, board, h - board), uncoated, 0.025)
    mark_start = tower / 2
    mark_end = d["targets"][-1] + 1
    box(
        "Removable target line", ((mark_start + mark_end) / 2, 0, 0.015), (mark_end - mark_start, 0.9, 0.03), tape, 0.01
    )
    for side, across in ((-1, -3), (1, 2.5)):
        box("Tower tape foot", (across, side * (tower / 2 + 0.7), 0.02), (1.8, 1.4, 0.04), tape, 0.01)
        box("Tower tape", (across, side * (tower / 2 + 0.02), 0.8), (1.8, 0.04, 1.6), tape, 0.01)
    for x in d["targets"]:
        box("Position mark", (x, 0, 0.03), (0.16, 1.35, 0.04), line_finish, 0.008)
    surface = material("Pale clay tabletop", (0.62, 0.60, 0.55), (12, 12, 12), 0.008)
    box("Table", (0, 0, -1), (250, 250, 2), surface, 0.18)
    # The optional roll tower replaces the box under the same arm, so it stays out of the opening render.
    roll = material("Grey toilet-roll card", (0.58, 0.50, 0.40), (18, 18, 18), 0.012)
    cap = material("White bottle cap", (0.85, 0.85, 0.82), (20, 20, 20), 0.004, 0.4)
    _check_roll_crane(d, (kraft, roll, cap))
    light((-20, -19, 34), (5, 0, 4), 13000, 21)
    light((25, 0, 27), (5, 0, 5), 5000, 22)
