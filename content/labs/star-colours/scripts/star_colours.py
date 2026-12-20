"""Check the colour cards and their removable reading order.

Purpose: Model three identical folded paper cards with equal-size colour swatches.
Scope: Dimensions are centimetres. The opening view shows the cards closed so the temperature values remain hidden.
Usage: Run make model star-colours or make render star-colours.
Outputs: Display the three folded cards and report their width, swatch size and spacing.
Failure: Raise ValueError if the cards are unequal, touch or cannot contain the swatches and card identities.
Used by: The lab builder and its illustrated opening workflow.
"""

from geometry import check_length, flat_disc, mesh_extent
from studio import box, dimensions, light, material


def assemble() -> None:
    """Check the closed and open envelopes and show the closed cards on a table."""
    d = dimensions()
    width, length, thickness = d["card"]
    half, spacing, diameter = length / 2, d["spacing"], d["swatch_diameter"]
    if half != width or not 0 < diameter < min(width, half) - 1 or spacing <= width:
        raise ValueError("Equal square flaps must fit a swatch and label without overlapping their neighbours")

    cream = material("Same paper for all cards", (0.90, 0.89, 0.84), (14, 14, 14), 0.004)
    desk = material("Matte desk", (0.22, 0.26, 0.32), (1, 24, 16), 0.012)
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
        dot = flat_disc(f"Swatch {letter}", (x, 0.4, thickness * 2 + 0.006), diameter / 2, 0.01, ink)
        low, high = mesh_extent(dot, 0)
        check_length("Swatch diameter", high - low, diameter)
    print(f"Three {width:g} × {half:g} cm cards, {diameter:g} cm swatches, {spacing - width:g} cm gaps")
    light((-8, -15, 25), (0, 0, 0), 1650, 22)
    light((14, 11, 24), (0, 0, 0), 340, 15)
