"""Build and measure the gridded picture and its two copies.

Purpose: Check the distance between the landmarks the child transfers and present the source picture.
Scope: Place three grids on one A4 sheet using centimetre dimensions from out/geometry.json.
    Represent the printed picture, pencil lines and transfer marks as thin layers on the paper.
Usage: Run make model picture-without-stretching or make render picture-without-stretching.
Outputs: Add the drawing, paper, table and lighting to the studio and log the measured
    diameters and rise/run for each drawing. Frame only the original drawing for publication.
Failure: Raise ValueError when the grids do not fit the paper, the marks leave their
    intersections or the measured drawings differ from the expected dimensions.
Used by: The shared Blender studio for this lab's model and rendered artwork.
"""

from math import cos, sin, tau

import bpy
from geometry import check_length, flat_disc, mesh_bounds, mesh_object, plan_stroke
from studio import box, dimensions, light, material


def assemble() -> None:
    """Place the source and both copies on the same portrait sheet and measure each one."""
    spec = dimensions()
    columns, rows, cell = spec["columns"], spec["rows"], spec["cell"]
    cx, cy = spec["ball_center"]
    radius, thickness = spec["ball_radius"], spec["paper_thickness"]
    landmarks = [(cx - radius, cy), (cx + radius, cy), (cx, cy - radius), (cx, cy + radius), *spec["diagonal"]]
    if not all(0 <= x <= columns and 0 <= y <= rows and x % 1 == y % 1 == 0 for x, y in landmarks):
        raise ValueError("The four diameter extremes and both line ends must be on grid intersections")
    if min(cell, radius, thickness) <= 0 or 2 * columns * cell >= 21 or 4 * rows * cell + 5.7 >= 29.7:
        raise ValueError("The grids must fit on one portrait A4 sheet with gaps for pencil labels")

    paper = material("Drawing paper", (0.86, 0.83, 0.74), (13, 13, 10), 0.002)
    table = material("Pale ash tabletop", (0.38, 0.48, 0.50), (0.8, 8, 8), 0.011)
    blue = material("Blue pencil", (0.023, 0.17, 0.29), (10, 10, 10), 0.002)
    grid = material("Grey grid", (0.25, 0.34, 0.41), (10, 10, 10), 0.001)
    edge = material("Ochre pencil outline", (0.29, 0.084, 0.018), (10, 10, 10), 0.001)
    yellow = material("Yellow pencil fill", (0.94, 0.53, 0.10), (16, 16, 16), 0.008)
    # The paper starts below the source so all three grids fit above the camera's lower edge.
    box("A4 paper", (0, 12.15, thickness / 2), (21, 29.7, thickness), paper, 0)
    box("Table", (0, 0, -1), (100, 100, 2), table, 0.1)
    baseline = -2.0
    variants = [
        ((1, 1), (2, 2, 2, 2)),
        ((2, 1), (4, 2, 4, 2)),
        ((2, 2), (4, 4, 4, 4)),
    ]
    for (sx, sy), expected in variants:
        width, height = columns * cell * sx, rows * cell * sy
        x0, top = -width / 2, baseline + height
        z = thickness + 0.015

        # The transformed circle is sampled from the source coordinates, including its four exact extrema.
        ink_layers = [(radius, edge, z), (radius - 0.035, yellow, z + 0.001)]
        for ring_radius, finish, level in ink_layers:
            points = [
                (
                    x0 + (cx + ring_radius * cos(tau * index / 96)) * cell * sx,
                    top - (cy + ring_radius * sin(tau * index / 96)) * cell * sy,
                    level,
                )
                for index in range(96)
            ]
            shape = mesh_object("Ball outline", points, [list(range(96))], finish)
            if finish == edge:
                ball = shape

        targets = [(x0 + x * cell * sx, top - y * cell * sy) for x, y in landmarks]
        start, end = targets[-2:]
        plan_stroke("Sloping pencil line", start, end, z + 0.005, blue, width=0.073)
        for column in range(columns + 1):
            x = x0 + column * cell * sx
            plan_stroke("Grid column", (x, baseline), (x, top), z + 0.01, grid, width=0.030)
        for row in range(rows + 1):
            y = top - row * cell * sy
            plan_stroke("Grid row", (x0, y), (x0 + width, y), z + 0.01, grid, width=0.030)
        marks = [flat_disc("Transfer point", (*point, z + 0.03), 0.067, 0.008, blue, sides=32) for point in targets]
        bpy.context.view_layer.update()
        (left, right), (bottom, upper), _ = mesh_bounds(ball)
        check_length("Left mark", marks[0].location.x, left)
        check_length("Right mark", marks[1].location.x, right)
        check_length("Top mark", marks[2].location.y, upper)
        check_length("Bottom mark", marks[3].location.y, bottom)
        measured = (
            right - left,
            upper - bottom,
            marks[5].location.x - marks[4].location.x,
            marks[5].location.y - marks[4].location.y,
        )
        labels = ("Diameter across", "Diameter up", "Run", "Rise")
        for label, amount, reference in zip(labels, measured, expected, strict=True):
            check_length(label, amount, reference)
        print(
            f"{sx} × {sy} cm cell: ball {measured[0]:g} × {measured[1]:g} cm, "
            f"run {measured[2]:g} cm, rise {measured[3]:g} cm"
        )
        baseline = top + (4.2 if sx == 1 else 1.5)

    light((-10, -6, 24), (0, 0, 0), 3400, 20)
    light((10, 6, 19), (0, 0, 0), 2200, 19)
