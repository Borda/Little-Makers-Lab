"""Build the position cards and score strip for the paper tilt counter.

Purpose: Give the publication an editable view of the paper readings, including the drawings on both sides.
Scope: Read centimetres from out/geometry.json and place the paper parts; the static model shows five sample positions
    from the middle row of the card and the strip used to track position and score. The board drawings are symbols with a nominal angle, independent of any sensor.
Usage: Run make model tilt-counter or make render tilt-counter from the repository root.
Outputs: Populate the shared Blender scene and report the spacing, fit and orientation of the marks on each card.
Failure: Raise an error on misplaced marks or insufficient clearance before the scene is published.
Used by: The publication builder via tools/studio.py.
"""

from itertools import pairwise
from math import isclose, radians

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _bounds(obj):
    """Measure world limits of a finished card or marker stroke."""
    graph = bpy.context.evaluated_depsgraph_get()
    obj = obj.evaluated_get(graph)
    points = [obj.matrix_world @ Vector(vertex) for vertex in obj.bound_box]
    return tuple((min(axis), max(axis)) for axis in zip(*points))


def _face(d, card, front, tilted, board_ink, reference_ink):
    """Draw the board and its horizontal reference line on one face."""
    depth = d["mark_thickness"]
    (left, right), (near, far), (bottom, top) = _bounds(card)
    x, y = card.location.x, card.location.y
    direction = 1 if front else -1
    plane = top if front else bottom
    z = plane + direction * depth / 2
    reference = box(
        "Level reference", (x, y - direction * 1.15, z), (d["reference_mark"], 0.09, depth), reference_ink, 0
    )
    board = box("Board position", (x, y + direction * 0.45, z), (d["board_mark"], 0.42, depth), board_ink, 0)
    angle = radians(d["tilt_degrees"]) if tilted else 0
    board.rotation_euler.z = direction * angle

    # Test the rotated board footprint and its separation from the line on both faces.
    for mark in (reference, board):
        (west, east), (south, north), (base, roof) = _bounds(mark)
        if not (
            left < west < east < right
            and near < south < north < far
            and isclose(base if front else roof, plane, abs_tol=1e-5)
        ):
            raise ValueError(f"{mark.name} extends beyond a card or floats off its face")
    board_near, board_far = _bounds(board)[1]
    reference_near, reference_far = _bounds(reference)[1]
    if (front and board_near <= reference_far) or (not front and board_far >= reference_near):
        raise ValueError("The drawn board crosses its horizontal reference")


def assemble() -> None:
    """Set out reading row 2 and verify front and back marks fit every card."""
    d = dimensions()
    side, thickness, depth = d["card_side"], d["card_thickness"], d["mark_thickness"]
    if not 0 < d["tilt_degrees"] < 45:
        raise ValueError("Keep the board angle distinct from horizontal and within a small printed square")
    stock = material("Off-white cardstock", (0.89, 0.86, 0.76), (19, 20, 23), 0.004)
    orange = material("Coral pencil", (0.83, 0.11, 0.027), (14, 16, 23), 0.003)
    blue = material("Blue pencil", (0.04, 0.27, 0.59), (14, 16, 23), 0.003)
    grey = material("Graphite guideline", (0.16, 0.21, 0.26), (14, 16, 23), 0.003)
    cards = []
    for index, tilted in enumerate((True, True, False, True, True)):
        x = (index - 2) * (side + d["card_gap"])
        card = box(f"Reading card {index + 1}", (x, 0, depth + thickness / 2), (side, side, thickness), stock, 0.015)
        cards.append(card)
        (left, right), (near, far), _ = _bounds(card)
        if not (isclose(right - left, side, abs_tol=1e-5) and isclose(far - near, side, abs_tol=1e-5)):
            raise ValueError("Every reading card must be square and the same size")
        _face(d, card, True, tilted, orange if tilted else blue, grey)
        _face(d, card, False, not tilted, blue if tilted else orange, grey)

    for left, right in pairwise(cards):
        if not isclose(_bounds(right)[0][0] - _bounds(left)[0][1], d["card_gap"], abs_tol=1e-5):
            raise ValueError("The reading cards must sit in a row without touching")
    print(
        f"Tilt counter fit verified: five {side:g} × {side:g} cm two-sided cards, {d['card_gap']:g} cm gaps, "
        f"{d['board_mark']:g} cm horizontal and {d['tilt_degrees']:g}° slanted marks clear on both faces"
    )

    # Keep the reference positions together on the left and leave the right side for running scores.
    strip_x, strip_y = d["strip_length"], d["strip_width"]
    y = -side / 2 - d["card_gap"] - strip_y / 2
    strip = box("Score strip", (0, y, thickness / 2), (strip_x, strip_y, thickness), stock, 0.015)
    (left, right), (near, far), (_, top) = _bounds(strip)
    if far >= _bounds(cards[0])[1][0]:
        raise ValueError("The score strip and sample row overlap")
    for x, angle in ((left + 1.7, 0), (left + 4.7, radians(d["tilt_degrees"]))):
        mark = box("Previous position", (x, y, top + depth / 2), (2, 0.3, depth), grey, 0)
        mark.rotation_euler.z = angle
        (west, east), (south, north), _ = _bounds(mark)
        if not (left < west < east < right and near < south < north < far):
            raise ValueError("The reference mark extends beyond the score strip")
    print(f"Checked {strip_x:g} × {strip_y:g} cm score strip with distinct reference marks")

    surface = material("Pale blue work mat", (0.27, 0.49, 0.59), (13, 14, 9), 0.018)
    box("Table", (0, 0, -1), (130, 120, 2), surface, 0.1)
    light((-17, -16, 27), (0, 0, 0), 4000, 22)
    light((17, 13, 25), (0, 0, 0), 2300, 17)
