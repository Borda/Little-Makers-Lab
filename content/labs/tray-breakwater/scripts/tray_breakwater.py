"""Build the stationary tray and narrow-gap wall used to observe spreading water ripples.

Purpose: Give the child a view of the wall, gap and ruler before making a ripple.
Scope: Read household sizes in centimetres. Build a shallow fixed tray, two rows of clay
    blocks, a water surface and a ruler. Use the same mesh dimensions to check the gap
    with and without the two inner clay blocks. The static water does not generate ripples.
Usage: Run make model tray-breakwater or make render tray-breakwater from the repository root.
Outputs: Add the parts, counter and lights to the scene and log both measured openings.
Failure: Raise ValueError if the wall leaks at the side in the model or the ruler or wall does not fit.
Used by: The shared Blender studio for this lab's fit check and illustrated opening views.
"""

from itertools import pairwise
from math import isclose, radians

import bpy
from basin import molded_basin, shallow_fill
from liquids import liquid
from studio import box, dimensions, light, material


def _check_fit(walls, tray, source_x, clearance, level, block_edge):
    """Check both gaps against actual block bounds before considering wave behaviour."""
    bpy.context.view_layer.update()
    ends = []
    for sign, wall in zip((-1, 1), walls, strict=True):
        hits_side, side, _, _ = tray.ray_cast((0, 0, level), (0, sign, 0))
        if not hits_side:
            raise ValueError("The basin must have a wall beside both halves of the clay barrier")
        tray_face = abs(side.y)
        box_face = abs(wall[0].location.y) + wall[0].dimensions.y / 2
        seams = [
            abs(outer.location.y - inner.location.y) - (outer.dimensions.y + inner.dimensions.y) / 2
            for outer, inner in pairwise(wall)
        ]
        if not isclose(box_face, tray_face, abs_tol=0.0001) or any(abs(seam) > 0.0001 for seam in seams):
            raise ValueError("Close the side and block seams")
        if min(obj.location.z + obj.dimensions.z / 2 for obj in wall) <= level:
            raise ValueError("The wall must stand above the water")
        ends.append([abs(obj.location.y) - obj.dimensions.y / 2 for obj in reversed(wall[-2:])])
    narrow, wide = [sum(pair) for pair in zip(*ends, strict=True)]
    if not isclose(narrow, 2, abs_tol=0.0001) or not isclose(wide, 6, abs_tol=0.0001):
        raise ValueError(f"Expected 2 and 6 cm openings, measured {narrow:g} and {wide:g} cm")
    if min(clearance, abs(source_x) - block_edge / 2) <= 0:
        raise ValueError("Keep the ruler inside the walls but clear of the clay")
    print(
        f"Openings {narrow:g} and {wide:g} cm; ruler {abs(source_x) - block_edge / 2:g} cm before the wall, side clearance {clearance:g} cm"
    )


def assemble() -> None:
    """Set up the water, clay and source ruler with a clear view of the opening."""
    d = dimensions()
    length, width, base = d["inside_length"], d["inside_width"], d["base"]
    lip, rise, depth = d["rim_width"], d["rim_height"], d["water_depth"]
    plastic = material("Blue molded plastic", (0.035, 0.29, 0.49), (6, 6, 6), 0.001, 0.22)
    clay = material("Cinnabar clay", (0.77, 0.22, 0.085), (19, 19, 19), 0.025, 0.66)
    ruler_finish = material("Amber acrylic", (0.96, 0.63, 0.08), (7, 7, 7), 0.001, 0.26)
    marks = material("Ruler marks", (0.08, 0.035, 0.016), (3, 3, 3), 0)
    water = material("Blue water", (0.27, 0.62, 0.77), (4, 4, 4), 0, 0.12)
    liquid(water, ripple=0.02)
    corner = 2.2
    tray = molded_basin(length, width, base, lip, rise, corner, plastic)
    shallow_fill(length, width, base, depth, corner, water)
    edge = d["block_edge"]
    walls = [
        [
            box("Clay block", (0, s * (width / 2 - (i + 0.5) * edge), base + edge / 2), (edge,) * 3, clay, 0.085)
            for i in range(4)
        ]
        for s in (-1, 1)
    ]
    source_x = -d["ruler_offset"] - edge / 2
    mark = d["mark_radius"]
    for side in (-1, 1):
        centre = (source_x, side * (width / 2 + lip / 2), base + rise + mark * 0.75)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=mark, location=centre)
        bpy.context.object.name = "Clay mark"
        bpy.context.object.data.materials.append(clay)
        bpy.ops.object.shade_smooth()
    ruler_length, ruler_width, thickness = d["ruler_length"], d["ruler_width"], d["ruler_thickness"]
    level = base + depth
    if rise <= depth or ruler_width >= 2 * (length / 2 - abs(source_x)):
        raise ValueError("Leave room for the water and ruler")
    # Stand the ruler on its narrow edge at the water's surface. Marks face the camera.
    ruler_centre = (source_x, 0, level + ruler_width / 2)
    ruler = box("Ruler", ruler_centre, (thickness, ruler_length, ruler_width), ruler_finish, 0.045)
    for i in range(29):
        mark_height = 0.78 if i % 2 == 0 else 0.43
        y = (i - 14) / 2
        z = -ruler_width / 2 + 0.2 + mark_height / 2
        line = box("Ruler tick", (-thickness / 2, y, z), (0.025, 0.034, mark_height), marks, 0)
        line.parent = ruler
    ruler.rotation_euler.y = radians(-9)
    _check_fit(walls, tray, source_x, (width - ruler_length) / 2, level, edge)
    print(f"Water depth {depth:g} cm, ruler span {ruler_length:g} cm, tray {length:g} × {width:g} cm")
    counter = material("Pale limestone", (0.68, 0.62, 0.47), (10, 10, 10), 0.012)
    box("Counter", (0, 0, -0.5), (140, 140, 1), counter, 0)
    light((-20, -18, 30), (0, 0, 0), 11500, 25)
    light((17, 15, 23), (0, 0, 0), 8800, 20)
