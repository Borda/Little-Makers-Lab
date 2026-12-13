"""Lay out a colour word chart and its matching dots on an A4 sheet.

Purpose: Model a familiar tabletop setup for the colour word comparison and check writing space.
Scope: Read example sheet and mark dimensions from out/geometry.json in centimetres. The opening displays
    coloured stroke marks as a language-neutral stand-in for a handwritten word in each position.
Usage: Run make model colour-words to measure the chart or make render colour-words to see it locally.
Outputs: Add the sheet, nine word marks, nine matching dots and three markers to the shared studio. Report
    the measured margins and spacing for both rows before the scene is published.
Failure: Raise ValueError if any marks touch or leave the usable paper or if the rows differ in length.
Used by: The workshop studio in the colour-words card build.
"""

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _bounds(item, graph):
    """Measure evaluated world-space limits for an object on the table."""
    placed = item.evaluated_get(graph)
    points = [placed.matrix_world @ Vector(corner) for corner in placed.bound_box]
    return tuple((min(axis), max(axis)) for axis in zip(*points))


def _ink_dot(x, y, z, width, surface):
    """Put a round painted dot on the sheet."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=width / 2, depth=0.012, location=(x, y, z + 0.006))
    dot = bpy.context.object
    dot.name = "Ink dot"
    dot.data.materials.append(surface)
    return dot


def assemble() -> None:
    """Place two matched rows and measure the six margins and clearances."""
    d = dimensions()
    paper = material("Off-white writing paper", (0.92, 0.91, 0.85), (12, 12, 12), 0.002)
    width, depth, top = d["sheet_width"], d["sheet_depth"], d["sheet_thickness"]
    sheet = box("A4 paper", (0, 0, top / 2), (width, depth, top), paper, 0.008)
    colors = [
        material("Blue ink", (0.011, 0.21, 0.66), (15, 15, 15), 0.002),
        material("Red ink", (0.70, 0.041, 0.057), (15, 15, 15), 0.002),
        material("Green ink", (0.021, 0.38, 0.16), (15, 15, 15), 0.002),
    ]
    # A three-stroke symbol stands for each word. Its larger footprint gives the writing space check.
    slots, pitch = d["slots"], d["slot_width"]
    sequence = [0, 1, 2, 1, 0, 2, 0, 2, 1]
    if slots != len(sequence):
        raise ValueError("Both written rows need nine positions")
    words, dots = [], []
    for index, ink in enumerate(sequence):
        x = (index - (slots - 1) / 2) * pitch
        shade = colors[ink]
        word_width = pitch * (0.69 if index % 2 else 0.75)
        strokes = []
        for offset, length in [(0.23, word_width), (0, word_width * 0.91), (-0.23, word_width * 0.63)]:
            strokes.append(box("Word mark", (x, 3.0 + offset, top + 0.006), (length, 0.13, 0.012), shade, 0.005))
        words.append(strokes)
        dots.append(_ink_dot(x, -1, top, d["dot_size"], shade))

    graph = bpy.context.evaluated_depsgraph_get()
    (left, right), (near, far), _ = _bounds(sheet, graph)
    for name, row in [("Words", words), ("Matching dots", [[item] for item in dots])]:
        footprints = [_bounds(item, graph) for group in row for item in group]
        margin = min(min(x0 - left, right - x1, y0 - near, far - y1) for (x0, x1), (y0, y1), _ in footprints)
        widest = max(x1 - x0 for (x0, x1), _, _ in footprints)
        if margin <= 0 or widest >= pitch:
            raise ValueError(f"{name} must fit inside the paper and remain separate")
        print(f"{name}: {len(row)} marks, {margin:.2f} cm minimum page margin, {pitch - widest:.2f} cm gap")

    length, thickness, spacing = d["marker_length"], d["marker_width"], d["marker_spacing"]
    for index, shade in enumerate(colors):
        y = -depth / 2 - 1.6 - index * spacing
        box("Felt-tip body", (2.25, y, thickness / 2), (length - 3.5, thickness * 0.9, thickness), paper, 0.16)
        box("Coloured cap", (4.0 + length / 2 - 1.75, y, thickness / 2), (3.5, thickness, thickness), shade, 0.23)
    table = material("Pale grey-lilac table", (0.50, 0.48, 0.57), (6, 8, 8), 0.011)
    box("Table", (0, 0, -1), (150, 150, 2), table, 0.13)
    light((-20, -14, 43), (0, 0, 0), 16500, 25)
    light((25, 16, 33), (0, 0, 0), 5400, 28)
