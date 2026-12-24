"""Lay out two question cards and three herb cards as a simple identification key.

Purpose: Show the finished key as a child would arrange it on a table. Yes leads down, no leads to the right.
Scope: Illustrate one representative rosemary, spearmint and sweet basil leaf per card. The sizes are in
    centimetres and describe these model samples. Real samples may use different sizes.
Usage: Run make model leaf-key or make render leaf-key from the project root.
Outputs: Add five paper cards, leaf meshes, pencil marks, a table and lighting to the shared studio. Report
    the length, width, minimum support gap and margin of each leaf in the Blender log.
Failure: Raise ValueError if a modeled blade exceeds its card or if blade measurements disagree with the configured dimensions.
Used by: tools/studio.py prepares the lab opening and preview in Blender from this assembly.
"""

from math import cos, isclose, pi, sin

import bpy
from studio import box, dimensions, light, material


def _leaf(name, x, y, height, length, width, green, ink):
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
    blade.location = (x + 0.55, y, height)
    blade.rotation_euler = (0, 0, -pi / 2)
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


def _stroke(name, points, height, ink, radius=0.045):
    """Draw one pencil line on a card."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.materials.append(ink)
    line = curve.splines.new("POLY")
    line.points.add(len(points) - 1)
    for point, (px, py) in zip(line.points, points, strict=True):
        point.co = (px, py, height, 1)
    bpy.context.collection.objects.link(bpy.data.objects.new(name, curve))


def _question(name, x, y, height, ink, yes, no):
    """Draw the needle or the teeth with yes at the lower edge and no at the right edge."""
    if name == "A":
        sign = [(1.4 * cos(pi * k / 20), 0.7 + 0.25 * sin(pi * k / 20)) for k in range(41)]
    else:
        sign = [(-1.6 + 0.55 * k, 0.2 if k % 2 == 0 else 1.2) for k in range(7)]
    _stroke(f"{name} sign", [(x + px, y + py) for px, py in sign], height, ink)
    _stroke(f"{name} yes", [(x + px, y + py) for px, py in [(-0.4, -1.6), (0, -2), (0.7, -1.1)]], height, yes, 0.06)
    for slope in (-1, 1):
        ends = [(x + 2.4, y - 0.35 * slope), (x + 3.1, y + 0.35 * slope)]
        _stroke(f"{name} no {slope}", ends, height, no, 0.06)


def assemble() -> None:
    """Place the five cards of the key and measure the three leaves on them."""
    d = dimensions()
    card_width, card_height, thickness = d["card_width"], d["card_height"], d["card_thickness"]
    across, down = d["card_spacing"]
    if across <= card_width or down <= card_height:
        raise ValueError("Cards of the key cannot overlap")
    paper = material("White paper", (0.88, 0.87, 0.82), (12, 12, 12), 0.006)
    top = material("Pale tabletop", (0.36, 0.5, 0.56), (3, 22, 8), 0.02)
    ink = material("Pencil line", (0.02, 0.04, 0.07), (15, 15, 15), 0.003)
    yes = material("Teal pencil", (0.0, 0.16, 0.14), (15, 15, 15), 0.003)
    no = material("Red pencil", (0.5, 0.03, 0.015), (15, 15, 15), 0.003)
    rib = material("Pale veins", (0.43, 0.66, 0.12), (8, 8, 8), 0.006)
    box("Table", (0, 0, -0.5), (72, 72, 1), top, 0)
    places = {"A": (-1, 0.5), "B": (0, 0.5), "3": (1, 0.5), "1": (-1, -0.5), "2": (0, -0.5)}
    cards = {}
    for mark, (column, row) in places.items():
        x, y = column * across, row * down
        cards[mark] = box(f"Card {mark}", (x, y, thickness / 2), (card_width, card_height, thickness), paper, 0.008)
        bpy.ops.object.text_add(location=(x - 2.85, y + 1.25, thickness + 0.01))
        label = bpy.context.object
        label.data.body = mark
        label.data.align_x = "CENTER"
        label.data.size = 1.1
        label.data.offset = 0.02
        label.data.materials.append(ink)
        if mark in "AB":
            _question(mark, x, y, thickness + 0.02, ink, yes, no)
    colors = [(0.064, 0.22, 0.096), (0.057, 0.32, 0.11), (0.18, 0.45, 0.028)]
    for index, ((name, (length, width)), color) in enumerate(zip(d["leaves"].items(), colors, strict=True), 1):
        column, row = places[str(index)]
        card = cards[str(index)]
        color_mat = material(name, color, (8, 8, 8), 0.025 if index == 2 else 0.008, 0.42)
        blade = _leaf(name, column * across, row * down, thickness, length, width, color_mat, rib)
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
            raise ValueError(f"{name} must lie just above its card")
        if not (
            isclose(blade.dimensions.x, width, abs_tol=0.001) and isclose(blade.dimensions.y, length, abs_tol=0.001)
        ):
            raise ValueError(f"{name} dimensions do not match its card sample")
        print(f"{name}: {length:g} x {width:g} cm; {margin:.2f} cm minimum card margin; {support_gap:g} cm above card")

    light((-16, -12, 24), (0, 0, 1), 3650, 17)
    light((10, 14, 23), (0, 0, 0), 2400, 14)
