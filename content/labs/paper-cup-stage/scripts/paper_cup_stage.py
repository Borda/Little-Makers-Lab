"""Model a stage of twelve upturned paper cups under a board, with one more cup beside it.

Purpose: Check that every cup stands fully under the board and carries it, and show the setup before the test.
Scope: Cups are revolved shells standing on their rims. The board is a solid slab. Dimensions are in centimetres.
Usage: Run make model paper-cup-stage or make render paper-cup-stage from the repository root.
Outputs: Populate the shared studio with thirteen cups, one board and a wooden floor.
Failure: Reject touching cups, cups outside the board, a board that can tip, a gap below it and missing spare cups.
Used by: The local studio workflow for the paper cup stage lab's illustrated opening.
"""

from math import cos, pi, radians, sin

import bpy
from geometry import check_length, mesh_extent, mesh_object
from playroom import floorboards
from studio import box, dimensions, material


def _cup(d: dict, x: float, y: float, finish: bpy.types.Material) -> bpy.types.Object:
    """Revolve one thin cup that stands on its rolled rim."""
    rim, base, height, wall = d["cup_width"] / 2, d["cup_base"] / 2, d["cup_height"], d["cup_wall"]
    body = rim - 0.15
    profile = [
        (0, height - 0.4),
        (base - 0.15, height - 0.4),
        (base - 0.12, height),
        (base, height),
        (body, 0.35),
        (rim, 0.28),
        (rim, 0.08),
        (rim - 0.08, 0),
        (body - wall, 0),
        (base - 0.2, height - 0.6),
        (0, height - 0.6),
    ]
    n = 96
    points = [(r * cos(2 * pi * j / n), r * sin(2 * pi * j / n), z) for r, z in profile for j in range(n)]
    faces = [
        (k + j, k + (j + 1) % n, k + (j + 1) % n + n, k + j + n) for k in range(0, len(points) - n, n) for j in range(n)
    ]
    cup = mesh_object("Paper cup", points, faces, finish)
    for face in cup.data.polygons:
        face.use_smooth = True
    cup.modifiers.new("Crisp edges", "EDGE_SPLIT").split_angle = radians(40)
    cup.location = (x, y, 0)
    low, high = mesh_extent(cup, 0)
    check_length("cup width", high - low, d["cup_width"])
    low, high = mesh_extent(cup, 2)
    check_length("cup height", high - low, d["cup_height"])
    return cup


def _check_layout(d: dict) -> None:
    """Keep the cups apart, under the board and near enough to its edges to stop it tipping."""
    if d["pitch"] <= d["cup_width"]:
        raise ValueError("Neighbouring cups touch")
    for label, count, size in (("length", d["columns"], d["board_length"]), ("depth", d["rows"], d["board_depth"])):
        spare = size / 2 - (count - 1) * d["pitch"] / 2 - d["cup_width"] / 2
        if not 0 <= spare <= 1.5:
            raise ValueError(f"The board reaches {spare:.2f} cm past the cups along its {label}")
        print(f"The board reaches {spare:.2f} cm past the outer cups along its {label}")
    if d["columns"] * d["rows"] + 1 > d["cups"] - 6:
        raise ValueError("Keep six spare cups for the challenges")
    # The challenges keep the four corner cups and add one in the middle of each long side.
    half_x, half_y = (d["columns"] - 1) * d["pitch"] / 2, (d["rows"] - 1) * d["pitch"] / 2
    if min(half_x, 2 * half_y) <= d["cup_width"]:
        raise ValueError("The six cups of the challenge touch")
    print(f"Six cups: corners at ±{half_x:g} and ±{half_y:g} cm, {half_x - d['cup_width']:g} cm beside each middle cup")


def assemble() -> None:
    """Stand twelve cups in rows, lay the board on them and put the single cup beside the stage."""
    d = dimensions()
    _check_layout(d)
    paper = material("Blue paper", (0.10, 0.42, 0.80), (6, 6, 6), 0.002, 0.5)
    for column in range(d["columns"]):
        for row in range(d["rows"]):
            x = d["stage_x"] + (column - (d["columns"] - 1) / 2) * d["pitch"]
            _cup(d, x, (row - (d["rows"] - 1) / 2) * d["pitch"], paper)
    size = (d["board_length"], d["board_depth"], d["board_thickness"])
    birch = material("Birch wood", (0.86, 0.66, 0.40), (0.3, 8, 8), 0.004)
    board = box("Board", (d["stage_x"], 0, d["cup_height"] + size[2] / 2), size, birch, 0.2)
    check_length("board underside", mesh_extent(board, 2)[0], d["cup_height"])
    gap = d["single_x"] - d["cup_width"] / 2 - d["stage_x"] - size[0] / 2
    if gap < 5:
        raise ValueError("Keep the single cup clear of the stage")
    _cup(d, d["single_x"], -4, paper)
    floorboards()
    print(
        f"{d['columns'] * d['rows']} cups carry the board at {d['cup_height']:g} cm, the single cup is {gap:g} cm away"
    )
