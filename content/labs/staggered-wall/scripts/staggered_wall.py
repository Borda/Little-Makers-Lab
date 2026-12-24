"""Build two dry-stacked walls and check their courses and push clearance.

Purpose: Illustrate how aligned and half-offset joints compare.
Scope: Place foam blocks and the shared paper base in centimetres.
Usage: Run make model staggered-wall from the repository root.
Outputs: Save the two walls after checking lengths, seams and the push path.
Failure: Raise an error if courses, support or the push path do not fit.
Used by: The staggered brickwork card's model and render targets.
"""

from itertools import pairwise
from math import isclose, pi

from geometry import box_bounds, flat_disc
from mathutils import Vector
from studio import box, dimensions, light, material


def assemble() -> None:
    """Check that the walls differ only in the layout of the middle course."""
    d = dimensions()
    length, height, depth = d["block_length"], d["block_height"], d["block_depth"]
    width = 2 * length
    sheet_top = d["paper_thickness"]
    foam = material("Ochre foam", (0.80, 0.40, 0.05), (18, 18, 18), 0.035)
    paper = material("Warm white paper", (0.87, 0.90, 0.88), (18, 18, 18), 0.006)
    line = material("Pencil", (0.03, 0.05, 0.08), (10, 10, 10), 0.005)
    front = -depth / 2
    sheet = box("A4 sheet", (0, front, sheet_top / 2), (d["paper_length"], d["paper_width"], sheet_top), paper, 0)
    sheet_x, sheet_y, _ = box_bounds(sheet)
    for side in (-1, 1):
        centre = side * (width + d["wall_gap"]) / 2
        left, right = centre - width / 2, centre + width / 2
        courses = []
        for row in range(3):
            cursor = left
            parts = (length / 2, length, length / 2) if row == 1 and side == 1 else (length, length)
            course = []
            for part in parts:
                z = sheet_top + (row + 0.5) * height
                block = box(
                    "Foam block",
                    (cursor + part / 2, 0, z),
                    (part, depth, height),
                    foam,
                    0.11,
                )
                course.append(box_bounds(block))
                cursor += part
            courses.append(course)

        for row, course in enumerate(courses):
            if not (
                isclose(course[0][0][0], left, abs_tol=0.00001) and isclose(course[-1][0][1], right, abs_tol=0.00001)
            ):
                raise ValueError("The courses do not share the same end faces")
            for first, second in pairwise(course):
                if not isclose(first[0][1], second[0][0], abs_tol=0.00001):
                    raise ValueError("Adjacent blocks do not meet")
            if any(not isclose(block[2][0], sheet_top + row * height, abs_tol=0.00001) for block in course):
                raise ValueError("A block is not seated at the expected course height")

        if side == 1:
            bridge_x = courses[1][1][0]
            seam = courses[0][0][0][1]
            if any(not isclose(abs(end - seam), length / 2, abs_tol=0.00001) for end in bridge_x):
                raise ValueError("The middle block must share equal overlap on both sides")
        push_x, push_y, _ = courses[0][0]
        far_edge = push_y[1] + d["push_distance"]
        if not (sheet_x[0] < push_x[0] < right < sheet_x[1] and sheet_y[0] < push_y[0] < far_edge < sheet_y[1]):
            raise ValueError("The wall or push path extends beyond the paper")
        if not isclose(push_y[0], front, abs_tol=0.00001):
            raise ValueError("The wall does not stand on the front line")
        dot = flat_disc("Pencil dot", (left + length / 2, front, sheet_top + height / 2), 0.3, 0.02, line)
        dot.rotation_euler.x = pi / 2

    for y in (front, front + d["push_distance"]):
        box("Pencil line", (0, y, sheet_top + 0.001), (d["paper_length"], 0.14, 0.002), line, 0)

    print(
        f"Wall fit verified: two {width:g} × {depth:g} × {3 * height:g} cm walls; "
        f"{length / 2:g} cm overlap each side; {10 * d['push_distance']:g} mm push path"
    )
    table = material("Light smoky blue tabletop", (0.52, 0.64, 0.67), (14, 14, 7), 0.012)
    box("Table", (0, 0, -0.5), (135, 125, 1), table, 0)
    target = Vector((0, 0, 3))
    light((-12, -14, 21), target, 6200, 18)
    light((17, 7, 18), target, 3800, 20)
