"""Build the four-state paper traffic light on the shared tabletop.

Purpose: Give the publication an editable scene of the full signal cycle, its paper button and its current-state arrow.
Scope: Read centimetres from out/geometry.json and place the paper parts; the static model shows the signal states and
    their placement. Press and release handling is tested separately using the paper procedure.
Usage: Run make model traffic-lights or make render traffic-lights from the repository root.
Outputs: Populate the shared Blender scene and report lamp spacing, card clearance and the pointer position.
Failure: Raise an error on misplaced parts or insufficient clearance before the scene is published.
Used by: The publication builder via tools/studio.py.
"""

from itertools import pairwise
from math import isclose

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _bounds(obj):
    """Measure world limits of a finished paper part or ink circle."""
    graph = bpy.context.evaluated_depsgraph_get()
    obj = obj.evaluated_get(graph)
    points = [obj.matrix_world @ Vector(vertex) for vertex in obj.bound_box]
    return tuple((min(axis), max(axis)) for axis in zip(*points))


def _ink(name, x, y, z, radius, pigment):
    """Lay a thin filled marker circle above the card face."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=radius, depth=0.006, location=(x, y, z + 0.003))
    mark = bpy.context.object
    mark.name = name
    mark.data.materials.append(pigment)
    return mark


def _number(value, x, y, z, size, ink):
    """Write the card number flat on the card, centred on the given point."""
    bpy.ops.object.text_add()
    digit = bpy.context.object
    digit.name = f"Card number {value}"
    digit.data.body = str(value)
    digit.data.size = size
    digit.data.offset = 0.02
    digit.data.materials.append(ink)
    bpy.ops.object.convert(target="MESH")
    bpy.ops.object.origin_set(type="ORIGIN_GEOMETRY", center="BOUNDS")
    digit.location = (x, y, z + 0.004)
    return digit


def assemble() -> None:
    """Set out four cards, a pointer and a button and verify their mesh clearances."""
    d = dimensions()
    width, length, thickness = d["card_width"], d["card_length"], d["card_thickness"]
    pitch = width + d["card_gap"]
    stock = material("Ivory card stock", (0.83, 0.79, 0.67), (23, 24, 20), 0.004)
    pigments = [
        material(name, color, (18, 19, 20), 0.002)
        for name, color in zip(
            ("Red marker", "Yellow marker", "Green marker", "Circle outline"),
            ((0.6, 0.008, 0.012), (0.95, 0.42, 0.005), (0.008, 0.3, 0.08), (0.12, 0.2, 0.28)),
        )
    ]
    blank = material("Uncoloured paper", (0.95, 0.95, 0.93), (23, 24, 20), 0.002)
    writing = material("Blue marker", (0.03, 0.12, 0.38), (18, 19, 20), 0.002)
    cards = []
    for index, active in enumerate(((0,), (0, 1), (2,), (1,)), start=1):
        x = (index - 2.5) * pitch
        card = box(f"Signal card {index}", (x, 1, thickness / 2), (width, length, thickness), stock, 0.012)
        cards.append(card)
        (left, right), (near, far), (_, top) = _bounds(card)
        previous = far
        _number(index, left + 0.85, far - 1.1, top, d["number_size"], writing)
        for position in range(3):
            y = 1 + (1 - position) * d["light_spacing"]
            pigment = pigments[position if position in active else 3]
            circle = _ink(
                "Lit circle" if position in active else "Unlit circle", x, y, top, d["light_diameter"] / 2, pigment
            )
            (west, east), (south, north), (base, _) = _bounds(circle)
            if not (
                left < west < east < right and near < south < north < previous and isclose(base, top, abs_tol=1e-5)
            ):
                raise ValueError(f"Signal card {index} has a circle crossing an edge or another circle")
            previous = south
            if position not in active:
                _ink("Uncoloured centre", x, y, top + 0.004, d["light_diameter"] / 2 - 0.08, blank)

    for left_card, right_card in pairwise(cards):
        if not isclose(_bounds(right_card)[0][0] - _bounds(left_card)[0][1], d["card_gap"], abs_tol=1e-5):
            raise ValueError("The laid out cards must have equal, clear gaps")

    # Cut the marker from paper as a single triangle, aligned below the first card.
    x = cards[0].location.x
    arrow_width = d["arrow_width"]
    arrow_length = d["arrow_length"]
    tip = _bounds(cards[0])[1][0] - 0.4
    vertices = [(x - arrow_width / 2, tip - arrow_length, 0), (x + arrow_width / 2, tip - arrow_length, 0), (x, tip, 0)]
    mesh = bpy.data.meshes.new("Paper arrow")
    mesh.from_pydata(vertices, [], [(0, 1, 2)])
    mesh.update()
    arrow = bpy.data.objects.new("Current signal marker", mesh)
    bpy.context.collection.objects.link(arrow)
    arrow.data.materials.append(material("Blue paper", (0.012, 0.1, 0.38), (22, 23, 26), 0.003))
    arrow.modifiers.new("Paper thickness", "SOLIDIFY").thickness = -thickness
    (start, end), (_, far), _ = _bounds(arrow)
    (left, right), (near, _), _ = _bounds(cards[0])
    if not (left < start < x < end < right and far < near):
        raise ValueError("The paper arrow must point at card 1 without touching it")

    button_size = d["button_size"]
    button = box(
        "Button card", (cards[-1].location.x, -5.85, thickness / 2), (button_size, button_size, thickness), stock, 0.012
    )
    _ink("Drawn button", button.location.x, button.location.y, thickness, button_size * 0.35, pigments[1])
    if _bounds(button)[1][1] >= _bounds(cards[-1])[1][0]:
        raise ValueError("The button must fit below the card row without overlap")
    print(
        f"Traffic light fit verified: four {width:g} × {length:g} cm cards, {d['card_gap']:g} cm gaps, "
        f"{d['light_diameter']:g} cm lamps, {arrow_width:g} × {arrow_length:g} cm arrow centred below card 1"
    )

    surface = material("Light birch worktop", (0.63, 0.45, 0.27), (2, 12, 14), 0.018)
    box("Table", (0, 0, -1), (130, 120, 2), surface, 0.09)
    light((-30, 8, 36), (0, 0, 0), 18000, 25)
    light((26, -20, 33), (0, 0, 0), 10000, 28)
