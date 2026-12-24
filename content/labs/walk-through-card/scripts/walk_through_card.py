"""Measure the slit pattern and model one opened paper loop beside an uncut postcard.

Purpose: Check that every cut leaves a joined strip and compare how far loops with three and seven cuts can reach.
Scope: Dimensions are in centimetres. The reach is the shortest closed path through the unstretched paper, laid double.
    The opened ring is illustrative. Crease stiffness, paper tearing and the pull of a hand are unmodelled.
Usage: Run make model walk-through-card or make render walk-through-card from the repository root.
Outputs: Add loop B and a plain postcard to the studio and log the greatest reach of loops A, B and the third trial.
Failure: Raise an error on an interrupted end, a cut that parts the paper or a loop that breaks the expected order.
Used by: The guide's illustrated opening and its geometry proof.
"""

from itertools import pairwise
from math import cos, dist, pi, sin, sqrt

from geometry import check_length, mesh_object
from studio import box, dimensions, light, material


def _reach(data: dict, count: int, pitch: float) -> float:
    """Follow the taut paper path from one crease end to the other, touching each cut tip."""
    folded, depth, first = (data[key] for key in ("folded_width", "cut_depth", "first_cut"))
    places = [first + pitch * index for index in range(count)]
    check_length("End left whole", data["length"] - places[-1], first)
    if count % 2 == 0 or not 0 < folded - depth < depth < folded:
        raise ValueError(f"{count} cuts of {depth} cm part the paper or leave no zigzag")
    # Odd cuts rise from the crease and even cuts descend from the open edge.
    tips = [(x, depth if index % 2 == 0 else folded - depth) for index, x in enumerate(places)]
    return 2 * depth + sum(dist(p, q) for p, q in pairwise(tips))


def _ring(cuts: int, leg: float, width: float) -> tuple[list, list]:
    """Lay the zigzag strip around a circle with one outer bridge for each crease cut and layer."""
    joints = 2 * (cuts + 1)
    inner = 4.9
    turn = cos(2 * pi / joints)
    outer = inner * turn + sqrt(inner**2 * (turn**2 - 1) + leg**2)
    centres = [
        (r * cos(2 * pi * i / joints), r * sin(2 * pi * i / joints))
        for i in range(joints)
        for r in [outer if i % 2 else inner]
    ]
    check_length("Leg of the zigzag", dist(centres[0], centres[1]), leg)
    vertices: list[tuple[float, float, float]] = []
    faces: list[tuple[int, ...]] = []
    for i, (x, y) in enumerate(centres):
        before, after = centres[i - 1], centres[(i + 1) % joints]
        legs = [((x - before[0]) / leg, (y - before[1]) / leg), ((after[0] - x) / leg, (after[1] - y) / leg)]
        # The strip bends towards alternate sides, so its notch changes side at each joint.
        side = -1 if i % 2 else 1
        normals = [(side * dy * width / 2, -side * dx * width / 2) for dx, dy in legs]
        across = (normals[0][0] + normals[1][0], normals[0][1] + normals[1][1])
        size = width**2 / 2 / (across[0] ** 2 + across[1] ** 2)
        lift = 0.35 if i % 2 else 0.03
        vertices += [
            (x + across[0] * size, y + across[1] * size, lift),
            (x - normals[0][0], y - normals[0][1], lift),
            (x - normals[1][0], y - normals[1][1], lift),
        ]
        here, there = 3 * i, 3 * ((i + 1) % joints)
        faces += [(here, here + 1, here + 2), (here, here + 2, there, there + 1)]
    return vertices, faces


def assemble() -> None:
    """Check the three cutting patterns and show loop B beside a postcard that is still whole."""
    data = dimensions()
    reaches = [_reach(data, count, data[key]) for count, key in ((3, "pitch_a"), (7, "pitch_b"), (13, "pitch_trial"))]
    for name, reach in zip(("A, 3 cuts", "B, 7 cuts", "Third postcard, 13 cuts"), reaches, strict=True):
        print(f"{name}: reaches at most {reach:.1f} cm, {2 * reach:.1f} cm around.")
    if not reaches[0] + 5 < reaches[1] < 30:
        raise ValueError("Loops A and B are too close to compare or B is longer than the ruler")
    paper = material("Leaf green paper", (0.53, 0.79, 0.35), (5, 5, 5), 0.004)
    vertices, faces = _ring(7, 4.4, data["strip_width"])
    loop = mesh_object("Opened paper loop B", vertices, faces, paper)
    loop.location.x = 8.6
    thickness = data["paper_thickness"]
    card = box(
        "Uncut paper postcard", (-10.2, 0, 0.03), (data["length"], 2 * data["folded_width"], thickness), paper, 0
    )
    check_length("Postcard length", card.dimensions.x, 14.8)
    worktop = material("Table surface", (0.62, 0.48, 0.34), (0.25, 4, 4), 0.008)
    box("Table surface", (0, 0, -0.5), (120, 120, 1), worktop, 0)
    light((-8, -9, 20), (0, 0, 0), 1600, 18)
    light((10, 7, 16), (0, 0, 0), 900, 12)
