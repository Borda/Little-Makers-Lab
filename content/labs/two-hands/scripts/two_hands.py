"""Build the drawing sheet and two coloured pencils for the hand coordination trial.

Purpose: Give the illustrator a dimensioned tabletop view of all three drawing tasks.
Scope: Read centimetres from the staged out/geometry.json file. Lay out the A4 sheet with three trial rows and
    two hand zones. Rows A and B hold four finished shapes per working hand. Row C shows
    a circle and a square just begun and leaves the outcome to the child.
Usage: Run make model two-hands or make render two-hands from the repository root.
Outputs: Add the drawing surface, comparison marks, matched pencils and area lights to the shared Blender scene.
Failure: Invalid dimensions, a wrong pencil length or marks outside their zones raise before publication.
Used by: The drawing coordination card's standalone model and illustration pipeline.
"""

from math import cos, isclose, pi, sin, tau

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _stroke(name, points, ink, height, radius, *, closed=False):
    """Draw a graphite or pigment line slightly proud of the paper for the render."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 2
    spline = curve.splines.new("POLY")
    spline.points.add(len(points) - 1)
    for point, (x, y) in zip(spline.points, points):
        point.co = (x, y, height, 1)
    spline.use_cyclic_u = closed
    stroke = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(stroke)
    curve.materials.append(ink)
    return stroke


def _pencil(name, tip, angle, d, colour, wood):
    """Build matched hexagonal pencils with the full tapered tip and a flat back."""
    radius, length, taper = (d[key] for key in ("pencil_radius", "pencil_length", "tip_length"))
    axis = Vector((cos(angle), sin(angle), 0))
    across = Vector((-sin(angle), cos(angle), 0))
    up = Vector((0, 0, 1))
    start = Vector((*tip, radius))
    vertices = []
    # The first ring meets the pigment point. The two wide rings share the hexagon.
    for offset, ring in [(0, 0.035), (0.32, 0.11), (taper, radius), (length, radius)]:
        for index in range(6):
            theta = index * tau / 6
            vertices.append(start + offset * axis + ring * (cos(theta) * up + sin(theta) * across))
    faces = [tuple(reversed(range(6)))]
    for row in range(0, 18, 6):
        faces.extend((row + i, row + (i + 1) % 6, row + 6 + (i + 1) % 6, row + 6 + i) for i in range(6))
    faces.append(tuple(range(18, 24)))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    pencil = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(pencil)
    pencil.data.materials.append(colour)
    pencil.data.materials.append(wood)
    for polygon in mesh.polygons[7:13]:
        polygon.material_index = 1

    # Measure axial extent and table contact from the finished mesh coordinates.
    actual = [vertex.co for vertex in mesh.vertices]
    projection = [(point - start).dot(axis) for point in actual]
    measured = max(projection) - min(projection)
    height = min(point.z for point in actual)
    if not isclose(measured, length, abs_tol=0.00001) or not isclose(height, 0, abs_tol=0.00001):
        raise ValueError(f"{name}: pencil length {measured:g} cm, table gap {height:g} cm")
    return measured


def _shape(x, y, radius, side, *, square, begun):
    """Give the outline of one shape, leading over the top and leaving a begun square open below."""
    if square:
        corners = [(-1, -1), (-1, 1), (1, 1), (1, -1)]
        return [(x + a * radius, y + b * radius) for a, b in corners]
    count = 39 if begun else 64
    return [(x - side * radius * cos(i * tau / 64), y + radius * sin(i * tau / 64)) for i in range(count)]


def assemble() -> None:
    """Set up the three drawing trials on one sheet and measure their usable space."""
    d = dimensions()
    width, depth, thickness = (d[key] for key in ("sheet_width", "sheet_depth", "sheet_thickness"))
    paper = material("Warm white fibre", (0.92, 0.90, 0.81), (4, 4, 3), 0.006)
    teal = material("Prussian blue", (0.023, 0.28, 0.44), (2, 2, 6), 0.012)
    amber = material("Vermilion", (0.85, 0.21, 0.035), (2, 2, 6), 0.012)
    line = material("Grey pencil", (0.25, 0.31, 0.37), (5, 5, 6), 0.005)
    wood = material("Exposed cedar", (0.66, 0.40, 0.21), (1, 3, 10), 0.008)
    surface = material("Slate blue tabletop", (0.25, 0.42, 0.53), (2, 2, 2), 0.008)
    box("Table", (0, 0, -1), (130, 120, 2), surface, 0.2)
    sheet = box("A4 sheet", (0, 0, thickness / 2), (width, depth, thickness), paper, 0)
    if any(
        not isclose(actual, expected, abs_tol=0.00001)
        for actual, expected in zip(sheet.dimensions, (width, depth, thickness))
    ):
        raise ValueError("The paper must match the specified A4 size")

    for y in (-depth / 6, depth / 6):
        _stroke("Trial divider", [(-width / 2 + 0.15, y), (width / 2 - 0.15, y)], line, thickness, 0.023)
    _stroke("Hand zone divider", [(0, -depth / 2 + 0.15), (0, depth / 2 - 0.15)], line, thickness, 0.023)
    radius, pitch, first = (d[key] for key in ("shape_radius", "shape_pitch", "first_shape"))
    tips = {}
    for row, trial in enumerate(("Circles alone", "Circles and circles", "Circles and squares")):
        y = depth * (1 - row) / 3
        letters = bpy.data.curves.new("Trial letter", "FONT")
        letters.body = "ABC"[row]
        letters.size = 3.4
        label = bpy.data.objects.new(trial, letters)
        bpy.context.collection.objects.link(label)
        label.location = (-width / 2 + 0.85, y - 1.2, thickness + 0.03)
        letters.materials.append(line)
        for side, ink in ((1, teal), (-1, amber)):
            if row == 0 and side == -1:
                continue
            for index in range(1 if row == 2 else 4):
                x = side * (first + index * pitch)
                points = _shape(x, y, radius, side, square=row == 2 and side == -1, begun=row == 2)
                mark = _stroke(trial, points, ink, thickness, 0.08, closed=row < 2)
                drawn = [point.co for point in mark.data.splines[0].points]
                if any(not 0.08 < side * v[0] < width / 2 - 3 or abs(v[1] - y) + 0.08 >= depth / 6 for v in drawn):
                    raise ValueError(f"Trial mark crosses a divider or the row letter: {trial}")
                tips[side] = points[-1]

    lengths = [
        _pencil("Blue pencil", tips[1], -0.65, d, teal, wood),
        _pencil("Red pencil", tips[-1], pi + 0.65, d, amber, wood),
    ]
    print(
        f"Drawing fit verified: {sheet.dimensions.x:g} × {sheet.dimensions.y:g} cm, 3 × {depth / 3:g} cm trial rows, 2 × {width / 2:g} cm hand zones, {2 * radius:g} cm shapes, pencil lengths {lengths[0]:g} and {lengths[1]:g} cm"
    )
    light((-20, 6, 32), (0, 0, 0), 13700, 25)
    light((17, -17, 26), (0, 0, 0), 5600, 20)
