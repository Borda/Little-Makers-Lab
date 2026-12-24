"""Check the colour cards and their removable reading order.

Purpose: Model three identical folded paper cards with equal-size colour swatches.
Scope: Dimensions are centimetres. The opening view shows the flaps sprung slightly on their folds, with the values hidden.
Usage: Run make model star-colours or make render star-colours.
Outputs: Display the three folded cards and report their width, swatch size and spacing.
Failure: Raise ValueError if the cards are unequal, touch or cannot contain the swatches and card identities.
Used by: The lab builder and its illustrated opening workflow.
"""

from math import radians

import bpy
from geometry import check_length, flat_disc, mesh_extent
from mathutils import Matrix
from studio import box, dimensions, light, material


def assemble() -> None:
    """Check the closed and open envelopes and show the closed cards on a table."""
    d = dimensions()
    width, length, thickness = d["card"]
    half, spacing, diameter = length / 2, d["spacing"], d["swatch_diameter"]
    if half != width or not 0 < diameter < min(width, half) - 1 or spacing <= width:
        raise ValueError("Equal square flaps must fit a swatch and label without overlapping their neighbours")

    cream = material("Same paper for all cards", (0.97, 0.95, 0.89), (14, 14, 14), 0.004)
    desk = material("Matte desk", (0.36, 0.48, 0.60), (1, 24, 16), 0.012)
    lead = material("Pencil letters", (0.06, 0.12, 0.18), (20, 20, 20), 0.005)
    box("Desk", (0, 0, -0.5), (140, 120, 1), desk, 0.15)
    for letter, x, colour in (
        ("A", -spacing, (0.51, 0.76, 0.94)),
        ("B", 0, (0.84, 0.15, 0.16)),
        ("C", spacing, (0.92, 0.46, 0.12)),
    ):
        stock = box(f"Card {letter} underside", (x, 0, thickness / 2), (width, half, thickness), cream, 0)
        flap = box(f"Card {letter} flap", (x, 0, thickness * 1.5), (width, half, thickness), cream, 0)
        low, high = mesh_extent(stock, 0)
        check_length("Closed card width", high - low, width)
        low, high = mesh_extent(flap, 1)
        check_length("Both halves unfolded", 2 * (high - low), length)
        ink = material(f"Colour pencil {letter}", colour, (20, 20, 20), 0.005)
        dot = flat_disc(f"Swatch {letter}", (x, 0.65, thickness * 2 + 0.006), diameter / 2, 0.01, ink)
        low, high = mesh_extent(dot, 0)
        check_length("Swatch diameter", high - low, diameter)
        bpy.ops.object.text_add()
        mark = bpy.context.object
        mark.name = f"Letter {letter}"
        mark.data.body = letter
        mark.data.size = d["letter_size"]
        mark.data.align_x = "CENTER"
        mark.data.materials.append(lead)
        mark.location = (x, -half / 2 + 0.3, thickness * 2 + 0.01)
        fold = Matrix.Translation((x, half / 2, thickness))
        lift = fold @ Matrix.Rotation(-radians(d["flap_lift_degrees"]), 4, "X") @ fold.inverted()
        bpy.context.view_layer.update()
        for part in (flap, dot, mark):
            part.matrix_world = lift @ part.matrix_world
    print(f"Three {width:g} × {half:g} cm cards, {diameter:g} cm swatches, {spacing - width:g} cm gaps")
    light((-8, -15, 25), (0, 0, 0), 2600, 22)
    light((14, 11, 24), (0, 0, 0), 600, 15)
