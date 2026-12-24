"""Model a sorting sheet and three samples beside a cased fridge magnet.

Purpose: Show what the child prepares before sorting the three samples by whether the magnet lifts them.
Scope: Build with the lab's centimetre dimensions. Blue-green wood contrasts with the white sheet, the orange
    case and the three samples. The foil and thin card are slightly thicker than life so that their edges show.
Usage: Run make model magnetic-sorter or make render magnetic-sorter at the repository root.
Outputs: Populate the Blender studio scene and report the clearances and measured dimensions for each sample.
Failure: Reject samples that overlap or do not sit on the working surface, and sheet fields too small for the layout.
Used by: The shared Blender studio for chapter previews and the illustrated lab card.
"""

from itertools import pairwise
from math import atan2, cos, hypot, isclose, pi, sin

import bpy
from studio import box, dimensions, light, material


def _clip(length, width, wire, x, y, finish):
    """Shape the nested turns of the steel clip from one continuous wire."""
    end = (length - wire) / 2
    radius = (width - wire) / 2
    pitch = wire * 1.6
    path = [(0.8, radius)]
    for cx, cy, r, start in [
        (-end + radius, 0, radius, pi / 2),
        (end - radius + pitch / 2, -pitch / 2, radius - pitch / 2, -pi / 2),
        (-end + radius + pitch, 0, radius - pitch, pi / 2),
    ]:
        for i in range(33):
            angle = start + i * pi / 32
            path.append((cx + r * cos(angle), cy + r * sin(angle)))
    path.append((end - radius, -radius + pitch))
    curve = bpy.data.curves.new("Bent steel wire", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = wire / 2
    curve.bevel_resolution = 6
    curve.use_fill_caps = True
    spline = curve.splines.new("POLY")
    spline.points.add(len(path) - 1)
    for point, (px, py) in zip(spline.points, path):
        point.co = (x + px, y + py, wire / 2, 1)
    curve.materials.append(finish)
    clip = bpy.data.objects.new("Steel paper clip", curve)
    bpy.context.collection.objects.link(clip)
    return clip


def _mark(name, points, height, finish):
    """Draw one bent or straight line of the tick or the cross as flat bars on the sheet."""
    for (ax, ay), (bx, by) in pairwise(points):
        size = hypot(bx - ax, by - ay) + 0.4, 0.42, 0.01
        bar = box(name, ((ax + bx) / 2, (ay + by) / 2, height), size, finish, 0)
        bar.rotation_euler.z = atan2(by - ay, bx - ax)


def _bounds(obj, graph):
    """Measure the evaluated mesh in world coordinates, including the clip's wire thickness."""
    evaluated = obj.evaluated_get(graph)
    mesh = evaluated.to_mesh()
    points = [evaluated.matrix_world @ vertex.co for vertex in mesh.vertices]
    evaluated.to_mesh_clear()
    return tuple((min(axis), max(axis)) for axis in zip(*points))


def _check_layout(paper, parts, d):
    """Check all objects sit flat, can be reached separately and fit the sorting fields."""
    graph = bpy.context.evaluated_depsgraph_get()
    paper_x, paper_y, _ = _bounds(paper, graph)
    field_width = (paper_x[1] - paper_x[0]) / 2 - 0.025
    field_depth = paper_y[1] - paper_y[0]
    occupied = None
    samples = []
    for obj, expected in parts:
        ((left, right), (near, far), (bottom, top)) = _bounds(obj, graph)
        actual = right - left, far - near, top - bottom
        if not all(isclose(a, e, abs_tol=0.001) for a, e in zip(actual, expected)):
            raise ValueError(f"{obj.name}: measured {actual}, expected {expected}")
        if not isclose(bottom, 0, abs_tol=0.001) or far >= paper_y[0]:
            raise ValueError(f"{obj.name} must sit on the table clear of the sheet")
        if occupied is not None and left <= occupied:
            raise ValueError(f"Leave room beside {obj.name} for the centred magnet")
        # In a trial the magnet sits over this sample. Its footprint must clear the next sample.
        occupied = (left + right) / 2 + max(actual[0], d["magnet_diameter"]) / 2
        if obj != parts[-1][0]:
            samples.append(actual)
        print(f"Checked {obj.name}: {actual[0]:.2f} × {actual[1]:.2f} × {actual[2]:.2f} cm on table")
    # Either outcome field must hold all samples in one column, with 1 cm between them.
    if max(sample[0] for sample in samples) >= field_width or sum(sample[1] for sample in samples) + 2 >= field_depth:
        raise ValueError("Leave room to place all three samples in either field")
    print(f"Checked sorting fields: {field_width:.2f} × {field_depth:.2f} cm each")


def assemble() -> None:
    """Set up a sorting sheet with its tick and cross, the three trial objects and one magnet at rest."""
    d = dimensions()
    length, width = d["sample_length"], d["sample_width"]
    wire = d["wire_diameter"]
    magnet_diameter = d["magnet_diameter"]
    sheet_width, sheet_depth, sheet_thickness = d["paper_width"], d["paper_depth"], d["paper_thickness"]
    if min(d.values()) <= 0 or d["clip_width"] <= 4.2 * wire or length <= d["clip_width"]:
        raise ValueError("Use positive dimensions and leave room for the nested bends of the paper clip")

    steel = material("Bright zinc-coated steel", (0.56, 0.63, 0.68), (10, 10, 10), 0.002, 0.28)
    steel.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value = 0.82
    aluminium = material("Kitchen foil", (0.64, 0.69, 0.73), (3, 5, 5), 0.075, 0.29)
    aluminium.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value = 0.88
    card = material("Kraft card", (0.62, 0.39, 0.17), (18, 19, 16), 0.016)
    sheet = material("White paper", (0.91, 0.9, 0.84), (18, 20, 16), 0.002)
    graphite = material("Pencil divider", (0.29, 0.32, 0.31), (22, 24, 16), 0.001)
    teal = material("Teal crayon", (0.03, 0.36, 0.33), (22, 24, 16), 0.001)
    plastic = material("Orange magnet case", (0.94, 0.23, 0.045), (7, 7, 8), 0.003, 0.29)
    table = material("Teal wood", (0.09, 0.36, 0.39), (0.38, 6, 6), 0.021)

    paper = box(
        "A4 sorting sheet", (0, 3.2, sheet_thickness / 2), (sheet_width, sheet_depth, sheet_thickness), sheet, 0
    )
    box("Pencil divider", (0, 3.2, sheet_thickness + 0.001), (0.05, sheet_depth - 1, 0.002), graphite, 0)
    mark_height = sheet_thickness + 0.012
    _mark("Tick", [(-9.4, 3.2), (-7.9, 1.4), (-5.4, 5.4)], mark_height, teal)
    _mark("Cross", [(5.7, 5), (9.1, 1.4)], mark_height, teal)
    _mark("Cross", [(9.1, 5), (5.7, 1.4)], mark_height, teal)
    clip = _clip(length, d["clip_width"], wire, -11, -11, steel)
    foil = box(
        "Foil sample", (-3.5, -11, d["foil_thickness"] / 2), (length, width, d["foil_thickness"]), aluminium, 0.01
    )
    carton = box("Card sample", (4, -11, d["card_thickness"] / 2), (length, width, d["card_thickness"]), card, 0.02)
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=96, radius=magnet_diameter / 2, depth=d["magnet_height"], location=(11.5, -11, d["magnet_height"] / 2)
    )
    magnet = bpy.context.object
    magnet.name = "Cased fridge magnet"
    magnet.data.materials.append(plastic)
    bevel = magnet.modifiers.new("Rounded case", "BEVEL")
    bevel.width = 0.22
    bevel.segments = 8
    for polygon in magnet.data.polygons:
        polygon.use_smooth = len(polygon.vertices) == 4

    parts = [
        (clip, (length, d["clip_width"], wire)),
        (foil, (length, width, d["foil_thickness"])),
        (carton, (length, width, d["card_thickness"])),
        (magnet, (magnet_diameter, magnet_diameter, d["magnet_height"])),
    ]
    _check_layout(paper, parts, d)
    box("Table", (0, 0, -1), (100, 100, 2), table, 0.04)
    light((-16, -16, 22), (0, 0, 0), 2550, 19)
    light((15, 9, 15), (0, 0, 0), 1400, 14)
