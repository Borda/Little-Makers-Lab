"""Arrange a timer and recording sheet for the wrist pulse comparison.

Purpose: Model a tabletop where the participant can time each count and record it.
Scope: Dimensions are in centimetres. The geometry covers only the timer and sheet,
    so the model measures the display fit and writing clearance rather than a body.
Usage: Run make model pulse-footsteps or make render pulse-footsteps at the repository root.
Outputs: Add the reusable timer, recording sheet and a work surface to the studio.
Failure: Raise an error if the sheet overlaps the timer or the display extends past its case.
Used by: The Little Makers Lab Blender model check and illustrated opening. Pulse count,
    repeatability and the time needed to find the pulse require direct observation.
"""

from geometry import mesh_extent, plan_stroke
from studio import box, dimensions, light, material


def assemble() -> None:
    """Check that the timer display and recording sheet remain accessible."""
    d = dimensions()
    sheet_width, sheet_depth, sheet_thickness = d["sheet"]
    timer_width, timer_depth, timer_height = d["timer"]
    screen_width, screen_depth, screen_thickness = d["display"]
    paper = material("Ivory record sheet", (0.90, 0.85, 0.68), (15, 15, 15), 0.002)
    teal = material("Kitchen timer", (0.055, 0.31, 0.34), (11, 11, 11), 0.006)
    display = material("Timer display", (0.21, 0.32, 0.24), (11, 11, 11), 0.001)
    ink = material("Pencil marks", (0.08, 0.09, 0.07), (12, 12, 12), 0.001)
    table = material("Pale tabletop", (0.61, 0.47, 0.31), (1, 16, 16), 0.012)

    sheet = box("Recording sheet", (-4, 0, sheet_thickness / 2), d["sheet"], paper, 0)
    timer_x = -4 + sheet_width / 2 + d["gap"] + timer_width / 2
    timer = box("Countdown timer", (timer_x, 3, timer_height / 2), d["timer"], teal, 0.12)
    box("Display", (timer_x, 3, timer_height + screen_thickness / 2), d["display"], display, 0.04)
    left = mesh_extent(timer, 0)[0]
    right = mesh_extent(sheet, 0)[1]
    if left - right < 1 or screen_width >= timer_width or screen_depth >= timer_depth:
        raise ValueError("Check screen fit and clearance between timer and paper")
    # Keep the sheet blank inside the three rows for entered counts.
    for y in (-2.8, 0, 2.8, 5.6):
        plan_stroke("Count row", (-11, y), (3, y), sheet_thickness, ink, 0.05)
    for x in (-11, -5, -1, 3):
        plan_stroke("Column edge", (x, -2.8), (x, 5.6), sheet_thickness, ink, 0.05)
    if sheet_depth <= 11.2:
        raise ValueError("Table does not fit on the chosen paper")

    print(f"Pulse recording station: {sheet_width:g} × {sheet_depth:g} cm paper, timer clearance {left - right:.2f} cm")
    box("Tabletop", (0, 0, -0.5), (180, 160, 1), table, 0.2)
    light((-16, -13, 30), (0, 0, 0), 1450, 26)
    light((17, 7, 18), (0, 0, 0), 480, 18)
