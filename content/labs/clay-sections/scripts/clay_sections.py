"""Compare the freshly cut faces of a modelling-clay cylinder.

Purpose: Model how three vertical cut planes cross the same horizontal clay roll.
Scope: Read centimetres and cut slopes from out/geometry.json. Check the rings of both matching cut
    pieces, then stage the uncut roll on the drawn square. The roll and cut planes are ideal geometry.
Usage: Run make model clay-sections or make lab clay-sections from the repository root.
Outputs: Report the two diameters of each cut and stage the roll, sheet, floss and lighting.
Failure: Raise ValueError if any plane reaches an end of the roll, fails to meet the matching half
    or yields face dimensions inconsistent with its slope.
Used by: tools/studio.py in geometry checks and in the illustrated card and cover render.
"""

from math import atan2, cos, isclose, pi, sin, sqrt, tau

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
        raise ValueError("The roll must touch the paper")
    return width


def _draw_sheet(square: float, diameter: float, slopes: list, sheet: list, offset: float) -> None:
    """Lay down the paper with the square, the lane for the roll and one line for each cut."""
    paper = material("White paper sheet", (0.86, 0.86, 0.83), (3, 3, 3), 0.002)
    pencil = material("Pencil line", (0.05, 0.07, 0.1), (5, 5, 5), 0.001)
    half = square / 2
    if half > sheet[1] / 2 or offset - sheet[0] / 2 > -half:
        raise ValueError("The drawn square must fit on the sheet")
    box("Paper sheet", (offset, 0, -0.01), (*sheet, 0.02), paper, 0)
    ends = [((-half, y), (half, y)) for y in (-half, half)]
    ends += [((x, -half), (x, half)) for x in (-half, -diameter / 2, diameter / 2, half)]
    ends += [((-half, -half * slope), (half, half * slope)) for slope in slopes]
    for start, end in ends:
        run = Vector(end) - Vector(start)
        middle = (Vector(end) + Vector(start)) / 2
        line = box("Pencil line", (middle.x, middle.y, 0.004), (run.length, 0.07, 0.008), pencil, 0)
        line.rotation_euler.z = atan2(run.y, run.x)


def _lay_floss(length: float, place: float, sheet: list, offset: float) -> None:
    """Lay the loose floss beside the roll at its actual length."""
    path = [Vector((1.1 * sin(i * tau / 40), i * 17 / 96 - 8.5, 0.03)) for i in range(97)]
    factor = length / sum((point - path[i - 1]).length for i, point in enumerate(path) if i)
    curve = bpy.data.curves.new("Dental floss", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = 0.045
    spline = curve.splines.new("POLY")
    spline.points.add(len(path) - 1)
    for point, position in zip(spline.points, path, strict=True):
        point.co = (position.x * factor + place, position.y * factor, position.z, 1)
    if (
        max(abs(point.co.y) for point in spline.points) >= sheet[1] / 2
        or max(point.co.x for point in spline.points) >= offset + sheet[0] / 2
    ):
        raise ValueError("Leave room to show the whole floss on the sheet")
    thread = bpy.data.objects.new("Dental floss", curve)
    bpy.context.collection.objects.link(thread)
    thread.data.materials.append(material("Mint floss", (0.12, 0.5, 0.45), (50, 50, 50), 0.001))


def assemble() -> None:
    """Check all slopes and display the uncut roll on the drawn lines."""
    data = dimensions()
    length, diameter, square, sheet = data["length"], data["diameter"], data["square"], data["sheet"]
    clay = material("Terracotta modelling clay", (0.63, 0.13, 0.051), (22, 22, 22), 0.035, 0.84)
    table = material("Blue tabletop", (0.12, 0.3, 0.4), (5, 5, 5), 0.008)
    box("Worktop", (0, 0, -1.02), (100, 100, 2), table, 0)

    for index, slope in enumerate(data["slopes"]):
        pieces = [_piece("Clay half", length, diameter / 2, slope, side, clay, clay) for side in (1, -1)]
        width = _check_cut(pieces[0], pieces[1], diameter, length, slope)
        print(f"Cut {'ABC'[index]}: slope {slope:g}; axes {diameter:g} × {width:.2f} cm")
        for piece in pieces:
            bpy.data.objects.remove(piece, do_unlink=True)
        if data["floss_length"] < square * sqrt(1 + slope**2) + 10:
            raise ValueError("Leave at least 5 cm of floss to hold at each end of the line")

    offset = 1.6
    _draw_sheet(square, diameter, data["slopes"], sheet, offset)
    _lay_floss(data["floss_length"], 6.6, sheet, offset)
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=96, radius=diameter / 2, depth=length, location=(0, 0, diameter / 2), rotation=(pi / 2, 0, 0)
    )
    roll = bpy.context.object
    roll.name = "Clay roll"
    roll.data.materials.append(clay)
    for polygon in roll.data.polygons:
        polygon.use_smooth = len(polygon.vertices) == 4
    edge = roll.modifiers.new("Rounded ends", "BEVEL")
    edge.width, edge.segments, edge.limit_method = 0.15, 4, "ANGLE"
    light((14, -12, 19), (0, 0, 1), 4200, 11)
    light((8, 10, 17), (0, 0, 1), 1900, 9)
