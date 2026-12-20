"""Stage the calculator, angle card and viewing lens.

Purpose: Check the nominal display field and rotation clearances.
Scope: Model household parts at representative sizes in centimetres.
Usage: Run make model dimming-display or make render dimming-display.
Outputs: Draw the starting rig and report the lens coverage.
Failure: Raise ValueError if the rig has insufficient clearance or coverage.
Used by: Standalone, chapter and book builds through the shared studio.
"""

from math import hypot, radians

import bpy
from studio import box, dimensions, light, material


def assemble() -> None:
    """Place the lens above the middle of the calculator display."""
    d = dimensions()
    width, length, height = (d[f"calculator_{axis}"] for axis in ("width", "length", "height"))
    screen_w, screen_h = d["display_width"], d["display_depth"]
    lens_w, lens_h, lens_z = (d[f"lens_{axis}"] for axis in ("width", "depth", "height"))
    lens_x, lens_y = 0, length * 0.30
    if not (
        hypot(screen_w, screen_h) < min(lens_w, lens_h)
        and lens_z > height
        and width < d["card_width"]
        and length < d["card_length"]
    ):
        raise ValueError("The display needs to fit under the lens throughout the turn.")

    charcoal = material("Dark blue casing", (0.055, 0.085, 0.105), (12, 12, 12), 0.002)
    glass = material("Sunglass lens", (0.18, 0.20, 0.17), (8, 8, 8), 0, 0.17)
    green = material("Calculator display", (0.38, 0.53, 0.37), (8, 8, 8), 0.001)
    paper = material("Angle card", (0.83, 0.75, 0.57), (18, 18, 18), 0.008)
    table = material("Teal tabletop", (0.085, 0.22, 0.25), (7, 7, 8), 0.015)
    box("Table", (0, 0, -1), (64, 64, 2), table, 0.05)
    box("Card", (0, 0, 0.07), (d["card_width"], d["card_length"], 0.14), paper, 0)
    box("Calculator", (0, 0, 0.14 + height / 2), (width, length, height), charcoal, 0.18)
    box("LCD", (0, lens_y, height + 0.15), (screen_w, screen_h, 0.12), green, 0.04)
    for row in range(4):
        for column in range(3):
            box("Key", ((column - 1) * 1.3, 0.8 - row * 1.25, height + 0.25), (0.94, 0.72, 0.27), green, 0.12)
    # Arms fold behind the frame and remain above the fixed calculator.
    for offset in (0, d["lens_spacing"]):
        box("Frame", (lens_x + offset, lens_y, lens_z), (lens_w + 0.34, lens_h + 0.34, 0.35), charcoal, 0.65)
        box("Lens face", (lens_x + offset, lens_y, lens_z + 0.19), (lens_w, lens_h, 0.13), glass, 0.20)
        box(
            "Folded arm",
            (lens_x + offset - 0.1, lens_y + 0.65, lens_z - 0.22),
            (lens_w + 0.2, 0.28, 0.26),
            charcoal,
            0.08,
        )
    box("Bridge", (lens_x + d["lens_spacing"] / 2, lens_y, lens_z), (1.2, 0.42, 0.35), charcoal, 0.12)
    for angle in (0, 45, 90):
        mark = box("Angle reference", (-6, -2, 0.15), (3.4, 0.055, 0.02), charcoal, 0)
        mark.rotation_euler.z = radians(angle)

    light((-12, -9, 20), (0, 0, 0), 950, 11)
    light((9, 4, 17), (0, 0, 0), 430, 10)
    bpy.context.view_layer.update()
    print(f"Display diagonal {hypot(screen_w, screen_h):.2f} cm; nominal clear lens depth {lens_h:g} cm.")
