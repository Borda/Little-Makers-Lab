"""Build the standing four-state paper traffic light on its box.

Purpose: Give the publication an editable scene of the numbered column in its cover, with the button on the same box.
Scope: Read centimetres from out/geometry.json, place the paper parts and check that they fit. Press and release
    handling is tested separately using the paper procedure.
Usage: Run make model traffic-lights or make render traffic-lights from the repository root.
Outputs: Populate the shared Blender scene and report clearance, window margins and the lift needed for a turn.
Failure: Raise an error on a jammed column, a hidden light or a part outside the lid before the scene is published.
Used by: The publication builder via tools/studio.py.
"""

from math import cos, hypot, pi, radians, sin

import bpy
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material

LIT = ((0,), (0, 1), (2,), (1,))


def _bounds(obj):
    """Measure world limits of a finished part."""
    bpy.context.view_layer.update()
    obj = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    points = [obj.matrix_world @ Vector(vertex) for vertex in obj.bound_box]
    return tuple((min(axis), max(axis)) for axis in zip(*points))


def _stand(obj, turn):
    """Swing a part made for the front wall round the upright axis of the column."""
    bpy.context.view_layer.update()
    obj.matrix_world = Matrix.Rotation(radians(turn), 4, "Z") @ obj.matrix_world
    return obj


def _ink(name, z, radius, front, pigment):
    """Lay a filled marker circle on the front wall."""
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=64, radius=radius, depth=0.006, location=(0, front - 0.003, z), rotation=(pi / 2, 0, 0)
    )
    mark = bpy.context.object
    mark.name = name
    mark.data.materials.append(pigment)
    return mark


def _number(value, z, front, ink):
    """Write a number upright on the front wall."""
    bpy.ops.object.text_add()
    digit = bpy.context.object
    digit.name = f"Face number {value}"
    digit.data.body = str(value)
    digit.data.size = 3
    digit.data.offset = 0.03
    digit.data.materials.append(ink)
    bpy.ops.object.convert(target="MESH")
    bpy.ops.object.origin_set(type="ORIGIN_GEOMETRY", center="BOUNDS")
    digit.rotation_euler = (pi / 2, 0, 0)
    digit.location = (0, front - 0.004, z)
    return digit


def _window_wall(d, stock):
    """Cut the round-bottomed window into the front wall of the cover."""
    half, high, wide = d["cover_face"] / 2, d["cover_height"], d["window_width"] / 2
    foot, corner = high - d["window_depth"], 1
    edge = [(-wide, high), (-wide, foot + corner)]
    edge += [(-wide + corner * (1 - cos(a)), foot + corner * (1 - sin(a))) for a in (pi * i / 16 for i in range(1, 9))]
    edge += [(-x, z) for x, z in reversed(edge)]
    outline = [(-half, 0), (half, 0), (half, high), *reversed(edge), (-half, high)]
    mesh = bpy.data.meshes.new("Cover front with a window")
    mesh.from_pydata([(x, -half, z) for x, z in outline], [], [tuple(range(len(outline)))])
    wall = bpy.data.objects.new("Cover front with a window", mesh)
    bpy.context.collection.objects.link(wall)
    wall.data.materials.append(stock)
    wall.modifiers.new("Card thickness", "SOLIDIFY").thickness = -d["card_thickness"]
    return wall


def _check(d):
    """Stop when a child could not slide, turn or read the column."""
    thick, face, inner = d["card_thickness"], d["column_face"], d["cover_face"] - 2 * d["card_thickness"]
    play = inner - face - thick
    if not 0.2 <= play <= 0.6:
        raise ValueError(f"The column has {play:g} cm of play in the cover")
    if hypot(face, face) <= inner:
        raise ValueError("The column could turn inside the cover and lose its place")
    side = d["window_width"] / 2 - d["light_diameter"] / 2 - play / 2
    window = d["cover_height"] - d["window_depth"]
    lowest = d["column_height"] - d["number_row"] - 2.5 * d["light_row"] - d["light_diameter"] / 2
    highest = d["column_height"] - d["number_row"] - 0.5 * d["light_row"] + d["light_diameter"] / 2
    if side <= 0 or lowest <= window or highest >= d["cover_height"]:
        raise ValueError("The cover hides part of a light")
    if d["column_height"] - d["number_row"] != d["cover_height"]:
        raise ValueError("The number row must stand above the cover")
    length, depth, _ = d["box"]
    left, near = d["box_corner"]
    button_x, button_y = d["button_corner"]
    flat = d["cover_face"] + d["flap"]
    if not (
        left < -d["flap"] and near < -d["flap"] and near + depth > flat and flat < button_x
        and button_x + d["button_size"] < left + length and near < button_y
        and button_y + d["button_size"] < near + depth
    ):  # fmt: skip
        raise ValueError("The flaps and the button must lie apart on the lid")
    if 4 * face + d["glue_strip"] > 21 or 4 * d["cover_face"] + d["glue_strip"] > 29.7:
        raise ValueError("A strip is longer than its A4 sheet")
    return play, side


def assemble() -> None:
    """Stand the column in its cover on the box and verify the fit."""
    d = dimensions()
    play, side = _check(d)
    thick, face, height = d["card_thickness"], d["column_face"], d["column_height"]
    white = material("Ivory card stock", (0.86, 0.83, 0.74), (23, 24, 20), 0.004)
    colour = material("Slate card stock", (0.075, 0.125, 0.17), (23, 24, 20), 0.004)
    pigments = [
        material(name, tint, (18, 19, 20), 0.002)
        for name, tint in (
            ("Red marker", (0.6, 0.008, 0.012)),
            ("Yellow marker", (0.95, 0.42, 0.005)),
            ("Green marker", (0.008, 0.3, 0.08)),
            ("Circle outline", (0.12, 0.2, 0.28)),
        )
    ]
    blank = material("Uncoloured paper", (0.95, 0.95, 0.93), (23, 24, 20), 0.002)
    writing = material("Blue marker", (0.03, 0.12, 0.38), (18, 19, 20), 0.002)
    radius, front = d["light_diameter"] / 2, -face / 2

    for index, active in enumerate(LIT):
        turn = 90 * index
        wall = box(f"Column wall {index + 1}", (0, front + thick / 2, height / 2), (face, thick, height), white, 0.012)
        parts = [wall, _number(index + 1, height - d["number_row"] / 2, front, writing)]
        for row in range(3):
            z = height - d["number_row"] - d["light_row"] * (row + 0.5)
            parts.append(_ink("Circle", z, radius, front, pigments[row if row in active else 3]))
            if row not in active:
                parts.append(_ink("Uncoloured centre", z, radius - 0.08, front - 0.004, blank))
        for part in parts:
            _stand(part, turn)

    half, high, flap = d["cover_face"] / 2, d["cover_height"], d["flap"]
    tape = material("Masking tape", (0.86, 0.66, 0.22), (23, 24, 20), 0.003)
    window = _window_wall(d, colour)
    for index in range(4):
        parts = []
        if index:
            size = (2 * half, thick, high)
            parts.append(box(f"Cover wall {index + 1}", (0, -half + thick / 2, high / 2), size, colour, 0.012))
        parts.append(box("Cover flap", (0, -half - flap / 2, thick / 2), (2 * half, flap, thick), colour, 0.012))
        parts.append(box("Tape strip", (0, -half - flap - 0.1, thick + 0.01), (2, 1.9, 0.02), tape, 0.005))
        for part in parts:
            _stand(part, 90 * index)
    (west, east), (wall_near, _), (_, top) = _bounds(window)
    (left, right), (near, _), _ = _bounds(bpy.data.objects["Column wall 1"])
    if not (west < left < right < east and wall_near < near and top < height):
        raise ValueError("The column does not stand inside the cover")

    length, depth, tall = d["box"]
    shift = Vector((d["box_corner"][0] + length / 2 - half, d["box_corner"][1] + depth / 2 - half))
    kraft = material("Kraft cardboard", (0.55, 0.36, 0.19), (20, 22, 18), 0.008)
    box("Low box", (shift.x, shift.y, -tall / 2), (length, depth, tall), kraft, 0.12)
    size = d["button_size"]
    x, y = (corner + size / 2 - half for corner in d["button_corner"])
    box("Button card", (x, y, thick / 2), (size, size, thick), white, 0.012)
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=1.4, depth=0.01, location=(x, y, thick + 0.005))
    bpy.context.object.name = "Drawn button"
    bpy.context.object.data.materials.append(pigments[1])
    print(
        f"Traffic light fit verified: {face:g} cm column with {play:.2f} cm of play in the cover, "
        f"lights at least {side:.2f} cm inside the window edge, a {high:g} cm lift frees the column for a quarter turn, "
        f"flaps and button apart on the {length:g} × {depth:g} cm lid"
    )

    surface = material("Green painted worktop", (0.13, 0.27, 0.2), (2, 12, 14), 0.012)
    box("Table", (0, 0, -tall - 1), (130, 120, 2), surface, 0.09)
    light((-24, -26, 34), (0, 0, 6), 15000, 22)
    light((28, -14, 30), (2, 0, 4), 8000, 26)
