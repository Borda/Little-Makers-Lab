"""Build printed pressure maps and their folded paper pointer.

Purpose: Check the arrangement of the three practice charts and the flat placement of the pointer.
Scope: Chart sizes and pointer folds are modelled in centimetres. The numbers are illustrative surface pressures in
    hectopascals. Each paper card has three nested isobars showing pressure increasing or decreasing inward.
Usage: Run make model pressure-map or make render pressure-map from the repository root.
Outputs: Add chart cards, ink, a folded pointer and a table to the shared studio. Report nesting and pointer contact.
Failure: Stop preparation before saving the model if the contours fail to nest, a pointer overlaps an adjacent card
    during the inward sequence, or the paper layers lose contact.
Used by: Standalone builds and the rendered chapter and book editions.
"""

from math import cos, isclose, pi, sin, sqrt

import bpy
from studio import box, dimensions, light, material


def _contour(cx, z, rx, ry, ink):
    """Trace one closed ellipse as a thin line of ink."""
    curve = bpy.data.curves.new("Isobar", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = 0.012
    loop = curve.splines.new("POLY")
    loop.points.add(63)
    loop.use_cyclic_u = True
    for index, point in enumerate(loop.points):
        angle = index * pi / 32
        point.co = cx + rx * cos(angle), ry * sin(angle), z, 1
    line = bpy.data.objects.new("Isobar", curve)
    bpy.context.collection.objects.link(line)
    line.data.materials.append(ink)


def _label(text, x, y, z, size, ink):
    """Print a centred numeral on the horizontal chart."""
    font = bpy.data.curves.new(f"Reading {text}", "FONT")
    font.body = str(text)
    font.size = size
    font.align_x = "CENTER"
    font.align_y = "CENTER"
    obj = bpy.data.objects.new(f"Reading {text}", font)
    bpy.context.collection.objects.link(obj)
    obj.location = x, y, z
    obj.data.materials.append(ink)


def _triangle(side, thickness, paper, fold):
    """Build the folded square as a two-ply triangular paper pointer."""
    half_base = side / sqrt(2)
    vertices = [(0, 0, 0), (-half_base, -half_base, 0), (half_base, -half_base, 0)]
    mesh = bpy.data.meshes.new("Diagonal paper fold")
    mesh.from_pydata(vertices, [], [(0, 1, 2)])
    mesh.update()
    pointer = bpy.data.objects.new("Folded pointer", mesh)
    bpy.context.collection.objects.link(pointer)
    pointer.data.materials.append(paper)
    modifier = pointer.modifiers.new("Two plies", "SOLIDIFY")
    modifier.thickness = thickness
    modifier.offset = 1
    crease = box(
        "Folded edge", (0, -half_base + 0.035, thickness / 2), (2 * half_base - 0.05, 0.07, thickness), fold, 0
    )
    crease.parent = pointer
    return pointer, half_base


def assemble() -> None:
    """Check all three map faces and place the paper pointer at the first outer line."""
    d = dimensions()
    width, depth = d["card_width"], d["card_depth"]
    pitch, z = width + d["card_gap"], d["card_thickness"]
    paper = material("Sage paper", (0.65, 0.79, 0.71), (14, 14, 24), 0.007)
    ink = material("Marine ink", (0.035, 0.10, 0.14), (18, 18, 24), 0.002)
    amber = material("Orange pointer", (0.93, 0.44, 0.12), (18, 12, 24), 0.004)
    fold = material("Pointer crease", (0.64, 0.25, 0.07), (12, 12, 18), 0.002)
    desk = material("Pale clay table", (0.57, 0.36, 0.31), (5, 6, 8), 0.009)
    box("Table", (0, 0, -1), (80, 60, 2), desk, 0.2)
    pointer, half_base = _triangle(d["pointer_side"], d["pointer_thickness"], amber, fold)
    outer, middle, inner = d["radii"]
    for axis, half_card in enumerate((width / 2, depth / 2)):
        if not 0 < inner[axis] < middle[axis] < outer[axis] < half_card:
            raise ValueError("Isobars must nest on the paper chart")
    # Keep the tip on the near half of each path, below its printed number.
    for cx, letter, readings in zip((-pitch, 0, pitch), "ABC", d["pressures"], strict=True):
        card = box(f"Chart {letter}", (cx, 0, z / 2), (width, depth, z), paper, 0.014)
        _label(letter, cx + 2.7, 3.40, z + 0.016, 0.60, ink)
        for (rx, ry), reading in zip(d["radii"], readings, strict=True):
            _contour(cx, z + 0.008, rx, ry, ink)
            box("Clear space under pressure label", (cx, ry, z + 0.023), (1.38, 0.30, 0.009), paper, 0.003)
            _label(reading, cx, ry, z + 0.035, 0.46, ink)
            pointer.location = (cx, -ry, z)
            if not isclose(pointer.location.z, card.location.z + card.dimensions.z / 2, abs_tol=0.00001):
                raise ValueError("Paper pointer must sit on the chart")
            if half_base > width / 2 or pointer.location.y - half_base < -card.dimensions.y / 2:
                raise ValueError("The folded pointer must fit within the chart boundaries")
        front_clearance = depth / 2 - outer[1] - half_base
        print(
            f"Chart {letter}: three nested rings, {width / 2 - half_base:.2f} cm side clearance "
            f"and {front_clearance:.2f} cm front clearance for folded pointer"
        )
    pointer.location = (-pitch, -outer[1], z)
    light((-12, -9, 30), (0, 0, 0), 7200, 17)
    light((10, 14, 24), (0, 0, 0), 3100, 16)
