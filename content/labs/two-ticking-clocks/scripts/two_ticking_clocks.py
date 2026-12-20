"""Model paper clocks as marked strips and verify how the intervals align.

Purpose: Check the common origin, scale and coverage for the two comparisons that the child makes at the table.
Scope: Strips and marks are drawn in centimetres. The 1 cm marks stand for seconds in the activity. The studio view shows
    the prepared strips before they have been fully marked, so the opening does not give away either meeting time.
Usage: Run make model two-ticking-clocks or make render two-ticking-clocks from the repository root.
Outputs: Add three paper strips with visible marks to the scene and log the first two meeting times checked.
Failure: Raise an error on unexpected paper size, missing meetings or shifted origins.
Used by: The shared tabletop studio for the standalone guide and its illustrated opening.
"""

from geometry import check_length, mesh_extent, plan_stroke
from studio import box, dimensions, light, material


def assemble() -> None:
    """Place strips and check alignment, scale, and first positive common ticks."""
    data = dimensions()
    pitch, ticks = data["pitch"], data["ticks"]
    width, thickness = data["strip_width"], data["paper_thickness"]
    periods = data["periods"]
    marks = [step * pitch for step in range(ticks + 1)]
    length = (ticks + 1) * pitch
    graphite = material("Pencil", (0.10, 0.14, 0.20), (1, 1, 1), 0.001)
    for index, (period, colour) in enumerate(zip(periods, ((0.76, 0.89, 0.98), (1, 0.85, 0.53), (0.71, 0.88, 0.69)))):
        y = 2.6 - index * 2.6
        paper = material(f"Strip {index + 1}", colour, (4, 4, 4), 0.01)
        strip = box("Tick strip", (0, y, thickness / 2), (length, width, thickness), paper, 0)
        left, right = mesh_extent(strip, 0)
        check_length("Strip length", right - left, 26)
        for second, distance in enumerate(marks):
            x = distance - ticks * pitch / 2
            check_length("Position from strip start", x - left, distance + 0.5)
            depth = 1.5 if second in (0, period) else 0.55
            plan_stroke("Second mark", (x, y - 0.9), (x, y - 0.9 + depth), thickness, graphite, 0.05)
    for other, expected in zip(periods[1:], (12, 20), strict=True):
        common = set(range(1, ticks + 1)).intersection(range(0, ticks + 1, periods[0]), range(0, ticks + 1, other))
        if min(common, default=None) != expected or expected == ticks:
            raise ValueError(
                f"{periods[0]} and {other} s: expected {expected} s before the end, found {sorted(common)}"
            )
        print(f"{periods[0]} and {other} s: first shared mark at {expected} s. Strip extends to {ticks} s.")
    worktop = material("Table surface", (0.23, 0.19, 0.15), (0.25, 4, 4), 0.008)
    box("Table surface", (0, 0, -0.5), (120, 120, 1), worktop, 0)
    light((-8, -9, 20), (0, 0, 0), 1600, 18)
    light((10, 7, 16), (0, 0, 0), 900, 12)
