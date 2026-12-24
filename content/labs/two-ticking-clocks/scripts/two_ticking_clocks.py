"""Model paper clocks as marked strips and verify how the intervals align.

Purpose: Check the strip size, the common zero and the coverage for every pair of strips that the child compares.
Scope: Strips and lines are drawn in centimetres. One centimetre stands for one second in the activity. The studio view
    shows the finished strips apart and shifted along the table, so the opening does not give away either meeting time.
Usage: Run make model two-ticking-clocks or make render two-ticking-clocks from the repository root.
Outputs: Add three paper strips with letters and coloured lines to the scene and log the first shared ticks.
Failure: Raise an error on unexpected paper size, missing meetings or lines away from their measured places.
Used by: The shared tabletop studio for the standalone guide and its illustrated opening.
"""

from itertools import pairwise
from math import cos, pi, sin

from geometry import check_length, mesh_extent, plan_stroke
from studio import box, dimensions, light, material

LETTERS = {
    "A": [[(-0.42, -0.6), (0, 0.6), (0.42, -0.6)], [(-0.27, -0.2), (0.27, -0.2)]],
    "B": [
        [(-0.35, -0.6), (-0.35, 0.6), (0.1, 0.6), (0.3, 0.45), (0.3, 0.2), (0.1, 0.05), (-0.35, 0.05)],
        [(0.1, 0.05), (0.38, -0.12), (0.38, -0.42), (0.15, -0.6), (-0.35, -0.6)],
    ],
    "C": [[(0.05 + 0.45 * cos(pi * turn / 12), 0.6 * sin(pi * turn / 12)) for turn in range(4, 21)]],
    "0": [[(0.33 * cos(pi * turn / 8), 0.6 * sin(pi * turn / 8)) for turn in range(17)]],
}


def check_meetings(data: dict) -> None:
    """Check the first shared tick of A with every other strip."""
    periods, reach = data["periods"], data["strip_length"] - data["zero_margin"]
    first = periods[0]
    for other, expected in zip([*periods[1:], data["extra_period"]], (12, 20, 8), strict=True):
        common = [tick for tick in range(1, int(reach) + 1) if tick % first == 0 and tick % other == 0]
        if not common or common[0] != expected:
            raise ValueError(f"{first} and {other} s: expected {expected} s on the strip, found {common}")
        print(f"{first} and {other} s: shared lines at {common} s. The strip reaches {reach:g} s.")


def assemble() -> None:
    """Lay out the finished strips and check their size and lines."""
    data = dimensions()
    length, width, margin = data["strip_length"], data["strip_width"], data["zero_margin"]
    thickness = data["paper_thickness"]
    check_meetings(data)
    paper = material("White paper", (0.88, 0.87, 0.83), (4, 4, 4), 0.01)
    graphite = material("Pencil graphite", (0.03, 0.05, 0.09), (1, 1, 1), 0.001)
    colours = ((0.02, 0.13, 0.45), (0.55, 0.05, 0.02), (0.02, 0.22, 0.08))
    for name, period, colour, shift, y in zip(
        "ABC", data["periods"], colours, (0, 1, -0.5), (4.2, 0, -4.2), strict=True
    ):
        strip = box(f"Paper strip {name}", (shift, y, thickness / 2), (length, width, thickness), paper, 0)
        left, right = mesh_extent(strip, 0)
        check_length("Strip length", right - left, length)
        crayon = material(f"Coloured pencil {name}", colour, (1, 1, 1), 0.001)
        zero = left + margin
        for tick in range(0, int(right - zero) + 1, period):
            line = plan_stroke(
                "Tick line", (zero + tick, y - width / 2), (zero + tick, y + width / 2), thickness, crayon, 0.2
            )
            low, high = mesh_extent(line, 0)
            check_length("Tick line from the strip end", (low + high) / 2 - left, margin + tick)
        for sign, x in ((name, left + margin / 2), ("0", zero + 0.9)):
            for stroke in LETTERS[sign]:
                for start, end in pairwise(stroke):
                    ends = [(x + point[0], y + point[1]) for point in (start, end)]
                    plan_stroke(f"Letter {sign}", ends[0], ends[1], thickness, graphite, 0.17)
    worktop = material("Table surface", (0.30, 0.42, 0.50), (0.25, 4, 4), 0.008)
    box("Table surface", (0, 0, -0.5), (120, 120, 1), worktop, 0)
    light((-8, -9, 20), (0, 0, 0), 4200, 18)
    light((10, 7, 16), (0, 0, 0), 2400, 12)
