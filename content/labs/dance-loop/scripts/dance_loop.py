"""Lay out dance cards and verify the clearance of the written instructions.

Purpose: Model a literal eight-card dance and three cards that express repetitions
    of the same two gestures, with readable symbols on every card at scale.
Scope: Inspect the dimensions, tabletop contact and separation of the cards and
    fit of their printed marks. The gestures are performed by a child at the table.
Usage: Run make model dance-loop or make render dance-loop from the repository root.
Outputs: Add cream movement cards, purple loop cards, ink and lights to the
    shared studio. Report tightest gaps and compare the written gesture orders.
Failure: Raise ValueError if any card overlaps, leaves the tabletop or has missing
    or misplaced ink, or if any comparison changes the sequence.
Used by: The Blender studio for lab, chapter and book opening images.
"""

from itertools import combinations
from math import cos, isclose, pi, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _symbol(name, x, y, z, radius, sides, ink):
    """Place a filled circle or upright triangle on a card."""
    vertices = [
        (x + radius * cos(pi / 2 + i * 2 * pi / sides), y + radius * sin(pi / 2 + i * 2 * pi / sides), z)
        for i in range(sides)
    ]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], [list(range(sides))])
    shape = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(shape)
    shape.data.materials.append(ink)
    return shape


def _label(x, y, z, size, repeats, ink):
    """Set a repeat count below the pair of gestures it controls."""
    number = bpy.data.curves.new("Repeat count", "FONT")
    number.body = f"×{repeats}"
    number.align_x = "CENTER"
    number.align_y = "CENTER"
    number.size = size
    text = bpy.data.objects.new("Repeat count", number)
    text.location = (x, y, z)
    bpy.context.collection.objects.link(text)
    text.data.materials.append(ink)
    return text


def _check_fit(cards):
    """Check that the evaluated cards rest separately and keep the ink on the stock."""
    graph = bpy.context.evaluated_depsgraph_get()

    def bounds(obj):
        """Measure an evaluated part in world coordinates."""
        part = obj.evaluated_get(graph)
        corners = [part.matrix_world @ Vector(vertex) for vertex in part.bound_box]
        return [(min(axis), max(axis)) for axis in zip(*corners)]

    card_boxes = [bounds(card) for card, _ in cards]
    gap = min(
        max(max(a[0], b[0]) - min(a[1], b[1]) for a, b in zip(left[:2], right[:2]))
        for left, right in combinations(card_boxes, 2)
    )
    if gap <= 0:
        raise ValueError("Cards must have room between them")
    margin = float("inf")
    for (_, marks), footprint in zip(cards, card_boxes):
        if not isclose(footprint[2][0], 0, abs_tol=1e-5):
            raise ValueError("Cards must rest on the table")
        for mark in marks:
            area = bounds(mark)
            margin = min(margin, *(min(a[0] - b[0], b[1] - a[1]) for a, b in zip(area[:2], footprint[:2])))
    if margin <= 0:
        raise ValueError("A mark crosses a card edge")
    print(f"{len(cards)} cards: {gap:.3f} cm minimum gap, {margin:.3f} cm minimum ink margin")


def assemble() -> None:
    """Set out the literal dance above three one-card versions of its repeated pair."""
    d = dimensions()
    card, gap, thick = d["card"], d["gap"], d["thickness"]
    pitch = card + gap
    table = material("Dusty plum wood", (0.32, 0.13, 0.18), (0.2, 5, 6), 0.01)
    cream = material("Cream card", (0.94, 0.84, 0.64), (17, 17, 17), 0.004)
    violet = material("Lavender card", (0.65, 0.56, 0.86), (17, 17, 17), 0.004)
    ink = material("Plum ink", (0.071, 0.019, 0.08), (9, 9, 9), 0.002)
    teal = material("Teal ink", (0.02, 0.17, 0.17), (9, 9, 9), 0.002)
    box("Table", (0, 0, -1), (160, 160, 2), table, 0.1)

    moves = ["Clap", "Tap"] * 4
    cards = []
    for i, move in enumerate(moves):
        x, y = (i - 3.5) * pitch, 0.7 * pitch
        stock = box(f"{move} card", (x, y, thick / 2), (card, card, thick), cream, thick / 4)
        mark = _symbol(move, x, y, thick + 0.002, 0.27 * card, 32 if move == "Clap" else 3, teal)
        cards.append((stock, [mark]))
    for repeats in (2, 3, 4):
        x, y = (repeats - 3) * pitch, -0.65 * pitch
        z = thick + 0.002
        stock = box("Loop card", (x, y, thick / 2), (card, card, thick), violet, thick / 4)
        circle = _symbol("Clap", x - 0.21 * card, y + 0.20 * card, z, 0.13 * card, 32, teal)
        triangle = _symbol("Tap", x + 0.21 * card, y + 0.20 * card, z, 0.15 * card, 3, teal)
        count = _label(x, y - 0.16 * card, z, 0.40 * card, repeats, ink)
        cards.append((stock, [circle, triangle, count]))
        expanded = [circle.name.split(".")[0], triangle.name.split(".")[0]] * repeats
        if moves[: 2 * repeats] != expanded:
            raise ValueError(f"Loop {repeats} does not match the gesture row")
        print(f"Repeat {repeats}: {len(expanded)} gestures match in order")
    _check_fit(cards)
    light((-20, 15, 32), (0, 0, 0), 16000, 25)
    light((22, -21, 33), (0, 0, 0), 8400, 20)
