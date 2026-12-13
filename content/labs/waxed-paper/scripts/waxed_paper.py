"""Arrange six drop positions on one half-coloured sheet of absorbent paper.

Purpose: Check the paired test sites and illustrate their placement for the family.
Scope: Read centimetre dimensions from out/geometry.json in Blender. Both columns show the same starting
    drop shape so that the reader can predict the outcome. The coating is idealised as a thin continuous
    layer. Neither spreading nor absorption is simulated.
Usage: Run make model waxed-paper or make render waxed-paper from the project root.
Outputs: Add the paper, coating, drops, crayon, table and lighting to the shared studio scene.
Failure: Raise ValueError for unsupported drops, overlap or incorrect placement before the scene is saved.
Used by: tools/studio.py during local model checks and preparation of illustrated print editions.
"""

from math import isclose, pi

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _crayon(d):
    """Lay the crayon beside the paper with a paper sleeve and two narrow bands."""
    length, radius = d["crayon_length"], d["crayon_radius"]
    wax = material("Orange wax", (1, 0.21, 0.01), (14, 14, 14), 0.003, 0.34)
    sleeve = material("Apricot label", (1, 0.55, 0.08), (20, 20, 20), 0.004)
    stripe = material("Ink", (0.17, 0.04, 0.015), (15, 15, 15), 0.001)
    x = d["width"] / 2 + 1.45
    tip = length * 0.14
    for name, y, depth, r1, r2, finish in (
        ("Stick", tip / 2, length - tip, radius, radius, wax),
        ("Point", (tip - length) / 2, tip, radius, 0.08, wax),
        ("Wrapper", 0.35, length * 0.68, radius + 0.01, radius + 0.01, sleeve),
        ("Front band", 0.35 - length * 0.29, 0.14, radius + 0.012, radius + 0.012, stripe),
        ("Back band", 0.35 + length * 0.29, 0.14, radius + 0.012, radius + 0.012, stripe),
    ):
        bpy.ops.mesh.primitive_cone_add(
            vertices=64, radius1=r1, radius2=r2, depth=depth, location=(x, y, radius + 0.012), rotation=(pi / 2, 0, 0)
        )
        obj = bpy.context.object
        obj.name = name
        obj.data.materials.append(finish)


def _bounds(obj):
    """Measure finished mesh limits in the tabletop coordinate system."""
    mesh = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    corners = [mesh.matrix_world @ Vector(v) for v in mesh.bound_box]
    return [(min(axis), max(axis)) for axis in zip(*corners)]


def _check_fit(d, paper, coating, drops):
    """Require a coated right half and three separate pairs with matching contact positions."""

    def check(label, actual, expected):
        """Allow for Blender's single-precision mesh coordinates."""
        if not isclose(actual, expected, abs_tol=0.00001):
            raise ValueError(f"{label}: measured {actual:g} cm, expected {expected:g} cm")

    (left, right), (front, back), (base, top) = _bounds(paper)
    (start, end), (near, far), (bottom, wax_top) = _bounds(coating)
    check("Sheet width", right - left, d["width"])
    check("Sheet depth", back - front, d["depth"])
    check("Table contact", base, 0)
    check("Wax contact", bottom, top)
    check("Wax thickness", wax_top - top, d["wax"])
    check("Wax boundary", start, (left + right) / 2)
    check("Right edge", end, right)
    check("Front edge", near, front)
    check("Back edge", far, back)
    if len(drops) != 6 or d["row_spacing"] <= 2 * d["drop_radius"]:
        raise ValueError("Provide three separate rows of paired drops")
    for index, drop in enumerate(drops):
        lo, hi, surface = (left, start, top) if index % 2 == 0 else (start, end, wax_top)
        (x0, x1), (y0, y1), (z0, z1) = _bounds(drop)
        if not lo < x0 < x1 < hi or not front < y0 < y1 < back:
            raise ValueError(f"{drop.name} falls outside its test area")
        check("Drop contact", z0, surface)
        check("Drop height", z1 - z0, d["drop_height"])
        check("Drop width", x1 - x0, 2 * d["drop_radius"])
        check("Drop depth", y1 - y0, 2 * d["drop_radius"])
        check("Column centre", (x0 + x1) / 2, (lo + hi) / 2)
        check("Row centre", (y0 + y1) / 2, (1 - index // 2) * d["row_spacing"])
    print(f"Six drops in contact, {right - start:g} cm per half, {d['row_spacing']:g} cm between rows.")


def assemble() -> None:
    """Show both test surfaces with identical illustrative beads before observation."""
    d = dimensions()
    width, depth, paper, wax = d["width"], d["depth"], d["paper"], d["wax"]
    fibre = material("Drawing paper", (0.94, 0.91, 0.84), (21, 21, 21), 0.016)
    colour = material("Crayon strokes", (1.0, 0.36, 0.018), (10, 0.65, 8), 0.012, 0.47)
    sheet = box("Sheet", (0, 0, paper / 2), (width, depth, paper), fibre, 0)
    coating = box("Wax", (width / 4, 0, paper + wax / 2), (width / 2, depth, wax), colour, 0)
    water = material("Water", (0.09, 0.58, 0.98), (1, 1, 1), 0, 0.06)
    shader = water.node_tree.nodes["Principled BSDF"]
    shader.inputs["IOR"].default_value = 1.333
    shader.inputs["Transmission Weight"].default_value = 0.6
    drops = []
    for row in (1, 0, -1):
        for x, z in ((-width / 4, paper), (width / 4, paper + wax)):
            bpy.ops.mesh.primitive_uv_sphere_add(radius=d["drop_radius"], location=(x, row * d["row_spacing"], z))
            drop = bpy.context.object
            drop.name = "Water bead"
            # Flatten the underside so the entire footprint rests on the local surface.
            for vertex in drop.data.vertices:
                vertex.co.z = max(0, vertex.co.z) * d["drop_height"] / d["drop_radius"]
            drop.data.materials.append(water)
            bpy.ops.object.shade_smooth()
            drops.append(drop)
    _check_fit(d, sheet, coating, drops)
    _crayon(d)
    desk = material("Blue tabletop", (0.026, 0.16, 0.24), (0.3, 5, 6), 0.02)
    box("Table", (0, 0, -1), (100, 100, 2), desk, 0)
    light((-8, 8, 17), Vector((0, 0, 0)), 3800, 9)
    light((10, -12, 16), Vector((0, 0, 0)), 1500, 12)
