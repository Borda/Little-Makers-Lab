"""Model an unfinished flower of upturned cups with a bowl and a tower of spare cups.

Purpose: Check how many cups fit around each middle and show the parts without revealing a finished ring.
Scope: Cups and bowl are revolved shells standing on their rims. Dimensions are in centimetres.
Usage: Run make model six-cup-flower or make render six-cup-flower from the repository root.
Outputs: Populate the shared studio with twelve cups, one bowl and a kitchen table.
Failure: Reject parts whose measured width is wrong, rings that do not close, cups that cannot nest and
    groups that touch each other.
Used by: The local studio workflow for the cup flower lab's illustrated opening.
"""

from itertools import pairwise
from math import asin, cos, hypot, pi, radians, sin

import bpy
from geometry import check_length, mesh_extent, mesh_object
from playroom import kitchen_table
from studio import dimensions, material

#: Directions of the cups already standing around the middle cup in the opening.
PETALS = (120, 180, 240)
#: Outward roll of a cup rim.
LIP = 0.15


def _shell(name: str, profile: list, place: tuple, finish: bpy.types.Material) -> bpy.types.Object:
    """Revolve a closed profile that starts and ends on the axis."""
    n = 96
    points = [(r * cos(2 * pi * j / n), r * sin(2 * pi * j / n), z) for r, z in profile for j in range(n)]
    faces = [
        (k + j, k + (j + 1) % n, k + (j + 1) % n + n, k + j + n) for k in range(0, len(points) - n, n) for j in range(n)
    ]
    shell = mesh_object(name, points, faces, finish)
    for face in shell.data.polygons:
        face.use_smooth = True
    crease = shell.modifiers.new("Crisp edges", "EDGE_SPLIT")
    crease.split_angle = radians(40)
    shell.location = place
    return shell


def _cup(d: dict, place: tuple, finish: bpy.types.Material) -> bpy.types.Object:
    """Stand one cup on its rolled rim."""
    rim, base, height, wall = d["cup_width"] / 2, d["cup_base"] / 2, d["cup_height"], d["cup_wall"]
    body = rim - LIP
    profile = [
        (0, height),
        (base - 0.1, height),
        (base, height - 0.1),
        (body, 0.35),
        (rim, 0.28),
        (rim, 0.08),
        (rim - 0.08, 0),
        (body - wall, 0),
        (base - wall, height - 0.5),
        (0, height - 0.5),
    ]
    cup = _shell("Paper cup", profile, place, finish)
    low, high = mesh_extent(cup, 0)
    check_length("cup width", high - low, d["cup_width"])
    return cup


def ring(middle: float, cup: float) -> int:
    """Count the cups around a round middle, measure the gaps and try one more cup."""
    reach = (middle + cup) / 2
    count = int(pi / asin(cup / 2 / reach) + 1e-9)
    for cups, fits in ((count, True), (count + 1, False)):
        spots = [(reach * cos(2 * pi * i / cups), reach * sin(2 * pi * i / cups)) for i in range(cups)]
        gap = hypot(spots[1][0] - spots[0][0], spots[1][1] - spots[0][1]) - cup
        if (gap > -1e-9) != fits:
            raise ValueError(f"{cups} cups around {middle:g} cm leave {gap:.2f} cm between neighbours")
        if fits:
            print(f"Middle {middle:g} cm: {cups} cups, {max(gap, 0):.2f} cm between neighbours")
    return count


def _check_rings(d: dict) -> None:
    """Compare every middle used on the card, also for slightly narrower and wider cups."""
    for cup in (d["cup_width"] - 1, d["cup_width"], d["cup_width"] + 1):
        tube, same, small, big = (
            ring(middle, cup) for middle in (d["tube_width"], cup, d["small_bowl_width"], d["bowl_width"])
        )
        if same != 6 or not tube < same < small < big:
            raise ValueError(f"The rings of {cup:g} cm cups must grow from the tube to the big bowl")
        if big + 1 > d["cups"]:
            raise ValueError("Keep one cup to squeeze into the ring around the big bowl")


def assemble() -> None:
    """Place the started flower, the bowl and the tower on the table."""
    d = dimensions()
    _check_rings(d)
    cup_finish = material("Blue paper", (0.10, 0.42, 0.80), (6, 6, 6), 0.002, 0.5)
    width, x = d["cup_width"], d["flower_x"]
    middle = _cup(d, (x, 0, 0), cup_finish)
    petals = [_cup(d, (x + width * cos(radians(a)), width * sin(radians(a)), 0), cup_finish) for a in PETALS]
    for petal in petals:
        check_length("contact with the middle", (petal.location - middle.location).length, width)
    for one, other in pairwise(petals):
        check_length("contact between neighbours", (one.location - other.location).length, width)

    step, height = d["nest_step"], d["cup_height"]
    slope = (width / 2 - LIP - d["cup_base"] / 2) / (height - 0.45)
    if step * slope <= d["cup_wall"] or step < 0.5:
        raise ValueError("The stacked cups cut into each other")
    spare = d["cups"] - 1 - len(petals)
    for k in range(spare):
        _cup(d, (d["stack_x"], 0, k * step), cup_finish)

    rim, foot, tall, wall = d["bowl_width"] / 2, d["bowl_base"] / 2, d["bowl_height"], d["bowl_wall"]
    arc = [(foot + (rim - foot) * sin(pi / 2 * t / 12), (tall - 0.6) * cos(pi / 2 * t / 12)) for t in range(13)]
    outside = [(0, tall - 0.3), (foot - 0.5, tall - 0.3), (foot - 0.4, tall), (foot, tall), *arc]
    inside = [(max(r - wall, 0), max(z - wall, 0)) for r, z in reversed(arc)]
    bowl_finish = material("Teal plastic", (0.04, 0.50, 0.45), (5, 5, 5), 0.002, 0.35)
    bowl = _shell("Plastic bowl", [*outside, *inside, (0, tall - 0.6 - wall)], (d["bowl_x"], 0, 0), bowl_finish)
    low, high = mesh_extent(bowl, 0)
    check_length("bowl width", high - low, d["bowl_width"])

    gaps = (d["bowl_x"] - rim - (x + width / 2), d["stack_x"] - width / 2 - (d["bowl_x"] + rim))
    if min(gaps) < 1:
        raise ValueError("Keep the flower, the bowl and the tower apart")
    kitchen_table(66, 32, material("Cream cotton", (0.90, 0.84, 0.70), (22, 22, 10), 0.004))
    print(
        f"{1 + len(petals)} cups in the started flower, {spare} in the tower, clearances {gaps[0]:g} and {gaps[1]:g} cm"
    )
