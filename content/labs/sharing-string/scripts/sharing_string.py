"""Lay two strings and three paper measures out for a division trial.

Purpose: Give the family a reference for aligning the ends and checking the equal increments.
Scope: Dimensions are in centimetres. The straight string and paper gauges rest on a sheet.
Usage: Run make model sharing-string to check the assembly or make render sharing-string for the opening.
Outputs: Add the cords, gauge cards and paper to the shared studio. Report lengths and remainders.
Failure: Raise ValueError if the pieces do not sit on the sheet, the string lengths or gauges are wrong,
    or the trial fails to demonstrate the greatest common divisor.
Used by: The lab's illustration workflow in the shared Blender studio. A family trial must still test
    the accuracy of transferring marks and cutting string with real materials.
"""

from math import gcd, isclose, pi

import bpy
from studio import box, dimensions, light, material


def _cord(name, length, diameter, y, paper, yarn):
    """Place a straight length of yarn with one end on the shared origin."""
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=32,
        radius=diameter / 2,
        depth=length,
        location=(-12 + length / 2, y, paper + diameter / 2),
        rotation=(0, pi / 2, 0),
    )
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(yarn)
    for polygon in obj.data.polygons:
        polygon.use_smooth = len(polygon.vertices) == 4
    return obj


def _span(obj):
    """Measure world bounds from the finished object mesh."""
    vertices = [obj.matrix_world @ vertex.co for vertex in obj.data.vertices]
    return tuple((min(axis), max(axis)) for axis in zip(*vertices))


def assemble() -> None:
    """Check measured layouts and compare how many times each gauge fits."""
    d = dimensions()
    t = d["paper_thickness"]
    gold = material("Saffron cotton cord", (0.95, 0.44, 0.061), (26, 42, 42), 0.031)
    plum = material("Plum cotton cord", (0.58, 0.075, 0.29), (26, 42, 42), 0.031)
    page = material("Ivory paper", (0.91, 0.89, 0.82), (16, 16, 18), 0.008)
    colors = [
        material("Gauge blue", (0.14, 0.51, 0.72), (24, 21, 22), 0.006),
        material("Gauge mint", (0.34, 0.69, 0.46), (24, 21, 22), 0.006),
        material("Gauge yellow", (0.96, 0.72, 0.28), (24, 21, 22), 0.006),
    ]
    sheet = box("Recording sheet", (0, 0, t / 2), (27, 11, t), page, 0)
    cords = [
        _cord(f"{length} cm string", length, d["cord_diameter"], y, t, yarn)
        for length, y, yarn in zip(d["lengths"], (2.6, 0.8), (gold, plum))
    ]
    cards = []
    left = -12
    for length, color in zip(d["gauges"], colors):
        card = box(f"{length} cm gauge", (left + length / 2, -2.35, 1.5 * t), (length, d["gauge_width"], t), color, 0)
        cards.append(card)
        left += length + 1
    bpy.context.view_layer.update()
    paper_bounds = _span(sheet)
    lengths = []
    for obj, expected in zip(cords + cards, d["lengths"] + d["gauges"]):
        (start, end), (near, far), (base, _) = _span(obj)
        if not (
            paper_bounds[0][0] <= start < end <= paper_bounds[0][1]
            and paper_bounds[1][0] < near < far < paper_bounds[1][1]
            and isclose(base, paper_bounds[2][1], abs_tol=0.00001)
            and isclose(end - start, expected, abs_tol=0.00001)
        ):
            raise ValueError(f"{obj.name} must have the intended length and lie flat inside the sheet")
        lengths.append(round(end - start))
    if any(not isclose(_span(cord)[0][0], -12, abs_tol=0.00001) for cord in cords):
        raise ValueError("Both strings must start at the same line")
    short, long, *gauges = lengths
    trials = {gauge: (divmod(short, gauge), divmod(long, gauge)) for gauge in gauges}
    fits = [gauge for gauge, results in trials.items() if not any(remainder for _, remainder in results)]
    if fits != [gcd(short, long)] or len(gauges) != 3:
        raise ValueError("Exactly one of three gauges must demonstrate the greatest common divisor")
    print(f"Strings: {short}, {long} cm; by gauge, pairs of (pieces, leftover cm): {trials}.")
    backdrop = material("Dark teal worktop", (0.043, 0.14, 0.16), (11, 12, 12), 0.026)
    box("Table", (0, 0, -0.5), (140, 140, 1), backdrop, 0)
    light((-12, -9, 24), (0, 0, 0), 8500, 17)
    light((10, 11, 18), (0, 0, 0), 2600, 12)
