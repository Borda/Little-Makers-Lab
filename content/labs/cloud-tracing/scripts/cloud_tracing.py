"""Model the first cloud outline traced on a clear sheet against a closed window.

Purpose: Show how to keep a roof peak as a fixed reference for successive observations.
Scope: Read centimetres from the isolated lab's out/geometry.json. The view outdoors is a miniature
    backdrop. The cloud position and shape are illustrative, chosen for legibility.
Usage: Run make model cloud-tracing or make render cloud-tracing at the repository root.
Outputs: Add the pane, frame, clear sheet, tape, marker strokes and outdoor scenery to the Blender scene.
Failure: Reject a loose sheet, insufficient tape overlap, or marks that miss the usable drawing area.
    Geometry and Blender errors propagate before the shared studio saves the model.
Used by: tools/studio.py for the cloud tracker card and chapter illustrations.
"""

from math import atan, isclose, pi

import bpy
from geometry import mesh_bounds
from studio import box, dimensions, light, material

# Cloud profile in centimetres around its middle.
PROFILE = [
    (-3.4, 0),
    (-2.2, 1.3),
    (-1.9, 1.25),
    (0, 2.7),
    (1.8, 1.4),
    (2.1, 1.45),
    (3.4, 0.15),
    (2.8, -0.8),
    (0, -1.1),
    (-2.8, -0.8),
]


def _check_fit(pane, film, strips, marks):
    """Check tape contact on both sides of each edge and the clear drawing area between strips."""
    (left, right), (glass, _), (bottom, top) = mesh_bounds(pane)
    (a, b), (front, back), (low, high) = mesh_bounds(film)
    if not (left < a < b < right and bottom < low < high < top and isclose(back, glass, abs_tol=1e-5)):
        raise ValueError("The sheet must lie flat against the inside of the window")
    if not (isclose(b - a, 29.7, abs_tol=1e-5) and isclose(high - low, 21, abs_tol=1e-5)):
        raise ValueError("Use A4 in landscape orientation")
    margins = []
    strokes = {mark.name: mesh_bounds(mark) for mark in marks}
    for strip in strips:
        (x0, x1), (y0, y1), (z0, z1) = mesh_bounds(strip)
        inside = min(x1, b) - max(x0, a)
        outside = x1 - x0 - inside
        if not (left < x0 < x1 < right and low < z0 < z1 < high and min(inside, outside) > 0):
            raise ValueError("Each tape strip must span the film edge without reaching the frame")
        if not (isclose(y0, front - 0.015, abs_tol=1e-5) and isclose(y1, glass, abs_tol=1e-5)):
            raise ValueError("Tape must touch both the film and the glass")
        margins.append(min(inside, outside))
        for name, ((u, v), (_, ink), (s, t)) in strokes.items():
            if not (a < u < v < b and low < s < t < high and isclose(ink, front, abs_tol=1e-5)):
                raise ValueError(f"{name} must sit on the sheet")
            if u < x1 and v > x0 and s < z1 and t > z0:
                raise ValueError(f"Tape obscures {name}")
    print(f"Clear sheet {b - a:g} x {high - low:g} cm, {len(strips)} strips with {min(margins):g} cm minimum overlap")
    print(f"On the film: {len(marks)} marks (roof peak, cloud outline and its 0), clear of the tape")


def _outdoors():
    """Place a tiled gable behind the glass with its apex under the alignment mark."""
    blue = material("Sky", (0.17, 0.57, 0.93), (0.04, 0.04, 0.04), 0)
    box("Sky", (0, 15, 0), (90, 1, 60), blue, 0)
    wall = material("Warm plaster", (0.96, 0.82, 0.53), (8, 8, 8), 0.04)
    mesh = bpy.data.meshes.new("Gable")
    mesh.from_pydata([(-12, 6, -18), (12, 6, -18), (12, 6, -11), (0, 6, -4.4), (-12, 6, -11)], [], [(0, 1, 2, 3, 4)])
    house = bpy.data.objects.new("House", mesh)
    bpy.context.collection.objects.link(house)
    mesh.materials.append(wall)
    clay = material("Terracotta", (0.75, 0.13, 0.045), (3, 2, 1), 0.04)
    for side in (-1, 1):
        roof = box("Roof", (side * 6.5, 6, -7.975), (14.84, 2, 0.87), clay, 0.08)
        roof.rotation_euler.y = side * atan(0.55)
    trim = material("Painted wood", (0.025, 0.15, 0.19), (1, 2, 4), 0.02)
    box("Attic window", (0, 5.8, -10.7), (4.8, 0.3, 4.3), trim, 0.08)
    for x in (-1.05, 1.05):
        box("Skylight reflection", (x, 5.6, -10.7), (1.84, 0.1, 3.55), blue, 0.02)


def _trace(cloud, front):
    """Draw the roof mark and the first outline on the film, with the real cloud behind the outline."""
    ink = material("Navy marker", (0.004, 0.012, 0.075), (1, 1, 1), 0)
    x, z, scale = cloud
    marks = []

    def stroke(name, points, closed):
        """Use rounded pen strokes for the cloud and straight lines for the peak."""
        curve = bpy.data.curves.new(name, "CURVE")
        curve.dimensions = "3D"
        curve.bevel_depth = 0.13
        curve.bevel_resolution = 2
        _spline(curve, [(u, front - curve.bevel_depth, v) for u, v in points], closed)
        marks.append(_mesh(name, curve, ink))

    stroke("Roof peak", [(-2, -4.8), (0, -3.7), (2, -4.8)], False)
    stroke("Outline 0", [(x + u * scale, z + v * scale) for u, v in PROFILE], True)
    bpy.ops.object.text_add(location=(x, front - 0.01, z - 2.1 * scale - 1.4), rotation=(pi / 2, 0, 0))
    label = bpy.context.object
    label.data.body = "0"
    label.data.align_x = "CENTER"
    label.data.size = 3.4
    label.data.extrude = 0.01
    label.data.materials.append(ink)
    bpy.ops.object.convert(target="MESH")
    label.select_set(False)
    marks.append(label)

    # The camera stands 100 cm away, so a cloud 7 cm behind the glass is drawn 7% larger to fill the outline.
    fill = bpy.data.curves.new("Cloud", "CURVE")
    fill.dimensions = "2D"
    fill.fill_mode = "BOTH"
    _spline(fill, [(1.07 * (x + u * scale), 1.07 * (z + v * scale), 0) for u, v in PROFILE], True)
    white = material("Cloud white", (1, 1, 1), (1, 1, 1), 0)
    real = _mesh("Cloud", fill, white)
    real.location.y = 7
    real.rotation_euler.x = pi / 2
    return marks


def _spline(curve, points, closed):
    """Add one Bezier spline through the points, smooth when closed."""
    spline = curve.splines.new("BEZIER")
    spline.bezier_points.add(len(points) - 1)
    for point, position in zip(spline.bezier_points, points, strict=True):
        point.co = position
        point.handle_left_type = point.handle_right_type = "AUTO" if closed else "VECTOR"
    spline.use_cyclic_u = closed


def _mesh(name, curve, surface):
    """Turn a curve into a mesh object with one material."""
    obj = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(obj)
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    bpy.ops.object.convert(target="MESH")
    obj.select_set(False)
    obj.data.materials.append(surface)
    return obj


def assemble() -> None:
    """Tape down four corners and verify the first tracing before rendering."""
    d = dimensions()
    width, thickness, height = d["pane"]
    length, gauge, _ = d["film"]
    _outdoors()
    wood = material("White oak", (0.86, 0.81, 0.68), (7, 7, 0.14), 0.02)
    for side in (-1, 1):
        box("Window jamb", (side * (width / 2 + 2), 0, 0), (4, 4, height + 10), wood, 0.13)
        box("Window rail", (0, 0, side * (height / 2 + 2)), (width, 4, 4), wood, 0.13)
    glass = material("Glass", (0.7, 0.9, 1), (1, 1, 1), 0, 0.16)
    clear = material("Clear film", (0.78, 0.93, 1), (1, 1, 1), 0, 0.28)
    glass.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = 0.04
    clear.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = 0.18
    pane = box("Closed pane", (0, thickness / 2, 0), d["pane"], glass, 0)
    film = box("Clear A4", (0, -gauge / 2, 0), d["film"], clear, 0)
    gold = material("Yellow masking tape", (1, 0.53, 0.012), (4, 8, 7), 0.015)
    strips = []
    for side in (-1, 1):
        edge = side * length / 2
        half = side * d["tape_length"] / 2
        # The strip steps down from the film onto the exposed pane.
        path = [(edge - half, -gauge), (edge, -gauge), (edge + side * gauge, 0), (edge + half, 0)]
        for z in (-d["tape_height"], d["tape_height"]):
            mesh = bpy.data.meshes.new("Tape")
            vertices = [(x, y, z + dz * d["tape_width"] / 2) for x, y in path for dz in (-1, 1)]
            mesh.from_pydata(vertices, [], [(i, i + 2, i + 3, i + 1) for i in (0, 2, 4)])
            strip = bpy.data.objects.new("Tape", mesh)
            bpy.context.collection.objects.link(strip)
            mesh.materials.append(gold)
            # Add material on the room side only so the adhesive face stays in contact.
            layer = strip.modifiers.new("Tape thickness", "SOLIDIFY")
            layer.thickness = 0.015
            layer.offset = side
            strips.append(strip)
    marks = _trace(d["cloud"], -gauge)
    _check_fit(pane, film, strips, marks)
    light((-20, -32, 25), (0, 0, 0), 18000, 25)
    light((17, -23, 3), (0, 0, 0), 7800, 16)
