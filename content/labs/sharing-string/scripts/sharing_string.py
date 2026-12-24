"""Lay two strings and three paper measures out for a division trial.

Purpose: Give the family a reference for aligning the ends and checking the equal increments.
Scope: Dimensions are in centimetres. Both strings are taped to a sheet at one start line above the paper gauges.
Usage: Run make model sharing-string to check the assembly or make render sharing-string for the opening.
Outputs: Add the cords, tape, gauge cards and paper to the shared studio. Report lengths and remainders.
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


def _tape(end, y, size, paper, diameter, tan):
    """Bend a piece of tape over the string so both its ends stick to the paper."""
    width, length = size
    lift = paper + 0.012
    crown = paper + diameter + 0.012
    side = diameter / 2 + 0.02
    profile = [(-length / 2, lift), (-side - 0.2, lift), (-side, lift + diameter * 0.6), (-side / 2, crown)]
    profile += [(-across, height) for across, height in reversed(profile)]
    vertices = [(end + edge, y + across, height) for edge in (-width / 2, width / 2) for across, height in profile]
    count = len(profile)
    mesh = bpy.data.meshes.new("Paper tape")
    mesh.from_pydata(vertices, [], [(i, i + count, i + count + 1, i + 1) for i in range(count - 1)])
    obj = bpy.data.objects.new("Paper tape", mesh)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(tan)


def _span(obj):
    """Measure world bounds from the finished object mesh."""
    vertices = [obj.matrix_world @ vertex.co for vertex in obj.data.vertices]
    return tuple((min(axis), max(axis)) for axis in zip(*vertices))


def assemble() -> None:
    """Check measured layouts and compare how many times each gauge fits."""
    d = dimensions()
    t = d["paper_thickness"]
    gold = material("Saffron cotton cord", (0.8, 0.28, 0.02), (26, 42, 42), 0.031)
    plum = material("Plum cotton cord", (0.36, 0.02, 0.15), (26, 42, 42), 0.031)
    page = material("Ivory paper", (0.91, 0.89, 0.82), (16, 16, 18), 0.008)
    colors = [
        material("Teal paper gauge", (0.03, 0.34, 0.28), (24, 21, 22), 0.006),
        material("Blue paper gauge", (0.04, 0.2, 0.62), (24, 21, 22), 0.006),
        material("Red paper gauge", (0.72, 0.06, 0.03), (24, 21, 22), 0.006),
    ]
    sheet = box("Recording sheet", (0, 0, t / 2), (*d["paper"], t), page, 0)
    ink = material("Dark ink", (0.02, 0.06, 0.09), (20, 20, 20), 0, finish="paper")
    box("Start line", (-12, 4.5, t + 0.002), (0.14, 7.4, 0.004), ink, 0)
    cords = [
        _cord(f"{length} cm string", length, d["cord_diameter"], y, t, yarn)
        for length, y, yarn in zip(d["lengths"], (6.5, 2.5), (gold, plum))
    ]
    tan = material("Yellow paper tape", (0.9, 0.58, 0.08), (18, 18, 18), 0.004)
    for length, y in zip(d["lengths"], (6.5, 2.5)):
        for end in (-12 + d["tape_inset"], -12 + length - d["tape_inset"]):
            _tape(end, y, d["tape"], t, d["cord_diameter"], tan)
    cards = []
    left = -12
    for length, color in zip(d["gauges"], colors):
        card = box(f"{length} cm gauge", (left + length / 2, -3.5, 1.5 * t), (length, d["gauge_width"], t), color, 0)
        cards.append(card)
        left += length + 1.5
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
    light((-24, -10, 20), (0, 0, 0), 7000, 10)
    light((26, -6, 20), (0, 0, 0), 2500, 10)
