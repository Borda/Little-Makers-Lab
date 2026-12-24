"""Fit three square foundations beneath one rice-filled tower with a single leg.

Purpose: Illustrate the sand settlement experiment and verify the starting geometry.
Scope: Use centimetres for the pot, leg, tray and three bases. The sand surface starts flat in every trial.
Usage: Run make model sand-foundation from the repository root.
Outputs: Save the tower on the 3 cm square after checking all three contact areas and clearances.
Failure: Raise an error on misplaced parts, a mismatched contact, a wrong volume or inadequate tray clearance.
Used by: The sand foundation card's local model, preview and opening render.
"""

from math import isclose, pi

import bpy
from geometry import box_bounds, smooth_cylinder
from mathutils import Vector
from studio import box, dimensions, light, material


def _tower(base: float, d: dict) -> tuple:
    """Stand the leg on the given height and the full pot centrally on the leg."""
    leg_side, height, radius = d["leg_side"], d["pot_height"], d["pot_radius"]
    red = material("Red wooden block", (0.62, 0.075, 0.035), (9, 9, 14), 0.008)
    leg = box("Single leg", (0, 0, base + leg_side / 2), (leg_side,) * 3, red, 0.07)
    bottom = base + leg_side
    pale = material("Cream plastic", (0.80, 0.74, 0.58), (10, 10, 18), 0.008, 0.33)
    body = smooth_cylinder("Pot of rice", (0, 0, bottom + height / 2), radius, height, pale, sides=64)
    blue = material("Blue plastic lid", (0.05, 0.30, 0.66), (10, 10, 18), 0.008, 0.33)
    lid_height = d["lid_height"]
    top = (0, 0, bottom + height + lid_height / 2)
    lid = smooth_cylinder("Lid", top, radius + 0.2, lid_height, blue, sides=64)
    return leg, body, lid


def assemble() -> None:
    """Check the bare leg and both squares on the same level sand surface beneath the same pot."""
    d = dimensions()
    length, width, depth = d["tray_length"], d["tray_width"], d["tray_depth"]
    sand_depth, card_depth, leg_side = d["sand_depth"], d["square_thickness"], d["leg_side"]
    squares = d["square_widths"]
    if not (0 < sand_depth < depth and 0 < leg_side < squares[0] < squares[1]):
        raise ValueError("The tray needs freeboard and three increasing base widths")
    capacity = pi * (d["pot_radius"] - d["pot_wall"]) ** 2 * (d["pot_height"] - d["pot_wall"])
    if not 250 <= capacity < 260:
        raise ValueError("The pot must be full with 250 ml of rice")

    enamel = material("Teal tray", (0.025, 0.32, 0.29), (11, 11, 11), 0.006, 0.29)
    sand = material("Golden play sand", (0.68, 0.42, 0.19), (25, 25, 25), 0.10, 0.91)
    card = material("Kraft card", (0.65, 0.49, 0.33), (17, 17, 20), 0.017)
    floor = box("Tray floor", (0, 0, -0.15), (length + 0.6, width + 0.6, 0.3), enamel, 0.1)
    for side in (-1, 1):
        box("Tray end", (side * (length / 2 + 0.15), 0, depth / 2), (0.3, width + 0.6, depth), enamel, 0.09)
        box("Tray side", (0, side * (width / 2 + 0.15), depth / 2), (length, 0.3, depth), enamel, 0.09)
    fill = box("Loose level sand", (0, 0, sand_depth / 2), (length, width, sand_depth), sand, 0)
    sand_x, sand_y, sand_z = box_bounds(fill)
    if not isclose(sand_z[0], box_bounds(floor)[2][1], abs_tol=0.00001):
        raise ValueError("The sand must touch the tray floor")

    # The tower keeps its height over the 3 cm square. The other trials only change what touches the sand.
    leg, body, _ = _tower(sand_depth + card_depth, d)
    leg_x, leg_y, leg_z = box_bounds(leg)
    if not isclose(leg_z[1], box_bounds(body)[2][0], abs_tol=0.00001):
        raise ValueError("The pot must rest on the leg")
    for size in (leg_side, *squares):
        if size == leg_side:
            base_x, base_y = leg_x, leg_y
        else:
            center = (0, 0, sand_depth + card_depth / 2)
            square = box("Card foundation", center, (size, size, card_depth), card, 0.02)
            base_x, base_y, base_z = box_bounds(square)
            if not (isclose(base_z[0], sand_z[1], abs_tol=0.00001) and isclose(base_z[1], leg_z[0], abs_tol=0.00001)):
                raise ValueError("The square must contact both the sand and the leg")
        for base_axis, leg_axis, sand_axis in ((base_x, leg_x, sand_x), (base_y, leg_y, sand_y)):
            if not (
                isclose(base_axis[1] - base_axis[0], size, abs_tol=0.00001)
                and isclose(sum(base_axis), sum(leg_axis), abs_tol=0.00001)
                and sand_axis[0] < base_axis[0] < base_axis[1] < sand_axis[1]
            ):
                raise ValueError("The foundation must have the intended size and centre on the sand")
        margin = min(base_x[0] - sand_x[0], base_y[0] - sand_y[0])
        print(f"Foundation {size:g} cm: {size**2:g} cm² footprint, {margin:g} cm minimum clearance")
        if size == squares[1]:
            bpy.data.objects.remove(square, do_unlink=True)
    print(f"Pot: {capacity:.0f} ml, held {leg_side:g} cm above its base, {sand_depth:g} cm of sand below")

    table = material("Pale blue worktop", (0.57, 0.68, 0.74), (13, 13, 9), 0.009)
    box("Table", (0, 0, -0.8), (140, 135, 1), table, 0.1)
    target = Vector((0, 0, 5))
    light((-16, -12, 27), target, 7200, 19)
    light((17, 8, 24), target, 4500, 20)
