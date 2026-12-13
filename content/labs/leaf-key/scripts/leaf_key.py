"""Lay out three culinary herb leaves as references for a simple identification key.

Purpose: Show the three reference cards as a child would arrange them on a table.
Scope: Illustrate one representative rosemary, spearmint and sweet basil leaf per card. The sizes are in
    centimetres and describe these model samples. Real samples may use different sizes.
Usage: Run make model leaf-key or make render leaf-key from the project root.
Outputs: Add three paper cards, leaf meshes, ink marks, a table and lighting to the shared studio. Report
    the length, width, minimum support gap and margin of each leaf in the Blender log.
Failure: Raise ValueError if a modeled blade exceeds its card or if blade measurements disagree with the configured dimensions.
Used by: tools/studio.py prepares the lab opening and preview in Blender from this assembly.
"""

from math import isclose, pi, sin

import bpy
from studio import box, dimensions, light, material


def _leaf(name, x, height, length, width, green, ink):
    """Build a gently raised blade with the corresponding edge profile."""
    vertices = []
    faces = []
    for row in range(41):
        t = row / 40
        profile = sin(pi * t) ** (0.32 if name == "rosemary" else 0.8)
        if name == "mint" and row % 2:
            profile *= 0.82
        half_width = max(0.007, width * profile / 2)
        for column in range(7):
            side = (column - 3) / 3
            lift = width * sin(pi * t) * (0.05 + 0.07 * (1 - side**2))
            vertices.append((half_width * side, length * (t - 0.5), 0.012 + lift))
            if row and column:
                k = len(vertices) - 1
                faces.append((k - 8, k - 7, k, k - 1))

    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    blade = bpy.data.objects.new(name, mesh)
    blade.location = (x, 0.45, height)
    bpy.context.collection.objects.link(blade)
    mesh.materials.append(green)
    for face in mesh.polygons:
        face.use_smooth = True

    veins = bpy.data.curves.new(f"{name} veins", "CURVE")
    veins.dimensions = "3D"
    veins.bevel_depth = min(width * 0.035, 0.026)
    veins.materials.append(ink)
    midrib = veins.splines.new("POLY")
    midrib.points.add(40)
    for row, point in enumerate(midrib.points):
        vx, vy, vz = vertices[7 * row + 3]
        point.co = (vx, vy, vz + 0.008, 1)
        point.radius = 1 - 0.96 * row / 40
    if name != "rosemary":
        for row in (6, 12, 18, 24, 30):
            for columns in [(3, 2, 1), (3, 4, 5)]:
                rib = veins.splines.new("POLY")
                rib.points.add(2)
                for i, (point, column) in enumerate(zip(rib.points, columns, strict=True)):
                    vx, vy, vz = vertices[7 * (row + i * 2) + column]
                    point.co = (vx, vy, vz + 0.008, 1)
                    point.radius = 0.55 - 0.23 * i
    marks = bpy.data.objects.new(f"{name} veins", veins)
    bpy.context.collection.objects.link(marks)
    marks.parent = blade
    return blade


def assemble() -> None:
    """Place and measure the three reference leaves on separate paper cards."""
    d = dimensions()
    card_width, card_height, thickness = d["card_width"], d["card_height"], d["card_thickness"]
    spacing = d["card_spacing"]
    if spacing <= card_width:
        raise ValueError("Reference cards cannot overlap")
    paper = material("Warm paper", (0.88, 0.83, 0.68), (12, 12, 12), 0.006)
    grain = material("Teal tabletop", (0.045, 0.28, 0.32), (3, 22, 8), 0.023)
    ink = material("Number ink", (0.06, 0.09, 0.12), (15, 15, 15), 0.003)
    rib = material("Pale veins", (0.43, 0.66, 0.12), (8, 8, 8), 0.006)
    box("Table", (0, 0, -0.5), (72, 72, 1), grain, 0)
    colors = [(0.064, 0.22, 0.096), (0.057, 0.32, 0.11), (0.18, 0.45, 0.028)]
    for index, ((name, (length, width)), color) in enumerate(zip(d["leaves"].items(), colors, strict=True), 1):
        x = (index - 2) * spacing
        card = box(f"Reference card {index}", (x, 0, thickness / 2), (card_width, card_height, thickness), paper, 0.008)
        bpy.ops.object.text_add(location=(x, -2.95, thickness + 0.01))
        number = bpy.context.object
        number.data.body = str(index)
        number.data.align_x = "CENTER"
        number.data.size = 0.68
        number.data.materials.append(ink)
        color_mat = material(name, color, (8, 8, 8), 0.025 if index == 2 else 0.008, 0.42)
        blade = _leaf(name, x, thickness, length, width, color_mat, rib)
        bpy.context.view_layer.update()
        points = [blade.matrix_world @ vertex.co for vertex in blade.data.vertices]
        card_points = [card.matrix_world @ vertex.co for vertex in card.data.vertices]
        margin = min(
            min(
                min(p[axis] for p in points) - min(q[axis] for q in card_points),
                max(q[axis] for q in card_points) - max(p[axis] for p in points),
            )
            for axis in (0, 1)
        )
        support_gap = min(p.z for p in points) - max(q.z for q in card_points)
        if margin <= 0 or not isclose(support_gap, 0.012, abs_tol=0.001):
            raise ValueError(f"{name} must lie just above its reference card")
        if not (
            isclose(blade.dimensions.x, width, abs_tol=0.001) and isclose(blade.dimensions.y, length, abs_tol=0.001)
        ):
            raise ValueError(f"{name} dimensions do not match its card sample")
        print(f"{name}: {length:g} x {width:g} cm; {margin:.2f} cm minimum card margin; {support_gap:g} cm above card")

    light((-16, -12, 24), (0, 0, 1), 3650, 17)
    light((10, 14, 23), (0, 0, 0), 2400, 14)
