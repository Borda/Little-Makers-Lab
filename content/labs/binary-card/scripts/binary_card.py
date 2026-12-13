"""Build a four-place counting card with movable paper covers.

Purpose: Show how visible and covered place values look on one card before a new target.
Scope: Read the board, cover and glyph dimensions in centimetres from out/geometry.json.
    Two covers hide 8 and 1 while two lie below the open fields. Ink has a small display
    offset. The covers are centred in all four fields for measurement before showing
    the example sum of six.
Usage: Run make model binary-card or make render binary-card from the project root.
Outputs: Add the board, paper covers, marks, tabletop and lighting to the studio.
    Print the measured field clearance and the smallest mask overlap beyond each glyph.
Failure: Raise ValueError when a glyph sticks out from a cover or a cover crosses a field edge.
Used by: The shared Blender studio for the model and realistic opening illustration.
"""

from math import isclose

import bpy
from studio import box, dimensions, light, material


def _bounds(obj):
    """Read the bounds of the evaluated mesh in tabletop coordinates."""
    part = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    corners = [part.matrix_world @ vertex.co for vertex in part.data.vertices]
    return [(min(axis), max(axis)) for axis in zip(*corners)]


def assemble() -> None:
    """Check all four covered fields, then show two uncovered for the example."""
    d = dimensions()
    width, height, thickness = d["width"], d["height"], d["thickness"]
    mask_width, mask_height, mask_thickness = d["mask_width"], d["mask_height"], d["mask_thickness"]
    if min(width, height, thickness, mask_width, mask_height, mask_thickness, d["number_size"]) <= 0:
        raise ValueError("Use positive board, mask and glyph dimensions")
    field = width / 4
    paper = material("Warm white card stock", (0.93, 0.81, 0.59), (25, 25, 25), 0.009)
    mask_paper = material("Terracotta scrap", (0.8, 0.15, 0.053), (25, 25, 25), 0.006)
    ink = material("Graphite", (0.018, 0.028, 0.038), (30, 30, 30), 0.003)
    board = box("Base card", (0, 0, thickness / 2), (width, height, thickness), paper, 0)
    (board_left, board_right), (board_low, board_high), (base, top) = _bounds(board)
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
        cover = box(
            f"Cover {value}",
            (x, 0, top + mask_thickness / 2),
            (mask_width, mask_height, mask_thickness),
            mask_paper,
            0,
        )
        (left, right), (low, high), (bottom, _) = _bounds(cover)
        (x0, x1), (y0, y1), _ = _bounds(digit)
        overlap = min(x0 - left, right - x1, y0 - low, high - y1)
        clearance = min(left - (x - field / 2), (x + field / 2) - right, low - board_low, board_high - high)
        if min(overlap, clearance) <= 0 or not isclose(bottom, top, abs_tol=1e-5):
            raise ValueError(f"Cover {value} must hide its number and sit within its marked field")
        print(f"Field {value}: {clearance:.2f} cm edge clearance, {overlap:.2f} cm past glyph")
        # Set the loose covers on the table clear of the board's front edge.
        if value in (4, 2):
            cover.location.y = board_low - mask_height / 2 - 0.65
            cover.location.z = mask_thickness / 2
            _, (_, loose_high), (loose_bottom, _) = _bounds(cover)
            if loose_high >= board_low or not isclose(loose_bottom, 0, abs_tol=1e-5):
                raise ValueError(f"Loose cover {value} must rest in front of the card")

    desk = material("Blue tabletop", (0.021, 0.17, 0.25), (0.13, 9, 9), 0.012)
    box("Table", (0, 0, -1), (120, 100, 2), desk, 0.1)
    light((-25, 17, 31), (0, 0, 0), 10200, 13)
    light((25, -22, 38), (0, 0, 0), 8000, 27)
