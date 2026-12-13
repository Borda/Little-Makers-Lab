"""Lay out the fictional observation cards for the planet hunt.

Purpose: Build a tabletop version of the records on the worksheet and verify that each card fits its row.
Scope: Make a separate paper card for each day, show the printed day number and distinguish two model brightness
    levels. The short, noiseless data series illustrate candidate selection from regular intervals.
Usage: Run make model exoplanet-search or make render exoplanet-search from the repository root.
Outputs: Add the three rows with their day marks, contrasting tabletop and lights, and print the verified measurements.
Failure: Raise an error for overlapping cards, invalid day sets, or a mismatch in brightness spacing.
Used by: The laboratory model workflow in the shared Blender studio.
"""

from itertools import pairwise
from math import isclose

import bpy
from studio import box, dimensions, light, material


def _label(text: str, position: tuple, size: float, ink: bpy.types.Material) -> None:
    """Set a large reading mark at the chosen paper coordinates."""
    bpy.ops.object.text_add(location=position)
    label = bpy.context.object
    label.name = f"Record {text}"
    label.data.body = text
    label.data.align_x = "CENTER"
    label.data.size = size
    label.data.materials.append(ink)


def _brightness(x: float, y: float, z: float, dim: bool, ink: bpy.types.Material) -> None:
    """Draw a small mark for a dim record and a larger diamond for a bright one."""
    bpy.ops.mesh.primitive_circle_add(
        vertices=24 if dim else 4, radius=0.15 if dim else 0.48, fill_type="NGON", location=(x, y, z)
    )
    symbol = bpy.context.object
    symbol.name = "Dim mark" if dim else "Bright mark"
    symbol.data.materials.append(ink)


def assemble() -> None:
    """Lay out three equal-length day series and check geometry and interval results."""
    d = dimensions()
    ink = material("Dark blue ink", (0.03, 0.08, 0.18), (18, 19, 20), 0.003)
    gold = material("Deep ochre ink", (0.75, 0.27, 0.04), (12, 12, 17), 0.003)
    table = material("Blush clay tabletop", (0.45, 0.26, 0.22), (6, 6, 9), 0.014)
    colors = [(0.92, 0.81, 0.61), (0.44, 0.74, 0.67), (0.67, 0.66, 0.90)]
    width, depth = d["card_width"], d["card_depth"]
    x_gap, y_gap = d["horizontal_gap"], d["vertical_gap"]
    z = d["card_thickness"]
    all_gaps = []
    for index, ((group, records), color) in enumerate(zip(d["records"].items(), colors, strict=True)):
        days, dim_days = records["days"], records["dim_days"]
        if sorted(days) != list(range(1, 8)) or len(set(dim_days)) != 3 or set(dim_days) - set(days):
            raise ValueError(f"{group} must contain days one to seven with three distinct dim records")
        all_gaps.append([end - start for start, end in pairwise(sorted(dim_days))])
        stock = material(f"Group {group} paper", color, (10, 10, 18), 0.009)
        y = (1 - index) * (depth + y_gap)
        _label(group, (-11.55, y - 0.45, 0.01), 1.65, ink)
        cards = []
        for column, day in enumerate(days, -3):
            x = column * (width + x_gap)
            card = box(f"{group} · day {day}", (x, y, z / 2), (width, depth, z), stock, 0.012)
            cards.append(card)
            _label(str(day), (x, y + 0.06, z + 0.003), 1.34, ink)
            dim = day in dim_days
            _brightness(x, y - 0.72, z + 0.003, dim, ink if dim else gold)
        # Compare actual card positions and widths rather than trusting packing arithmetic.
        for left, right in pairwise(cards):
            clearance = right.location.x - left.location.x - (left.dimensions.x + right.dimensions.x) / 2
            if clearance <= 0 or not isclose(clearance, x_gap, abs_tol=0.00001):
                raise ValueError(f"{group} cards do not leave the intended horizontal clearance")
        if not isclose(cards[0].dimensions.y, depth, abs_tol=0.00001) or y_gap <= 0:
            raise ValueError(f"{group} must fit in its row")
    if all_gaps != [[3, 3], [2, 4], [2, 2]]:
        raise ValueError(f"Unexpected intervals between dim days: {all_gaps}")
    print(f"Record cards: 3 × 7, {width:g} × {depth:g} cm each, clearances {x_gap:g} × {y_gap:g} cm, gaps {all_gaps}")
    box("Tabletop", (0, 0, -1), (64, 56, 2), table, 0.2)
    light((-12, -9, 21), (0, 0, 0), 6500, 21)
    light((12, 10, 18), (0, 0, 0), 2900, 17)
