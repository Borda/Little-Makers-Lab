"""Build and measure the paper slips used to compare two summaries of jump lengths.

Purpose: Check the spacing and order of five paper slips and render their numbers clearly at tabletop scale.
Scope: Read slip geometry and illustrative distances in centimetres from out/geometry.json in the isolated lab copy.
    Verify the original and changed data with the standard library, then show the original order in the opening view.
Usage: Run make model middle-value or make lab middle-value from the repository root.
Outputs: Provide the slips, their printed numbers, the work surface and the lighting to the shared studio.
Failure: Raise an error before rendering if the example or the measured geometry differs from the intended comparison.
Used by: tools/studio.py during model preparation and illustrated publication builds.
"""

from itertools import pairwise
from math import isclose
from statistics import mean, median

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _bounds(obj):
    """Measure world bounds from the evaluated geometry."""
    measured = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    corners = [measured.matrix_world @ corner for corner in map(Vector, measured.bound_box)]
    return [(min(axis), max(axis)) for axis in zip(*corners)]


def assemble() -> None:
    """Check slip fit and example arithmetic, then light the original sorted set."""
    d = dimensions()
    values = d["jumps"]
    changed = [*values[:-1], values[-1] + d["increase"]]
    if len(values) != 5 or values != sorted(values) or d["increase"] != 100:
        raise ValueError(f"Expected five sorted lengths and an increase of 100 cm, got {values} and {d['increase']}")
    if median(changed) != median(values) or not isclose(mean(changed) - mean(values), 20):
        raise ValueError(f"Example summary mismatch for {values} and {changed}")

    paper = material("Ivory scrap paper", (0.95, 0.88, 0.75), (32, 32, 32), 0.003)
    middle = material("Golden scrap paper", (0.95, 0.63, 0.22), (32, 32, 32), 0.003)
    ink = material("Graphite", (0.035, 0.051, 0.068), (22, 22, 22), 0.002)
    width, depth, thickness = (d["slip_width"], d["slip_depth"], d["slip_thickness"])
    edges = []
    for index, value in enumerate(values):
        x = (index - 2) * d["pitch"]
        slip = box(
            f"Paper slip {index + 1}",
            (x, 0, thickness / 2),
            (width, depth, thickness),
            middle if index == 2 else paper,
            0.012,
        )
        (left, right), (front, back), (bottom, top) = _bounds(slip)
        expected = (x - width / 2, x + width / 2, -depth / 2, depth / 2, 0, thickness)
        if not all(
            isclose(a, b, abs_tol=0.00002)
            for a, b in zip((left, right, front, back, bottom, top), expected, strict=True)
        ):
            raise ValueError(f"Slip {index + 1} has unexpected dimensions or contact")
        edges.append((left, right))
        bpy.ops.object.text_add(location=(x, 0, top + 0.001))
        label = bpy.context.object
        label.name = f"Graphite marking {value}"
        label.data.body = str(value)
        label.data.align_x = "CENTER"
        label.data.align_y = "CENTER"
        label.data.size = 2.25
        label.data.materials.append(ink)
        # Check the longest replacement label on the same slip, then restore the opening view.
        candidates = (value, changed[-1]) if index == len(values) - 1 else (value,)
        for candidate in candidates:
            label.data.body = str(candidate)
            (label_left, label_right), (label_front, label_back), _ = _bounds(label)
            if not (left < label_left < label_right < right and front < label_front < label_back < back):
                raise ValueError(f"Marking {candidate} extends beyond its slip")
        label.data.body = str(value)

    gaps = [next_left - right for (_, right), (next_left, _) in pairwise(edges)]
    if min(gaps) <= 0 or not all(isclose(gap, d["pitch"] - width, abs_tol=0.00002) for gap in gaps):
        raise ValueError(f"Paper slips require equal positive gaps, got {gaps}")
    print(f"Slip geometry verified: five {width:g} × {depth:g} cm slips, {min(gaps):g} cm gaps, labels inside paper")
    print(
        f"Checked example: median {median(values)} → {median(changed)} cm, mean {mean(values):g} → {mean(changed):g} cm"
    )

    board = material("Matte blue-grey worktop", (0.12, 0.31, 0.40), (10, 10, 10), 0.007)
    box("Worktop", (0, 0, -0.75), (130, 130, 1.5), board, 0.12)
    light((-16, -12, 25), (0, 0, 0), 5200, 14)
    light((15, 11, 19), (0, 0, 0), 2800, 12)
