"""Check how the folded paper seed lines up with a hand fan and a ruler.

Purpose: Give the child a view of the starting position and check all three wing sizes.
Scope: Read centimetres from the prepared geometry and measure the paper, fan and ruler
    in the shared Blender studio. Flat layers touch at each fold. The model omits the
    curve of a crease, the hands and the motion of the air and paper.
Usage: Run make model windborne-seeds or make render windborne-seeds at the project root.
Outputs: Print measurements and leave the unfolded wing and fan at their starting marks.
Failure: Raise ValueError for wrong folds, missing clearance or misplaced reference edges.
Used by: The publication builder via tools/studio.py for the illustrated card and chapter.
"""

from math import isclose

import bpy
from studio import box, dimensions, light, material


def _bounds(obj):
    """Measure finished mesh vertices along the direction of travel, across it and vertically."""
    part = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    vertices = [part.matrix_world @ v.co for v in part.data.vertices]
    return [(min(axis), max(axis)) for axis in zip(*vertices)]


def _check(label, measured, expected):
    """Allow for Blender's single-precision coordinates in centimetres."""
    if not isclose(measured, expected, abs_tol=0.00001):
        raise ValueError(f"{label}: measured {measured:g} cm, expected {expected:g} cm")


def _ruler(d, ink):
    """Place the zero tick directly below the front corner of the wing."""
    timber = material("Maple", (0.96, 0.6, 0.17), (0.45, 16, 16), 0.021)
    length, width, thickness = d["ruler_length"], d["ruler_width"], d["ruler_thickness"]
    edge = -d["wing_width"] / 2
    ruler = box("Ruler", (length / 2, edge - width / 2, thickness / 2), (length + 1, width, thickness), timber, 0.05)
    (start, end), _, (base, top) = _bounds(ruler)
    _check("Ruler on table", base, 0)
    _check("Graduated length", end - start - 1, length)
    for cm in range(length + 1):
        reach = width * (0.75 if cm % 5 == 0 else 0.36)
        tick = box("Tick", (cm, edge - reach / 2, top), (0.1, reach, 0.012), ink, 0)
        if cm == 0:
            zero = _bounds(tick)
    return zero


def assemble() -> None:
    """Check all three releases and both limits of the fan stroke before saving the first trial."""
    d = dimensions()
    if d["layers"] != [1, 2, 4] or not 0 < d["stroke"] < d["start_gap"]:
        raise ValueError("Fold twice in half and stop the fan short of the paper")
    table = material("Deep blue table", (0.044, 0.155, 0.285), (6, 6, 6), 0.01)
    box("Table", (0, 0, -1), (500, 500, 2), table, 0.2)
    graphite = material("Graphite", (0.048, 0.032, 0.025), (18, 18, 18), 0.01)
    zero = _ruler(d, graphite)
    card = material("Kraft card", (0.64, 0.342, 0.14), (9, 9, 9), 0.035)
    side, gauge, height = d["fan_side"], d["card_thickness"], d["release_height"]
    fan = box("Hand fan", (0, 0, height), (gauge, side, side), card, 0.036)
    paper = material("Lime paper", (0.72, 0.91, 0.056), (15, 15, 15), 0.007)
    width, thickness = d["wing_width"], d["paper_thickness"]
    for count in reversed(d["layers"]):
        length = d["wing_length"] / count
        layers = []
        back = sum(zero[0]) / 2
        total = 0.0
        for index in range(count):
            position = (-(index + 0.5) * thickness, 0, height + length / 2)
            layer = box("Wing", position, (thickness, width, length), paper, 0)
            layers.append(layer)
            (left, right), (near, far), (bottom, top) = _bounds(layer)
            _check("Wing at zero or touching previous layer", right, back)
            _check("Corner over ruler", near, zero[1][1])
            _check("Release height", bottom, height)
            _check("Width", far - near, width)
            _check("Exposed length", top - bottom, length)
            total += top - bottom
            back = left
        _check("Unfolded length", total, d["wing_length"])
        for gap in (d["start_gap"] - d["stroke"], d["start_gap"]):
            fan.location.x = back - gap - gauge / 2
            (_, face), (front, rear), (low, high) = _bounds(fan)
            if low <= 0 or front > near or rear < far:
                raise ValueError("The fan must clear the table and span the width of the paper")
            _check("Fan height", high - low, side)
            _check("Fan width", rear - front, side)
            _check("Fan centre at bottom edge", (high + low) / 2, bottom)
            _check("Air gap", back - face, gap)
            print(f"Wing {width:g} × {top - bottom:g} cm at {bottom:g} cm, fan gap {back - face:g} cm")
        if count > 1:
            for layer in layers:
                bpy.data.objects.remove(layer, do_unlink=True)

    # The drawn seed stays below both creases on the outward face.
    bpy.ops.mesh.primitive_uv_sphere_add(location=(0, 0, height + 1.5))
    seed = bpy.context.object
    seed.name = "Pencil seed"
    seed.scale = (0.008, 1.55, 0.93)
    seed.data.materials.append(graphite)
    (_, _), (near, far), (bottom, top) = _bounds(seed)
    if near < -width / 2 or far > width / 2 or bottom < height or top > height + d["wing_length"] / 4:
        raise ValueError("The pencil seed must stay inside the shortest wing")
    for pos, power, size in [((26, -21, 43), 18000, 24), ((-24, 5, 37), 9500, 22)]:
        light(pos, (-8, 0, 12), power, size)
