"""Lay out a tempera chart, a flat brush and a mixing lid.

Purpose: Check the footprint of every sample against the paper used in the activity and show a finished chart.
Scope: Read centimetres from out/geometry.json in the isolated lab copy. The colours illustrate one possible
    sequence. No optical model predicts how particular paints mix or how much paint the brush takes up.
Usage: Run make model colour-mixing or make render colour-mixing from the repository root.
Outputs: Add three painted squares with cumulative drop counts, a brush and the last mixture to the studio.
Failure: Raise ValueError before saving if a sample misses the sheet, overlaps its neighbour or the paint
    does not fit the mixing lid. Blender and input failures propagate to the build.
Used by: The shared studio for standalone, chapter and book illustrations.
"""

from math import cos, isclose, pi, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _bounds(obj):
    """Measure finished mesh limits along the three world axes."""
    final = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    corners = [final.matrix_world @ Vector(v) for v in final.bound_box]
    return [(min(axis), max(axis)) for axis in zip(*corners)]


def _chart(d, colours):
    """Check that the three equal samples sit separately on one card."""
    w, h, t = d["card_width"], d["card_height"], d["card_thickness"]
    white = material("Watercolour paper", (0.95, 0.94, 0.91), (18, 18, 18), 0.01)
    pencil = material("Graphite", (0.046, 0.045, 0.064), (9, 9, 9), 0.002)
    card = box("Chart", (0, 0, t / 2), (w, h, t), white, 0.01)
    (left, right), (front, back), (_, surface) = _bounds(card)
    side = d["square"]
    previous = left
    for drops, paint in enumerate(colours):
        x = (drops - 1) * d["spacing"]
        patch = box(f"{drops} blue drops", (x, 0.55, t + 0.006), (side, side, 0.012), paint, 0.005)
        (a, b), (c, e), (base, _) = _bounds(patch)
        if not (previous < a < b < right and front < c < e < back):
            raise ValueError(f"Sample {drops} exceeds the paper or overlaps its neighbour")
        if not all(isclose(v, side, abs_tol=1e-5) for v in (b - a, e - c)) or not isclose(base, surface, abs_tol=1e-5):
            raise ValueError(f"Sample {drops} must have equal sides and touch the paper")
        bpy.ops.object.text_add(location=(x, -1.93, t + 0.001))
        label = bpy.context.object
        label.data.body = str(drops)
        label.data.align_x = "CENTER"
        label.data.align_y = "CENTER"
        label.data.size = 1.52
        label.data.materials.append(pencil)
        (_, _), (bottom, top), _ = _bounds(label)
        if not front < bottom < top < c:
            raise ValueError("The blue drop count needs space below its sample")
        print(f"Sample {drops}: {b - a:.2f} × {e - c:.2f} cm on card, {a - previous:.2f} cm clear on left")
        previous = b


def _lid(d, paint):
    """Form a shallow rim around a solid base and check the remaining paint fits."""
    r, h, t = d["lid_diameter"] / 2, d["lid_height"], d["lid_thickness"]
    x = d["card_width"] / 2 + r + 0.8
    coral = material("Coral lid", (0.93, 0.145, 0.084), (11, 11, 11), 0.002, 0.35)
    n = 96
    # Trace the outside, lip and inside in order, then cap the two circular floors.
    angles = [2 * pi * i / n for i in range(n)]
    profile = [(r, 0), (r, h), (r - t, h), (r - t, t)]
    vertices = [(radius * cos(a), radius * sin(a), z) for radius, z in profile for a in angles]
    faces = [list(reversed(range(n))), list(range(3 * n, 4 * n))]
    for row in range(3):
        for i in range(n):
            start, end = row * n + i, row * n + (i + 1) % n
            faces.append([start, end, end + n, start + n])
    mesh = bpy.data.meshes.new("Lid section")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    lid = bpy.data.objects.new("Mixing lid", mesh)
    bpy.context.collection.objects.link(lid)
    lid.location.x = x
    mesh.materials.append(coral)
    bevel = lid.modifiers.new("Soft lip", "BEVEL")
    bevel.width, bevel.segments = 0.035, 4
    bpy.ops.mesh.primitive_uv_sphere_add(radius=d["puddle_radius"], location=(x, 0, t + 0.06))
    puddle = bpy.context.object
    puddle.name = "Last mixture"
    puddle.dimensions.z = 0.12
    puddle.data.materials.append(paint)
    (a, b), _, (base, top) = _bounds(puddle)
    (left, right), _, (_, rim) = _bounds(lid)
    if not (left + t < a < b < right - t and isclose(base, t, abs_tol=1e-5) and top < rim):
        raise ValueError("Final mixture must rest inside the lid below its rim")
    print(f"Paint pool {b - a:.2f} cm across, {rim - top:.2f} cm below rim")


def _brush(d, paint):
    """Lay the flat brush above the card, with the last mixture on the bristle tips."""
    y = d["card_height"] / 2 + 1.4
    start = -d["brush_length"] / 2
    handle = material("Lacquered wood", (0.89, 0.12, 0.05), (0.3, 10, 10), 0.01, 0.26)
    silver = material("Ferrule", (0.61, 0.69, 0.74), (2, 9, 9), 0.002, 0.25)
    silver.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value = 0.83
    hair = material("Bristles", (0.52, 0.245, 0.063), (0.5, 65, 65), 0.042)
    box("Painted tip", (start + 0.33, y, 0.35), (0.66, 1.28, 0.29), paint, 0.045)
    box("Flat bristles", (start + 1.43, y, 0.35), (1.54, 1.28, 0.29), hair, 0.025)
    box("Metal band", (start + 3.2, y, 0.35), (2, 1.32, 0.7), silver, 0.14)
    box("Handle", (2.1, y, 0.35), (d["brush_length"] - 4.2, 0.7, 0.7), handle, 0.34)


def assemble() -> None:
    """Stage a single chart for comparing cumulative additions of blue paint."""
    d = dimensions()
    colours = [
        material(name, rgb, (34, 0.8, 1), 0.019, 0.45)
        for name, rgb in [
            ("Sun yellow", (1.0, 0.635, 0.003)),
            ("Leaf green", (0.29, 0.53, 0.016)),
            ("Pine green", (0.009, 0.24, 0.084)),
        ]
    ]
    _chart(d, colours)
    _lid(d, colours[-1])
    _brush(d, colours[-1])
    table = material("Slate blue desk", (0.075, 0.17, 0.26), (0.5, 6, 6), 0.014)
    box("Desk", (0, 0, -1), (100, 100, 2), table, 0.1)
    light((-13, -9, 25), (2, 0, 0), 4500, 15)
    light((15, 5, 20), (3, 0, 0), 1600, 12)
