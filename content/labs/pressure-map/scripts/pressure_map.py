"""Build the printed pressure maps with a folded paper triangle on each.

Purpose: Check that one folded square hides the two inner numbers and reveals them one at a time.
Scope: Map sizes and folds are modelled in centimetres. The numbers are illustrative surface pressures in
    hectopascals. Each printed map has three nested isobars showing pressure increasing or decreasing inward.
Usage: Run make model pressure-map or make render pressure-map from the repository root.
Outputs: Add the page, ink, three folded triangles and a table to the shared studio. Report cover and clearance.
Failure: Stop preparation before saving the model if the contours fail to nest, a triangle leaves an inner number
    visible, hides the number just revealed, or touches the triangle on the next map.
Used by: Standalone builds and the rendered chapter and book editions.
"""

from math import cos, pi, sin, sqrt

import bpy
from studio import box, dimensions, light, material


def _contour(cx, z, rx, ry, ink):
    """Trace one closed ellipse as a thin line of ink."""
    curve = bpy.data.curves.new("Isobar", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = 0.028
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
    font.offset = 0.012
    font.align_x = "CENTER"
    font.align_y = "CENTER"
    obj = bpy.data.objects.new(f"Reading {text}", font)
    bpy.context.collection.objects.link(obj)
    obj.location = x, y, z
    obj.data.materials.append(ink)


def _triangle(side, thickness, paper, fold):
    """Build the folded square as a two-ply paper triangle."""
    half_base = side / sqrt(2)
    vertices = [(0, 0, 0), (-half_base, -half_base, 0), (half_base, -half_base, 0)]
    mesh = bpy.data.meshes.new("Diagonal paper fold")
    mesh.from_pydata(vertices, [], [(0, 1, 2)])
    mesh.update()
    pointer = bpy.data.objects.new("Folded triangle", mesh)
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


def _hides(tip, depth, y, half) -> bool:
    """Tell whether a triangle with its tip at the given height covers a whole number."""
    return tip - (y + half[1]) >= half[0] and tip - depth <= y - half[1]


def _check(d, depth) -> None:
    """Follow the triangle from the outer number to the inner one."""
    outer, middle, inner = d["radii"]
    for axis, half_map in enumerate((d["map_width"] / 2, d["map_depth"] / 2)):
        if not 0 < inner[axis] < middle[axis] < outer[axis] < half_map:
            raise ValueError("Isobars must nest on the printed map")
    half = d["number_half"]
    heights = [ring[1] for ring in d["radii"]]
    tips = [y - half[1] - d["tip_below_number"] for y in heights]
    for index, tip in enumerate(tips):
        if not all(_hides(tip, depth, y, half) for y in heights[index + 1 :]):
            raise ValueError("The triangle must hide every number nearer to the centre")
        if tip - depth < -d["map_depth"] / 2:
            raise ValueError("The triangle must stay on the map")
    gap = d["map_width"] + d["map_gap"] - 2 * depth
    if gap <= 0:
        raise ValueError("Triangles on neighbouring maps must not touch")
    print(
        f"Triangle {2 * depth:.2f} x {depth:.2f} cm hides both inner numbers with "
        f"{heights[2] - half[1] - tips[0] + depth:.2f} cm to spare at the fold, {gap:.2f} cm between triangles"
    )


def assemble() -> None:
    """Lay the page on a table and cover the two inner numbers of every map."""
    d = dimensions()
    width, depth = d["map_width"], d["map_depth"]
    pitch, z = width + d["map_gap"], d["paper_thickness"]
    white = material("White paper", (0.95, 0.95, 0.92), (14, 14, 24), 0.007)
    paper = material("Sage paper", (0.62, 0.82, 0.71), (14, 14, 24), 0.007)
    ink = material("Marine ink", (0.01, 0.04, 0.06), (18, 18, 24), 0.002)
    amber = material("Orange paper", (0.90, 0.36, 0.04), (18, 12, 24), 0.004)
    fold = material("Paper crease", (0.64, 0.28, 0.07), (12, 12, 18), 0.002)
    desk = material("Pale wooden table", (0.40, 0.25, 0.15), (5, 6, 8), 0.009)
    half_base = d["pointer_side"] / sqrt(2)
    _check(d, half_base)
    box("Table", (0, 0, -1), (80, 60, 2), desk, 0.2)
    page = d["page"]
    box("Template page", (0, depth / 2 + 0.6 - page[1] / 2, z / 2), (page[0], page[1], z), white, 0.01)
    outer = d["radii"][0]
    tip = outer[1] - d["number_half"][1] - d["tip_below_number"]
    for cx, letter, readings in zip((-pitch, 0, pitch), "ABC", d["pressures"], strict=True):
        box(f"Map border {letter}", (cx, 0, z + 0.002), (width, depth, 0.004), ink, 0)
        box(f"Map {letter}", (cx, 0, z + 0.004), (width - 0.08, depth - 0.08, 0.006), paper, 0)
        top = z + 0.007
        _label(letter, cx - 2.75, outer[1], top + 0.016, 0.76, ink)
        for (rx, ry), reading in zip(d["radii"], readings, strict=True):
            _contour(cx, top + 0.004, rx, ry, ink)
            box("Clear space under number", (cx, ry, top + 0.018), (1.95, 0.60, 0.006), paper, 0)
            _label(reading, cx, ry, top + 0.024, d["number_size"], ink)
        cover, _ = _triangle(d["pointer_side"], d["pointer_thickness"], amber, fold)
        cover.location = (cx, tip, top + 0.03)
    light((-26, -6, 24), (0, 0, 0), 13000, 12)
    light((28, -10, 24), (0, 0, 0), 6500, 14)
