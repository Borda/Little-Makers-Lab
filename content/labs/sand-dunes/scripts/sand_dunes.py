"""Build the tray, paper grains and optional obstacle for a wind deposition model.

Purpose: Show the sheet with its line of paper grains, barrier and drawn counting square, and the card that fans them.
Scope: Geometry comes from centimetres and checks the matched layouts before either trial. No airflow or transport
    data are inferred from the mesh.
Usage: Run make model sand-dunes or make render sand-dunes from the repository root.
Outputs: Add the tested tray, sheet and barrier, with the fanning card lying beside the tray, to the shared scene.
Failure: Stop if parts or the card's sweep leave the tray, touch the grains, or cover the counting square.
Used by: The opening image in the default illustrated edition of the dune model card.
"""

from itertools import pairwise
from math import isclose, radians

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _bounds(obj):
    """Return world-space limits for each axis of a model component."""
    corners = [obj.matrix_world @ Vector(vertex) for vertex in obj.bound_box]
    return [(min(axis), max(axis)) for axis in zip(*corners, strict=True)]


def assemble() -> None:
    """Check the fixed start, both barrier settings and the marked square."""
    d = dimensions()
    width, length = d["tray"]
    square = d["square"]
    line = d["line_x"]
    near_square = line + d["line_to_square"]
    base_top = 0.20
    deck_top = 0.22
    tray_color = material("Deep teal tray", (0.038, 0.22, 0.24), (10, 10, 10), 0.02)
    ink = material("Pencil line", (0.04, 0.06, 0.09), (15, 15, 15), 0.002)
    white = material("White sheet", (0.90, 0.90, 0.87), (15, 15, 15), 0.003)
    tape = material("Yellow tape", (0.95, 0.68, 0.12), (15, 15, 15), 0.006)
    paper = material("Marigold confetti", (0.97, 0.45, 0.045), (21, 21, 21), 0.006)
    plywood = material("Pale wooden block", (0.65, 0.42, 0.24), (5, 5, 23), 0.038)
    board = material("Corrugated kraft", (0.58, 0.34, 0.17), (3, 17, 28), 0.035)
    box("Tray deck", (0, 0, base_top / 2), (width, length, base_top), tray_color, 0.08)
    for side in (-1, 1):
        box("Tray side", (0, side * (length / 2 - 0.20), 0.55), (width, 0.4, 1.10), tray_color, 0.16)
        box("Tray end", (side * (width / 2 - 0.20), 0, 0.55), (0.4, length - 0.8, 1.10), tray_color, 0.16)
    sheet = box("Sheet", (2, 0, base_top + 0.01), (*d["sheet"], 0.02), white, 0.004)
    corners = [
        box("Corner tape", (2 + x * d["sheet"][0] / 2, y * d["sheet"][1] / 2, 0.225), (2.6, 1.4, 0.03), tape, 0.008)
        for x in (-1, 1)
        for y in (-1, 1)
    ]
    outline = []
    for side in (-1, 1):
        outline.append(
            box("Crosswise line", (near_square + (side + 1) * square / 2, 0, 0.225), (0.18, square, 0.01), ink, 0.002)
        )
        outline.append(
            box(
                "Lengthwise line",
                (near_square + square / 2, side * square / 2, 0.225),
                (square, 0.18, 0.01),
                ink,
                0.002,
            )
        )
    box("Start line", (line, 0, 0.225), (0.15, d["start_line"], 0.01), ink, 0.002)
    grains = []
    for index in range(d["grain_count"]):
        y = (index - (d["grain_count"] - 1) / 2) * d["grain_pitch"]
        grain = box(f"Paper square {index + 1}", (line, y, 0.25), (d["grain"], d["grain"], 0.04), paper, 0.009)
        grain.rotation_euler.z = radians((-19, 17, -8)[index % 3])
        grains.append(grain)

    barrier_length, _, height = d["barrier"]
    barrier = box(
        "Barrier", (near_square - barrier_length / 2 - 0.12, 0, deck_top + height / 2), d["barrier"], plywood, 0.12
    )
    fan = box(
        "Cardboard fan at rest",
        (-width / 2 - 2 - d["fan_size"] / 2, 0, 0.175),
        (d["fan_size"], d["fan_size"], 0.35),
        board,
        0.12,
    )
    bpy.context.view_layer.update()

    near_edge, far_edge = sorted(piece.location.x for piece in outline if piece.name.startswith("Crosswise line"))
    if not isclose(far_edge - near_edge, square) or not isclose(near_edge - line, d["line_to_square"]):
        raise ValueError("The square must keep its size and distance from the grain line")
    if _bounds(barrier)[0][1] > _bounds(outline[0])[0][0]:
        raise ValueError("The barrier covers part of the counting zone")
    fan_start = line - d["fan_to_line"]
    if fan_start - 0.35 < -width / 2 + 0.40 or d["fan_sweep"] >= d["fan_to_line"]:
        raise ValueError("The upright card must start inside the tray and stop before the grains")
    if d["fan_size"] > length - 0.8 or _bounds(fan)[0][1] >= -width / 2:
        raise ValueError("The card must fit between the tray walls and rest beside the tray")
    for item in [sheet, *corners, *outline, *grains, barrier]:
        (left, right), (near, far), _ = _bounds(item)
        if not (
            -width / 2 + 0.40 < left <= right < width / 2 - 0.40
            and -length / 2 + 0.40 < near <= far < length / 2 - 0.40
        ):
            raise ValueError(f"{item.name} crosses the tray wall")
    for before, after in pairwise(grains):
        if _bounds(before)[1][1] >= _bounds(after)[1][0]:
            raise ValueError("Paper squares overlap in the starting row")
    print(
        f"Both settings share the {square:g} × {square:g} cm square, {near_edge - line:g} cm from the row of {len(grains)}"
    )
    print(
        f"Card start {line - fan_start:g} cm upstream, sweep {d['fan_sweep']:g} cm. Optional barrier fits immediately before square"
    )
    tabletop = material("Sandstone-colored bench", (0.52, 0.41, 0.30), (11, 11, 11), 0.014)
    box("Table", (0, 0, -0.5), (170, 130, 1), tabletop, 0.15)
    light((-19, -10, 49), (0, 0, 0), 17500, 32)
    light((24, 19, 30), (0, 0, 0), 9200, 23)
