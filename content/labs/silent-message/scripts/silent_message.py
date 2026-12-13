"""Build the three message cards and their face-to-face tabletop illustration.

Purpose: Check the reusable blank shapes of the three word cards, then show where the players sit.
Scope: Read centimetres from the prepared out/geometry.json. The freestanding cut-paper profiles depict
    participants. They are illustrative display pieces and remain outside the card layout.
Usage: Run make model silent-message or make render silent-message at the repository root.
Outputs: Populate the shared Blender scene with three equal opaque cards, a worktop and two portraits.
    Print the checked dimensions, spacing and source-sheet margins.
Failure: Raise ValueError if the cards overlap, vary or do not fit within the chosen sheet.
Used by: Standalone model verification and render generation in the shared studio.
"""

from itertools import pairwise
from math import isclose

import bpy
from studio import box, dimensions, light, material


def _paper_shape(name, origin, side, outline, finish):
    """Stand a solid cut-paper silhouette on the worktop facing the other player."""
    x0, y0 = origin
    vertices = [(x0 + x * side, y0, z) for x, z in outline]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], [tuple(range(len(vertices)))])
    mesh.update()
    shape = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(shape)
    shape.data.materials.append(finish)
    sheet = shape.modifiers.new("Layer of paper", "SOLIDIFY")
    sheet.thickness = 0.20
    sheet.offset = 0
    return shape


def _portrait(center, side, skin, hair, ink):
    """Give each paper profile a readable nose, lips and line of sight."""
    y = 2.8
    outline = [
        (-4.2, 0),
        (3.3, 0),
        (1.7, 1.8),
        (1.6, 3.5),
        (3.4, 3.7),
        (4.6, 4.4),
        (4.7, 5.3),
        (4.3, 5.6),
        (4.8, 6.0),
        (4.8, 6.4),
        (4.3, 6.8),
        (5.55, 7.0),
        (5.7, 7.5),
        (4.6, 8.7),
        (4.4, 10.1),
        (3.8, 11.6),
        (2.4, 12.7),
        (0.25, 13.2),
        (-2.0, 13.15),
        (-3.95, 12.45),
        (-5.35, 10.65),
        (-5.7, 8.4),
        (-5.1, 6.15),
        (-3.45, 4.6),
        (-2.9, 3.25),
        (-3.3, 1.7),
    ]
    _paper_shape("Paper face", (center, y), side, outline, skin)
    _paper_shape(
        "Paper hair",
        (center, y - 0.22),
        side,
        [
            (-5.4, 6.0),
            (-4.25, 5.0),
            (-4.15, 7.8),
            (-3.1, 8.7),
            (-2.55, 7.65),
            (-1.9, 9.5),
            (-0.75, 10.0),
            (1.05, 10.55),
            (2.45, 11.7),
            (4.55, 10.8),
            (4.1, 12.4),
            (2.7, 13.65),
            (0.45, 14),
            (-2.1, 13.9),
            (-4.3, 13.1),
            (-5.7, 11.0),
            (-5.95, 8.8),
        ],
        hair,
    )
    _paper_shape("Paper eye", (center, y - 0.23), side, [(3.2, 8.5), (4.25, 8.65), (3.96, 8.18), (3.4, 8.15)], ink)
    _paper_shape("Closed lips", (center, y - 0.23), side, [(4.25, 5.6), (4.7, 5.6), (4.72, 5.78), (3.75, 5.75)], ink)
    box("Illustration support", (center, y + 0.6, 0.16), (4, 1.85, 0.32), hair, 0.07)


def assemble() -> None:
    """Check card size and spacing, then depict the two players with folded-paper shapes."""
    d = dimensions()
    n = d["cards"]
    width, length, thickness, gap = d["card_width"], d["card_height"], d["card_thickness"], d["card_gap"]
    sheet_width, sheet_height = d["source_sheet"]
    span = n * width + (n - 1) * gap
    if n != 3 or min(width, length, thickness, gap) <= 0 or span > sheet_width or length > sheet_height:
        raise ValueError("Cut three matching cards with positive margins from one sheet")

    parchment = material("Cream cardstock", (0.84, 0.74, 0.51), (19, 20, 19), 0.009)
    ink = material("Mulberry paper", (0.19, 0.052, 0.111), (23, 23, 21), 0.017)
    warm = material("Warm maple skin", (0.85, 0.44, 0.24), (18, 19, 21), 0.011)
    clay = material("Soft terracotta skin", (0.58, 0.26, 0.17), (18, 19, 21), 0.011)
    hair = material("Midnight blue paper", (0.027, 0.13, 0.24), (25, 23, 21), 0.023)
    tabletop = material("Matte pale blue worktop", (0.29, 0.52, 0.55), (10, 10, 10), 0.014)
    intervals = []
    for index in range(n):
        pos = (index - (n - 1) / 2) * (width + gap)
        card = box("Face-down word card", (pos, -5.1, thickness / 2), (width, length, thickness), parchment, 0.012)
        points = [card.matrix_world @ vertex.co for vertex in card.data.vertices]
        limits = [(min(axis), max(axis)) for axis in zip(*points)]
        for (lower, upper), expected in zip(limits, (width, length, thickness)):
            if not isclose(upper - lower, expected, abs_tol=0.00001):
                raise ValueError("The face-down cards must have matching dimensions")
        intervals.append(limits[0])
    measured_span = intervals[-1][1] - intervals[0][0]
    for first, second in pairwise(intervals):
        if not isclose(second[0] - first[1], gap, abs_tol=0.00001):
            raise ValueError("The three cards must be separate while cutting")
    if min(sheet_width - measured_span, sheet_height - length) <= 0:
        raise ValueError("The cut layout exceeds its paper")
    print(f"{n} cards {width:g} × {length:g} cm; {gap:g} cm gaps; layout {measured_span:g} × {length:g} cm")

    half = d["portrait_separation"] / 2
    if half <= 5.8:
        raise ValueError("Leave a gap between the facing profiles")
    _portrait(-half, 1, warm, hair, ink)
    _portrait(half, -1, clay, ink, hair)
    box("Desk", (0, 0, -0.5), (105, 75, 1), tabletop, 0)
    light((-12, -14, 26), (0, 0, 3.5), 6100, 15)
    light((15, 7, 15), (0, 0, 4.5), 2000, 12)
