"""Build a tabletop hydraulic hand and check how plunger B swings its thumb.

Purpose: Give the lab opening a dimensioned view of two connected oral dispensers, a paper hand on a toothpaste box,
    a hinged thumb and a ball.
Scope: Read centimetres, degrees and millilitres from out/geometry.json. Check the hose, the mount of B, the rail that
    joins plunger and thumb, and the travel from rest through contact and back. The model describes rigid geometry and
    ideal liquid displacement.
Usage: Run make model hydraulic-hand or make render hydraulic-hand from the project root.
Outputs: Populate the shared Blender scene with the hand at rest and log the fit and travel.
Failure: Raise ValueError before export on a short hose, mismatched parts, blocked travel or an unreachable ball.
Used by: The shared Blender studio for model checks and illustrated editions.
"""

from itertools import pairwise
from math import asin, atan, cos, degrees, dist, isclose, pi, radians, sin, tan, tau

import bpy
from basin import molded_basin
from liquids import clear_wall, liquid
from mathutils import Vector
from studio import box, dimensions, light, material


def _barrel(y, z, d, clear):
    """Mesh the wall and open tip as one hollow dispenser."""
    tip = d["tip_end"]
    mouth = tip + d["tip_length"]
    end = mouth + d["barrel_length"]
    inner = d["bore"] / 2
    outer = inner + d["barrel_wall"]
    neck = d["tip_od"] / 2
    rings = [
        (tip, neck),
        (mouth, neck),
        (mouth, outer),
        (end - 0.2, outer),
        (end - 0.2, d["pad_radius"]),
        (end, d["pad_radius"]),
        (end, inner),
        (mouth + 0.15, inner),
        (mouth + 0.15, neck - 0.07),
        (tip, neck - 0.07),
    ]
    n = 48
    vertices = [(x, y + r * cos(i * tau / n), z + r * sin(i * tau / n)) for x, r in rings for i in range(n)]
    faces = []
    for start in range(0, len(vertices), n):
        for i in range(n):
            a, b = start + i, start + (i + 1) % n
            faces.append((a, b, (b + n) % len(vertices), (a + n) % len(vertices)))
    mesh = bpy.data.meshes.new("Hollow dispenser")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(clear)
    for face in mesh.polygons:
        face.use_smooth = abs(face.normal.x) < 0.01
    obj = bpy.data.objects.new("Oral syringe barrel", mesh)
    bpy.context.collection.objects.link(obj)
    return obj, max(v.co.y - y for v in mesh.vertices[6 * n : 7 * n])


def _cylinder(name, x, y, z, length, radius, finish):
    """Place a rounded syringe component on its horizontal axis."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=radius, depth=length, location=(x, y, z))
    obj = bpy.context.object
    obj.name = name
    obj.rotation_euler.y = pi / 2
    obj.data.materials.append(finish)
    for face in obj.data.polygons:
        face.use_smooth = len(face.vertices) == 4
    return obj


def _hose(name, path, radius, finish, *, wall=0):
    """Sweep the hose section along the measured path into both tips."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 4
    curve.use_fill_caps = not wall
    route = curve.splines.new("POLY")
    route.points.add(len(path) - 1)
    for point, position in zip(route.points, path):
        point.co = (*position, 1)
    curve.materials.append(finish)
    shape = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(shape)
    if wall:
        # Keep the tube open around the separately modelled core of water.
        bpy.context.view_layer.update()
        mesh = bpy.data.meshes.new_from_object(shape.evaluated_get(bpy.context.evaluated_depsgraph_get()))
        bpy.data.objects.remove(shape, do_unlink=True)
        shell = bpy.data.objects.new(name, mesh)
        bpy.context.collection.objects.link(shell)
        thickness = shell.modifiers.new("Open tubing wall", "SOLIDIFY")
        thickness.thickness = wall
        thickness.offset = -1


def _card(name, outline, offset, finish):
    """Give a flat paper outline its thickness along the offset."""
    n = len(outline)
    vertices = [*outline, *(tuple(a + b for a, b in zip(point, offset)) for point in outline)]
    faces = [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))]
    faces.extend((i, i + n, (i + 1) % n + n, (i + 1) % n) for i in range(n))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    return obj


def _hand(d, z, finish, joint):
    """Lay the paper hand on the box and fold its four fingers down over the end."""
    length, depth, high = d["box"]
    end, near, top = d["box_end"] + length, d["lever"], z + high
    sheet, longest = d["card_thickness"], max(d["finger_hang"])
    knuckle = d["finger_slit"] - longest
    wrist = d["hand_length"] - longest
    if wrist > length or longest >= high:
        raise ValueError("The paper hand must lie on the box with its fingers above the board")
    middle, half, cuff = near + depth / 2, depth / 2, d["wrist_width"] / 2
    palm = [(knuckle, -half), (wrist - 2.5, -half), (wrist, -cuff), (wrist, cuff), (wrist - 2.5, half), (knuckle, half)]
    _card("Paper palm", [(end - x, middle + v, top) for x, v in palm], (0, 0, sheet), finish)
    finger, slit, tip = depth / 4, 0.08, 0.45
    for i, hang in enumerate(d["finger_hang"]):
        low, far = near + i * finger + slit, near + (i + 1) * finger - slit
        lid = [(end + sheet, low), (end - knuckle, low), (end - knuckle, far), (end + sheet, far)]
        _card("Paper finger on the lid", [(x, v, top) for x, v in lid], (0, 0, sheet), finish)
        bottom = top - hang
        side = [(low, top), (low, bottom + tip)]
        side.extend((low + tip * (1 - cos(a * pi / 12)), bottom + tip * (1 - sin(a * pi / 12))) for a in range(1, 7))
        side.extend((far - tip * (1 - sin(a * pi / 12)), bottom + tip * (1 - cos(a * pi / 12))) for a in range(7))
        side.append((far, top))
        _card("Paper finger on the side", [(end, v, h) for v, h in side], (sheet, 0, 0), finish)
        centre = (low + far) / 2
        for x in (0.75, knuckle):
            box("Drawn joint", (end - x, centre, top + sheet), (0.1, finger * 0.62, 0.02), joint, 0.005)
        box("Drawn joint", (end + sheet, centre, top - 1.1), (0.02, finger * 0.62, 0.1), joint, 0.005)


def thumb_plan(d, hinge, alpha):
    """Return hinge, back corner, outer tip and inner tip when the inner wall stands alpha from the box."""
    turn = radians(d["thumb_angle"])
    along, across = d["thumb_corner"]
    local = [
        (0, 0),
        (d["thumb_back"] * cos(turn), -d["thumb_back"] * sin(turn)),
        (along, -across),
        (d["thumb_inner"], 0),
    ]
    c, s = cos(alpha), sin(alpha)
    return [(hinge[0] + x * c + y * s, hinge[1] - x * s + y * c) for x, y in local]


def _wall(name, a, b, low, high, thickness, finish):
    """Stand a card wall between two points of the plan."""
    length = dist(a, b)
    side = (thickness * (b[1] - a[1]) / length, -thickness * (b[0] - a[0]) / length, 0)
    return _card(name, [(*a, low), (*b, low), (*b, high), (*a, high)], side, finish)


def _thumb(d, hinge, alpha, z, finish, joint, tape):
    """Fold the thumb strip, close it with its lid and add the rail on its back wall."""
    sheet, high = d["card_thickness"], d["thumb_height"]
    plan = thumb_plan(d, hinge, alpha)
    for a, b in zip(plan, plan[1:] + plan[:1]):
        _wall("Paper thumb wall", a, b, z, z + high, sheet, finish)
    _card("Paper thumb lid", [(x, y, z + high) for x, y in plan], (0, 0, sheet), finish)
    root, _, outer, inner = plan
    tip = ((outer[0] + inner[0]) / 2, (outer[1] + inner[1]) / 2)
    way = Vector((tip[0] - root[0], tip[1] - root[1])).normalized()
    # A nail near the tip and two joints show which end is which.
    across = Vector((-way.y, way.x))
    nail = [
        Vector(tip) - way * (0.75 + 0.55 * cos(i * tau / 24)) + across * 0.42 * sin(i * tau / 24) for i in range(24)
    ]
    pale = material("Pale paper nail", (0.80, 0.93, 0.86), (14, 14, 14), 0)
    _card("Drawn nail", [(p.x, p.y, z + high + sheet) for p in nail], (0, 0, 0.012), pale)
    for back, width in ((2.2, 0.35), (3.4, 0.55)):
        a, b = (Vector(tip) - way * back + across * side * width for side in (-1, 1))
        _wall("Drawn joint", a, b, z + high + sheet, z + high + sheet + 0.012, 0.1, joint)
    _wall("Paper hinge tab", (hinge[0] - d["thumb_tab"], hinge[1]), hinge, z, z + high, sheet, finish)
    _wall("Hinge tape", (hinge[0] - 1.5, hinge[1] - 0.05), (hinge[0], hinge[1] - 0.05), z, z + high, 0.015, tape)
    # The rail: back glued to the wall, two sides and two lips.
    inside, depth, lip, tall, lift = d["rail"]
    unit = Vector((plan[1][0] - root[0], plan[1][1] - root[1])).normalized()
    out = Vector((unit.y, -unit.x))
    low, far = d["lever"] - inside / 2, d["lever"] + inside / 2
    corner = [
        Vector(root) + unit * r + out * o
        for r, o in ((low + lip, depth), (low, depth), (low, 0.05), (far, 0.05), (far, depth), (far - lip, depth))
    ]
    for a, b in pairwise(corner):
        _wall("Paper rail", a, b, z + lift, z + lift + tall, sheet, finish)


def push_travel(d, phi):
    """Return how far the end of B stands past the hinge when its rim touches the back wall turned by phi."""
    return min(y * tan(phi) for y in (d["lever"] - d["pad_radius"], d["lever"] + d["pad_radius"]))


def rail_slack(d, phi, front):
    """Return the free space around the end of B in the rail: along the wall and behind the end."""
    inside, depth, *_ = d["rail"]
    near, far = d["lever"] - d["pad_radius"], d["lever"] + d["pad_radius"]
    corners = [(x, y) for x in (front, front - d["pad_thickness"]) for y in (near, far)]
    along = [y * cos(phi) + x * sin(phi) for x, y in corners]
    behind = [y * sin(phi) - x * cos(phi) for x, y in corners]
    return min(inside / 2 - abs(r - d["lever"]) for r in along), depth - max(behind)


def _checks(d, zero, area):
    """Check the drive of the thumb in every position and return the hinge and the angle at rest."""
    barrel_end = d["tip_end"] + d["tip_length"] + d["barrel_length"]
    turn = pi / 2 - radians(d["thumb_angle"])
    reach, place = d["thumb_inner"], d["ball_place"]
    rest = asin(d["start_gap"] / reach)
    start = push_travel(d, turn - rest)
    hinge = (zero + d["plunger_length"] - start, d["lever"])
    for label, alpha in (
        ("At rest", rest),
        ("Holding the ball", 2 * atan(d["ball_diameter"] / 2 / place)),
        *((f"Holding a {ball:g} cm ball", 2 * atan(ball / 2 / place)) for ball in d["challenge_balls"]),
    ):
        phi = turn - alpha
        front = push_travel(d, phi)
        stroke = front - start
        side, back = rail_slack(d, phi, front)
        left = d["input_ml"] - stroke * area
        plan = thumb_plan(d, hinge, alpha)
        unit = (plan[1][0] - hinge[0], plan[1][1] - hinge[1])
        inside, depth, *_ = d["rail"]
        lips = [
            hinge[0] + (r * unit[0] + depth * unit[1]) / d["thumb_back"]
            for r in (d["lever"] - inside / 2, d["lever"] + inside / 2)
        ]
        print(
            f"{label}: tip gap {reach * sin(alpha):.2f} cm, thumb turned {degrees(rest - alpha):.1f}°, B out "
            f"{stroke:.2f} cm, A reads {left:.2f} ml, rail slack {side:.2f} cm beside and {back:.2f} cm behind."
        )
        if side < 0 or back < 0:
            raise ValueError("The end of B must slide freely in the rail")
        if min(lips) <= barrel_end or plan[1][0] <= barrel_end + d["wing_gap"] / 2 + d["stop"]:
            raise ValueError("The rail and the thumb must clear the barrel and its stop")
        if left < 0 or stroke > d["barrel_length"] - 0.5:
            raise ValueError("Both seals must stay inside their barrels")
    # Pull B home again: the lips carry the wall with them until nothing is left behind the end.
    alpha = next(a for a in (radians(i / 20) for i in range(100, 1800)) if rail_slack(d, turn - a, start)[1] >= 0)
    alpha = min(alpha, rest)
    print(f"Pulling A back opens the tip to at least {reach * sin(alpha):.2f} cm.")
    if reach * sin(alpha) < d["ball_diameter"] + 1:
        raise ValueError("The rail must open the hand well past the ball")
    return hinge, rest


def _boards(d, z, board):
    """Lay the base and the two pieces that keep the wings of B."""
    length, width, thick = d["base"]
    left, near = d["base_edge"]
    box("Corrugated base", (left + length / 2, near + width / 2, z + thick / 2), (length, width, thick), board, 0.03)
    end = d["tip_end"] + d["tip_length"] + d["barrel_length"]
    slot = (d["wing_gap"] - 0.2) / 2
    rest_x, stop_x = end - 0.2 - slot - d["rest"][0] / 2, end + slot + d["stop"] / 2
    if rest_x - d["rest"][0] / 2 < left or d["tip_end"] + d["tube_insertion"] > left:
        raise ValueError("The rest must lie on the base and the joint of the tube beyond its edge")
    for name, x, size in (("rest", rest_x, d["rest"][0]), ("stop", stop_x, d["stop"])):
        box(f"Corrugated {name}", (x, 0, z + 1.5 * thick), (size, d["rest"][1], thick), board, 0.03)
    if d["rest"][1] / 2 >= d["lever"]:
        raise ValueError("The rest must clear the box")


def _syringe(name, y, z, d, zero, area, finishes):
    """Place one barrel with its water, seal and plunger."""
    clear, water, dark, finish = finishes
    volume = d["input_ml"] if name == "A" else 0
    _, radius = _barrel(y, z, d, clear)
    if not isclose(2 * radius, d["bore"], abs_tol=0.00001):
        raise ValueError("Both plunger seals must fit the matching bores")
    seal = zero + volume / area
    if volume:
        _cylinder("Visible water", (zero + seal) / 2, y, z, seal - zero, d["bore"] / 2 - 0.015, water)
    _cylinder("Rubber seal", seal + 0.10, y, z, 0.20, d["bore"] / 2 - 0.01, dark)
    end, thick = seal + d["plunger_length"], d["pad_thickness"]
    box("Plunger ribs", ((seal + end - thick) / 2, y, z), (end - thick - seal, 0.38, 0.38), finish, 0.07)
    _cylinder("Plunger pad " + name, end - thick / 2, y, z, thick, d["pad_radius"], finish)


def _letter(body, x, y, z, finish, turn=0):
    """Write a letter flat on a surface."""
    bpy.ops.object.text_add(location=(x, y, z))
    letter = bpy.context.object
    letter.data.body = body
    letter.data.size = 1.3
    letter.rotation_euler.z = turn
    letter.data.materials.append(finish)


def assemble() -> None:
    """Check hose, mount and thumb in every position, then render the hand at rest."""
    d = dimensions()
    tray_w, tray_d = d["tray"]
    board_top = d["base"][2]
    z_a = d["pad_radius"] + 0.02
    z_b = 2 * board_top + d["bore"] / 2 + d["barrel_wall"]
    space = d["barrel_spacing"]
    tip, sleeve, tube_r = d["tip_end"], d["tube_insertion"], d["tube_od"] / 2
    zero = tip + d["tip_length"] + 0.15
    area = pi * (d["bore"] / 2) ** 2
    if z_b - d["pad_radius"] <= board_top:
        raise ValueError("The end of B must glide above the board")
    # A gentle semicircle and two equal straight runs leave both connections in line.
    straight = (d["tube_length"] - pi * space / 2) / 2
    tangent = tip + sleeve - straight
    if not d["tube_id"] < d["tip_od"] < d["tube_od"] or not 0 < sleeve < d["tip_length"] or tangent >= tip:
        raise ValueError("Check tube diameter, tip overlap and both sleeves")
    path = [(tip + sleeve, -space, z_a)]
    path.extend(
        (
            tangent - space / 2 * sin(i * pi / 60),
            -space / 2 - space / 2 * cos(i * pi / 60),
            z_a + (z_b - z_a) * (1 - cos(i * pi / 60)) / 2,
        )
        for i in range(61)
    )
    path.append((tip + sleeve, 0, z_b))
    clear = material("Translucent plastic", (0.62, 0.88, 0.97), (1, 1, 1), 0, 0.2)
    clear_wall(clear)
    water = material("Blue water path", (0.028, 0.39, 0.68), (1, 1, 1), 0, 0.23)
    liquid(water, (0.48, 0.82, 0.98), ripple=0)
    _hose("Flexible tubing", path, tube_r, clear, wall=(d["tube_od"] - d["tube_id"]) / 2)
    _hose("Water in the tube", path, d["tube_id"] / 2 - 0.006, water)
    centres = [Vector(point) for point in path]
    length = sum((b - a).length for a, b in pairwise(centres))
    clearance = min(v.x for v in centres) - (d["tray_centre"] - tray_w / 2) - tube_r
    if not isclose(length, d["tube_length"], abs_tol=0.03) or clearance <= 0.35:
        raise ValueError("The tray needs space for the full bend")
    print(f"Hose {length:.2f} cm, overlap {sleeve:.2f} cm per tip, {clearance:.2f} cm to tray's left inside edge.")

    hinge, rest = _checks(d, zero, area)

    board = material("Amber cardboard", (0.66, 0.30, 0.085), (12, 14, 7), 0.018)
    carton = material("Coral printed carton", (0.80, 0.24, 0.13), (4, 4, 4), 0, 0.4)
    dark = material("Dark teal gripper", (0.028, 0.20, 0.21), (1, 1, 1), 0, 0.35)
    orange = material("Terracotta handle", (0.76, 0.22, 0.065), (1, 1, 1), 0, 0.33)
    tape = material("Yellow masking tape", (0.96, 0.73, 0.24), (12, 12, 12), 0.004)
    paper = material("Crumpled ivory paper", (0.92, 0.86, 0.64), (14, 14, 14), 0.048)
    tray_finish = material("Slate blue plastic", (0.13, 0.26, 0.35), (4, 4, 4), 0, 0.23)
    robot = material("Mint paper", (0.27, 0.62, 0.50), (14, 14, 14), 0.006)
    joint = material("Dark ink", (0.03, 0.2, 0.18), (1, 1, 1), 0)
    spill_tray = molded_basin(tray_w, tray_d, 0.36, 0.22, 0.75, 1.8, tray_finish)
    spill_tray.location = (d["tray_centre"], 0, -0.36)

    _boards(d, 0, board)
    size = d["box"]
    left, near = d["base_edge"]
    if (
        d["box_end"] < left
        or d["box_end"] + size[0] > left + d["base"][0]
        or d["lever"] + size[1] > near + d["base"][1]
    ):
        raise ValueError("The box must stand on the base")
    box(
        "Toothpaste box",
        (d["box_end"] + size[0] / 2, d["lever"] + size[1] / 2, board_top + size[2] / 2),
        size,
        carton,
        0.05,
    )
    _hand(d, board_top, robot, joint)
    _thumb(d, hinge, rest, board_top, robot, joint, tape)
    if max(y for _, y in thumb_plan(d, hinge, rest)[1:]) >= d["lever"] - 1:
        raise ValueError("The thumb must leave room for the ball")

    radius = d["ball_diameter"] / 2
    spot = (hinge[0] + d["ball_place"], d["lever"] - radius, board_top + radius)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=radius, location=spot)
    ball = bpy.context.object
    ball.name = "Crumpled paper ball"
    for v in ball.data.vertices:
        v.co *= 0.96 + 0.035 * sin(10 * v.co.x + 7 * v.co.y - 5 * v.co.z)
    ball.data.materials.append(paper)
    if spot[0] + radius > d["box_end"] + size[0] or not board_top < spot[2] < board_top + d["thumb_height"]:
        raise ValueError("The ball must touch the side of the box at the height of the thumb")

    _syringe("A", -space, z_a, d, zero, area, (clear, water, dark, orange))
    _syringe("B", 0, z_b, d, zero, area, (clear, water, dark, dark))
    # Two tapes hold B down on its rest and the base.
    lip = tip + d["tip_length"]
    around = d["bore"] / 2 + d["barrel_wall"] + 0.02
    floor = 2 * board_top + 0.025
    profile = [(-1.9, floor), (-around, z_b)]
    profile.extend((around * sin(i * pi / 32), z_b + around * cos(i * pi / 32)) for i in range(-15, 16))
    profile.extend([(around, z_b), (1.9, floor)])
    for x in (lip + 1.2, lip + 4.7):
        vertices = [(x + dx, py, pz) for py, pz in profile for dx in (-0.5, 0.5)]
        faces = [(i, i + 1, i + 3, i + 2) for i in range(0, len(vertices) - 2, 2)]
        mesh = bpy.data.meshes.new("Tape wrap")
        mesh.from_pydata(vertices, [], faces)
        mesh.update()
        mesh.materials.append(tape)
        bpy.context.collection.objects.link(bpy.data.objects.new("Tape wrap", mesh))
    _letter("A", -4.6, -9.4, 0.015, paper)
    _letter("B", -4.6, -3.6, board_top + 0.015, joint)
    surface = material("Pale limestone", (0.72, 0.68, 0.57), (8, 8, 10), 0.008)
    box("Table", (0, 0, -1.36), (180, 160, 2), surface, 0.2)
    light((-25, 2, 30), (0, 0, 0), 12000, 25)
    light((17, -18, 30), (0, 0, 0), 6500, 30)
