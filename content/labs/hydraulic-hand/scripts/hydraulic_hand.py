"""Build a tabletop hydraulic gripper and check its three positions.

Purpose: Give the lab opening a dimensioned view of two connected oral dispensers, a paper thumb, a
    paper hand on a fixed box and a ball.
Scope: Read centimetres and millilitres from out/geometry.json. Check the routes and available plunger travel from
    the open grip through contact and back. The model describes rigid geometry and ideal liquid displacement.
Usage: Run make model hydraulic-hand or make render hydraulic-hand from the project root.
Outputs: Populate the shared Blender scene with the open gripper and log the fit and travel.
Failure: Raise ValueError before export on a short hose, mismatched parts, blocked travel or an unreachable ball.
Used by: The shared Blender studio for model checks and illustrated editions.
"""

from itertools import pairwise
from math import cos, isclose, pi, sin, tau

import bpy
from basin import molded_basin
from liquids import clear_wall, liquid
from mathutils import Vector
from studio import box, dimensions, light, material


def _barrel(y, d, clear):
    """Mesh the wall and open tip as one hollow dispenser."""
    tip, z = d["tip_end"], d["axis_height"]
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


def _hand(d, edge, y, finish, joint):
    """Lay the paper hand on the lid and fold its four fingers down the side of the box."""
    _, depth, top = d["box"]
    sheet, hang = d["card_thickness"], d["finger_hang"]
    knuckle = d["finger_slit"] - hang
    wrist = d["hand_length"] - hang
    if d["hand_length"] - hang > d["box"][0] or hang >= top:
        raise ValueError("The paper hand must lie on the box with its fingers above the tray")
    half, cuff = depth / 2, d["wrist_width"] / 2
    palm = [(knuckle, -half), (wrist - 2.5, -half), (wrist, -cuff), (wrist, cuff), (wrist - 2.5, half), (knuckle, half)]
    _card("Paper palm", [(edge + x, y + v, top) for x, v in palm], (0, 0, sheet), finish)
    finger, slit, tip = depth / 4, 0.06, 0.5
    fronts = []
    for i in range(4):
        low, high = y - half + i * finger + slit, y - half + (i + 1) * finger - slit
        lid = [(edge - sheet, low), (edge + knuckle, low), (edge + knuckle, high), (edge - sheet, high)]
        _card("Paper finger on the lid", [(x, v, top) for x, v in lid], (0, 0, sheet), finish)
        end = top - hang
        side = [(low, top), (low, end + tip)]
        side.extend((low + tip * (1 - cos(a * pi / 12)), end + tip * (1 - sin(a * pi / 12))) for a in range(1, 7))
        side.extend((high - tip * (1 - sin(a * pi / 12)), end + tip * (1 - cos(a * pi / 12))) for a in range(7))
        side.append((high, top))
        fronts.append(_card("Paper finger on the side", [(edge, v, z) for v, z in side], (-sheet, 0, 0), finish))
        middle = (low + high) / 2
        for x in (0.75, knuckle):
            box("Drawn joint", (edge + x, middle, top + sheet), (0.1, finger * 0.62, 0.02), joint, 0.005)
        box("Drawn joint", (edge - sheet, middle, top - 1.1), (0.02, finger * 0.62, 0.1), joint, 0.005)
    return fronts


def _thumb(d, pad, y, finish, joint):
    """Fold the paper thumb over the edge of plunger B so its tail lies above the shaft."""
    width, face, tail = d["thumb"]
    sheet = d["card_thickness"]
    top = d["axis_height"] + d["pad_radius"]
    if top - face <= 0 or top < d["axis_height"] + d["bore"] / 2 + d["barrel_wall"]:
        raise ValueError("The thumb must clear the tray and the barrel")
    low, high = y - width / 2, y + width / 2
    front = [(pad, low, top - face), (pad, high, top - face), (pad, high, top), (pad, low, top)]
    _card("Paper thumb on the plunger", front, (sheet, 0, 0), finish)
    flat = [(pad + sheet, low, top), (pad + sheet, high, top), (pad - tail, high, top), (pad - tail, low, top)]
    _card("Paper thumb tail", flat, (0, 0, sheet), finish)
    for x in (0.7, 2):
        box("Drawn joint", (pad - x, y, top + sheet), (0.1, width * 0.62, 0.02), joint, 0.005)


def _bounds(obj):
    """Find the world bounds of the checked assembly part."""
    bpy.context.view_layer.update()
    eval_obj = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    corners = [eval_obj.matrix_world @ Vector(vertex) for vertex in eval_obj.bound_box]
    return [(min(axis), max(axis)) for axis in zip(*corners)]


def assemble() -> None:
    """Check hose overlap and three grip poses, then render the open pose."""
    d = dimensions()
    tray_w, tray_d = d["tray"]
    z = d["axis_height"]
    half_space = d["barrel_spacing"] / 2
    tip = d["tip_end"]
    sleeve = d["tube_insertion"]
    tube_r = d["tube_od"] / 2
    lip = tip + d["tip_length"]
    zero = lip + 0.15
    end = lip + d["barrel_length"]
    # A gentle semicircle and two equal straight runs leave both connections in line.
    straight = (d["tube_length"] - pi * half_space) / 2
    tangent = tip + sleeve - straight
    if not d["tube_id"] < d["tip_od"] < d["tube_od"] or not 0 < sleeve < d["tip_length"] or tangent >= tip:
        raise ValueError("Check tube diameter, tip overlap and both sleeves")
    path = [(tip + sleeve, -half_space, z)]
    path.extend((tangent - half_space * sin(i * pi / 60), -half_space * cos(i * pi / 60), z) for i in range(61))
    path.append((tip + sleeve, half_space, z))
    clear = material("Translucent plastic", (0.62, 0.88, 0.97), (1, 1, 1), 0, 0.2)
    clear_wall(clear)
    water = material("Blue water path", (0.028, 0.39, 0.68), (1, 1, 1), 0, 0.23)
    liquid(water, (0.48, 0.82, 0.98), ripple=0)
    _hose("Flexible tubing", path, tube_r, clear, wall=(d["tube_od"] - d["tube_id"]) / 2)
    _hose("Water in the tube", path, d["tube_id"] / 2 - 0.006, water)
    centres = [Vector(point) for point in path]
    length = sum((b - a).length for a, b in pairwise(centres))
    clearance = min(v.x for v in centres) + tray_w / 2 - tube_r
    if not isclose(length, d["tube_length"], abs_tol=0.01) or min(clearance, z - tube_r) <= 0.35:
        raise ValueError("The tray needs space for the full bend")
    print(f"Hose {length:.2f} cm, overlap {sleeve:.2f} cm per tip, {clearance:.2f} cm to tray's left inside edge.")

    fixed = material("Amber cardboard", (0.66, 0.30, 0.085), (12, 14, 7), 0.018)
    dark = material("Dark teal gripper", (0.028, 0.20, 0.21), (1, 1, 1), 0, 0.35)
    orange = material("Terracotta handle", (0.76, 0.22, 0.065), (1, 1, 1), 0, 0.33)
    tape = material("Yellow masking tape", (0.96, 0.73, 0.24), (12, 12, 12), 0.004)
    paper = material("Crumpled ivory paper", (0.92, 0.86, 0.64), (14, 14, 14), 0.048)
    tray_finish = material("Slate blue plastic", (0.13, 0.26, 0.35), (4, 4, 4), 0, 0.23)
    robot = material("Mint paper", (0.27, 0.62, 0.50), (14, 14, 14), 0.006)
    joint = material("Dark ink", (0.03, 0.2, 0.18), (1, 1, 1), 0)
    spill_tray = molded_basin(tray_w, tray_d, 0.36, 0.22, 0.75, 1.8, tray_finish)
    spill_tray.location.z = -0.36

    barrels = [_barrel(y, d, clear) for y in (-half_space, half_space)]
    if not all(isclose(2 * radius, d["bore"], abs_tol=0.00001) for _, radius in barrels):
        raise ValueError("Both plunger seals must fit the matching bores")
    open_pad = zero + d["plunger_length"]
    sheet = d["card_thickness"]
    thumb_front = open_pad + sheet
    fingers = thumb_front + d["start_gap"]
    box_x = fingers + sheet
    width, depth, box_height = d["box"]
    jaw = box("Fixed jaw", (box_x + width / 2, half_space, box_height / 2), d["box"], fixed, 0.05)
    box("Box lid", (box_x + width / 2, half_space, box_height - 0.12), (width, depth, 0.23), fixed, 0.04)
    box("Box tape on the tray", (box_x + width - 0.3, half_space, 0.025), (2, depth + 1.2, 0.045), tape, 0.015)
    fronts = _hand(d, box_x, half_space, robot, joint)
    touch = min(_bounds(front)[0][0] for front in fronts)
    if _bounds(jaw)[0][0] <= touch or not isclose(touch, fingers, abs_tol=0.002):
        raise ValueError("The ball must meet the paper fingers")
    ball_r = d["ball_diameter"] / 2
    bpy.ops.mesh.primitive_ico_sphere_add(
        subdivisions=3, radius=ball_r, location=(fingers - ball_r, half_space, ball_r)
    )
    ball = bpy.context.object
    ball.name = "Crumpled paper ball"
    for v in ball.data.vertices:
        v.co *= 0.96 + 0.035 * sin(10 * v.co.x + 7 * v.co.y - 5 * v.co.z)
    ball.data.update()
    bpy.context.view_layer.update()
    ball.dimensions = (2 * ball_r,) * 3
    bpy.context.view_layer.update()
    ball.location.x += touch - _bounds(ball)[0][1]
    ball.location.z -= _bounds(ball)[2][0]
    ball.data.materials.append(paper)
    (xmin, xmax), _, (bottom, top) = _bounds(ball)
    contact = xmin - thumb_front
    area = pi * barrels[1][1] ** 2
    if not (
        0 < contact < d["plunger_length"]
        and box_x + width < tray_w / 2
        and top < box_height
        and half_space + depth / 2 < tray_d / 2
        and bottom < z < top
        and isclose(xmax - xmin, d["ball_diameter"], abs_tol=0.01)
    ):
        raise ValueError(
            f"Grip clearance {contact:.2f} cm; ball range x={xmin:.2f}–{xmax:.2f}, z={bottom:.2f}–{top:.2f} cm. "
            "The paper ball and box must fit in the tray and line up with the pad."
        )

    for label, stroke in (
        ("At rest", 0),
        ("Press A", contact),
        ("Pull A", 0),
        ("Smaller ball", d["start_gap"] - d["challenge_ball"]),
    ):
        transfer = stroke * area
        left = zero + (d["input_ml"] - transfer) / area
        right = zero + stroke
        if not (zero <= left < end - 0.25 and zero <= right < end - 0.25):
            raise ValueError("Both seals must stay inside their barrels")
        gap = fingers - (right + d["plunger_length"] + sheet)
        print(
            f"{label}: gap {gap:.2f} cm; moving pad travel {stroke:.2f} cm; A reads {d['input_ml'] - transfer:.2f} ml."
        )

    for name, y, volume, finish in (
        ("A", -half_space, d["input_ml"], orange),
        ("B", half_space, 0, dark),
    ):
        seal = zero + volume / area
        if volume:
            _cylinder("Visible water", (zero + seal) / 2, y, z, seal - zero, d["bore"] / 2 - 0.015, water)
        _cylinder("Rubber seal", seal + 0.10, y, z, 0.20, d["bore"] / 2 - 0.01, dark)
        pad_x = seal + d["plunger_length"]
        shaft = pad_x - 0.20 - seal
        box("Plunger ribs", (seal + shaft / 2, y, z), (shaft, 0.38, 0.38), finish, 0.07)
        pad = _cylinder("Plunger pad " + name, pad_x - 0.10, y, z, 0.2, d["pad_radius"], finish)
        if name == "B":
            if not isclose(_bounds(pad)[0][1], open_pad, abs_tol=0.003):
                raise ValueError("The thumb must sit flat on the plunger at the start")
            _thumb(d, open_pad, y, robot, joint)
        # Follow the barrel from the tray, over the plastic and back to the tray.
        radius = d["bore"] / 2 + d["barrel_wall"] + 0.02
        profile = [(y - 1.35, 0.025), (y - radius, z)]
        profile.extend((y + radius * sin(i * pi / 32), z + radius * cos(i * pi / 32)) for i in range(-15, 16))
        profile.extend([(y + radius, z), (y + 1.35, 0.025)])
        for x in (lip + 1, lip + 4.9):
            vertices = [(x + dx, py, pz) for py, pz in profile for dx in (-0.35, 0.35)]
            faces = [(i, i + 1, i + 3, i + 2) for i in range(0, len(vertices) - 2, 2)]
            mesh = bpy.data.meshes.new("Tape wrap")
            mesh.from_pydata(vertices, [], faces)
            mesh.update()
            mesh.materials.append(tape)
            bpy.context.collection.objects.link(bpy.data.objects.new("Tape wrap", mesh))
        bpy.ops.object.text_add(location=(0.2, y - 1.9, 0.015))
        letter = bpy.context.object
        letter.data.body = name
        letter.data.size = 0.95
        letter.data.materials.append(paper)
    surface = material("Pale limestone", (0.72, 0.68, 0.57), (8, 8, 10), 0.008)
    box("Table", (0, 0, -1.36), (180, 160, 2), surface, 0.2)
    light((-25, 2, 30), (0, 0, 0), 12000, 25)
    light((17, -18, 30), (0, 0, 0), 6500, 30)
