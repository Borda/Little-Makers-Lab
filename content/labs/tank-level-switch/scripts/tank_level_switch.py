"""Model the paper tank and check the water marker and threshold strips.

Purpose: Show a dry table model whose moving water marker and reversible
    pump token let a reader apply two different switching rules.
Scope: Dimensions are in centimetres. The board and cards are flat layers,
    with printed lines treated as guides. The geometry check covers all ten
    numbered marker positions and both interchangeable threshold strips.
Usage: Run make model tank-level-switch or make render tank-level-switch
    at the repository root.
Outputs: Add the table, tank board, strips and token to the shared studio.
    Print clearances and the threshold alignments before rendering.
Failure: Raise ValueError if the cards exceed the board, the marker leaves
    the tank or a strip no longer aligns its marks to tank ticks.
Used by: The standalone lab preview and the chapter and book render workflow.
"""

from math import isclose

import bpy
from geometry import evaluated_box_bounds, plan_stroke
from studio import box, dimensions, light, material


def _label(text: str, x: float, y: float, z: float, size: float, ink: bpy.types.Material) -> None:
    """Place marker lettering flat on the visible face of the card."""
    curve = bpy.data.curves.new(f"Printed {text}", "FONT")
    curve.body = text
    curve.size = size
    curve.align_x = "CENTER"
    curve.align_y = "CENTER"
    curve.materials.append(ink)
    label = bpy.data.objects.new(f"Printed {text}", curve)
    bpy.context.collection.objects.link(label)
    label.location = (x, y, z)


def assemble() -> None:
    """Place the lab in its reset state and measure both overlay positions."""
    d = dimensions()
    side, depth = d["board_width"], d["board_height"]
    width, height = d["tank_width"], d["tank_height"]
    interval, thick = d["scale_interval"], d["card_thickness"]
    overlay_width, token_size = d["overlay_width"], d["token"]

    table = material("Teal tabletop", (0.046, 0.23, 0.21), (1.2, 13, 16), 0.012)
    paper = material("Pale card", (0.94, 0.87, 0.7), (15, 15, 15), 0.003)
    cream = material("Cream card", (0.93, 0.6, 0.2), (15, 15, 15), 0.003)
    blue = material("Blue card", (0.035, 0.44, 0.67), (15, 15, 15), 0.003)
    ink = material("Dark marker", (0.018, 0.025, 0.039), (12, 12, 12), 0.002)
    marks = material("Brown marker", (0.34, 0.09, 0.025), (12, 12, 12), 0.002)

    box("Table", (0, 0, -1), (160, 160, 2), table, 0.2)
    centre = -4
    board = box("Tank board", (centre, 0, thick / 2), (side, depth, thick), paper, 0)
    left, floor = centre - side / 2 + d["wall_margin"], -depth / 2 + d["floor_margin"]
    right = left + width
    for edge in (left, right):
        plan_stroke("Tank wall", (edge, floor), (edge, floor + height), thick + 0.005, ink)
    plan_stroke("Tank bottom", (left, floor), (right, floor), thick + 0.005, ink)
    tick_y = [floor + level * interval for level in range(10)]
    for level, y in enumerate(tick_y):
        plan_stroke("Scale mark", (left - 0.43, y), (left, y), thick + 0.006, ink, 0.07)
        if level % 2 == 0:
            _label(str(level), left - 1.4, y, thick + 0.007, 1.5, ink)

    marker = box(
        "Sliding water level",
        ((left + right) / 2, tick_y[8] - d["slider_height"] / 2, thick * 1.5),
        (d["slider_width"], d["slider_height"], thick),
        blue,
        0,
    )
    box("Pump token", (5, 1.5, thick / 2), (token_size, token_size, thick), paper, 0)
    _label("0", 5, 1.5, thick + 0.007, 1.6, ink)

    # Both strips have identical footprints. Measure the strip with two marks in
    # its parked position and translate its bounds to the test position.
    bpy.context.view_layer.update()
    board_x, board_y, board_z = evaluated_box_bounds(board)
    marker_x, marker_y, marker_z = evaluated_box_bounds(marker)
    clearance = min(marker_x[0] - left, right - marker_x[1])
    if clearance <= 0 or not isclose(marker_z[0], board_z[1], abs_tol=1e-5):
        raise ValueError("Seat the water level inside and directly on the tank board")
    for reading in tick_y:
        travel = reading - marker_y[1]
        if marker_y[0] + travel < board_y[0] or reading > board_y[1]:
            raise ValueError("The water level needs to fit on the board through its full travel")
    for name, shift, levels, fields in (
        ("with one mark", 0, (5,), (("I", 2.5), ("0", 7))),
        ("with two marks", 8.5, (3, 7), (("I", 1.5), ("0", 8))),
    ):
        x = right + shift
        z = thick * (1 if shift else 2)
        strip = box(
            f"Threshold strip {name}",
            (x + overlay_width / 2, floor + height / 2, z - thick / 2),
            (overlay_width, height, thick),
            cream,
            0,
        )
        for state, height_on_strip in fields:
            _label(state, x + overlay_width / 2, floor + height_on_strip, z + 0.007, 1.5, ink)
        threshold_marks = [
            plan_stroke(
                "Threshold",
                (x + 0.03, floor + level),
                (x + overlay_width - 0.13, floor + level),
                z + 0.006,
                marks,
                0.11,
            )
            for level in levels
        ]
        bpy.context.view_layer.update()
        strip_x, strip_y, _ = evaluated_box_bounds(strip)
        if (
            not isclose(strip_x[0] - shift, right, abs_tol=1e-5)
            or not isclose(strip_y[0], floor, abs_tol=1e-5)
            or strip_x[1] - shift > board_x[1]
            or strip_y[1] > board_y[1]
        ):
            raise ValueError(f"Seat strip {name} along the whole tank wall and inside the board")
        for level, mark in zip(levels, threshold_marks, strict=True):
            if not isclose(mark.location.y, tick_y[level], abs_tol=1e-5):
                raise ValueError(f"Strip {name} misses tick {level}")
        print(f"Strip {name}: {height:.2f} cm tall, {overlay_width:.2f} cm wide, marks {levels}")
    print(f"Water level: {clearance:.2f} cm side clearance, all ten positions supported")
    light((-16, -12, 37), (0, 0, 0), 11000, 25)
    light((24, 12, 26), (0, 0, 0), 7000, 23)
