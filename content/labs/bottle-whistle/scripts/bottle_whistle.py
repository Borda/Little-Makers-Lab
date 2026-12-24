"""Build the open bottle and the folded card, and check how much of the opening the card leaves free.

Purpose: Let maintainers check the seat of the folded card on the far rim and inspect the finished parts.
Scope: Work in centimetres from the prepared dimensions. The neck is a plain tube without a thread or support ring.
Usage: Run make model bottle-whistle or build the illustrated lab to render the opening image.
Outputs: Print the free opening for both folds and leave the bottle and the folded card on the table.
Failure: Raise an error if the short part closes the blowing gap, misses the opening or the long part reaches the shoulder.
Used by: Standalone proofing and opening artwork. The geometry does not establish which notes a physical bottle sounds.
"""

from math import acos, cos, pi, sin, sqrt, tau

from geometry import check_length, mesh_extent, mesh_object
from liquids import liquid
from studio import box, dimensions, light, material

SIDES = 96


def _free_share(inner: float, covered: float) -> float:
    """Return the share of a round opening left free by a straight edge that covers part of its width."""
    offset = covered - inner
    segment = inner**2 * acos(-offset / inner) + offset * sqrt(inner**2 - offset**2)
    return 1 - segment / (pi * inner**2)


def _check_card(d: dict) -> None:
    """Seat the short part on the far rim, with the long part behind the neck."""
    neck, wall = d["neck_radius"], d["wall"]
    inner = neck - wall
    width, depth, _ = d["card"]
    if width <= 2 * neck:
        raise ValueError("The card must be wider than the neck")
    if depth - d["fold"] > d["neck_height"] + d["shoulder"] / 4:
        raise ValueError("The long part must hang beside the neck, above the wide shoulder")
    for fold in (d["fold"], d["fold_teen"]):
        covered = fold - wall
        gap = 2 * inner - covered
        if covered <= 0 or gap < d["min_gap"]:
            raise ValueError("The short part must cover some of the opening and leave the blowing gap")
        print(
            f"Fold {fold * 10:g} mm: covers {covered:.2f} cm, leaves {gap:.2f} of {2 * inner:.2f} cm, free area {_free_share(inner, covered):.0%}"
        )
    if depth - d["fold"] <= 2 * inner:
        raise ValueError("The long part must be the one that closes the opening when the card is turned round")


def _bottle(d: dict, x: float) -> None:
    """Stand the clear bottle with its open mouth up."""
    r, h, neck, wall = d["bottle_radius"], d["height"], d["neck_radius"], d["wall"]
    foot, top = h - d["neck_height"] - d["shoulder"], h - d["neck_height"]
    outer = [(r - 0.5, 0), (r - 0.1, 0.2), (r, 0.6)]
    for z in (5, 9):
        outer += [(r, z - 0.3), (r - 0.12, z), (r, z + 0.3)]
    outer.append((r, foot))
    steps = 14
    for i in range(1, steps + 1):
        s = i / steps
        outer.append((r + (neck - r) * (1 - cos(pi * s)) / 2, foot + (top - foot) * s))
    for z in (h - 1.7, h - 1):
        outer += [(neck, z - 0.15), (neck + 0.12, z), (neck, z + 0.15)]
    outer.append((neck, h))
    profile = [*outer, *((rr - wall, max(z, wall)) for rr, z in reversed(outer))]
    vertices = [(rr * cos(tau * i / SIDES), rr * sin(tau * i / SIDES), z) for rr, z in profile for i in range(SIDES)]
    faces: list[tuple[int, ...]] = [
        (j * SIDES + i, j * SIDES + (i + 1) % SIDES, (j + 1) * SIDES + (i + 1) % SIDES, (j + 1) * SIDES + i)
        for j in range(len(profile) - 1)
        for i in range(SIDES)
    ]
    faces.extend((tuple(reversed(range(SIDES))), tuple(range(len(vertices) - SIDES, len(vertices)))))
    pet = material("Blue PET plastic", (0.55, 0.8, 0.95), (1, 1, 1), 0, 0.08)
    liquid(pet, (0.3, 0.68, 0.95), ripple=0, transmission=0.45)
    shell = mesh_object("Bottle", vertices, faces, pet)
    for face in shell.data.polygons:
        face.use_smooth = len(face.vertices) == 4
    check_length("Bottle height", mesh_extent(shell, 2)[1] - mesh_extent(shell, 2)[0], h)
    shell.location.x = x


def _card(d: dict, x: float) -> None:
    """Lay the long part on the table with the short part standing at its back edge."""
    width, depth, thick = d["card"]
    coral = material("Stiff coral card", (0.84, 0.3, 0.17), (14, 14, 14), 0.004)
    long = depth - d["fold"]
    box("Long part", (x, -long / 2, thick / 2), (width, long, thick), coral, 0)
    short = box("Short part", (x, thick / 2, d["fold"] / 2), (width, thick, d["fold"]), coral, 0)
    check_length("Short part", mesh_extent(short, 2)[1], d["fold"])


def assemble() -> None:
    """Check the card on the neck, then show both parts ready on the table."""
    d = dimensions()
    _check_card(d)
    _bottle(d, -4)
    _card(d, 5)
    table = material("Light oak table", (0.80, 0.66, 0.47), (3, 30, 30), 0.004)
    box("Table", (0, 0, -0.5), (145, 85, 1), table, 0)
    light((-20, -26, 34), (0, 0, 8), 13000, 16)
    light((18, 14, 30), (0, 0, 10), 5000, 16)
