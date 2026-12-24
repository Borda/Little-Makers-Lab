"""Model two clay trails whose stamp patterns record different placements.

Purpose: Check that the same small and large circular tool ends fit both track patterns without overlapping.
Scope: Dimensions are centimetres from dimensions.yaml. The modelled impressions have an equal preset depth
    and represent where the tools are pressed. Natural paw anatomy and physical clay behaviour are outside the model.
Usage: Run make model animal-tracks or make render animal-tracks from the project root.
Outputs: Add the work surface, two folded sheets, clay lanes and recessed tracks to Blender and report the model measurements.
Failure: Out-of-bounds stamps, overlapping prints or a missed recess stop the build with a diagnostic.
Used by: The shared Blender studio and the illustrated animal-tracks lab.
"""

from itertools import combinations
from math import hypot, isclose

import bpy
from geometry import flat_disc
from mathutils import Vector
from studio import box, dimensions, light, material


def _stamp_impression(lane, x, y, radius, height, depth, finish) -> None:
    """Subtract the stamp and verify the recess floor at its centre."""
    cutter = flat_disc("Temporary stamp", (x, y, height), radius, 2 * depth, finish, sides=32)
    operation = lane.modifiers.new("Press stamp", "BOOLEAN")
    operation.object = cutter
    operation.operation = "DIFFERENCE"
    bpy.context.view_layer.objects.active = lane
    bpy.ops.object.modifier_apply(modifier=operation.name)
    bpy.data.objects.remove(cutter, do_unlink=True)
    ray = lane.matrix_world.inverted() @ Vector((x, y, height + 1))
    hit, point, _, _ = lane.ray_cast(ray, Vector((0, 0, -1)))
    if not hit or not isclose((lane.matrix_world @ point).z, height - depth, abs_tol=0.0001):
        raise ValueError(f"Cannot measure a {depth:g} cm press at ({x:g}, {y:g})")


def assemble() -> None:
    """Build matching clay lanes and check the regular and grouped patterns."""
    d = dimensions()
    length, width, height = d["lane_length"], d["lane_width"], d["lane_thickness"]
    spacing, jump, depth = d["walk_spacing"], d["bound_spacing"], d["depth"]
    small, large = (diameter / 2 for diameter in d["stamp_diameters"])
    if not 0 < depth < height or not 0 < small < large:
        raise ValueError("Both unequal stamps must leave clay beneath the impression")
    group = d["group_length"]
    walk = [((i - 3.5) * spacing, (-1) ** i * 1.3, (small, small, large, large)[i % 4]) for i in range(8)]
    bound = [
        (x + shift, y, radius)
        for shift in (-jump / 2, jump / 2)
        for x, y, radius in (
            (-group / 2, -0.5, small),
            (1.5 - group / 2, 0.5, small),
            (group / 2, -1.3, large),
            (group / 2, 1.3, large),
        )
    ]
    if jump - group - small - large <= spacing:
        raise ValueError("Leave a longer gap between groups than between steps")
    clay = material("Terracotta modelling clay", (0.53, 0.245, 0.116), (16, 16, 16), 0.04)
    paper = material("Folded white paper", (0.86, 0.87, 0.86), (17, 17, 17), 0.007)
    table = material("Pale wooden table", (0.64, 0.47, 0.31), (14, 14, 14), 0.016)
    box("Table", (0, 0, -0.74), (140, 100, 1.4), table, 0.04)
    sheet_length, sheet_width = d["folded_sheet"]
    if length >= sheet_length or width >= sheet_width:
        raise ValueError("The clay lane does not fit on its folded sheet")
    centre = sheet_width / 2 + 0.3

    for offset, pattern in ((-centre, walk), (centre, bound)):
        for x, y, radius in pattern:
            if abs(x) + radius >= length / 2 or abs(y) + radius >= width / 2:
                raise ValueError("A print runs off the clay lane")
        for (x1, y1, r1), (x2, y2, r2) in combinations(pattern, 2):
            if hypot(x1 - x2, y1 - y2) <= r1 + r2:
                raise ValueError("Two impressions merge")
        box("Folded sheet", (0, offset, -0.02), (sheet_length, sheet_width, 0.04), paper, 0.0)
        lane = box("Model clay trail", (0, offset, height / 2), (length, width, height), clay, 0.17)
        bpy.context.view_layer.objects.active = lane
        bpy.ops.object.modifier_apply(modifier=lane.modifiers[0].name)
        for x, y, radius in pattern:
            _stamp_impression(lane, x, y + offset, radius, height, depth, clay)
    light((-20, -23, 24), (0, 0, 0), 7200, 13)
    light((22, 7, 33), (0, 0, 0), 4500, 22)
    print(f"Two {length:g} × {width:g} cm lanes, 8 prints each, {depth:g} cm recesses")
