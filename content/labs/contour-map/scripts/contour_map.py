"""Build the stack and matching plan used to compare contour spacing.

Purpose: Give the contour map card a scale model of four equal-thickness cardboard levels and their traced outlines.
Scope: Read centimetres from out/geometry.json and model the same offset between each pair of successive cardboard
    levels. Paper marks on the adjacent map follow the finished square edges.
Usage: Run make model contour-map or make lab contour-map from the repository root.
Outputs: Add the stepped hill and its map to the shared scene and report the left and right spacing of each pair.
Failure: Raise ValueError if a level fails to touch its support, if a contour step differs from the prescribed spacing
    or if the cardboard extends beyond its supporting level.
Used by: The shared studio entry point during geometry verification and illustrated openings.
"""

from math import isclose

from mathutils import Vector
from studio import box, dimensions, light, material


def assemble() -> None:
    """Check level spacing and draw matching square outlines on a sheet beside the stack."""
    data = dimensions()
    thickness = data["thickness"]
    offset = data["offset"]
    paper = material("Ivory graph paper", (0.91, 0.86, 0.72), (64, 64, 64), 0.008)
    line = material("Brown pencil line", (0.29, 0.10, 0.045), (50, 50, 50), 0.003)
    grid = material("Pale blue grid", (0.59, 0.68, 0.69), (50, 50, 50), 0)
    table = material("Petrol desk", (0.034, 0.19, 0.24), (8, 8, 8), 0.008)
    box("Table", (0, 0, -1), (100, 100, 2), table, 0)
    box("Map sheet", (data["map_center"], 0, 0.015), (16, 16, 0.03), paper, 0)
    for half_centimetres in range(-15, 16):
        position = half_centimetres / 2
        box("Grid ruling", (data["map_center"] + position, 0, 0.031), (0.022, 15.1, 0.002), grid, 0)
        box("Grid ruling", (data["map_center"], position, 0.031), (15.1, 0.022, 0.002), grid, 0)
    previous = None
    for index, (width, color) in enumerate(
        zip(
            data["levels"],
            [(0.56, 0.25, 0.087), (0.71, 0.39, 0.14), (0.75, 0.46, 0.22), (0.85, 0.57, 0.32)],
            strict=True,
        )
    ):
        cardboard = material(f"Cardboard {index + 1}", color, (30, 30, 1.8), 0.022)
        level = box(
            f"Level {index + 1}",
            (data["hill_center"] + index * offset, 0, (index + 0.5) * thickness),
            (width, width, thickness),
            cardboard,
            0.014,
        )
        bounds = tuple(zip(*(level.matrix_world @ Vector(vertex) for vertex in level.bound_box), strict=True))
        left, right = min(bounds[0]), max(bounds[0])
        front, back = min(bounds[1]), max(bounds[1])
        bottom, top = min(bounds[2]), max(bounds[2])
        if previous is not None:
            old_left, old_right, old_front, old_back, old_top = previous
            gaps = (left - old_left, old_right - right, front - old_front, old_back - back)
            if any(
                not isclose(actual, expected, abs_tol=0.00001)
                for actual, expected in zip(gaps, (2, 1, 1.5, 1.5), strict=True)
            ):
                raise ValueError(f"Incorrect spacing between levels {index} and {index + 1}: {gaps}")
            if not isclose(bottom, old_top, abs_tol=0.00001):
                raise ValueError("Each cardboard level must touch the one below")
            print(f"Pair {'ABC'[index - 1]}: left {gaps[0]:.1f} cm, right {gaps[1]:.1f} cm, rise {top - bottom:.1f} cm")
        previous = left, right, front, back, top

        # Transfer measured edges to the same datum on the map.
        translate = data["map_center"] - data["hill_center"]
        for x in (left, right):
            box("Traced edge", (x + translate, 0, 0.035), (0.085, back - front, 0.004), line, 0)
        for y in (front, back):
            box(
                "Traced edge", ((left + right) / 2 + translate, y, 0.035), (right - left + 0.085, 0.085, 0.004), line, 0
            )
    light((-20, -14, 32), (0, 0, 0), 14000, 25)
    light((17, 15, 24), (0, 0, 0), 5500, 18)
