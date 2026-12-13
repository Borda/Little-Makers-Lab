"""Build the carton example and measure its three unfolded routes.

Purpose: Check the relationship between a box seam and the flat route that crosses it.
Scope: Use nominal panel dimensions in centimetres from out/geometry.json. The render shows the marked box beside
    one pair of faces moved to a plane to expose the straight route, using the same measurements for both views.
Usage: Run make model box-ant or make lab box-ant from the repository root.
Outputs: Verify the matching face edges and the measured lengths of the flat and folded paths.
Failure: Raise an error when face sizes, shared edges or surface distances disagree with the closed box.
Used by: The local Blender model and opening render for the ant route card.
"""

from math import atan2, dist, hypot, isclose, pi

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _stroke(name, start, end, thickness, ink):
    """Place a narrow ink stroke along an XY segment at a common height."""
    midpoint = tuple((a + b) / 2 for a, b in zip(start, end))
    mark = box(name, midpoint, (dist(start, end), thickness, 0.006), ink, 0)
    mark.rotation_euler.z = atan2(end[1] - start[1], end[0] - start[0])


def _dot(location, ink, *, front=False):
    """Add the solid circular start mark to the front of the box or to flat paper."""
    bpy.ops.mesh.primitive_cylinder_add(
        radius=0.25, depth=0.008, location=location, rotation=(pi / 2 if front else 0, 0, 0)
    )
    obj = bpy.context.object
    obj.name = "Start dot"
    obj.data.materials.append(ink)


def _net(origin, start_width, end_width, seam, thickness, tan, cream):
    """Lay the opposite-corner faces together along the selected shared edge."""
    x, y = origin
    start = box("Dot face", (x + start_width / 2, y + seam / 2, thickness / 2), (start_width, seam, thickness), tan, 0)
    end = box(
        "Cross face",
        (x + start_width + end_width / 2, y + seam / 2, thickness / 2),
        (end_width, seam, thickness),
        cream,
        0,
    )
    return start, end


def _measure(panels, seam, start_width, end_width):
    """Measure the common edge and compare the flat route with its folded segments."""
    footprints = [sorted({tuple((part.matrix_world @ Vector(v)).xy) for v in part.bound_box}) for part in panels]
    entry, exit = footprints
    if entry[2:] != exit[:2]:
        raise ValueError(f"The two panels do not share the full {seam:g} cm edge")
    a, b = entry[0], exit[-1]
    measured = dist(a, b)
    if not isclose(dist(*entry[2:]), seam, abs_tol=1e-5):
        raise ValueError("The laid-out edge has a different length from the box edge")
    if not isclose(measured, hypot(start_width + end_width, seam), abs_tol=1e-5):
        raise ValueError("The unfolded path misses a box corner")

    # The crossing keeps the same coordinate along the shared edge when the panels fold back.
    across = seam * start_width / (start_width + end_width)
    total = hypot(start_width, across) + hypot(end_width, seam - across)
    if not isclose(total, measured, abs_tol=1e-5):
        raise ValueError("Folding must preserve the lengths on both faces")
    print(f"{seam:g} cm common edge: path {measured:.2f} cm, crosses {across:.2f} cm along seam")
    return a, b


def assemble() -> None:
    """Check all three unfoldings, then illustrate the marked box and one flat pair."""
    d = dimensions()
    width, depth, height = d["width"], d["depth"], d["height"]
    thickness = d["panel_thickness"]
    short, middle, long = sorted((width, depth, height))
    if not 0 < thickness < short < middle < long:
        raise ValueError("Use three distinct lengths and thin card")
    tan = material("Brown paperboard", (0.63, 0.36, 0.17), (18, 19, 20), 0.007)
    cream = material("Pale paperboard", (0.79, 0.55, 0.32), (18, 19, 20), 0.007)
    red = material("Brick red ink", (0.4, 0.022, 0.015), (20, 20, 20), 0)
    ink = material("Blue black marker", (0.009, 0.04, 0.065), (20, 20, 20), 0)
    carton = box("Closed cardboard box", (-10, 0, height / 2), (width, depth, height), tan, 0.025)
    if not all(isclose(a, b, abs_tol=1e-5) for a, b in zip(carton.dimensions, (width, depth, height))):
        raise ValueError("The carton and cutting dimensions disagree")
    _dot((-10 - width / 2 + 0.38, -depth / 2 - 0.004, 0.38), red, front=True)
    top_x, top_y = -10 + width / 2 - 0.4, depth / 2 - 0.4
    for rise in (-0.24, 0.24):
        _stroke(
            "Destination cross",
            (top_x - 0.24, top_y - rise, height + 0.006),
            (top_x + 0.24, top_y + rise, height + 0.006),
            0.08,
            ink,
        )

    sides = (short, middle, long)
    for seam in sides:
        first, second = sorted(set(sides) - {seam}, reverse=True)
        origin = (0, -seam / 2)
        panels = _net(origin, first, second, seam, thickness, tan, cream)
        bpy.context.view_layer.update()
        start, end = _measure(panels, seam, first, second)
        if seam != long:
            for part in panels:
                bpy.data.objects.remove(part, do_unlink=True)

    z = thickness + 0.006
    # Inset the pen marks so each remains on its assigned paper face.
    ax, ay = start[0] + 0.34, start[1] + 0.34
    bx, by = end[0] - 0.34, end[1] - 0.34
    _stroke("Straight path", (ax, ay, z), (bx, by, z), 0.09, ink)
    _dot((ax, ay, z + 0.006), red)
    for rise in (-0.24, 0.24):
        _stroke("Destination cross", (bx - 0.24, by - rise, z + 0.006), (bx + 0.24, by + rise, z + 0.006), 0.08, ink)

    table = material("Sea blue work surface", (0.26, 0.48, 0.58), (9, 9, 10), 0.005)
    box("Table", (0, 0, -0.5), (140, 120, 1), table, 0.08)
    light((-13, -16, 24), (0, 0, 0), 4500, 17)
    light((17, 7, 18), (0, 0, 0), 1900, 20)
