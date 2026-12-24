"""Build the solar calculator and measure how much of its cell a shade covers.

Purpose: Give the lab opening a recognisable calculator with a separate display, solar cell and strip of card.
Scope: Use representative centimetre dimensions for a typical solar-only calculator. Check masking at fixed part
    positions. The saved pose shows the start, with the strip on the table. The scene does not calculate electrical output or display contrast.
Usage: Run make model solar-electricity or make render solar-electricity from the repository root.
Outputs: Populate the shared Blender studio scene and print the covered fraction checked for each row.
Failure: Raise an error when the mask misses its target, collides with the display area or has an invalid trial position.
Used by: The lab builder via tools/studio.py.
"""

from math import isclose

from mathutils import Vector
from studio import box, dimensions, light, material


def _bounds(obj):
    """Return world-space limits from a part's mesh bounding box."""
    corners = [obj.matrix_world @ Vector(vertex) for vertex in obj.bound_box]
    return tuple((min(axis), max(axis)) for axis in zip(*corners))


def assemble() -> None:
    """Place the cell mask at the three trial positions and check each overlap."""
    d = dimensions()
    blue = material("Midnight blue plastic", (0.023, 0.14, 0.25), (7, 7, 7), 0.004)
    keys = material("Ivory keys", (0.83, 0.86, 0.83), (14, 14, 14), 0.003)
    glass = material("Liquid crystal glass", (0.52, 0.64, 0.50), (18, 18, 18), 0.002, 0.33)
    cell = material("Photovoltaic strip", (0.15, 0.060, 0.08), (4, 18, 26), 0.002, 0.22)
    copper = material("Cell separators", (0.49, 0.26, 0.17), (20, 20, 20), 0.002, 0.36)
    cardboard = material("Ochre cardboard", (0.66, 0.42, 0.15), (9, 9, 20), 0.012)

    width, length, height = d["body"]
    panel_w, panel_length, panel_t = d["panel"]
    screen_w, _, screen_t = d["screen"]
    panel_y, screen_y = d["panel_y"], d["screen_y"]
    shade_w, shade_length, shade_t = d["mask"]
    body = box("Calculator casing", (0, 0, height / 2), (width, length, height), blue, 0.22)
    panel = box("Solar cell edge", (0, panel_y, height + panel_t / 2), d["panel"], copper, 0.009)
    screen = box("LCD", (0, screen_y, height + screen_t / 2), d["screen"], glass, 0.03)
    for i in range(4):
        box(
            "Solar segment",
            ((i - 1.5) * panel_w / 4, panel_y, height + panel_t),
            (panel_w / 4 - 0.045, panel_length - 0.06, 0.024),
            cell,
            0.007,
        )
    for row in range(4):
        for column in range(5):
            box("Key", ((column - 2) * 1.29, -1.02 - 1.19 * row, height), (0.98, 0.80, 0.3), keys, 0.14)
    # Represent a single readable seven-segment digit in the selected pose.
    for x, y, w, h in (
        (0, 0.55, 0.64, 0.09),
        (0, 0, 0.64, 0.09),
        (0, -0.55, 0.64, 0.09),
        (-0.38, 0.28, 0.09, 0.42),
        (0.38, 0.28, 0.09, 0.42),
        (-0.38, -0.28, 0.09, 0.42),
        (0.38, -0.28, 0.09, 0.42),
    ):
        box("LCD segment", (2.05 + x, screen_y + y, height + screen_t), (w, h, 0.008), blue, 0.003)

    left, right = _bounds(panel)[0]
    panel_near, panel_far = _bounds(panel)[1]
    lcd_near = _bounds(screen)[1][0]
    contact = _bounds(panel)[2][1] + 0.012
    if screen_w > width or panel_w > width or _bounds(screen)[1][1] > _bounds(body)[1][1]:
        raise ValueError("Both insets must fit inside the calculator")
    for covered in d["cover_fractions"]:
        # The leading edge moves rightwards across the panel without reaching the LCD.
        shade = box(
            f"Mask at {covered:.0%}",
            (left + covered * panel_w - shade_w / 2, panel_y, contact + shade_t / 2),
            (shade_w, shade_length, shade_t),
            cardboard,
            0.01,
        )
        (start, end), (near, far), (base, _) = _bounds(shade)
        overlap = max(0, min(end, right) - max(start, left))
        if not isclose(overlap / panel_w, covered, abs_tol=0.00001):
            raise ValueError(f"Calculated shadow overlap differs from {covered:.0%}")
        if not near < panel_near < panel_far < far < lcd_near or not isclose(base, contact, abs_tol=0.00001):
            raise ValueError("The mask must span the panel, clear the screen and reach the cell surface")
        print(f"Mask {covered:.0%}: covers {overlap:.2f} cm of {panel_w:.2f} cm, clears LCD by {lcd_near - far:.2f} cm")
        shade.hide_render = True
        shade.hide_set(True)

    # Before the first trial the strip lies flat on the table, level with the cell.
    box(
        "Strip on the table",
        (-width / 2 - d["mask_gap"] - shade_w / 2, panel_y, shade_t / 2),
        d["mask"],
        cardboard,
        0.01,
    )

    table = material("Pale blue stone", (0.40, 0.66, 0.75), (5, 5, 11), 0.009)
    box("Table", (0, 0, -1), (100, 100, 2), table, 0.1)
    light((-8, -11, 20), (0, 0, 1), 5000, 10)
    light((10, 4, 14), (0, 0, 1), 2100, 9)
