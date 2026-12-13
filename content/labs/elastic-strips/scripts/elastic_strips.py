"""Arrange three knitted strips against a ruler and check their gauge marks.

Purpose: Let a reader locate the two ink marks independently of the fabric ends.
Scope: Read centimetres from out/geometry.json and model the flat strips with a fixed grip at each end.
    The second pose specifies the measured extension. Neither pose predicts the force or recovery of the cloth.
Usage: Run make model elastic-strips or make render elastic-strips at the repository root.
Outputs: Populate the Blender scene with the relaxed samples, ruler, tabletop and lights.
Failure: Raise ValueError if the marks miss the ruler ticks, a sample is misplaced or the grips change length.
Used by: The shared Blender studio for the materials chapter and the illustrated comparison card.
"""

from math import isclose

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _label(text, position, size, ink):
    """Print a sample identifier or a ruler number on its upper face."""
    bpy.ops.object.text_add(location=position)
    label = bpy.context.object.data
    label.body = text
    label.align_x = "CENTER"
    label.align_y = "CENTER"
    label.size = size
    label.offset = 0.012
    label.materials.append(ink)


def _ruler(length, zero, ink):
    """Lay out millimetre ticks and retain the reference ticks for direct measurement."""
    wood = material("Beech", (0.95, 0.59, 0.19), (0.4, 14, 18), 0.015)
    box("Ruler", (zero + length / 2, 3.75, 0.12), (length + 1.2, 2, 0.24), wood, 0.045)
    ticks = {}
    for mm in range(10 * length + 1):
        height = 0.68 if mm % 10 == 0 else 0.45 if mm % 5 == 0 else 0.24
        x = zero + mm / 10
        tick = box("Tick", (x, 2.81 + height / 2, 0.243), (0.034, height, 0.006), ink, 0)
        if mm % 10 == 0:
            ticks[mm // 10] = tick
            if mm % 50 == 0:
                _label(str(mm // 10), (x, 4.02, 0.244), 1.08, ink)
    return ticks


def _check_fit(d, ticks, samples, extra):
    """Measure finished strips, ink contact, grips and alignment with the scale."""
    graph = bpy.context.evaluated_depsgraph_get()

    def bounds(obj):
        """Read the three world-space extents of the evaluated mesh."""
        obj = obj.evaluated_get(graph)
        corners = [obj.matrix_world @ Vector(v) for v in obj.bound_box]
        return [(min(axis), max(axis)) for axis in zip(*corners)]

    def check(name, actual, expected):
        """Allow for Blender's single-precision coordinates."""
        if not isclose(actual, expected, abs_tol=0.00001):
            raise ValueError(f"{name}: measured {actual:g} cm, expected {expected:g} cm")

    gap = d["gauge"] + extra
    zero = sum(bounds(ticks[0])[0]) / 2
    target = sum(bounds(ticks[gap])[0]) / 2
    previous_edge = bounds(ticks[0])[1][0]
    for cloth, left, right in samples:
        (start, end), (front, back), (base, top) = bounds(cloth)
        check("Length", end - start, d["length"] + extra)
        check("Width", back - front, d["width"])
        check("Table contact", base, 0)
        if back >= previous_edge:
            raise ValueError("Leave a gap between adjacent samples and the ruler")
        previous_edge = front
        for line, tick in ((left, zero), (right, target)):
            x, y, z = bounds(line)
            check("Tick alignment", sum(x) / 2, tick)
            check("Ink on cloth", z[0], top)
            if y[0] < front or y[1] > back:
                raise ValueError("Ink outside the fabric")
        first = sum(bounds(left)[0]) / 2
        last = sum(bounds(right)[0]) / 2
        check("Left grip", first - start, d["grip"])
        check("Right grip", end - last, d["grip"])
        check("Mark spacing", last - first, gap)
        print(f"{cloth.name}: {end - start:g} × {back - front:g} cm, marks {last - first:g} cm apart")


def assemble() -> None:
    """Check all three textiles at the target extension and leave them relaxed for the picture."""
    d = dimensions()
    zero = -6.8
    ink = material("Felt pen", (0.009, 0.018, 0.033), (22, 23, 24), 0.005)
    if not 0 < d["gauge"] < d["gauge"] + d["extension"] <= d["scale_length"]:
        raise ValueError("Both readings must fit the ruler")
    ticks = _ruler(d["scale_length"], zero, ink)
    samples = []
    thickness = d["thickness"]
    for row, (letter, colour, grain) in enumerate(
        (
            ("A", (0.013, 0.51, 0.58), (24, 5, 15)),
            ("B", (0.97, 0.26, 0.15), (3, 32, 15)),
            ("C", (0.95, 0.70, 0.04), (17, 17, 15)),
        )
    ):
        y = 1.25 - row * 2.5
        knit = material(f"Knit {letter}", colour, grain, 0.06, 0.92)
        cloth = box(letter, (0, y, thickness / 2), (d["length"], d["width"], thickness), knit, 0.04)
        _label(letter, (zero - d["grip"] / 2, y, thickness + 0.004), 1.2, ink)
        marks = [
            box("Mark", (x, y, thickness + 0.003), (0.11, 0.8 * d["width"], 0.006), ink, 0)
            for x in (zero, zero + d["gauge"])
        ]
        samples.append((cloth, *marks))

    # The left grip stays still. Only the interval between marks gains the extra centimetre.
    for extra in (d["extension"], 0):
        length = d["length"] + extra
        for cloth, _, right in samples:
            cloth.dimensions.x = length
            cloth.location.x = zero - d["grip"] + length / 2
            right.location.x = zero + d["gauge"] + extra
        _check_fit(d, ticks, samples, extra)
    surface = material("Slate blue", (0.05, 0.095, 0.16), (4, 4, 4), 0.013)
    box("Table", (0, 0, -1), (80, 80, 2), surface, 0.2)
    for position, power, size in [((-13, -11, 14), 3600, 9), ((20, 7, 23), 3700, 17)]:
        light(position, (0, 0, 0), power, size)
