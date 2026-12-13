"""Build the standing houses and removable tracing-paper screen used to model fog.

Purpose: Illustrate the stationary pattern and screen with an independently measured gap.
Scope: Make a cardboard frame, a three-house target and two book supports. Check the fit of all three
    layer counts and show one translucent sheet in the final scene. The remaining paper stays removable.
Usage: Run make model fog-visibility or make render fog-visibility from the repository root.
Outputs: Add the frame, scenery, sheet and book stands as editable objects in the shared Blender studio.
Failure: Raise a fit error if a layer leaves the frame, the window crops the aligned target or a stand fails to meet its card.
Used by: The shared studio for the fog activity. This scene does not calculate the visibility threshold of fog or tracing paper.
"""

from math import isclose

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _bounds(obj):
    """Measure the world-coordinate envelope of each finished piece."""
    return [
        (min(values), max(values)) for values in zip(*(obj.matrix_world @ Vector(vertex) for vertex in obj.bound_box))
    ]


def _house(x, y, d, ink, name):
    """Draw a five-sided house with paper visible through its outline."""
    half = d["house_width"] / 2
    bottom, eave, peak = d["house_baseline"], d["roof_base"], d["roof_peak"]
    points = [(x - half, y, bottom), (x + half, y, bottom), (x + half, y, eave), (x, y, peak), (x - half, y, eave)]
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = 0.072
    curve.bevel_resolution = 2
    outline = curve.splines.new("POLY")
    outline.points.add(len(points) - 1)
    for point, position in zip(outline.points, points):
        point.co = (*position, 1)
    outline.use_cyclic_u = True
    obj = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(obj)
    curve.materials.append(ink)
    return obj


def _paper_material():
    """Give the tracing sheet a cloudy finish with soft transmitted light."""
    tracing = material("Tracing vellum", (0.79, 0.82, 0.79), (14, 14, 1), 0.006, 0.62)
    nodes = tracing.node_tree.nodes
    links = tracing.node_tree.links
    shader = nodes.get("Principled BSDF")
    shader.inputs["Transmission Weight"].default_value = 0.92
    shader.inputs["IOR"].default_value = 1.43
    translucent = nodes.new("ShaderNodeBsdfTranslucent")
    translucent.inputs["Color"].default_value = (0.85, 0.92, 0.96, 1)
    mix = nodes.new("ShaderNodeMixShader")
    mix.inputs[0].default_value = 0.24
    links.new(shader.outputs[0], mix.inputs[1])
    links.new(translucent.outputs[0], mix.inputs[2])
    # Preserve a subdued view of the landmarks so the screen reads as tracing paper in the opening.
    transparent = nodes.new("ShaderNodeBsdfTransparent")
    finish = nodes.new("ShaderNodeMixShader")
    finish.inputs[0].default_value = 0.22
    links.new(mix.outputs[0], finish.inputs[1])
    links.new(transparent.outputs[0], finish.inputs[2])
    links.new(finish.outputs[0], nodes.get("Material Output").inputs["Surface"])
    return tracing


def assemble() -> None:
    """Install two upright cards and check the window and layer positions."""
    d = dimensions()
    width, height, thick = d["card"]
    window_w, window_h = d["window"]
    sheet_w, sheet_h, sheer = d["tracing"]
    gap = d["gap"]
    book_width, book_depth, book_height = d["book"]
    mat = material("Ochre cardboard", (0.58, 0.36, 0.15), (10, 10, 10), 0.025)
    white = material("Drawing card", (0.93, 0.91, 0.82), (16, 16, 16), 0.008)
    teal = material("Cloth book cover", (0.036, 0.21, 0.27), (10, 10, 10), 0.017)
    purple = material("Cloth book cover", (0.18, 0.11, 0.29), (10, 10, 10), 0.017)
    pages = material("Page edges", (0.77, 0.67, 0.51), (2, 4, 60), 0.01)
    tape = material("Paper tape", (0.84, 0.63, 0.27), (2, 2, 5), 0.006)
    deck = material("Dusty blue work surface", (0.39, 0.49, 0.59), (1, 1, 1), 0.018)
    target_y = gap + thick
    table = box("Table", (0, gap / 2, -0.55), (160, 160, 1.1), deck, 0)

    cards = []
    border = (height - window_h) / 2
    for side in (-1, 1):
        upright = (width - window_w) / 2
        box("Cardboard upright", (side * (window_w + upright) / 2, 0, height / 2), (upright, thick, height), mat, 0.02)
        rail_z = height / 2 + side * (window_h + border) / 2
        cards.append(box("Cardboard window rail", (0, 0, rail_z), (window_w, thick, border), mat, 0.02))
    board = box("Houses on white card", (0, target_y, height / 2), (width, thick, height), white, 0.019)
    cards.append(board)

    books = []
    for y, cloth in ((0, teal), (target_y, purple)):
        centre_y = y + thick / 2 + book_depth / 2
        stack = box("Paperback page block", (0, centre_y, book_height / 2), d["book"], pages, 0.08)
        books.append(stack)
        for z in (0.07, book_height - 0.07):
            box("Book cover", (0, centre_y, z), (book_width + 0.25, book_depth, 0.14), cloth, 0.041)
        for x in (-7.7, 7.7):
            box("Tape at foot of card", (x, y - thick / 2 - 0.014, 1.2), (2.1, 0.028, 1.9), tape, 0.008)

    houses = []
    for i, x in enumerate(d["house_centres"]):
        color = (0.035, 0.28, 0.65)[i]
        ink = material("Outline shade", (color, color * 0.97, color * 0.95), (6, 6, 6), 0)
        houses.append(_house(x, target_y - thick / 2 - 0.027, d, ink, ("Ink", "Dark pencil", "Faint pencil")[i]))
    tracing = _paper_material()
    sheets = []
    for i in range(3):
        sheet_y = thick / 2 + sheer * (i + 0.5)
        layer = box(f"Tracing-paper layer {i + 1}", (0, sheet_y, sheet_h / 2), (sheet_w, sheer, sheet_h), tracing, 0)
        layer.hide_render = i > 0
        layer.hide_viewport = i > 0
        sheets.append(layer)

    bpy.context.view_layer.update()
    for part in (*books, cards[0], board):
        if not isclose(_bounds(part)[2][0], _bounds(table)[2][1], abs_tol=0.0001):
            raise ValueError("Each stand and the bottom of each panel must reach the table")
    measured_gap = _bounds(board)[1][0] - _bounds(cards[0])[1][1]
    if not isclose(measured_gap, gap, abs_tol=0.0001):
        raise ValueError(f"The inside panel faces must be {gap} cm apart, measured {measured_gap:.4f}")
    for house in houses:
        (left, right), _, (bottom, top) = _bounds(house)
        if not (-window_w / 2 < left < right < window_w / 2 and border < bottom < top < height - border):
            raise ValueError("The outlines must fit inside the window in a straight-on view")
    for layer in sheets:
        (left, right), (near, far), (bottom, top) = _bounds(layer)
        if not (left <= -window_w / 2 and right >= window_w / 2 and bottom < border < height - border < top):
            raise ValueError("Each layer must cover the whole window")
        if not (thick / 2 - 0.0001 <= near < far < _bounds(board)[1][0]):
            raise ValueError("The layer must stay in the window plane in front of the houses")
    print(f"Open window: {window_w} × {window_h} cm; gap {measured_gap:.2f} cm; all three {sheer} cm sheets cover it")
    light((-19, -15, 44), (0, 7, 5), 2600, 21)
    light((15, 27, 38), (0, 8, 4), 1700, 20)
