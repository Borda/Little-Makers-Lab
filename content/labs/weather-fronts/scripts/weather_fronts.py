"""Show a warm-air parcel climbing a paper cross-section of a warm front.

Purpose: Let the illustrator and family see how three equal horizontal steps produce a rise on the wedge.
Scope: Make a layered paper model in centimetres from out/geometry.json. The exaggerated diagram represents
    the boundary of air masses. The loose cloud marker represents a possible cloud where moist air rises.
Usage: Run make model weather-fronts or make render weather-fronts from the book root.
Outputs: Add an A5 board, wedge, tick marks, paper arrow and cloud to the studio. Log the three measured rises
    for both the main and taller challenge wedges.
Failure: Raise ValueError when a wedge or arrow leaves the board or a mark misses the expected position.
Used by: tools/studio.py to check the lab and render the Czech and English publication openings.
"""

from math import isclose

import bpy
from studio import box, dimensions, light, material


def _cutout(name, points, z, thickness, paper):
    """Make a paper silhouette whose outline remains editable."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata([(x, y, z) for x, y in points], [], [tuple(range(len(points)))])
    mesh.update()
    shape = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(shape)
    shape.data.materials.append(paper)
    sheet = shape.modifiers.new("Paper thickness", "SOLIDIFY")
    sheet.thickness = thickness
    sheet.offset = 0
    return shape


def _check_path(d, wedge, arrow, *, origin_y):
    """Check that the arrow tip reaches the wedge edge at all sample positions."""
    tip, right, high = (v.co for v in wedge.data.vertices)
    width = right.x - tip.x
    height = high.y - origin_y
    if not (isclose(width, d["wedge_width"], abs_tol=1e-5) and 0 < height <= d["challenge_height"]):
        raise ValueError("Check the wedge dimensions against the cutting instructions")
    positions = d["travel"]
    if (
        not positions[0] > 0
        or len(positions) != 3
        or positions != [positions[0] * n for n in (1, 2, 3)]
        or positions[-1] >= width
    ):
        raise ValueError("Use three equally spaced marks between the tip and the end")
    heights = []
    for step in positions:
        x = tip.x + step
        contact = tip.lerp(high, step / width)
        arrow.location = (x, contact.y, 0)
        bpy.context.view_layer.update()
        points = [arrow.matrix_world @ c.co for c in arrow.data.vertices]
        arrowhead = points[0]
        if not isclose(arrowhead.x, x, abs_tol=1e-5) or not isclose(arrowhead.y, contact.y, abs_tol=1e-5):
            raise ValueError("The arrow tip must touch the slope at the selected mark")
        if any(abs(point.x) >= d["board_width"] / 2 or abs(point.y) >= d["board_depth"] / 2 for point in points):
            raise ValueError("Keep the arrow on the A5 board")
        heights.append(arrowhead.y - origin_y)
    print(f"{height:g} cm wedge: marks {positions} cm; arrow rises {[round(value, 3) for value in heights]} cm")


def assemble() -> None:
    """Place the arrow at the last mark and set a loose cloud beside it."""
    d = dimensions()
    blue = material("Slate blue construction paper", (0.055, 0.41, 0.67), (27, 24, 21), 0.012)
    warm = material("Rust-orange paper", (0.37, 0.035, 0.01), (22, 22, 22), 0.012)
    white = material("Off-white paper", (0.93, 0.93, 0.88), (22, 22, 22), 0.011)
    chipboard = material("Natural mounting card", (0.66, 0.46, 0.28), (18, 19, 16), 0.024)
    pencil = material("Graphite guideline", (0.055, 0.18, 0.26), (24, 24, 24), 0.012)
    box("A5 board", (0, 0, 0.10), (d["board_width"], d["board_depth"], 0.20), chipboard, 0.035)

    left = -d["wedge_width"] / 2
    origin_y = -3.4
    length, width, thickness = d["arrow_length"], d["arrow_width"], d["paper"]
    arrow = _cutout(
        "Warm-air paper arrow",
        [
            (0, 0),
            (-0.44 * length, 0.22 * width),
            (-0.44 * length, -0.02 * width),
            (-length, -0.31 * width),
            (-length, -0.72 * width),
            (-0.44 * length, -0.43 * width),
            (-0.44 * length, -0.66 * width),
        ],
        0.20 + 1.5 * thickness,
        thickness,
        warm,
    )
    for height in (d["challenge_height"], d["wedge_height"]):
        wedge = _cutout(
            "Cold-air paper wedge",
            [(left, origin_y), (-left, origin_y), (-left, origin_y + height)],
            0.20 + thickness / 2,
            thickness,
            blue,
        )
        _check_path(d, wedge, arrow, origin_y=origin_y)
        if height == d["challenge_height"]:
            bpy.data.objects.remove(wedge, do_unlink=True)

    for step in d["travel"]:
        # Small paper-width strokes preserve the paper layer and keep the last arrow visible.
        stop = step * d["wedge_height"] / d["wedge_width"]
        for i in range(round(4 * stop)):
            box(
                "Graphite tick",
                (left + step, origin_y + (i + 0.5) * 0.25, 0.20 + thickness),
                (0.045, 0.12, 0.006),
                pencil,
                0,
            )

    _cutout(
        "Loose paper cloud",
        [
            (4.35, 1.18),
            (6.6, 1.18),
            (6.94, 1.32),
            (7.10, 1.67),
            (6.91, 2.01),
            (6.61, 2.12),
            (6.29, 2.04),
            (6.15, 2.40),
            (5.82, 2.59),
            (5.42, 2.58),
            (5.14, 2.40),
            (4.97, 2.10),
            (4.59, 2.12),
            (4.30, 1.97),
            (4.15, 1.65),
            (4.18, 1.37),
        ],
        0.20 + thickness / 2,
        thickness,
        white,
    )
    surface = material("Pale green table", (0.55, 0.65, 0.58), (14, 14, 14), 0.018)
    box("Table", (0, 0, -0.5), (72, 72, 1), surface, 0.3)
    light((-12, -9, 23), (0, 0, 0), 6500, 19)
    light((8, 12, 15), (0, 0, 0), 2300, 15)
