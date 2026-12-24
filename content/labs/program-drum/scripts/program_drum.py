"""Build the program drum box and check that each program lifts the two straw levers in order.

Purpose: Check the box frame, the drum on its skewer, the straw bumps, both straw levers, the chest plate notches
    and the order in which the three printed programs lift lever A and lever B.
Scope: Work in centimetres from the prepared geometry. The drum turns so its top moves away from the child. Each
    straw lever pivots in a hole in the back wall and rests on the drum by its own weight. The sweep finds the
    lowest straw angle that clears every point of the rotated drum and bumps, for the nominal roll and for the
    thinnest and thickest roll in the allowed range. It does not simulate friction, tape stiffness, bending of
    the straw or the play of hand-made holes beyond the stated hole sizes.
Usage: Run make model program-drum or make render program-drum from the project root.
Outputs: Print the lever rise, the clearances and the order for each program, then leave a fourth
    program, which the card never tests, in its first lift in the shared Blender studio.
Failure: Reject a lever that leaves its notch, touches the roof, stays up between rows or rises too little, a
    bump that reaches the other lever or a wall, a wrong order and a footprint that would tip.
Used by: The studio for the program drum card and the chapter preview.
"""

from math import acos, atan2, cos, hypot, pi, radians, sin, sqrt

import bpy
from geometry import beveled_cylinder, check_length, mesh_bounds
from playroom import kitchen_table
from studio import box, dimensions, light, material

SIDES = {"A": -1, "B": 1}
# The outline of a cut paper hand, wrist first, in thirteenths of a centimetre with height counted downwards.
PAPER_HAND = [
    *((-7, 0), (-13, -14), (-17, -24), (-15, -29), (-10, -30), (-7, -25), (-7, -34), (-5, -38), (0, -39)),
    *((4, -36), (9, -36), (12, -31), (15, -27), (15, -20), (8, 0)),
]


def _row_angle(d, row):
    """Return the angle of a row centre behind the drum top at the start, in radians.

    It is negative, in front.
    """
    return -radians(d["first_row"] + 90 * (row - 1))


def _profile(d, radius, rows):
    """Sample the drum circle and the straw bumps of one track as (y, z) points around the axle."""
    points = [(radius * sin(2 * pi * i / 360), radius * cos(2 * pi * i / 360)) for i in range(360)]
    r = d["bump_diameter"] / 2
    for row in rows:
        a = _row_angle(d, row)
        cy, cz = (radius + r) * sin(a), (radius + r) * cos(a)
        points += [(cy + r * sin(2 * pi * i / 72), cz + r * cos(2 * pi * i / 72)) for i in range(72)]
    return points


def _pivot(d):
    """Return the pivot point of both levers inside the back wall."""
    return d["box"][1] / 2 - d["wall"] / 2, d["pivot_height"]


def _elevation(d, points, turn):
    """Return the lowest straw elevation, in radians, whose underside clears every rotated point."""
    yp, zp = _pivot(d)
    r = d["straw_diameter"] / 2
    best = -pi / 2
    for y, z in points:
        y1 = y * cos(turn) - z * sin(turn)
        z1 = y * sin(turn) + z * cos(turn) + d["axle_height"]
        u, dz = yp - y1, z1 - zp
        best = max(best, acos(-r / hypot(u, dz)) - atan2(u, dz))
    return best


def _height(d, elevation, y):
    """Return the height of the straw axis above the table at position y."""
    yp, zp = _pivot(d)
    return zp + (yp - y) * sin(elevation) / cos(elevation)


def _tip(d, elevation):
    """Return the height of the straw tip in front of the box."""
    return d["pivot_height"] + (d["straw_length"] - d["straw_behind"]) * sin(elevation)


def _sweep(d, radius, rows):
    """Turn the drum once in half-degree steps and return the straw elevations."""
    points = _profile(d, radius, rows)
    return [_elevation(d, points, -radians(i / 2)) for i in range(720)]


def _check_track(d, radius):
    """Check rest, rise, roof, notch and the drop between neighbouring rows for one roll size."""
    rest = _sweep(d, radius, [])[0]
    full = _sweep(d, radius, [1, 2, 3, 4])
    top = max(full)
    rise = _tip(d, top) - _tip(d, rest)
    if rise < d["min_tip_rise"]:
        raise ValueError(f"Roll {2 * radius:g} cm: the hand rises only {rise:.2f} cm")
    # Between two neighbouring rows the hand must fall back most of the way, so the child sees two lifts.
    between = max(_tip(d, full[(row * 180 + 180) % 720]) - _tip(d, rest) for row in range(4))
    if between > d["rest_share"] * rise:
        raise ValueError(f"Roll {2 * radius:g} cm: the hand stays {between:.2f} cm up between rows")
    front = -d["box"][1] / 2
    low, high = _height(d, rest, front), _height(d, top, front)
    r = d["straw_diameter"] / 2
    if low - r < d["plate_bottom"] or high + r > d["plate_bottom"] + d["notch"][1]:
        raise ValueError(f"Roll {2 * radius:g} cm: the straw spans {low - r:.2f}–{high + r:.2f} cm, outside its notch")
    # The lifted straw slopes up towards the child, so it comes closest to the roof at the front edge.
    roof = d["box"][2] - d["wall"] - (high + r / cos(top))
    if roof < d["roof_gap"]:
        raise ValueError(f"Roll {2 * radius:g} cm: the straw touches the roof")
    print(
        f"Roll {2 * radius:g} cm: hand rises {rise:.2f} cm, straw in notch {low - r:.2f}–{high + r:.2f} cm, "
        f"{roof:.2f} cm under the roof, {between:.2f} cm up between rows"
    )


def _order(d, radius, program):
    """Return the lift order of one program, joining levers that rise together."""
    starts = []
    rest = _sweep(d, radius, [])[0]
    for lever in SIDES:
        rows = [row for name, row in program if name == lever]
        tips = [_tip(d, e) - _tip(d, rest) for e in _sweep(d, radius, rows)]
        high = max(tips) / 2
        starts += [(i, lever) for i in range(1, 720) if tips[i] > high >= tips[i - 1]]
    starts.sort()
    order = []
    for i, lever in starts:
        if order and i - order[-1][0] <= 6:
            order[-1] = (order[-1][0], order[-1][1] + lever)
        else:
            order.append((i, lever))
    return " ".join(name for _, name in order)


def _check_frame(d):
    """Check the axle, the drum ends, the bump tracks and the clearance of the bumps from the walls."""
    width, depth, _ = d["box"]
    wall, r = d["wall"], d["roll_diameter"] / 2
    if d["axle_hole"] <= d["skewer_diameter"] or d["pivot_hole"] <= d["straw_diameter"]:
        raise ValueError("Holes need running clearance")
    end_gap = width / 2 - wall - d["roll_length"] / 2 - d["disc_thickness"]
    reach = max(d["roll_range"]) / 2 + d["bump_diameter"]
    floor = d["axle_height"] - reach - wall
    back = depth / 2 - wall - reach
    play = (d["notch"][0] - d["straw_diameter"]) / 2
    track_gap = 2 * d["track_offset"] - d["bump_length"] - d["straw_diameter"] - 2 * play
    if min(end_gap, floor, back, track_gap) <= 0.5:
        raise ValueError("The drum, bumps and tracks need at least 0.5 cm of clearance")
    if d["knob_side"] / sqrt(2) >= d["axle_height"]:
        raise ValueError("The corners of the square knob must clear the table")
    if d["roll_length"] / 2 < d["track_offset"] + d["bump_length"] / 2:
        raise ValueError("Both tracks must sit on the roll")
    print(
        f"Drum ends {end_gap:.2f} cm from the sides, bumps {floor:.2f} cm above the floor and "
        f"{back:.2f} cm from the back, {track_gap:.2f} cm between a bump and the other lever, r = {r:g} cm"
    )


def _check_balance(d):
    """Check that the estimated centre of mass lies well inside the footprint of the box."""
    width, depth, height = d["box"]
    # Grams, estimated from 0.06 g/cm² corrugated board, 0.03 g/cm² card and typical part masses.
    parts = [
        (0.06 * (width * depth * 2 + 2 * depth * height + width * height), 0, 0.5),
        (0.03 * d["plate"][0] * d["plate"][1], 0, -depth / 2),
        (7, 0, 0),
        (0.03 * d["knob_side"] ** 2, width / 2 + d["knob_gap"], 0),
        (2, d["skewer_length"] / 2 - width / 2 - d["skewer_left"], 0),
        (1.2, -d["track_offset"], -3),
        (1.2, d["track_offset"], -3),
    ]
    mass = sum(m for m, _, _ in parts)
    x = sum(m * px for m, px, _ in parts) / mass
    y = sum(m * py for m, _, py in parts) / mass
    if abs(x) > width / 2 - 2 or abs(y) > depth / 2 - 2:
        raise ValueError("The box would tip; move the parts towards its centre")
    print(f"Estimated {mass:.0f} g, centre of mass {x:.2f} cm across and {y:.2f} cm deep from the box centre")


def _ball_rest(d, width, ball):
    """Return the height of a paper ball's centre above the cup floor and whether the floor, wall or rim holds it."""
    rim, depth, taper = width / 2, d["cup_depth"], d["cup_taper"]
    floor, radius = rim - taper, ball / 2
    slant = hypot(taper, depth)
    # The ball touches the sloping wall at radius * depth / slant from the axis; beyond the rim it sits on the rim.
    if radius * depth / slant > rim:
        return depth + sqrt(radius**2 - rim**2), "rim"
    wall = (radius * slant - depth * floor) / taper
    return (wall, "wall") if wall > radius else (radius, "floor")


def _tray_order(program):
    """Read the egg-box rows from 1 to 4 and join the arms whose balls share a row."""
    rows: dict[int, str] = {}
    for lever, row in program:
        rows[row] = rows.get(row, "") + lever
    return " ".join("".join(sorted(rows[row])) for row in sorted(rows))


def _check_tray(d):
    """Check that the egg-box program reads in the drum's order and that the printed circle sizes the balls."""
    columns, rows = d["tray_cells"]
    if columns != len(SIDES):
        raise ValueError("The egg box needs one column for each arm")
    for program, expected in zip(d["programs"], d["expected"]):
        if max(row for _, row in program) >= rows:
            raise ValueError(f"Program {program} needs the last row of the egg box, which parks spare balls")
        if _tray_order(program) != expected:
            raise ValueError(f"The egg box reads {_tray_order(program)} for {program}, the drum lifts {expected}")
    if d["balls"] - min(len(program) for program in d["programs"]) > columns:
        raise ValueError("The parking row cannot hold the spare balls")
    if not min(d["ball_range"]) <= d["ball_gauge"] <= max(d["ball_range"]):
        raise ValueError(f"The {d['ball_gauge']:g} cm circle must lie inside the ball range {d['ball_range']}")
    room = d["axle_height"] - max(d["roll_range"]) / 2 - d["wall"]
    print(
        f"Egg box reads {', '.join(map(_tray_order, d['programs']))} row by row with {d['ball_gauge']:g} cm balls; "
        f"a cup on the drum would stand {d['cup_depth']:g} cm out with {room:.2f} cm below the roll"
    )


def _tray(d, width, ball, x0, finishes):
    """Place one egg box with two balls in one row and a parked ball, and return its parts, ball rise and gap."""
    pulp, paper = finishes
    rows = d["tray_cells"][1]
    pitch, depth = width + d["cup_gap"], d["cup_depth"]
    rest, _ = _ball_rest(d, width, ball)
    cups: dict[tuple[str, int], bpy.types.Object] = {}
    balls: list[bpy.types.Object] = []
    for row in range(1, rows + 1):
        for lever, side in SIDES.items():
            centre = (x0 + side * pitch / 2, ((rows + 1) / 2 - row) * pitch)
            bpy.ops.mesh.primitive_cone_add(
                vertices=48,
                radius1=width / 2 - d["cup_taper"],
                radius2=width / 2,
                depth=depth,
                location=(*centre, depth / 2),
            )
            cups[lever, row] = bpy.context.object
            cups[lever, row].data.materials.append(pulp)
    # The program with two balls in one row gives the smallest gap between neighbouring balls.
    pair = next(program for program in d["programs"] if len({row for _, row in program}) < len(program))
    for lever, row in [*pair, ("A", rows)]:
        x, y, _ = cups[lever, row].location
        bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=ball / 2, location=(x, y, rest))
        balls.append(bpy.context.object)
        balls[-1].data.materials.append(paper)
    parts = [*cups.values(), *balls]
    lever, row = pair[0]
    rise = mesh_bounds(balls[0])[2][1] - mesh_bounds(cups[lever, row])[2][1]
    gap = mesh_bounds(balls[1])[0][0] - mesh_bounds(balls[0])[0][1]
    return parts, rise, gap


def _trays(d, finishes):
    """Measure the egg box for the narrowest and widest cups and the smallest and largest balls, then hide it."""
    for i, (width, ball) in enumerate((w, b) for w in d["cup_widths"] for b in d["ball_range"]):
        parts, rise, gap = _tray(d, width, ball, d["tray_offset"] + 15 * i, finishes)
        if rise < d["min_ball_show"] or gap < 0:
            raise ValueError(f"Cups {width:g} cm, ball {ball:g} cm: rises {rise:.2f} cm, {gap:.2f} cm between balls")
        print(
            f"Cups {width:g} cm, ball {ball:g} cm: held by the {_ball_rest(d, width, ball)[1]}, "
            f"{rise:.2f} cm above the rim, {gap:.2f} cm between neighbouring balls"
        )
        for part in parts:
            part.hide_render = True
            part.hide_set(True)


def _frame(d, board):
    """Place the open box with its back, floor, roof and both sides."""
    width, depth, height = d["box"]
    wall = d["wall"]
    box("Floor", (0, 0, wall / 2), (width, depth, wall), board, 0.05)
    box("Roof", (0, 0, height - wall / 2), (width, depth, wall), board, 0.05)
    box("Back", (0, depth / 2 - wall / 2, height / 2), (width, wall, height), board, 0.05)
    for side in (-1, 1):
        box("Side", (side * (width / 2 - wall / 2), 0, height / 2), (wall, depth, height), board, 0.05)


def _plate(d, card, ink):
    """Tape the chest plate to the front of the roof with two notches for the levers and a face above the box."""
    _, depth, height = d["box"]
    plate_w, plate_h = d["plate"]
    y, bottom = -depth / 2 - d["card"] / 2, d["plate_bottom"]
    notch_w, notch_h = d["notch"]
    top = bottom + notch_h
    box("Chest plate", (0, y, (top + bottom + plate_h) / 2), (plate_w, d["card"], bottom + plate_h - top), card, 0)
    edges = [-plate_w / 2, -d["track_offset"] - notch_w / 2, -d["track_offset"] + notch_w / 2]
    edges += [-e for e in reversed(edges)]
    for left, right in zip(edges[::2], edges[1::2]):
        box("Chest plate", ((left + right) / 2, y, (bottom + top) / 2), (right - left, d["card"], notch_h), card, 0)
    face = height + (bottom + plate_h - height) / 2
    for side in (-1, 1):
        box("Eye", (side * 2.2, y - 0.04, face + 0.6), (1.2, 0.03, 1.2), ink, 0.3)
    box("Mouth", (0, y - 0.04, face - 1.2), (4, 0.03, 0.4), ink, 0.1)


def _drum(d, turn, program, finishes):
    """Add the skewer, roll, end discs, program sheet, straw bumps and knob turned by the given angle."""
    width = d["box"][0]
    z, r = d["axle_height"], d["roll_diameter"] / 2
    wood, paper, card, straw, ink = finishes
    left = -width / 2 - d["skewer_left"]
    beveled_cylinder(
        "Skewer",
        (left + d["skewer_length"] / 2, 0, z),
        d["skewer_diameter"] / 2,
        d["skewer_length"],
        wood,
        horizontal=True,
    )
    sheet = beveled_cylinder("Program sheet", (0, 0, z), r, d["roll_length"], paper, horizontal=True)
    (_, _), (y0, y1), _ = mesh_bounds(sheet)
    check_length("Roll diameter", round(y1 - y0, 2), d["roll_diameter"])
    for side in (-1, 1):
        x = side * (d["roll_length"] + d["disc_thickness"]) / 2
        beveled_cylinder("End disc", (x, 0, z), r, d["disc_thickness"], card, horizontal=True)
    for k in range(4):
        b = radians(90 * k) - turn
        line = box("Fold", (0, r * sin(b), z + r * cos(b)), (d["roll_length"], 0.06, 0.02), ink, 0)
        line.rotation_euler.x = -b
    beveled_cylinder("Column fold", (0, 0, z), r + 0.01, 0.06, ink, horizontal=True)
    rb = r + d["bump_diameter"] / 2
    for lever, row in program:
        b = _row_angle(d, row) - turn
        centre = (SIDES[lever] * d["track_offset"], rb * sin(b), z + rb * cos(b))
        beveled_cylinder("Straw bump", centre, d["bump_diameter"] / 2, d["bump_length"], straw, horizontal=True)
    x = width / 2 + d["knob_gap"]
    knob = box("Knob", (x, 0, z), (d["card"], d["knob_side"], d["knob_side"]), card, 0)
    knob.rotation_euler.x = -turn
    arrow = box("Knob arrow", (x + 0.04, -sin(turn) * 1.3, z + cos(turn) * 1.3), (0.02, 0.3, 1.8), ink, 0)
    arrow.rotation_euler.x = -turn


def _lever(d, name, elevation, straw, hand, ink):
    """Lay one straw lever through its pivot at the given elevation with a lettered paper hand on its tip."""
    yp, zp = _pivot(d)
    x = SIDES[name] * d["track_offset"]
    along = d["straw_length"] / 2 - d["straw_behind"]
    centre = (x, yp - along * cos(elevation), zp + along * sin(elevation))
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=32, radius=d["straw_diameter"] / 2, depth=d["straw_length"], location=centre
    )
    tube = bpy.context.object
    tube.name = f"Lever {name}"
    tube.rotation_euler.x = pi / 2 - elevation
    tube.data.materials.append(straw)
    reach = d["straw_length"] - d["straw_behind"]
    tip = (x, yp - reach * cos(elevation), zp + reach * sin(elevation))
    outline = [(px / 13, 0, -pz / 13) for px, pz in PAPER_HAND]
    mesh = bpy.data.meshes.new(f"Hand {name}")
    mesh.from_pydata(outline, [], [tuple(range(len(outline)))])
    palm = bpy.data.objects.new(f"Hand {name}", mesh)
    bpy.context.collection.objects.link(palm)
    palm.location = (tip[0], tip[1] - 0.1, tip[2] - 0.5)
    palm.modifiers.new("Paper", "SOLIDIFY").thickness = d["card"]
    palm.data.materials.append(hand)
    letter = bpy.data.objects.new(f"Letter {name}", bpy.data.curves.new(f"Letter {name}", "FONT"))
    letter.data.body, letter.data.size, letter.data.align_x = name, 1.6, "CENTER"
    letter.data.materials.append(ink)
    bpy.context.collection.objects.link(letter)
    letter.location = (tip[0], tip[1] - 0.2, tip[2] - 0.1)
    letter.rotation_euler.x = pi / 2


def assemble() -> None:
    """Check the frame, every roll size and all three programs, then show a program that the card never tests."""
    d = dimensions()
    _check_frame(d)
    for diameter in sorted({*d["roll_range"], d["roll_diameter"]}):
        _check_track(d, diameter / 2)
        for program, expected in zip(d["programs"], d["expected"]):
            found = _order(d, diameter / 2, program)
            if found != expected:
                raise ValueError(f"Roll {diameter:g} cm, program {program}: order {found}, expected {expected}")
        print(f"Roll {diameter:g} cm: programs lift {', '.join(d['expected'])}")
    _check_balance(d)
    _check_tray(d)

    board = material("Corrugated carton", (0.53, 0.30, 0.15), (16, 16, 26), 0.045)
    card = material("Grey card", (0.78, 0.80, 0.82), (14, 14, 14), 0.01)
    paper = material("Program paper", (0.95, 0.94, 0.88), (14, 14, 14), 0.004)
    wood = material("Bamboo skewer", (0.86, 0.58, 0.24), (15, 15, 2), 0.012)
    straw = material("Green straw", (0.05, 0.55, 0.35), (20, 20, 20), 0.004, 0.3)
    ink = material("Marker ink", (0.04, 0.05, 0.08), (10, 10, 10), 0.001)
    hand = material("Yellow paper hand", (0.98, 0.72, 0.12), (15, 15, 15), 0.01)
    _frame(d, board)
    _plate(d, card, ink)
    turn = -radians(d["render_turn"])
    program = d["render_program"]
    if sorted(program) in [sorted(tested) for tested in d["programs"]]:
        raise ValueError("The opening must not show a tested program")
    _drum(d, turn, program, (wood, paper, card, straw, ink))
    r = d["roll_diameter"] / 2
    for name in SIDES:
        rows = [row for lever, row in program if lever == name]
        _lever(d, name, _elevation(d, _profile(d, r, rows), turn), straw, hand, ink)
    kitchen_table(40, 32, material("Pale blue mat", (0.54, 0.71, 0.75), (8, 8, 8), 0.009))
    light((-30, -45, 45), (0, -3, 7), 26000, 18)
    light((35, -20, 35), (0, -3, 7), 14000, 18)
    pulp = material("Egg box pulp", (0.70, 0.68, 0.62), (12, 12, 12), 0.02)
    _trays(d, (pulp, material("Paper ball", (0.96, 0.96, 0.94), (14, 14, 14), 0.01)))
