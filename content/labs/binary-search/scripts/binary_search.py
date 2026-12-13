"""Lay out a sorted row of seven number cards.

Purpose: Give the child a face-up reference for preparing each search at the table.
Scope: Read the card and pencil measurements in centimetres from out/geometry.json.
    The same face-up starting row serves every target. Moving a rejected card away
    or turning a card face down in place requires no extra room within the row.
Usage: Run make model binary-search or make render binary-search at the project root.
Outputs: Add seven labelled cards, a pencil, a tabletop and lights to the studio.
    Print the measured size, number clearance and gap between adjacent cards.
Failure: Raise ValueError on overlapping cards, oversize numbers or wrong dimensions.
Used by: The shared Blender studio for the local model and illustrated lab opening.
"""

from math import isclose, pi

import bpy
from studio import box, dimensions, light, material


def _check_fit(d, cards):
    """Measure finished card meshes and the ink actually inside each edge."""
    graph = bpy.context.evaluated_depsgraph_get()

    def bounds(obj):
        """Measure the mesh in tabletop coordinates, including modifiers."""
        part = obj.evaluated_get(graph)
        points = [part.matrix_world @ vertex.co for vertex in part.data.vertices]
        return [(min(axis), max(axis)) for axis in zip(*points)]

    def check(label, actual, expected):
        """Allow for Blender's single-precision mesh coordinates."""
        if not isclose(actual, expected, abs_tol=1e-5):
            raise ValueError(f"{label}: measured {actual:g} cm, expected {expected:g} cm")

    previous = None
    for card, number in cards:
        (left, right), (low, high), (base, top) = bounds(card)
        (x0, x1), (y0, y1), (z, _) = bounds(number)
        check("Width", right - left, d["width"])
        check("Height", high - low, d["height"])
        check("Table contact", base, 0)
        check("Card stock", top, d["thickness"])
        check("Row alignment", (high + low) / 2, 0)
        check("Ink offset", z - top, 0.001)
        margin = min(x0 - left, right - x1, y0 - low, high - y1)
        if margin <= 0:
            raise ValueError(f"{number.name} extends beyond its card")
        if previous is not None:
            check("Card gap", left - previous, d["gap"])
        previous = right
        print(f"{card.name}: {right - left:g} × {high - low:g} cm, minimum margin {margin:.3f} cm")
    print(f"Verified {len(cards) - 1} gaps of {d['gap']:g} cm")


def assemble() -> None:
    """Centre the labels and place a sharpened pencil above the sorted cards."""
    d = dimensions()
    width, height, thickness = d["width"], d["height"], d["thickness"]
    if min(width, height, thickness, d["gap"], d["number_size"]) <= 0:
        raise ValueError("Use positive card dimensions, type size and spacing")
    stock = material("Sunflower card", (1, 0.65, 0.09), (19, 19, 19), 0.009)
    graphite = material("Graphite", (0.023, 0.032, 0.055), (30, 30, 30), 0.003)
    cards = []
    for i, value in enumerate((1, 3, 4, 7, 10, 12, 15)):
        x = (i - 3) * (width + d["gap"])
        card = box(f"Card {value}", (x, 0, thickness / 2), (width, height, thickness), stock, 0.014)
        bpy.ops.object.text_add()
        number = bpy.context.object
        number.name = f"Number {value}"
        number.data.body = str(value)
        number.data.size = d["number_size"]
        number.data.materials.append(graphite)
        # Use the visible strokes for centring, so narrow digits have even margins.
        bpy.ops.object.convert(target="MESH")
        bpy.ops.object.origin_set(type="ORIGIN_GEOMETRY", center="BOUNDS")
        number.location = (x, 0, thickness + 0.001)
        cards.append((card, number))
    _check_fit(d, cards)

    paint = material("Coral lacquer", (0.96, 0.075, 0.018), (3, 12, 12), 0.004)
    cedar = material("Cedar", (0.9, 0.56, 0.27), (12, 12, 1), 0.012)
    radius = d["pencil_radius"]
    x = -d["pencil_length"] / 2
    for length, left, right, finish in (
        (0.35, 0.02, 0.1, graphite),
        (1.45, 0.1, radius, cedar),
        (d["pencil_length"] - 1.8, radius, radius, paint),
    ):
        bpy.ops.mesh.primitive_cone_add(
            vertices=24,
            radius1=left,
            radius2=right,
            depth=length,
            location=(x + length / 2, height / 2 + 1.6, radius),
            rotation=(0, pi / 2, 0),
        )
        bpy.context.object.data.materials.append(finish)
        x += length
    desk = material("Teal wood", (0.021, 0.17, 0.2), (0.15, 8, 8), 0.023)
    box("Desk", (0, 0, -1), (120, 100, 2), desk, 0.1)
    light((-25, 17, 31), (0, 0, 0), 10200, 13)
    light((25, -22, 38), (0, 0, 0), 8000, 27)
