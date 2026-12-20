"""Assemble the three listening positions for the pulsing voices card.

Purpose: Let maintainers inspect the seating arrangement and the listener's equal distance from both voices.
Scope: Resolve three household seats and the listener's note paper using the lab dimensions in centimetres.
Usage: Run make model pulsing-voices to check distances or build the illustrated lab to render the opening.
Outputs: Provide the shared studio with a quiet indoor setup and print the three measured seat-centre distances.
Failure: Raise an error if the seating positions are not equally spaced or the note paper does not fit.
Used by: Standalone proofing and opening artwork. The geometric result cannot establish that real voices keep steady near-matching notes or produce countable beats.
"""

from math import dist, sqrt

from geometry import check_length, mesh_extent
from studio import box, dimensions, light, material


def assemble() -> None:
    """Check that the two singers are equally far from the listener."""
    d = dimensions()
    side, height, spacing, foot = (d[key] for key in ("seat", "seat_height", "stool_spacing", "foot"))
    paper_w, paper_h = d["paper"]
    if max(paper_w, paper_h) >= side or side + 2 * foot >= spacing:
        raise ValueError("Seat tops must fit the paper and leave room between the seats")

    wood = material("Wooden stool legs", (0.62, 0.39, 0.21), (11, 12, 63), 0.015)
    yellow = material("Yellow seat", (0.90, 0.62, 0.17), (11, 11, 15), 0.009)
    blue = material("Blue seat", (0.14, 0.43, 0.55), (11, 11, 15), 0.009)
    red = material("Terracotta seat", (0.69, 0.32, 0.27), (11, 11, 15), 0.009)
    white = material("Note paper", (0.94, 0.91, 0.79), (14, 14, 14), 0.004)
    floor = material("Wood-look floor", (0.29, 0.22, 0.15), (9, 15, 11), 0.009)

    centres = []
    for (x, y), finish in zip(
        ((-spacing / 2, 0), (spacing / 2, 0), (0, spacing * sqrt(3) / 2)), (yellow, blue, red), strict=True
    ):
        seat = box("Seat", (x, y, height - 1), (side, side, 2), finish, 0.45)
        for dx in (-side / 2 + foot, side / 2 - foot):
            for dy in (-side / 2 + foot, side / 2 - foot):
                box("Leg", (x + dx, y + dy, (height - 2) / 2), (foot, foot, height - 2), wood, 0.3)
        centres.append(tuple(round(sum(mesh_extent(seat, axis)) / 2, 6) for axis in (0, 1)))
        if x == 0:
            box("Listener's note paper", (x, y, height + 0.04), (paper_w, paper_h, 0.08), white, 0)
    for index in range(len(centres)):
        check_length("Seat-centre spacing", dist(centres[index - 1], centres[index]), spacing)
    print(f"Three seat-centre distances of {spacing:g} cm")
    box("Quiet room floor", (0, 35, -1), (450, 450, 2), floor, 0)
    light((-90, -110, 150), (0, 40, 0), 180000, 78)
    light((100, 120, 110), (0, 30, 0), 85000, 50)
