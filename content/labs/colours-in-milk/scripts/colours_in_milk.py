"""Assemble the paired shallow dishes before the cotton buds touch the milk.

Purpose: Let readers recognise the matched dishes, milk samples and initial colour marks
    in the opening view, before they know how far the coloured front will travel.
Scope: Build a model in centimetres from the lab specification, including the dish rims,
    milk volumes, initial colour marks and the tabletop spill tray. Flow is outside the model.
Usage: Run make model colours-in-milk to inspect dimensions or build the illustrated lab
    to see the same geometry in the opening.
Outputs: Add the dishes and tray to the current studio scene and report their clearances.
Failure: Raise ValueError if the sample volume, colour mark or spacing is incompatible with the dishes.
Used by: tools/studio.py during Blender model checks and preparation of the two opening views.
"""

from math import isclose, pi

import bmesh
from geometry import cardboard_ring, flat_disc
from studio import box, dimensions, light, material


def assemble() -> None:
    """Check that the matched volumes and colour marks fit both dishes."""
    d = dimensions()
    radius, floor, rim = d["inner_radius"], d["floor"], d["rim"]
    outer = radius + d["wall"]
    depth = d["milk_ml"] / (pi * radius**2)
    height = floor + depth
    if not (0 < floor < height < rim and 0 < d["drop_offset"] < radius - 0.2 and d["spacing"] > 2 * outer):
        raise ValueError("Both dishes need room for the sample, mark and adjacent dish.")

    sea = material("Blue ceramic", (0.11, 0.27, 0.39), (10, 10, 8), 0.006, 0.24)
    milk = material("Whole milk", (0.98, 0.87, 0.69), (10, 10, 13), 0.002, 0.32)
    dye = material("Blue food colouring", (0.02, 0.15, 0.63), (10, 11, 12), 0.002, 0.36)
    sage = material("Sage tray", (0.26, 0.42, 0.36), (11, 11, 9), 0.009, 0.57)
    wood = material("Warm maple", (0.64, 0.42, 0.23), (0.2, 8, 5), 0.008)
    for x in (-d["spacing"] / 2, d["spacing"] / 2):
        flat_disc("Dish base", (x, 0, floor / 2), outer, floor, sea, sides=64)
        cardboard_ring("Dish rim", (x, 0, floor), outer, d["wall"], rim - floor, sea)
        sample = flat_disc("Milk sample", (x, 0, floor + depth / 2), radius, depth, milk, sides=64)
        flat_disc("Initial colour drop", (x + d["drop_offset"], 0, height + 0.003), 0.2, 0.006, dye, sides=32)

        # The polygonal mesh slightly undercounts an ideal circular volume.
        mesh = bmesh.new()
        mesh.from_mesh(sample.data)
        volume = mesh.calc_volume()
        mesh.free()
        if not isclose(volume, d["milk_ml"], abs_tol=0.06):
            raise ValueError(f"Milk mesh contains {volume:.2f} mL, expected {d['milk_ml']} mL.")
        print(f"Dish fit: {volume:.2f} mL, {rim - height:.2f} cm freeboard, mark offset {d['drop_offset']} cm.")

    box("Spill tray", (0, 0, -0.15), (30, 16, 0.3), sage, 0.15)
    for x in (-14.85, 14.85):
        box("Tray end", (x, 0, 0.13), (0.3, 16, 0.26), sage, 0.07)
    for y in (-7.85, 7.85):
        box("Tray side", (0, y, 0.13), (29.4, 0.3, 0.26), sage, 0.07)
    box("Kitchen table", (0, 0, -0.9), (130, 85, 1.2), wood, 0.08)
    light((-20, -14, 33), (0, 0, 0), 4900, 16)
    light((17, 15, 27), (0, 0, 0), 2900, 12)
