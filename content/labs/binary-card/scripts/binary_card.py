"""Build a four-place counting card with hinged paper flaps.

Purpose: Show how visible and covered place values look on one card before a new target.
Scope: Read the board, flap, tape and glyph dimensions in centimetres from out/geometry.json.
    Two flaps hide 8 and 1 while two lie open above their fields. Ink has a small display
    offset. Every flap is closed for measurement before two of them turn about the top edge
    to show the example sum of six.
Usage: Run make model binary-card or make render binary-card from the project root.
Outputs: Add the board, paper flaps, tape hinges, marks, tabletop and lighting to the studio.
    Print the measured field clearance, the lip for a finger and the overlap beyond each glyph.
Failure: Raise ValueError when a glyph sticks out from a flap or touches its tape, or when a flap
    crosses a field line or misses the table once open.
Used by: The shared Blender studio for the model and realistic opening illustration.
"""

from math import isclose

import bpy
from geometry import mesh_bounds
from studio import box, dimensions, light, material


def assemble() -> None:
    """Check all four closed flaps, then open two for the example."""
    d = dimensions()
    width, height, thickness = d["width"], d["height"], d["thickness"]
    flap_width, flap_height, flap_thickness = d["flap_width"], d["flap_height"], d["flap_thickness"]
    tape_width, tape_thickness = d["tape_width"], d["tape_thickness"]
    if min(d.values()) <= 0:
        raise ValueError("Use positive board, flap, tape and glyph dimensions")
    field = width / 4
    paper = material("Warm white card stock", (0.93, 0.81, 0.59), (25, 25, 25), 0.009)
    tape = material("Paper tape", (0.93, 0.78, 0.36), (30, 30, 30), 0.004)
    flap_paper = material("Terracotta scrap", (0.8, 0.15, 0.053), (25, 25, 25), 0.006)
    ink = material("Graphite", (0.018, 0.028, 0.038), (30, 30, 30), 0.003)
    board = box("Base card", (0, 0, thickness / 2), (width, height, thickness), paper, 0)
    (board_left, board_right), (board_low, board_high), (base, top) = mesh_bounds(board)
    for actual, expected in (
        (base, 0),
        (top, thickness),
        (board_right - board_left, width),
        (board_high - board_low, height),
    ):
        if not isclose(actual, expected, abs_tol=1e-5):
            raise ValueError("The base card must match its dimensions and rest on the table")
    for i in range(1, 4):
        box("Field divider", ((i - 2) * field, 0, top + 0.001), (0.03, height, 0.001), ink, 0)

    for i, value in enumerate((8, 4, 2, 1)):
        x = (i - 1.5) * field
        bpy.ops.object.text_add()
        digit = bpy.context.object
        digit.name = f"Number {value}"
        digit.data.body = str(value)
        digit.data.size = d["number_size"]
        digit.data.materials.append(ink)
        bpy.ops.object.convert(target="MESH")
        bpy.ops.object.origin_set(type="ORIGIN_GEOMETRY", center="BOUNDS")
        digit.location = (x, 0, top + 0.001)
        # The tape lies between the card and the closed flap, so the flap rests on both of its halves.
        flap = box(
            f"Flap {value}",
            (x, board_high - flap_height / 2, top + 2 * tape_thickness + flap_thickness / 2),
            (flap_width, flap_height, flap_thickness),
            flap_paper,
            0,
        )
        (left, right), (low, high), _ = mesh_bounds(flap)
        (x0, x1), (y0, y1), _ = mesh_bounds(digit)
        overlap = min(x0 - left, right - x1, y0 - low, high - y1)
        side = min(left - (x - field / 2), (x + field / 2) - right)
        lip = low - board_low
        below_tape = board_high - tape_width / 2 - y1
        if min(overlap, side, lip, below_tape) <= 0 or not isclose(high, board_high, abs_tol=1e-5):
            raise ValueError(f"Flap {value} must hang from the top edge and hide its number within its field")
        print(
            f"Field {value}: {side:.2f} cm to a line, {lip:.2f} cm lip, {overlap:.2f} cm past glyph, "
            f"{below_tape:.2f} cm glyph below tape"
        )
        # Turn two flaps by half a circle about the top edge, so that they lie on the table behind the card.
        if value in (4, 2):
            flap.location.y = 2 * board_high - flap.location.y
            flap.location.z = flap_thickness / 2
            (open_left, open_right), (open_low, _), (bottom, _) = mesh_bounds(flap)
            if (
                open_low < board_high - 1e-5
                or not isclose(bottom, 0, abs_tol=1e-5)
                or min(open_left - (x - field / 2), (x + field / 2) - open_right) <= 0
            ):
                raise ValueError(f"Open flap {value} must lie flat behind its own field")
            box(
                f"Tape hinge {value}",
                (x, board_high, top + tape_thickness / 2),
                (flap_width, tape_width, tape_thickness),
                tape,
                0,
            )

    desk = material("Blue tabletop", (0.021, 0.17, 0.25), (0.13, 9, 9), 0.012)
    box("Table", (0, 0, -1), (120, 100, 2), desk, 0.1)
    light((-25, 17, 31), (0, 0, 0), 10200, 13)
    light((25, -22, 38), (0, 0, 0), 8000, 27)
