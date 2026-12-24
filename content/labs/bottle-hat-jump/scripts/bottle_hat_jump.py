"""Stand an open bottle on the floor with a decorated paper hat resting on its neck.

Purpose: Check that the rolled hat sits loosely on the neck and show the setup before the first clap.
Scope: Work in centimetres from the prepared dimensions. The clap, the moving air and the jump are not simulated.
Usage: Run make model bottle-hat-jump or make render bottle-hat-jump from the repository root.
Outputs: Print the size, seat and weight of the hat and leave the bottle, hat and crayon in the shared studio.
Failure: Raise ValueError when the hat misses the rim, touches the ring or shoulder or cannot cover the neck.
Used by: The studio for the opening of the card and the chapter preview.
"""

from math import cos, hypot, pi, sin, sqrt, tau

import bpy
from geometry import check_length, mesh_extent, mesh_object, smooth_cylinder
from liquids import liquid
from playroom import floorboards
from studio import dimensions, light, material

SIDES = 96


def _turned(name: str, profile: list, finish: bpy.types.Material) -> bpy.types.Object:
    """Revolve a profile of radius and height around the vertical axis."""
    points = [(r * cos(tau * i / SIDES), r * sin(tau * i / SIDES), z) for r, z in profile for i in range(SIDES)]
    faces = [
        (j * SIDES + i, j * SIDES + (i + 1) % SIDES, (j + 1) * SIDES + (i + 1) % SIDES, (j + 1) * SIDES + i)
        for j in range(len(profile) - 1)
        for i in range(SIDES)
    ]
    part = mesh_object(name, points, faces, finish)
    for face in part.data.polygons:
        face.use_smooth = True
    return part


def _shoulder_radius(d: dict, drop: float) -> float:
    """Give the outer radius of the bottle at a distance below its rim."""
    s = min(1.0, max(0.0, (drop - d["neck_height"]) / d["shoulder"]))
    return d["neck_radius"] + (d["bottle_radius"] - d["neck_radius"]) * (1 - cos(pi * s)) / 2


def _check_hat(d: dict) -> tuple[float, float, float]:
    """Roll the quarter circle and return the radius of the hat, its height and the drop from tip to rim."""
    slant = d["paper"]
    radius = slant / 4
    height = sqrt(slant**2 - radius**2)
    seat = d["neck_radius"] * height / radius
    skirt = height - seat
    if radius <= d["ring_radius"] or not 0.3 * height < skirt < 0.7 * height:
        raise ValueError("The hat must cover the neck and rest on its rim about halfway up")
    ring_gap = (seat + d["ring_drop"]) * radius / height - d["ring_radius"]
    if ring_gap <= 0:
        raise ValueError("The hat must rest on the rim, not on the ring below it")
    gaps = [(seat + skirt * i / 20) * radius / height - _shoulder_radius(d, skirt * i / 20) for i in range(8, 21)]
    if min(gaps) < d["min_clearance"]:
        raise ValueError("The hat must stay clear of the shoulder, otherwise it jams")
    grams = pi * slant**2 / 4 * d["paper_grams_per_square_metre"] / 10_000
    lift = grams / 1000 * 9.81 / (pi * (d["neck_radius"] - d["wall"]) ** 2 / 10_000)
    print(f"Hat {2 * radius:g} cm wide, {height:.1f} cm high, tip {seat:.1f} cm above the rim, skirt {skirt:.1f} cm")
    print(f"Gap at the ring {ring_gap * 10:.1f} mm, at the shoulder {min(gaps) * 10:.1f} mm")
    print(f"Hat {grams:.2f} g, lifted by {lift:.0f} Pa")
    return radius, height, seat


def _bottle(d: dict) -> None:
    """Stand the clear bottle with its open neck up."""
    r, h, neck, wall = d["bottle_radius"], d["height"], d["neck_radius"], d["wall"]
    outer = [(0, 0.3), (r - 1.2, 0), (r - 0.4, 0.15), (r, 1)]
    for z in (6, 16):
        outer += [(r, z - 0.4), (r - 0.13, z), (r, z + 0.4)]
    outer += [
        (_shoulder_radius(d, drop), h - drop)
        for drop in (d["neck_height"] + d["shoulder"] * (1 - i / 18) for i in range(19))
    ]
    ring = h - d["ring_drop"]
    outer += [(d["ring_radius"], ring - 0.3), (d["ring_radius"], ring + 0.1), (neck, ring + 0.2), (neck, h)]
    inner = [(max(0, q - wall), max(z, 0.35)) for q, z in reversed(outer)]
    pet = material("Clear PET plastic", (0.6, 0.82, 0.93), (1, 1, 1), 0, 0.1)
    liquid(pet, (0.5, 0.8, 0.96), ripple=0, index=1.12, transmission=0.55)
    shell = _turned("Bottle", [*outer, *inner], pet)
    check_length("Bottle height", mesh_extent(shell, 2)[1], h)
    check_length("Bottle width", mesh_extent(shell, 0)[1] - mesh_extent(shell, 0)[0], 2 * r)


def _hat(d: dict) -> None:
    """Set the rolled hat on the rim with its orange pattern and its taped tip."""
    radius, height, seat = _check_hat(d)
    foot = d["height"] + seat - height
    thick = d["paper_thickness"]
    paper = material("White paper", (0.95, 0.95, 0.92), (8, 8, 8), 0.003)
    cone = _turned("Paper hat", [(radius, foot), (thick, foot + height)], paper)
    check_length("Hat width", mesh_extent(cone, 0)[1] - mesh_extent(cone, 0)[0], 2 * radius)

    def on(up: float, angle: float) -> tuple[float, float, float]:
        q = radius * (1 - up / height) + 0.04
        return q * cos(angle), q * sin(angle), foot + up

    wax = material("Orange wax crayon", (0.9, 0.24, 0.02), (9, 9, 9), 0.003)
    waves, n = 7, 420
    for name, middle, swing in (("Orange zigzag", 2.4, 1.0), ("Orange band", 5.2, 0.0)):
        points = []
        for i in range(n):
            t = i / n * waves % 1
            up = middle + swing * (4 * abs(t - 0.5) - 1)
            points += [on(up - 0.24, tau * i / n), on(up + 0.24, tau * i / n)]
        faces = [(2 * i, 2 * ((i + 1) % n), 2 * ((i + 1) % n) + 1, 2 * i + 1) for i in range(n)]
        mesh_object(name, points, faces, wax)
    tape = material("Yellow tape", (0.95, 0.62, 0.08), (5, 5, 5), 0.002)
    low = 8.0
    wide = radius * (1 - low / height) + 0.06
    _turned(
        "Taped tip",
        [(wide, foot + low), (0.14, foot + height - 0.1), (0.1, foot + height + 0.08), (0, foot + height + 0.1)],
        tape,
    )


def _crayon(d: dict) -> None:
    """Lay the orange crayon on the floor beside the bottle."""
    long, r = d["crayon"]
    x, y = d["crayon_place"]
    if hypot(x, y) - long / 2 < d["bottle_radius"] + 3:
        raise ValueError("Leave room for the palms beside the bottle")
    wax = material("Orange wax crayon", (0.9, 0.24, 0.02), (9, 9, 9), 0.003)
    label = material("Dark orange paper label", (0.55, 0.1, 0.02), (8, 8, 8), 0.003)
    body = _turned("Crayon", [(0, 0), (r, 0), (r, long - 1.5), (0.6 * r, long - 1.4), (0.2, long), (0, long)], wax)
    sleeve = smooth_cylinder("Crayon label", (0, 0, 0), r + 0.02, long - 3.2, label, sides=48)
    turn = 0.35
    for part, shift in ((body, 0.0), (sleeve, long / 2 - 0.9)):
        part.rotation_euler = (0, pi / 2, turn)
        start = shift - long / 2
        part.location = (x + start * cos(turn), y + start * sin(turn), r + 0.02)


def assemble() -> None:
    """Check the seat of the hat, then show the bottle ready for the first clap."""
    d = dimensions()
    _bottle(d)
    _hat(d)
    _crayon(d)
    floorboards(0)
    light((-45, -60, 80), (0, 0, 14), 95000, 40)
    light((50, 30, 70), (0, 0, 14), 36000, 45)
