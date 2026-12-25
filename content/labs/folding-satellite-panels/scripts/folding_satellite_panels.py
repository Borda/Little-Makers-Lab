"""Check the hinged, concertina-fold panel on a card satellite.

Purpose: Compare the deployment path for two locations of the same aerial.
Scope: Use rigid segments and ideal folds in centimetres, with the right wing centred on socket A.
Usage: Run make model folding-satellite-panels or make render folding-satellite-panels.
Outputs: Display the folded panels with the aerial in socket A and report the hinge sweep, obstruction and clearances.
Failure: Raise ValueError if the hinge, obstacle or unfolded panel falls outside the intended envelope.
Used by: The lab builder and its illustrated opening workflow.
"""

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

    # The short root fields of both panels and the lid between them are glued under one card roof.
    root = d["root"]
    roof_width, roof_depth, roof_card = d["roof"]
    if 2 * root > body_width or wing_width > roof_depth or (roof_width, roof_depth) != (body_width, body_depth):
        raise ValueError("The roof must match the lid and cover both short fields")
    check_length("Doubled aerial strip", 2 * aerial_height + foot, d["aerial_strip"])
    layer = aerial_card / 2

    kraft = material("Reused box", (0.50, 0.34, 0.20), (12, 12, 14), 0.005)
    panel_card = material("Thin panel card", (0.62, 0.72, 0.78), (15, 15, 15), 0.004)
    cell_ink = material("Blue pencil cells", (0.03, 0.16, 0.46), (15, 15, 15), 0.003)
    roof_paper = material("Card roof", (0.95, 0.90, 0.76), (15, 15, 15), 0.004)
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
    # The outer part hangs from the lid edge, the next two lie parallel behind it with a small gap at each fold.
    gap = paper + 0.005
    lean = d["flap"] - 2 * gap
    drop = (segment**2 - lean**2) ** 0.5
    parts = []
    for layer_behind in range(folds):
        shift_x, shift_z = layer_behind * gap * drop / segment, layer_behind * gap * lean / segment
        top_end = (2 * gap - shift_x, hinge_z - shift_z)
        parts.append((top_end, (top_end[0] + lean, top_end[1] - drop)))
    if parts[-1][0][0] < 0:
        raise ValueError("The folded packet must hang outside the wall of the box")
    for side in (-1, 1):
        for (x0, z0), (x1, z1) in parts:
            centre = (side * (hinge_x + (x0 + x1) / 2), 0, (z0 + z1) / 2)
            turn = -atan2(z1 - z0, side * (x1 - x0))
            panel = box("Fold panel", centre, (segment, wing_width, paper), panel_card, 0)
            panel.rotation_euler[1] = turn
            low, high = mesh_extent(panel, 1)
            check_length("Measured panel width", high - low, wing_width)
        (x0, z0), (x1, z1) = parts[0]
        turn = -atan2(z1 - z0, side * (x1 - x0))
        for cell in (-1, 0, 1):
            place = (side * (hinge_x + (x0 + x1) / 2 + 0.028), cell * 0.92, (z0 + z1) / 2 + 0.009)
            drawn = box("Solar cell", place, (segment - 0.4, 0.76, 0.012), cell_ink, 0)
            drawn.rotation_euler[1] = turn
        place = (side * (hinge_x + gap - root / 2), 0, hinge_z + paper / 2)
        box("Root field", place, (root + 2 * gap, wing_width, paper), panel_card, 0)
    box("Card roof", (0, 0, hinge_z + paper + roof_card / 2), d["roof"], roof_paper, 0.01)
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
        (socket_x - foot / 2, blocked_y, base_height + layer / 2),
        (foot, aerial_width, layer),
        red,
        0,
    )
    for side in (-1, 1):
        place = (socket_x + side * layer / 2, blocked_y, base_height + aerial_height / 2)
        box("Aerial layer", place, (layer, aerial_width, aerial_height), red, 0)
    print(f"Hinge sweep clearance {body_gap:.2f} cm, A first contact at {degrees(collision_angle):.1f}° fold angle")
    print(
        f"B side clearance {clear_gap:.2f} cm throughout deployment, fully open span {body_width + 2 * wing_length:g} cm"
    )
    print(f"Each panel holds {root:g} x {wing_width:g} cm under the {roof_width:g} x {roof_depth:g} cm roof")
    light((-16, -19, 31), (0, 0, 0), 2900, 18)
    light((17, 15, 24), (0, 0, 0), 900, 14)
