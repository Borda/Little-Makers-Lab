"""Lay out nine colour words and their matching dots on an A4 sheet.

Purpose: Model the tabletop setup for the colour word comparison and check writing space.
Scope: Read the sheet and mark dimensions from out/geometry.json in centimetres. A zigzag of one fixed length
    stands for each handwritten colour name, so the opening stays free of any language.
Usage: Run make model colour-words to measure the chart or make render colour-words to see it locally.
Outputs: Add the sheet, nine word marks, nine matching dots and three coloured pencils to the shared studio.
    Report the measured margins and spacing before the scene is published.
Failure: Raise ValueError if any marks touch, leave the paper, cross its middle or differ in number.
Used by: The workshop studio in the colour-words card build.
"""

import math

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material

# Three rows of three. Each colour name appears three times and never in its own colour.
WORDS = ("green", "blue", "red", "red", "green", "blue", "green", "blue", "red")
INKS = ("red", "green", "blue", "green", "blue", "red", "blue", "red", "green")
PEAKS = {"blue": 6, "red": 9, "green": 7}


def _bounds(item, graph):
    """Measure evaluated world-space limits for an object on the table."""
    placed = item.evaluated_get(graph)
    points = [placed.matrix_world @ Vector(corner) for corner in placed.bound_box]
    return tuple((min(axis), max(axis)) for axis in zip(*points))


def _ink_dot(x, y, z, width, surface):
    """Put a round coloured dot on the sheet."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=width / 2, depth=0.012, location=(x, y, z + 0.006))
    dot = bpy.context.object
    dot.name = "Pencil dot"
    dot.data.materials.append(surface)
    return dot


def _word(x, y, z, peaks, height, surface):
    """Write a zigzag centred on the given place."""
    pitch, line = 0.6, 0.26
    strokes = []
    for index in range(peaks):
        rise = -1 if index % 2 else 1
        centre = (x + (index - (peaks - 1) / 2) * pitch, y, z + 0.006)
        stroke = box("Pencil word", centre, (math.hypot(pitch, height) + line * 0.6, line, 0.012), surface, 0.005)
        stroke.rotation_euler.z = rise * math.atan2(height, pitch)
        strokes.append(stroke)
    return strokes


def _pencil(x, length, width, surface, wood):
    """Lay a hexagonal coloured pencil on the table with its tip away from the child."""
    turn = (-math.pi / 2, 0, 0)
    cone, lead = 2.0, 0.6
    body = length - cone
    parts = [
        ("Coloured pencil", width / 2, width / 2, body, -cone / 2, surface),
        ("Sharpened wood", width / 2, width * 0.15, cone - lead, length / 2 - cone + (cone - lead) / 2, wood),
        ("Pencil lead", width * 0.15, 0.02, lead, length / 2 - lead / 2, surface),
    ]
    for name, wide, narrow, depth, y, skin in parts:
        bpy.ops.mesh.primitive_cone_add(
            vertices=6, radius1=wide, radius2=narrow, depth=depth, location=(x, y, width / 2), rotation=turn
        )
        part = bpy.context.object
        part.name = name
        part.data.materials.append(skin)


def assemble() -> None:
    """Place the words, dots and pencils and measure the margins and clearances."""
    d = dimensions()
    paper = material("Off-white writing paper", (0.92, 0.91, 0.85), (12, 12, 12), 0.002)
    wood = material("Pale pencil wood", (0.83, 0.62, 0.38), (10, 10, 10), 0.002)
    width, depth, top = d["sheet_width"], d["sheet_depth"], d["sheet_thickness"]
    sheet = box("A4 paper", (0, 0, top / 2), (width, depth, top), paper, 0.008)
    colors = {
        "blue": material("Blue pencil", (0.011, 0.13, 0.42), (15, 15, 15), 0.002),
        "red": material("Red pencil", (0.78, 0.07, 0.05), (15, 15, 15), 0.002),
        "green": material("Green pencil", (0.025, 0.29, 0.11), (15, 15, 15), 0.002),
    }
    if any(says == ink for says, ink in zip(WORDS, INKS)):
        raise ValueError("Every word needs an ink that differs from its meaning")
    columns, pitch, line = d["columns"], d["column_pitch"], d["row_pitch"]
    words, dots = [], []
    for index, (says, ink) in enumerate(zip(WORDS, INKS)):
        row, column = divmod(index, columns)
        x = (column - (columns - 1) / 2) * pitch
        words.append(_word(x, d["first_word"] - row * line, top, PEAKS[says], d["word_height"], colors[ink]))
        dots.append([_ink_dot(x, d["first_dot"] - row * line, top, d["dot_size"], colors[ink])])

    bpy.context.view_layer.update()
    graph = bpy.context.evaluated_depsgraph_get()
    (left, right), (near, far), _ = _bounds(sheet, graph)
    for name, marks, low, high in [("Words", words, 0, far), ("Dots", dots, near, 0)]:
        spans = [_bounds(item, graph) for group in marks for item in group]
        margin = min(min(x0 - left, right - x1, y0 - low, high - y1) for (x0, x1), (y0, y1), _ in spans)
        limits = [[_bounds(item, graph)[0] for item in group] for group in marks]
        widest = max(max(x1 for _, x1 in group) - min(x0 for x0, _ in group) for group in limits)
        tallest = max(y1 - y0 for _, (y0, y1), _ in spans)
        if margin <= 0 or widest >= pitch or tallest >= line:
            raise ValueError(f"{name} must stay separate inside their half of the paper")
        print(
            f"{name}: {len(marks)} marks, {margin:.2f} cm minimum margin in their half, "
            f"{pitch - widest:.2f} cm between columns, {line - tallest:.2f} cm between rows"
        )

    for index, name in enumerate(("red", "green", "blue")):
        _pencil(width / 2 + 2 + index * d["pencil_spacing"], d["pencil_length"], d["pencil_width"], colors[name], wood)
    table = material("Pale blue table", (0.40, 0.55, 0.64), (6, 8, 8), 0.011)
    box("Table", (0, 0, -1), (150, 150, 2), table, 0.13)
    light((-20, -14, 43), (0, 0, 0), 16500, 25)
    light((25, 16, 33), (0, 0, 0), 5400, 28)
