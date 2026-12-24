"""Lay out the house drawing and the loose tracing-paper sheets that model fog.

Purpose: Show the finished drawing with the first sheet pulled back from the three houses.
Scope: Read the paper sizes in centimetres. Check that the outlines are equal, separate and on the card,
    and that one sheet laid edge to edge covers all of them.
Usage: Run make model fog-visibility or make render fog-visibility from the repository root.
Outputs: Add the card, outlines, six sheets, tabletop and lighting to the shared Blender studio.
Failure: Raise ValueError if an outline has the wrong size, touches its neighbour or leaves the card.
Used by: The shared studio for the fog activity. It does not calculate how many sheets hide a line.
"""

from math import isclose

import bpy
from geometry import box_bounds
from studio import box, dimensions, light, material


def _house(left, d, ink, weight, name):
    """Draw a five-sided house lying on the card."""
    base, width = d["house_base"], d["house_width"]
    eave, peak = base + d["wall_height"], base + d["house_height"]
    middle = left + width / 2
    points = [(left, base), (left + width, base), (left + width, eave), (middle, peak), (left, eave)]
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = weight
    curve.bevel_resolution = 2
    outline = curve.splines.new("POLY")
    outline.points.add(len(points) - 1)
    for point, (x, y) in zip(outline.points, points):
        point.co = (x, y, 0, 1)
    outline.use_cyclic_u = True
    obj = bpy.data.objects.new(name, curve)
    # Flatten the round line so that it reads as ink and leaves the sheet on the card.
    obj.scale.z = 0.02
    obj.location.z = d["card"][2]
    bpy.context.collection.objects.link(obj)
    curve.materials.append(ink)
    return obj


def _paper_material():
    """Give the tracing sheet a cloudy finish that keeps the lines below in view."""
    tracing = material("Tracing vellum", (0.79, 0.84, 0.86), (14, 14, 1), 0.006, 0.62)
    nodes = tracing.node_tree.nodes
    links = tracing.node_tree.links
    clear = nodes.new("ShaderNodeBsdfTransparent")
    finish = nodes.new("ShaderNodeMixShader")
    finish.inputs[0].default_value = 0.45
    links.new(nodes.get("Principled BSDF").outputs[0], finish.inputs[1])
    links.new(clear.outputs[0], finish.inputs[2])
    links.new(finish.outputs[0], nodes.get("Material Output").inputs["Surface"])
    return tracing


def _check_fit(d, card, houses):
    """Compare the outlines with the card and with a sheet laid edge to edge on it."""
    (card_left, card_right), (card_near, card_far), _ = box_bounds(card)
    sheet_w, sheet_h, _ = d["tracing"]
    if sheet_w < card_right - card_left - 1e-4 or sheet_h < card_far - card_near - 1e-4:
        raise ValueError("One sheet must cover the whole card")
    edge = card_left
    for house, weight in houses:
        (left, right), (near, far), _ = box_bounds(house)
        size = (right - left - 2 * weight, far - near - 2 * weight)
        if not all(isclose(a, b, abs_tol=0.08) for a, b in zip(size, (d["house_width"], d["house_height"]))):
            raise ValueError(f"The outline measures {size[0]:.2f} × {size[1]:.2f} cm")
        if left < edge + 1 or right > card_right - 1 or near < card_near + 1 or far > card_far - 1:
            raise ValueError("The outlines must stay apart and on the card")
        edge = right


def assemble() -> None:
    """Place the drawing, the first sheet and the stack on a table."""
    d = dimensions()
    width, height, thick = d["card"]
    sheet_w, sheet_h, sheer = d["tracing"]
    table = material("Pale wood tabletop", (0.68, 0.47, 0.27), (2, 30, 2), 0.018)
    white = material("Drawing card", (0.93, 0.91, 0.82), (16, 16, 16), 0.008)
    box("Table", (0, 0, -0.55), (160, 160, 1.1), table, 0)
    card = box("Houses on white card", (width / 2, height / 2, thick / 2), (width, height, thick), white, 0)

    houses = []
    looks = (("Marker ink", 0.03, 0.15), ("Firm pencil", 0.2, 0.09), ("Light pencil", 0.5, 0.07))
    for left, (name, tone, weight) in zip(d["house_lefts"], looks, strict=True):
        ink = material(name, (tone, tone, tone * 1.05), (6, 6, 6), 0)
        houses.append((_house(left, d, ink, weight, name), weight))

    tracing = _paper_material()
    shift_x, shift_y = d["first_sheet_shift"]
    size = (sheet_w, sheet_h, sheer)
    lift = thick + 0.004 + sheer / 2
    box("First tracing sheet", (shift_x + width / 2, shift_y + height / 2, lift), size, tracing, 0)
    left, near = d["stack_corner"]
    for i in range(d["layers"] - 1):
        place = (left + sheet_w / 2 - 0.3 * i, near + sheet_h / 2 + 0.3 * i, sheer * (i + 0.5))
        box(f"Tracing sheet {i + 2}", place, size, tracing, 0)

    bpy.context.view_layer.update()
    _check_fit(d, card, houses)
    print(
        f"Three {d['house_width']} × {d['house_height']} cm houses fit; each {sheet_w} × {sheet_h} cm sheet covers the card"
    )
    light((-14, 24, 44), (12, 2, 0), 4300, 21)
    light((46, -26, 38), (12, 0, 0), 2600, 20)
