"""Build the carton example and measure its three unfolded routes.

Purpose: Check the relationship between a box seam and the flat route that crosses it.
Scope: Use nominal panel dimensions in centimetres from out/geometry.json. The render shows the marked box beside
    two loose faces that still wait to be joined, so the opening does not show a route or name the shortest one.
Usage: Run make model box-ant or make lab box-ant from the repository root.
Outputs: Verify the matching face edges and the measured lengths of the flat and folded paths.
Failure: Raise an error when face sizes, shared edges or surface distances disagree with the closed box.
Used by: The local Blender model and opening render for the ant route card.
"""

from math import dist, hypot, isclose, pi, radians

import bpy
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material


def _cross(name, centre, across, up, ink):
    """Draw a cross in the plane of the two unit vectors across and up."""
    centre, across, up = Vector(centre), Vector(across), Vector(up)
    marks = []
    for sign in (-1, 1):
        along = (across + sign * up).normalized()
        side = across.cross(up)
        mark = box(name, (0, 0, 0), (0.95, 0.13, 0.012), ink, 0)
        turn = Matrix((along, side.cross(along), side)).transposed().to_4x4()
        mark.matrix_world = Matrix.Translation(centre) @ turn
        marks.append(mark)
    return marks


def _dot(location, ink, rotation=(0, 0, 0)):
    """Add the solid circular start mark to a face."""
    bpy.ops.mesh.primitive_cylinder_add(radius=0.42, depth=0.012, location=location, rotation=rotation)
    obj = bpy.context.object
    obj.name = "Start dot"
    obj.data.materials.append(ink)
    return obj


def _turn(parts, target, degrees):
    """Move a group built around the origin to its place on the table."""
    bpy.context.view_layer.update()
    move = Matrix.Translation(target) @ Matrix.Rotation(radians(degrees), 4, "Z")
    for part in parts:
        part.matrix_world = move @ part.matrix_world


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
    """Check all three unfoldings, then show the marked box and two loose faces."""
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
    carton = box("Closed cardboard box", (0, 0, height / 2), (width, depth, height), tan, 0.025)
    if not all(isclose(a, b, abs_tol=1e-5) for a, b in zip(carton.dimensions, (width, depth, height))):
        raise ValueError("The carton and cutting dimensions disagree")
    x, y, inset, above = width / 2, depth / 2, 0.85, 0.006
    marks = [
        _dot((inset - x, -y - above, inset), red, (pi / 2, 0, 0)),
        _dot((-x - above, inset - y, inset), red, (0, pi / 2, 0)),
        *_cross("Destination cross", (x - inset, y - inset, height + above), (1, 0, 0), (0, 1, 0), ink),
        *_cross("Destination cross", (x + above, y - inset, height - inset), (0, 1, 0), (0, 0, 1), ink),
    ]
    _turn([carton, *marks], (-9.5, 0, 0), 22)

    sides = (short, middle, long)
    for seam in sides:
        first, second = sorted(set(sides) - {seam}, reverse=True)
        panels = _net((0, -seam / 2), first, second, seam, thickness, tan, cream)
        bpy.context.view_layer.update()
        _measure(panels, seam, first, second)
        for part in panels:
            bpy.data.objects.remove(part, do_unlink=True)

    # Two loose faces with equal edges of the middle length. They stay apart, so no route shows.
    z = thickness + above
    start = box("Dot face", (0, 0, thickness / 2), (short, middle, thickness), tan, 0)
    spot = _dot((inset - short / 2, inset - middle / 2, z), red)
    _turn([start, spot], (4, -1, 0), 6)
    end = box("Cross face", (0, 0, thickness / 2), (long, middle, thickness), tan, 0)
    goal = _cross("Destination cross", (long / 2 - inset, middle / 2 - inset, z), (1, 0, 0), (0, 1, 0), ink)
    _turn([end, *goal], (14.2, 0.6, 0), -5)

    table = material("Sea blue work surface", (0.26, 0.48, 0.58), (9, 9, 10), 0.005)
    box("Table", (0, 0, -0.5), (200, 260, 1), table, 0.08)
    light((-13, -16, 24), (0, 0, 0), 4500, 17)
    light((17, 7, 18), (0, 0, 0), 1900, 20)
