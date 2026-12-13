"""Compare the freshly cut faces of a modelling-clay cylinder.

Purpose: Model how three vertical cut planes cross the same horizontal clay roll.
Scope: Read centimetres and cut slopes from out/geometry.json. Check the rings of both matching cut
    pieces before staging them apart. The circular roll and flat planes are ideal geometry.
Usage: Run make model clay-sections or make lab clay-sections from the repository root.
Outputs: Report the two diameters of each cut and stage trial B on a board with floss and lighting.
Failure: Raise ValueError if any plane reaches an end of the roll, fails to meet the matching half
    or yields face dimensions inconsistent with its slope.
Used by: tools/studio.py in geometry checks and in the illustrated card and cover render.
"""

from math import cos, isclose, pi, sin, sqrt, tau

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _piece(
    name: str, length: float, radius: float, slope: float, side: int, clay: bpy.types.Material, cut: bpy.types.Material
) -> bpy.types.Object:
    """Make one half-cylinder with a flat, elliptical mating face."""
    segments = 64
    ring = [(radius * cos(i * tau / segments), radius * (1 + sin(i * tau / segments))) for i in range(segments)]
    vertices = [(x, slope * x, z) for x, z in ring] + [(x, side * length / 2, z) for x, z in ring]
    indices = range(segments)
    faces = [tuple(indices), tuple(i + segments for i in reversed(indices))]
    faces += [(i, i + segments, (i + 1) % segments + segments, (i + 1) % segments) for i in indices]
    if side < 0:
        faces = [face[::-1] for face in faces]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    piece = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(piece)
    mesh.materials.append(clay)
    mesh.materials.append(cut)
    mesh.polygons[0].material_index = 1
    for polygon in list(mesh.polygons)[2:]:
        polygon.use_smooth = True
    return piece


def _check_cut(
    first: bpy.types.Object, second: bpy.types.Object, diameter: float, length: float, slope: float
) -> float:
    """Measure the common cut and verify clearance from both original cylinder ends."""
    rings = [[obj.data.vertices[i].co for i in range(64)] for obj in (first, second)]
    if any((left - right).length > 1e-6 for left, right in zip(*rings, strict=True)):
        raise ValueError("The two clay halves must meet along the entire cut perimeter")
    ring = rings[0]
    if max(abs(point.y) for point in ring) >= length / 2:
        raise ValueError("The chosen cut must clear both ends of the roll")
    width = (ring[0] - ring[32]).length
    height = (ring[16] - ring[48]).length
    if not (isclose(width, diameter * sqrt(1 + slope**2), abs_tol=1e-6) and isclose(height, diameter, abs_tol=1e-6)):
        raise ValueError("The mesh face dimensions do not match the measured cut angle")
    if min(point.z for point in ring) != 0:
        raise ValueError("The roll must touch the board")
    return width


def assemble() -> None:
    """Check all slopes and display the two faces from the middle trial."""
    data = dimensions()
    length, diameter = data["length"], data["diameter"]
    board_width, board_depth, board_thickness = data["board"]
    clay = material("Terracotta dough skin", (0.63, 0.13, 0.051), (22, 22, 22), 0.035, 0.84)
    cut = material("Fresh orange clay", (0.89, 0.30, 0.084), (47, 42, 42), 0.006, 0.76)
    board = material("Maple grain", (0.59, 0.32, 0.135), (0.45, 28, 8), 0.01)
    table = material("Navy laminate", (0.029, 0.15, 0.24), (5, 5, 5), 0.008)
    floss = material("White floss", (0.92, 0.91, 0.76), (50, 50, 50), 0.001)
    box("Worktop", (0, 0, -1 - board_thickness), (100, 100, 2), table, 0)
    box("Cutting board", (0, 0, -board_thickness / 2), tuple(data["board"]), board, 0.18)

    for index, slope in enumerate(data["slopes"]):
        rear = _piece("Clay roll rear half", length, diameter / 2, slope, 1, clay, cut)
        front = _piece("Clay roll front half", length, diameter / 2, slope, -1, clay, cut)
        width = _check_cut(rear, front, diameter, length, slope)
        print(f"Cut {'ABC'[index]}: slope {slope:g}; axes {diameter:g} × {width:.2f} cm")
        if index != 1:
            bpy.data.objects.remove(rear, do_unlink=True)
            bpy.data.objects.remove(front, do_unlink=True)
            continue
        rear.location = (-3.15, 0.25, 0)
        front.location = (3.15, -0.25, 0)
        front.rotation_euler.z = pi

    # Show the untied cutting thread beside the two split pieces, at its actual length.
    path = [Vector((i * 20.6 / 96 - 10.3, 1.65 * sin(i * tau / 48), 0.03)) for i in range(97)]
    measured = sum((point - path[i - 1]).length for i, point in enumerate(path) if i)
    factor = data["floss_length"] / measured
    curve = bpy.data.curves.new("Untied dental floss", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = 0.026
    spline = curve.splines.new("POLY")
    spline.points.add(len(path) - 1)
    for point, position in zip(spline.points, path, strict=True):
        point.co = (position.x * factor, position.y * factor - 3.65, position.z, 1)
    if (
        2 * max(abs(point.co.x) for point in spline.points) >= board_width
        or 2 * max(abs(point.co.y) for point in spline.points) >= board_depth
        or board_depth < length
    ):
        raise ValueError("Leave room to show the cutting thread and keep the roll on the board")
    thread = bpy.data.objects.new("Untied dental floss", curve)
    bpy.context.collection.objects.link(thread)
    thread.data.materials.append(floss)
    light((-12, -9, 19), (0, 0, 1), 4200, 11)
    light((10, 4, 17), (0, 0, 1), 1900, 9)
