"""Model two clay trails whose stamp patterns record different placements.

Purpose: Check that the same small and large circular tool ends fit both track patterns without overlapping.
Scope: Dimensions are centimetres from dimensions.yaml. The modelled impressions have an equal preset depth
    and represent where the tools are pressed. Natural paw anatomy and physical clay behaviour are outside the model.
Usage: Run make model animal-tracks or make render animal-tracks from the project root.
Outputs: Add the work surface, pens, clay lanes and recessed tracks to Blender and report the model measurements.
Failure: Out-of-bounds stamps, overlapping prints or a missed recess stop the build with a diagnostic.
Used by: The shared Blender studio and the illustrated animal-tracks lab.
"""

from itertools import combinations
from math import hypot, isclose

import bpy
from geometry import beveled_cylinder, flat_disc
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
    walk = [((i - 3.5) * spacing, (-1) ** i * 1.3, (small, small, large, large)[i % 4]) for i in range(8)]
    bound = [
        (x + shift, y, radius)
        for shift in (-jump / 2, jump / 2)
        for x, y, radius in ((-2, -0.5, small), (-0.7, 0.47, small), (1.4, -1.32, large), (1.4, 1.32, large))
    ]
    if jump - 3.4 - small - large <= spacing:
        raise ValueError("Leave a longer gap between groups than between steps")
    clay = material("Terracotta modelling clay", (0.53, 0.245, 0.116), (16, 16, 16), 0.04)
    paper = material("Plain grey scrap paper", (0.69, 0.73, 0.72), (17, 17, 17), 0.007)
    table = material("Pale wooden table", (0.64, 0.47, 0.31), (14, 14, 14), 0.016)
    pen = material("Plastic pen barrels", (0.16, 0.32, 0.37), (13, 13, 13), 0.02)
    box("Table", (0, 0, -0.74), (140, 100, 1.4), table, 0.04)
    box("Protective paper", (0, 0, -0.02), (29, 22, 0.04), paper, 0.0)

    for offset, pattern in ((-4.1, walk), (4.1, bound)):
        for x, y, radius in pattern:
            if abs(x) + radius >= length / 2 or abs(y) + radius >= width / 2:
                raise ValueError("A print runs off the clay lane")
        for (x1, y1, r1), (x2, y2, r2) in combinations(pattern, 2):
            if hypot(x1 - x2, y1 - y2) <= r1 + r2:
                raise ValueError("Two impressions merge")
        lane = box("Model clay trail", (0, offset, height / 2), (length, width, height), clay, 0.17)
        bpy.context.view_layer.objects.active = lane
        bpy.ops.object.modifier_apply(modifier=lane.modifiers[0].name)
        for x, y, radius in pattern:
            _stamp_impression(lane, x, y + offset, radius, height, depth, clay)
    for x, radius in ((-6, small), (6, large)):
        beveled_cylinder("Flat-ended marker stamp", (x, -9.1, radius), radius, 8.5, pen, horizontal=True)
    light((-20, -23, 24), (0, 0, 0), 7200, 13)
    light((22, 7, 33), (0, 0, 0), 4500, 22)
    print(f"Two {length:g} × {width:g} cm lanes, 8 prints each, {depth:g} cm recesses")
