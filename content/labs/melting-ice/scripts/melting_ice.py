"""Set two matching ice cubes on the dry surfaces used in each trial.

Purpose: Give the family a view of one pair at the instant timing starts.
Scope: Read centimetres from the isolated geometry file. Build a shallow metal tray and a wooden
    board with equal footprints. Place one rounded cube on each. All three trials use the same
    starting geometry. This still scene does not calculate heat flow or the spread of water.
Usage: Run make model melting-ice or make render melting-ice from the project root.
Outputs: Add the parts, counter and lights to the current Blender scene and report measured clearances.
Failure: Raise ValueError before export on uneven support, unequal ice or an obstructed contact area.
Used by: The shared Blender studio for this lab's geometry check and two illustrated views.
"""

from math import isclose

import bpy
from studio import box, dimensions, light, material


def _check_fit(d, tray, board, cubes, rims):
    """Measure finished mesh extents and check the same centred start on both surfaces."""
    graph = bpy.context.evaluated_depsgraph_get()

    def bounds(obj):
        """Include the bevel in each world-space measurement."""
        obj = obj.evaluated_get(graph)
        points = [obj.matrix_world @ v.co for v in obj.data.vertices]
        return [(min(axis), max(axis)) for axis in zip(*points)]

    def check(label, actual, expected):
        """Allow for Blender's single-precision coordinates."""
        if not isclose(actual, expected, abs_tol=0.00001):
            raise ValueError(f"{label} measured {actual:g} cm, expected {expected:g} cm")

    metal, wood = bounds(tray), bounds(board)
    gap = wood[0][0] - metal[0][1]
    check("Gap", gap, d["gap"])
    if gap <= 0:
        raise ValueError("Keep the metal and wood apart")
    # Keep the ice clear of the actual inner lips, not just the tray's outer edges.
    left, right, front, back = map(bounds, rims)
    for rim in (left, right, front, back):
        check("Rim contact", rim[2][0], metal[2][1])
    inside = [(left[0][1], right[0][0]), (front[1][1], back[1][0])]
    for surface, area, ice in zip((metal, wood), (inside, wood), cubes, strict=True):
        cube = bounds(ice)
        check("Counter contact", surface[2][0], 0)
        check("Ice contact", cube[2][0], surface[2][1])
        for low, high in cube:
            check("Ice edge", high - low, d["cube"])
        clearance = []
        for axis, length in enumerate((d["width"], d["depth"])):
            start, end = surface[axis]
            check("Footprint", end - start, length)
            low, high = cube[axis]
            check("Ice centre", (low + high) / 2, (start + end) / 2)
            clearance.extend((low - area[axis][0], area[axis][1] - high))
        if min(clearance) <= d["rim_width"]:
            raise ValueError("Ice needs a flat contact area clear of the rounded edges")
        print(
            f"{ice.name}: edge {high - low:g} cm, base {cube[2][0]:g} cm, nearest edge {min(clearance):g} cm, gap {gap:g} cm"
        )


def assemble() -> None:
    """Place the two fresh cubes and check their support before lighting the scene."""
    d = dimensions()
    width, depth = d["width"], d["depth"]
    base, height = d["tray_base"], d["board_height"]
    x = (width + d["gap"]) / 2
    metal = material("Brushed aluminium", (0.53, 0.59, 0.66), (0.3, 45, 28), 0.005, 0.32)
    metal.node_tree.nodes.get("Principled BSDF").inputs["Metallic"].default_value = 0.86
    tray = box("Tray", (-x, 0, base / 2), (width, depth, base), metal, 0.08)
    lip, rise = d["rim_width"], d["rim_height"]
    z = base + rise / 2
    rims = [box("Side", (-x + side * (width - lip) / 2, 0, z), (lip, depth, rise), metal, 0.09) for side in (-1, 1)]
    for side in (-1, 1):
        centre = (-x, side * (depth - lip) / 2, z)
        rims.append(box("End", centre, (width - 2 * lip, lip, rise), metal, 0.09))
    wood = material("Oiled beech", (0.67, 0.30, 0.078), (0.14, 5, 6), 0.032, 0.5)
    board = box("Cutting board", (x, 0, height / 2), (width, depth, height), wood, 0.3)
    ice = material("Cloudy ice", (0.56, 0.88, 1.0), (3, 3, 3), 0.055, 0.16)
    shader = ice.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Transmission Weight"].default_value = 0.55
    shader.inputs["IOR"].default_value = 1.31
    edge = d["cube"]
    cubes = [
        box(name, (offset, 0, level + edge / 2), (edge,) * 3, ice, 0.35)
        for name, offset, level in (("Ice on metal", -x, base), ("Ice on wood", x, height))
    ]
    _check_fit(d, tray, board, cubes, rims)
    counter = material("Midnight teal", (0.018, 0.095, 0.13), (11, 11, 11), 0.008)
    box("Counter", (0, 0, -1), (160, 160, 2), counter, 0)
    light((-16, 23, 24), (0, 0, 1), 8500, 19)
    light((17, -14, 22), (0, 0, 1), 4200, 15)
