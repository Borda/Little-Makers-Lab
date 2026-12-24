"""Arrange a stopwatch, a pencil and a record sheet for the wrist pulse comparison.

Purpose: Model a tabletop where the child can record each count beside the stopwatch.
Scope: Dimensions are in centimetres. The geometry covers only the sheet, stopwatch and pencil,
    so the model measures the table fit and the clearances rather than a body.
Usage: Run make model pulse-footsteps or make render pulse-footsteps at the repository root.
Outputs: Add the record sheet, stopwatch, pencil and a work surface to the studio.
Failure: Raise an error if the sheet touches the tools or the drawn table leaves the paper.
Used by: The Little Makers Lab Blender model check and illustrated opening. Pulse count,
    repeatability and the time needed to find the pulse require direct observation.
"""

from math import cos, pi, radians, sin

import bpy
from geometry import beveled_cylinder, flat_disc, mesh_extent, mesh_object, plan_stroke
from studio import box, dimensions, light, material

SHEET_X = -5.5
COLUMNS = (-13.5, -8.2, -2.9, 2.5)
ROWS = (5.4, 2.9, -0.1, -3.1, -5.6)


def heart(x: float, y: float, z: float, size: float) -> None:
    """Mark the count column with a flat heart."""
    turns = [2 * pi * i / 64 for i in range(64)]
    points = [
        (
            x + size * 16 * sin(t) ** 3 / 17,
            y + size * (13 * cos(t) - 5 * cos(2 * t) - 2 * cos(3 * t) - cos(4 * t)) / 17,
            z,
        )
        for t in turns
    ]
    red = material("Red heart", (0.86, 0.10, 0.06), (12, 12, 12), 0.001)
    mesh_object("Heart mark", points, [tuple(reversed(range(64)))], red)


def stopwatch(x: float, y: float, diameter: float, height: float) -> bpy.types.Object:
    """Lay a round stopwatch with its button away from the child."""
    teal = material("Stopwatch case", (0.055, 0.42, 0.39), (11, 11, 11), 0.006)
    white = material("Stopwatch face", (0.92, 0.93, 0.90), (11, 11, 11), 0.001)
    gold = material("Stopwatch button", (0.86, 0.50, 0.07), (11, 11, 11), 0.004)
    ink = material("Stopwatch marks", (0.05, 0.09, 0.12), (12, 12, 12), 0.001)
    radius = diameter / 2
    case = beveled_cylinder("Stopwatch", (x, y, height / 2), radius, height, teal)
    flat_disc("Face", (x, y, height + 0.02), radius * 0.78, 0.04, white, sides=64)
    box("Button stem", (x, y + radius + 0.35, height / 2), (0.7, 0.9, 0.6), gold, 0.08)
    box("Button", (x, y + radius + 0.9, height / 2), (1.3, 0.5, 0.9), gold, 0.12)
    top = height + 0.05
    for angle in (0, 90, 180, 270):
        a = radians(angle)
        near, far = radius * 0.58, radius * 0.7
        plan_stroke("Mark", (x + near * cos(a), y + near * sin(a)), (x + far * cos(a), y + far * sin(a)), top, ink)
    plan_stroke("Hand", (x, y), (x, y + radius * 0.55), top, ink, 0.14)
    return case


def pencil(x: float, y: float, length: float, width: float) -> None:
    """Lay a hexagonal pencil with its tip to the left."""
    paint = material("Red pencil", (0.80, 0.09, 0.05), (16, 16, 9), 0.005)
    wood = material("Bare pencil wood", (0.78, 0.55, 0.32), (16, 16, 9), 0.004)
    lead = material("Graphite", (0.06, 0.07, 0.08), (16, 16, 16), 0.002)
    r, start = width / 2, x
    for name, depth, left, right, finish in (
        ("Pencil lead", 0.4, 0.03, 0.09, lead),
        ("Bare pencil wood", 1.3, 0.09, r, wood),
        ("Pencil", length - 1.7, r, r, paint),
    ):
        bpy.ops.mesh.primitive_cone_add(
            vertices=6,
            radius1=left,
            radius2=right,
            depth=depth,
            location=(start + depth / 2, y, r),
            rotation=(0, pi / 2, 0),
        )
        part = bpy.context.object
        part.name = name
        part.data.materials.append(finish)
        start += depth


def assemble() -> None:
    """Check that the stopwatch, pencil and record sheet lie side by side."""
    d = dimensions()
    width, depth, thickness = d["sheet"]
    diameter, height = d["stopwatch"]
    length, thick = d["pencil"]
    paper = material("White record sheet", (0.90, 0.89, 0.84), (15, 15, 15), 0.002)
    ink = material("Pencil marks", (0.08, 0.09, 0.07), (12, 12, 12), 0.001)
    table = material("Pale tabletop", (0.61, 0.47, 0.31), (1, 16, 16), 0.012)

    sheet = box("Recording sheet", (SHEET_X, 0, thickness / 2), d["sheet"], paper, 0)
    right = mesh_extent(sheet, 0)[1]
    watch = stopwatch(right + d["gap"] + diameter / 2, 2.8, diameter, height)
    pencil(right + 1, -5, length, thick)
    clearance = mesh_extent(watch, 0)[0] - right
    if clearance < 1:
        raise ValueError("The stopwatch lies too close to the paper")
    if max(abs(x - SHEET_X) for x in COLUMNS) >= width / 2 or max(map(abs, ROWS)) >= depth / 2:
        raise ValueError("The table does not fit on the paper")
    for y in ROWS:
        plan_stroke("Row line", (COLUMNS[0], y), (COLUMNS[-1], y), thickness, ink, 0.09)
    for x in COLUMNS:
        plan_stroke("Column line", (x, ROWS[-1]), (x, ROWS[0]), thickness, ink, 0.09)
    heart((COLUMNS[2] + COLUMNS[3]) / 2, (ROWS[0] + ROWS[1]) / 2 + 0.05, thickness + 0.01, 0.85)

    print(f"Pulse recording station: {width:g} × {depth:g} cm paper, stopwatch clearance {clearance:.2f} cm")
    box("Tabletop", (0, 0, -0.5), (180, 160, 1), table, 0.2)
    light((-16, -13, 30), (0, 0, 0), 1450, 26)
    light((17, 7, 18), (0, 0, 0), 480, 18)
