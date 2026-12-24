"""Lay out a tempera chart, a brush, a mixing lid, a pot of blue paint and a dropper.

Purpose: Check the footprint of every sample against the paper used in the activity and show the station
    before the first blue drop, so the picture does not give the result away.
Scope: Read centimetres from out/geometry.json in the isolated lab copy. The fit check covers all three samples,
    painted or empty. No optical model predicts how paints mix or how much paint the brush takes up.
Usage: Run make model colour-mixing or make render colour-mixing from the repository root.
Outputs: Add one yellow and two empty squares with drop counts, a brush, yellow paint in the lid, blue paint and a dropper.
Failure: Raise ValueError before saving if a sample misses the sheet, overlaps its neighbour or the paint
    does not fit the mixing lid. Blender and input failures propagate to the build.
Used by: The shared studio for standalone, chapter and book illustrations.
"""

from math import cos, isclose, pi, sin

import bpy
from geometry import evaluated_box_bounds
from liquids import clear_wall
from studio import box, dimensions, light, material


def _chart(d, paints):
    """Check that the three equal samples sit separately on one card."""
    w, h, t = d["card_width"], d["card_height"], d["card_thickness"]
    white = material("Watercolour paper", (0.95, 0.94, 0.91), (18, 18, 18), 0.01)
    pencil = material("Graphite", (0.046, 0.045, 0.064), (9, 9, 9), 0.002)
    card = box("Chart", (0, 0, t / 2), (w, h, t), white, 0.01)
    (left, right), (front, back), (_, surface) = evaluated_box_bounds(card)
    side = d["square"]
    previous = left
    for drops, paint in enumerate(paints):
        x = (drops - 1) * d["spacing"]
        patch = box(f"{drops} blue drops", (x, 0.5, t + 0.006), (side, side, 0.012), paint or white, 0.005)
        (a, b), (c, e), (base, _) = evaluated_box_bounds(patch)
        if not (previous < a < b < right and front < c < e < back):
            raise ValueError(f"Sample {drops} exceeds the paper or overlaps its neighbour")
        if not all(isclose(v, side, abs_tol=1e-5) for v in (b - a, e - c)) or not isclose(base, surface, abs_tol=1e-5):
            raise ValueError(f"Sample {drops} must have equal sides and touch the paper")
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            size = (0.05, side + 0.05, 0.004) if dx else (side + 0.05, 0.05, 0.004)
            box("Pencil line", (x + dx * side / 2, 0.5 + dy * side / 2, t + 0.014), size, pencil, 0)
        bpy.ops.object.text_add(location=(x, -1.93, t + 0.001))
        label = bpy.context.object
        label.data.body = str(drops)
        label.data.align_x = "CENTER"
        label.data.align_y = "CENTER"
        label.data.size = 1.52
        label.data.materials.append(pencil)
        (_, _), (bottom, top), _ = evaluated_box_bounds(label)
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
    puddle.name = "Yellow paint"
    puddle.dimensions.z = 0.12
    puddle.data.materials.append(paint)
    (a, b), _, (base, top) = evaluated_box_bounds(puddle)
    (left, right), _, (_, rim) = evaluated_box_bounds(lid)
    if not (left + t < a < b < right - t and isclose(base, t, abs_tol=1e-5) and top < rim):
        raise ValueError("Yellow paint must rest inside the lid below its rim")
    print(f"Paint pool {b - a:.2f} cm across, {rim - top:.2f} cm below rim")


def _brush(d, paint):
    """Lay the brush above the card with yellow paint on the bristle tips."""
    y = d["card_height"] / 2 + 1.4
    start = -d["brush_length"] / 2
    handle = material("Lacquered wood", (0.89, 0.12, 0.05), (0.3, 10, 10), 0.01, 0.26)
    silver = material("Ferrule", (0.61, 0.69, 0.74), (2, 9, 9), 0.002, 0.25)
    silver.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value = 0.83
    hair = material("Brush hair", (0.52, 0.245, 0.063), (0.5, 65, 65), 0.042)
    box("Painted tip", (start + 0.33, y, 0.35), (0.66, 1.28, 0.29), paint, 0.045)
    box("Flat bristles", (start + 1.43, y, 0.35), (1.54, 1.28, 0.29), hair, 0.025)
    box("Metal band", (start + 3.2, y, 0.35), (2, 1.32, 0.7), silver, 0.14)
    box("Handle", (2.1, y, 0.35), (d["brush_length"] - 4.2, 0.7, 0.7), handle, 0.34)


def _round(name, radius, height, centre, surface, *, top=None, lying=False):
    """Add an upright or lying round part, optionally tapered."""
    turn = (0, pi / 2, 0) if lying else (0, 0, 0)
    bpy.ops.mesh.primitive_cone_add(
        vertices=64,
        radius1=radius,
        radius2=radius if top is None else top,
        depth=height,
        location=centre,
        rotation=turn,
    )
    part = bpy.context.object
    part.name = name
    part.data.materials.append(surface)
    bpy.ops.object.shade_smooth_by_angle()
    return part


def _blue(d):
    """Stand an open pot of blue paint behind the lid and lay its dropper in front of the card."""
    blue = material("Blue paint", (0.025, 0.2, 0.68), (34, 0.8, 1), 0.01, 0.35, finish="plastic")
    white = material("White plastic pot", (0.82, 0.86, 0.88), (4, 4, 4), 0.002)
    r, h = d["pot_diameter"] / 2, d["pot_height"]
    x, y = d["card_width"] / 2 + d["lid_diameter"] / 2 + 0.8, d["lid_diameter"] / 2 + r + 0.6
    _round("Pot", r, h, (x, y, h / 2), white)
    _round("Pot rim", r + 0.08, 0.16, (x, y, h - 0.08), white)
    _round("Blue paint", r - 0.2, 0.04, (x, y, h + 0.01), blue)
    red = material("Red rubber", (0.72, 0.05, 0.035), (4, 4, 4), 0.002)
    clear = material("Clear plastic", (0.9, 0.95, 1), (1, 1, 1), 0)
    clear_wall(clear)
    length, low = d["dropper_length"], 0.55
    y = -d["card_height"] / 2 - 1.5
    if not y + 0.8 < -d["card_height"] / 2:
        raise ValueError("The dropper must lie clear of the card")
    start = -length / 2
    _round("Tip", 0.12, 1.4, (start + 0.7, y, low), clear, top=0.33, lying=True)
    _round("Tube", 0.33, 3.2, (start + 3, y, low), clear, lying=True)
    _round("Collar", 0.55, 0.35, (start + 4.75, y, low), red, lying=True)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=1, location=(start + 6.4, y, low))
    bulb = bpy.context.object
    bulb.name = "Rubber bulb"
    bulb.dimensions = (3.2, 1.1, 1.1)
    bulb.data.materials.append(red)
    bpy.ops.object.shade_smooth()
    print(f"Dropper {length:.1f} cm long, lying {-d['card_height'] / 2 - y - 0.55:.2f} cm in front of the card")


def assemble() -> None:
    """Stage the chart before the first blue drop, with only square 0 painted."""
    d = dimensions()
    yellow = material("Yellow paint", (1.0, 0.5, 0.012), (34, 0.8, 1), 0.019, 0.45)
    _chart(d, (yellow, None, None))
    _lid(d, yellow)
    _brush(d, yellow)
    _blue(d)
    table = material("Pale teal table", (0.32, 0.55, 0.53), (0.5, 6, 6), 0.014)
    box("Table", (0, 0, -1), (100, 100, 2), table, 0.1)
    light((-13, -9, 25), (2, 0, 0), 4500, 15)
    light((15, 5, 20), (3, 0, 0), 1600, 12)
