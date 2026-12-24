"""Build the coin-toss station and measure the parts used by the tally activity.

Purpose: Model a low-rim tray, one coin and a paper record after five of the twenty tosses.
Scope: Read centimetres and an illustrative list of coin faces from out/geometry.json. Check the tray rim, coin contact and tally capacity at each of the three exact checkpoints. The scene represents a landed coin and does not model its flight.
Usage: Run make model coin-toss or make lab coin-toss from the repository root.
Outputs: Supply a checked tabletop arrangement for the standard Blender preview and lab opening.
Failure: Raise an error on inconsistent dimensions, a misplaced coin or incomplete tally marks.
Used by: tools/studio.py during local model preparation and illustrated publication builds.
"""

from math import cos, isclose, pi, sin

import bpy
from geometry import evaluated_box_bounds, flat_disc, mesh_object
from studio import box, dimensions, light, material


def coin_mark(place: tuple[float, float, float], size: float, surface: bpy.types.Material) -> None:
    """Write the value of the coin flat at the given place."""
    bpy.ops.object.text_add(location=place)
    numeral = bpy.context.object
    numeral.data.body = "1"
    numeral.data.align_x = "CENTER"
    numeral.data.align_y = "CENTER"
    numeral.data.size = size
    numeral.data.offset = 0.035 * size
    numeral.data.materials.append(surface)


def star_mark(place: tuple[float, float, float], radius: float, surface: bpy.types.Material) -> None:
    """Lay a flat five-pointed star for the other side of the coin."""
    x, y, z = place
    reach = [radius if i % 2 == 0 else 0.45 * radius for i in range(10)]
    rim = [(x + r * sin(i * pi / 5), y + r * cos(i * pi / 5), z) for i, r in enumerate(reach)]
    faces = [(0, 1 + (i + 1) % 10, 1 + i) for i in range(10)]
    mesh_object("Star heading", [(x, y, z), *rim], faces, surface)


def assemble() -> None:
    """Verify the landed coin and tally positions before illuminating the station."""
    d = dimensions()
    width, depth = d["tray_width"], d["tray_depth"]
    wall, floor, rim = d["wall"], d["floor"], d["rim_height"]
    radius, thickness = d["coin_diameter"] / 2, d["coin_thickness"]
    cardboard = material("Terracotta box lid", (0.66, 0.19, 0.095), (17, 17, 17), 0.018)
    paper = material("Warm white paper", (0.95, 0.89, 0.73), (25, 25, 25), 0.006)
    nickel = material("Brushed gold finish", (0.66, 0.36, 0.09), (13, 13, 13), 0.008, 0.32)
    relief = material("Raised coin rim", (0.92, 0.61, 0.22), (13, 13, 13), 0.007, 0.27)
    ink = material("Graphite", (0.035, 0.048, 0.072), (16, 16, 16), 0.002)
    centre = -6.5
    tray = box("Tray floor", (centre, 0, floor / 2), (width, depth, floor), cardboard, 0.06)
    z = floor + rim / 2
    sides = [
        box("Side rim", (centre + side * (width - wall) / 2, 0, z), (wall, depth, rim), cardboard, 0.03)
        for side in (-1, 1)
    ]
    ends = [
        box("End rim", (centre, side * (depth - wall) / 2, z), (width - 2 * wall, wall, rim), cardboard, 0.03)
        for side in (-1, 1)
    ]
    coin_x, coin_y = centre + 0.8, -0.5
    coin = flat_disc("One coin", (coin_x, coin_y, floor + thickness / 2), radius, thickness, nickel)
    flat_disc("Coin bezel", (coin_x, coin_y, floor + thickness + 0.009), 0.94 * radius, 0.018, relief)
    flat_disc("Inset face", (coin_x, coin_y, floor + thickness + 0.027), 0.80 * radius, 0.018, nickel)
    coin_mark((coin_x, coin_y, floor + thickness + 0.037), 1.65, ink)
    (left, right), (front, back), (base, top) = evaluated_box_bounds(coin)
    (_, _), (_, _), (_, floor_top) = evaluated_box_bounds(tray)
    checks = [
        isclose(base, floor_top, abs_tol=0.00001),
        isclose(top - base, thickness, abs_tol=0.00001),
        isclose(right - left, 2 * radius, abs_tol=0.00001),
        evaluated_box_bounds(sides[0])[0][1] < left < right < evaluated_box_bounds(sides[1])[0][0],
        evaluated_box_bounds(ends[0])[1][1] < front < back < evaluated_box_bounds(ends[1])[1][0],
    ]
    if not all(checks):
        raise ValueError("The coin must lie flat and completely inside the tray")

    sx, sy, sz = 9.5, 0, d["paper_thickness"]
    sheet = box("Slips for tally marks", (sx, sy, sz / 2), (d["paper_width"], d["paper_depth"], sz), paper, 0.01)
    (p0, p1), (q0, q1), (_, paper_top) = evaluated_box_bounds(sheet)
    if p0 <= evaluated_box_bounds(tray)[0][1]:
        raise ValueError("The record sheet must sit outside the toss tray")
    box("Pencil divider", (sx, sy, sz + 0.005), (0.07, 7.8, 0.01), ink, 0)
    sequence = d["example_tosses"]
    if len(sequence) != 20 or set(sequence) != {0, 1} or d["checkpoints"] != [5, 10, 20]:
        raise ValueError("The example needs twenty binary outcomes and three fixed checkpoints")
    for take in d["checkpoints"]:
        heads = sum(sequence[:take])
        print(
            f"Coin-toss fit verified at {take} tosses: example {heads}/{take - heads}, tray coin diameter {2 * radius:g} cm"
        )
    early = sum(sequence[: d["checkpoints"][0]])
    shown = {-1: early, 1: d["checkpoints"][0] - early}  # The opening stops at the first checkpoint.
    for column, count in zip((-1, 1), (sum(sequence), len(sequence) - sum(sequence)), strict=True):
        cx = sx + 2.45 * column
        for index in range(count):
            x = cx + 0.9 * (index % 4 - 1.5)
            y = sy + 1.2 - 1.75 * (index // 4)
            mark = box("Pencil tally", (x, y, paper_top + 0.005), (0.15, 1.3, 0.01), ink, 0)
            (x0, x1), (y0, y1), (bottom, _) = evaluated_box_bounds(mark)
            if not (p0 < x0 < x1 < p1 and q0 < y0 < y1 < q1 and isclose(bottom, paper_top, abs_tol=0.00001)):
                raise ValueError("Each illustrative pencil mark must fit on the paper")
            if index >= shown[column]:
                bpy.data.objects.remove(mark)
    for x in (sx - 2.45, sx + 2.45):
        flat_disc("Drawn heading ring", (x, 3.1, paper_top + 0.004), 1.15, 0.008, ink)
        flat_disc("Heading inside", (x, 3.1, paper_top + 0.01), 1.07, 0.008, paper)
    star_mark((sx - 2.45, 3.1, paper_top + 0.02), 0.75, ink)
    coin_mark((sx + 2.45, 3.1, paper_top + 0.02), 1.5, ink)
    tabletop = material("Pale blue tabletop", (0.50, 0.63, 0.72), (12, 12, 12), 0.009, 0.82)
    box("Table", (0, 0, -1), (150, 150, 2), tabletop, 0.18)
    light((-20, -8, 28), (0, 0, 0), 7800, 22)
    light((16, -14, 24), (0, 0, 0), 4500, 18)
