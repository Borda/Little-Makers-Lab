"""Check the hinged, concertina-fold panel on a paper satellite.

Purpose: Compare the deployment path for two locations of the same aerial.
Scope: Use rigid segments and ideal folds in centimetres, with the right wing centred on socket A.
Usage: Run make model folding-satellite-panels or make render folding-satellite-panels.
Outputs: Display the folded panels with the aerial in socket A and report the hinge sweep, obstruction and clearances.
Failure: Raise ValueError if the hinge, obstacle or unfolded panel falls outside the intended envelope.
Used by: The lab builder and its illustrated opening workflow.
"""

from itertools import pairwise
from math import acos, atan2, degrees, sin

from geometry import check_length, mesh_extent
from studio import box, dimensions, light, material


def assemble() -> None:
    """Check all deployment phases and show the folded panels beside the aerial before the first test."""
    d = dimensions()
    base_width, base_depth, base_height = d["base"]
    body_width, body_depth, body_height = d["body"]
    wing_length, wing_width, paper = d["wing"]
    aerial_width, aerial_height, aerial_card = d["aerial"]
    socket_length, socket_width, socket_height = d["socket"]
    socket_x = d["socket_x"]
    blocked_y, clear_y = d["socket_y"]
    foot = d["foot"]
    folds = d["folds"]
    segment = wing_length / folds
    hinge_x = body_width / 2
    hinge_z = base_height + body_height
    # During the hinge swing the folded packet's corners stay within a radius
    # that includes its stack thickness. The alternate folds then extend along x.
    hinge_sweep = (segment**2 + (folds * paper) ** 2) ** 0.5
    near_face = socket_x - aerial_card / 2
    distance = near_face - hinge_x
    body_gap = distance - hinge_sweep
    clear_gap = clear_y - (wing_width + aerial_width) / 2
    if body_gap <= 0 or distance >= wing_length or clear_gap <= 0:
        raise ValueError("Both sockets must clear the hinge and only A may obstruct full extension")
    if abs(blocked_y) + aerial_width / 2 >= wing_width / 2 or body_height <= segment:
        raise ValueError("Socket A must cross the panel and the packet must swing above the base")
    collision_angle = acos(distance / wing_length)
    tip_z = hinge_z + segment * sin(collision_angle)
    if base_height + aerial_height <= tip_z:
        raise ValueError("The opening panel must meet the side of the aerial at first contact")
    if hinge_x + wing_length > base_width / 2 or socket_x - foot <= hinge_x:
        raise ValueError("The open wings and the aerial foot must remain over the card base")
    if socket_width <= aerial_width or clear_y + socket_width / 2 >= base_depth / 2:
        raise ValueError("Both channels must fit over the foot and sit entirely over the base")

    kraft = material("Reused box", (0.50, 0.34, 0.20), (12, 12, 14), 0.005)
    blue = material("Paper solar panel", (0.045, 0.17, 0.37), (15, 15, 15), 0.004)
    grid = material("Pencil grid", (0.27, 0.44, 0.62), (15, 15, 15), 0.003)
    cream = material("Card base", (0.86, 0.76, 0.56), (16, 16, 16), 0.004)
    yellow = material("Tape", (0.85, 0.60, 0.11), (16, 16, 16), 0.004)
    pale = material("Card strap", (0.55, 0.74, 0.86), (16, 16, 16), 0.004)
    red = material("Card aerial", (0.64, 0.17, 0.09), (16, 16, 16), 0.004)
    ink = material("Pencil line", (0.05, 0.06, 0.08), (15, 15, 15), 0.002)
    desk = material("Desk", (0.36, 0.52, 0.48), (1, 18, 16), 0.012)
    box("Card base", (0, 0, base_height / 2), d["base"], cream, 0.02)
    box("Desk", (0, 0, -0.5), (140, 120, 1), desk, 0.2)
    box("Reused box", (0, 0, base_height + body_height / 2), d["body"], kraft, 0.04)
    box("Box lid", (0, 0, hinge_z - 0.09), (body_width, body_depth, 0.18), kraft, 0.03)
    low_z = hinge_z - (segment**2 - d["flap"] ** 2) ** 0.5
    if low_z <= base_height:
        raise ValueError("The hanging panels must clear the card base")
    inner = 0.06
    rise = (segment**2 - (d["flap"] - inner) ** 2) ** 0.5
    # The outer part hangs from the lid edge, the next two fold back between it and the box.
    creases = [(0, hinge_z), (d["flap"], low_z), (inner, low_z + rise), (inner, low_z + rise - segment)]
    for side in (-1, 1):
        for (x0, z0), (x1, z1) in pairwise(creases):
            centre = (side * (hinge_x + (x0 + x1) / 2), 0, (z0 + z1) / 2)
            turn = -atan2(z1 - z0, side * (x1 - x0))
            panel = box("Fold panel", centre, (segment, wing_width, paper), blue, 0)
            panel.rotation_euler[1] = turn
            low, high = mesh_extent(panel, 1)
            check_length("Measured panel width", high - low, wing_width)
        (x0, z0), (x1, z1) = creases[:2]
        turn = -atan2(z1 - z0, side * (x1 - x0))
        for cell in (-1, 0, 1):
            lines = box(
                "Panel grid",
                (side * (hinge_x + (x0 + x1) / 2 + 0.06), cell * 0.72, (z0 + z1) / 2 + 0.02),
                (segment - 0.20, 0.035, 0.012),
                grid,
                0,
            )
            lines.rotation_euler[1] = turn
        box("Tape on the lid", (side * (hinge_x - 0.3), 0, hinge_z + 0.015), (0.6, wing_width, 0.03), yellow, 0.005)
        tape = box(
            "Tape on the panel", (side * (hinge_x + 0.13), 0, hinge_z - 0.28), (0.6, wing_width, 0.03), yellow, 0.005
        )
        tape.rotation_euler[1] = turn
    for mark in range(d["scale"] + 1):
        length = 0.6 if mark % 5 == 0 else 0.4
        box(
            "Scale mark",
            (hinge_x + mark, -body_depth / 2 + length / 2, base_height + 0.006),
            (0.07, length, 0.012),
            ink,
            0,
        )
    box(
        "Scale line",
        (hinge_x + d["scale"] / 2, -body_depth / 2, base_height + 0.006),
        (d["scale"] + 0.07, 0.07, 0.012),
        ink,
        0,
    )
    for y in (blocked_y, clear_y):
        box(
            "Socket strap",
            (socket_x - socket_length / 2, y, base_height + aerial_card + socket_height / 2),
            (socket_length, socket_width, socket_height),
            pale,
            0.01,
        )
        for side in (-1, 1):
            box(
                "Socket tape",
                (socket_x - socket_length / 2, y + side * socket_width / 2, base_height + 0.04),
                (socket_length, 0.75, 0.07),
                yellow,
                0.01,
            )
    box(
        "Aerial foot",
        (socket_x - foot / 2, blocked_y, base_height + aerial_card / 2),
        (foot, aerial_width, aerial_card),
        red,
        0,
    )
    box(
        "Upright aerial",
        (socket_x, blocked_y, base_height + aerial_height / 2),
        (aerial_card, aerial_width, aerial_height),
        red,
        0,
    )
    print(f"Hinge sweep clearance {body_gap:.2f} cm, A first contact at {degrees(collision_angle):.1f}° fold angle")
    print(
        f"B side clearance {clear_gap:.2f} cm throughout deployment, fully open span {body_width + 2 * wing_length:g} cm"
    )
    light((-16, -19, 31), (0, 0, 0), 1650, 18)
    light((17, 15, 24), (0, 0, 0), 500, 14)
