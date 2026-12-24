"""Hang the paper windsock from a pencil and measure the space for the cardboard fan.

Purpose: Check the open ends of the tube, the cord under the upper band, the hanging loop and both approaches of the fan.
Scope: Work in centimetres from the prepared geometry. Treat the paper as round and the cotton as taut.
    The bands follow one turn around the paper. Spare tape overlaps the seam and is not drawn twice.
    The view freezes the start of a stroke. It does not simulate airflow, tape adhesion or motion.
Usage: Run make model paper-windsock or make render paper-windsock from the project root.
Outputs: Print measurements and leave the left-hand setup in the shared Blender studio.
Failure: Reject insufficient material, a misplaced attachment or a wrong starting gap before saving.
Used by: The studio for the windsock card and the chapter preview.
"""

from math import acos, atan2, cos, dist, hypot, pi, sin, sqrt, tau

import bpy
from geometry import check_length
from studio import box, dimensions, light, material


def _wrap(name, radius, bottom, height, finish, thickness, shape=(0, ())):
    """Roll a strip around the vertical axis and leave both ends open."""
    ridge, places = shape
    vertices = []
    count = 192
    for i in range(count):
        angle = tau * i / count
        # The upper tape rises over the cord where each end lies.
        near = min((abs((angle - place + pi) % tau - pi) for place in places), default=1)
        r = radius + ridge * max(0, 1 - near * 10)
        vertices.extend((r * cos(angle), r * sin(angle), z) for z in (bottom, bottom + height))
    faces = [(i, (i + 2) % len(vertices), (i + 2) % len(vertices) + 1, i + 1) for i in range(0, len(vertices), 2)]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = True
    part.modifiers.new("Layer", "SOLIDIFY").thickness = thickness
    return part


def _loop(d, reach):
    """Find the rim depth below the pencil axis and the arc for a taut half of the free string."""
    free = d["string"] / 2 - d["tape_width"]
    bend = d["pencil_radius"] + d["cord_radius"]
    if free <= reach + bend:
        raise ValueError("Allow enough string to lift the loop above the tube")

    def half(drop):
        away = hypot(reach, drop)
        lift = atan2(reach, drop) + acos(bend / away)
        return sqrt(away**2 - bend**2) + bend * (pi - lift), lift

    low, high = bend, free
    for _ in range(60):
        middle = (low + high) / 2
        low, high = (middle, high) if half(middle)[0] < free else (low, middle)
    return low, half(low)[1], bend


def _sleeve(d, base):
    """Measure the open paper cylinder and both bands."""
    red = material("Vermilion paper", (0.95, 0.069, 0.018), (16, 16, 16), 0.011)
    gold = material("Golden tape", (1.0, 0.67, 0.029), (12, 12, 12), 0.008)
    radius, height, width = d["circumference"] / tau, d["height"], d["tape_width"]
    if not 0 < 2 * width < height or base <= 0:
        raise ValueError("Leave a visible paper section between the bands and room below the tail")
    # The seam faces the table. The string ends lie an equal distance from it on both sides.
    turn = tau * d["string_inset"] / d["circumference"]
    places = (pi / 2 - turn, pi / 2 + turn)
    paper = _wrap("Sleeve", radius, base, height, red, d["paper_thickness"])
    top, tape = base + height, d["paper_thickness"]
    lower = _wrap("Tail", radius + tape, base, width, gold, tape)
    upper = _wrap("Hanger band", radius + tape, top - width, width, gold, tape, (2 * d["cord_radius"], places))

    # Read the actual strip edges. The polygonal approximation shortens the paper by about 0.001 cm.
    for obj in (paper, lower, upper):
        edge = [v.co for v in obj.data.vertices][::2]
        length = sum(dist(a, b) for a, b in zip(edge, edge[1:] + edge[:1]))
        if obj == paper:
            if abs(length - d["circumference"]) > 0.002:
                raise ValueError("The short sides of the sheet must meet without overlap")
        elif length >= d["tape_length"]:
            raise ValueError("Each tape strip must reach beyond the seam")
        print(f"{obj.name}: one turn {length:.3f} cm")
    check_length("Tail band at foot", lower.data.vertices[0].co.z, paper.data.vertices[0].co.z)
    check_length("Top band at rim", upper.data.vertices[1].co.z, paper.data.vertices[1].co.z)
    check_length("Paper height", upper.data.vertices[1].co.z - lower.data.vertices[0].co.z, height)
    shift = (radius + d["cord_radius"]) * cos(turn)
    for part in (paper, lower, upper):
        part.location.y = -shift
    print(f"String ends {shift:.2f} cm nearer the seam than the middle of the tube")
    return lower


def _hang(d):
    """Hang the sleeve by its loop and measure the string and the room under the table edge."""
    reach = (d["circumference"] / tau + d["cord_radius"]) * sin(tau * d["string_inset"] / d["circumference"])
    drop, lift, bend = _loop(d, reach)
    axis = d["table_height"] + d["pencil_radius"]
    top = axis - drop
    base = top - d["height"]
    tail = _sleeve(d, base)
    side = [(reach, top - d["tape_width"]), (reach, top)]
    arc = 24
    side += [
        (bend * sin(lift + (pi - lift) * i / arc), axis - bend * cos(lift + (pi - lift) * i / arc))
        for i in range(arc + 1)
    ]
    points = side + [(-x, z) for x, z in reversed(side[:-1])]
    curve = bpy.data.curves.new("Cotton", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = d["cord_radius"]
    path = curve.splines.new("POLY")
    path.points.add(len(points) - 1)
    for point, (x, z) in zip(path.points, points):
        point.co = (x, 0, z, 1)
    curve.materials.append(material("Blue cotton", (0.015, 0.04, 0.088), (11, 11, 11), 0.015))
    bpy.context.collection.objects.link(bpy.data.objects.new("String", curve))
    # Short straight pieces stand for the bend over the pencil.
    if abs(path.calc_length() - d["string"]) > 0.01:
        raise ValueError(f"String length: measured {path.calc_length():g} cm")
    print(f"String {path.calc_length():.2f} cm")
    room = d["loop_from_table"] - d["circumference"] / tau
    if room < 2 or d["pencil_out"] <= d["loop_from_table"]:
        raise ValueError("Keep the tube clear of the table and the loop on the pencil")
    print(f"Pencil axis {drop:.2f} cm above rim, tail {base:.2f} cm above floor, tube {room:.2f} cm from table")
    return tail, base


def _support(d):
    """Lay half the pencil on the table and hold it with two pieces of tape."""
    edge, radius = d["loop_from_table"], d["pencil_radius"]
    axis = d["table_height"] + radius
    centre = edge - d["pencil_out"] + d["pencil_length"] / 2
    paint = material("Ochre painted wood", (0.75, 0.38, 0.03), (6, 6, 6), 0.004)
    parts = [("Pencil", 6, radius, d["pencil_length"], centre, paint)]
    rubber = material("Pink rubber", (0.75, 0.16, 0.13), (6, 6, 6), 0.004)
    parts.append(("Pencil eraser", 32, radius * 0.95, 1.0, centre - d["pencil_length"] / 2 - 0.45, rubber))
    for name, sides, size, length, y, finish in parts:
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=sides, radius=size, depth=length, location=(0, y, axis), rotation=(pi / 2, 0, 0)
        )
        bpy.context.object.name = name
        bpy.context.object.data.materials.append(finish)
    gold = material("Clear yellow tape", (1.0, 0.67, 0.029), (12, 12, 12), 0.008, finish="paper")
    top = d["table_height"]
    for y in (edge + 2.3, edge + 6.4):
        _strap(y, radius, top, gold)
    for x in (-d["starting_gaps"][0], d["starting_gaps"][0]):
        box("Distance mark", (x, edge + 1.6, top + 0.01), (0.8, 2.2, 0.02), gold, 0)
    table = material("Pale limestone", (0.65, 0.73, 0.77), (4, 4, 4), 0.012)
    box("Table", (0, edge + 30, top - 1.25), (140, 60, 2.5), table, 0.15)
    print(f"Pencil: {d['pencil_out']:g} cm over the edge, {d['pencil_length'] - d['pencil_out']:g} cm on the table")


def _strap(y, radius, top, finish):
    """Bend one piece of tape over the pencil and down to the table on both sides."""
    line = [
        (-3.2, 0.02),
        (-1.1, 0.02),
        (-radius, 1.7 * radius),
        (0, 2 * radius + 0.02),
        (radius, 1.7 * radius),
        (1.1, 0.02),
        (3.2, 0.02),
    ]
    vertices = [(x, y + side, top + z) for x, z in line for side in (-0.95, 0.95)]
    faces = [(i, i + 1, i + 3, i + 2) for i in range(0, len(vertices) - 2, 2)]
    mesh = bpy.data.meshes.new("Pencil tape")
    mesh.from_pydata(vertices, [], faces)
    mesh.materials.append(finish)
    bpy.context.collection.objects.link(bpy.data.objects.new("Pencil tape", mesh))


def assemble() -> None:
    """Check the still reference, then set the same fan on either side at each trial distance."""
    d = dimensions()
    tail, base = _hang(d)
    _support(d)
    card = material("Brown cardboard", (0.62, 0.36, 0.15), (17, 15, 15), 0.017)
    size, thickness = d["fan_size"], d["fan_thickness"]
    # The tail sits inside the lower half of the card.
    centre = base + 5
    fan = box("Cardboard fan", (0, 0, centre), (thickness, size, size), card, 0.045)
    for gap in reversed(d["starting_gaps"]):
        for side in (1, -1):
            fan.location.x = side * (gap + thickness / 2)
            graph = bpy.context.evaluated_depsgraph_get()
            mesh = fan.evaluated_get(graph)
            vertices = [mesh.matrix_world @ v.co for v in mesh.data.vertices]
            near = min(side * v.x for v in vertices)
            edge = max(side * v.co.x for v in tail.evaluated_get(graph).data.vertices)
            bottom, top = min(v.z for v in vertices), max(v.z for v in vertices)
            # The stroke stops halfway to the pencil.
            if near / 2 <= edge or bottom >= base or top >= d["table_height"]:
                raise ValueError("Keep the stopped card clear of the sleeve, level with the tail and below the table")
            check_length("Gap to pencil", near, gap)
            check_length("Fan height", top - bottom, size)
            check_length("Fan width", max(v.y for v in vertices) - min(v.y for v in vertices), size)
            print(f"Fan on {'left' if side < 0 else 'right'}: {near:.2f} cm to pencil, {near - edge:.2f} cm to tail")
            print(f"Stopped halfway: {near / 2 - edge:.2f} cm to tail")
    wood = material("Pale wood floor", (0.5, 0.36, 0.22), (4, 4, 4), 0.012)
    box("Floor", (0, 40, -1), (400, 400, 2), wood, 0)
    for pos, power, size in [((19, -40, 95), 13500, 25), ((-24, -30, 88), 8500, 24)]:
        light(pos, (-10, 0, 60), power, size)
