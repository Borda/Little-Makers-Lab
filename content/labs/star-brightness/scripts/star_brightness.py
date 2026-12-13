"""Frame a downward torch and check all four lens heights over a sheet of paper.

Purpose: Check the distance from the lens to the paper and the space for a ruler outside the light.
Scope: Read centimetres from out/geometry.json and illustrate a fixed beam angle. This ideal cone
    checks placement only. Its edge and brightness are not measurements of a household torch.
Usage: Run make model star-brightness or make render star-brightness at the repository root.
Outputs: Populate the studio scene and print lens heights, cone widths and clearances for each trial.
Failure: Raise ValueError before export if the measuring scale, sheet or beam no longer fits.
Used by: tools/studio.py in an isolated copy of the lab prepared by tools/build.py.
"""

from math import isclose, radians, tan

import bpy
from studio import box, dimensions, light, material


def _torch(d, ink):
    """Keep the lens at the local origin so the complete torch moves with it."""
    teal = material("Teal aluminium", (0.008, 0.46, 0.53), (15, 15, 15), 0.01, 0.25)
    amber = material("Amber switch", (1, 0.28, 0.01), (9, 9, 9), 0.01)
    glass = material("Lens", (1, 0.93, 0.64), (1, 1, 1), 0)
    radius, length = d["torch_radius"], d["torch_length"]
    bpy.ops.object.empty_add()
    torch = bpy.context.object
    torch.name = "Handheld torch"

    def cylinder(name, bottom, height, size, finish):
        """Stack short cylinders along the torch axis from the lens upwards."""
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=64, radius=size, depth=height, location=(0, 0, bottom + height / 2)
        )
        part = bpy.context.object
        part.name = name
        part.parent = torch
        part.data.materials.append(finish)
        bevel = part.modifiers.new("Soft rim", "BEVEL")
        bevel.width = min(0.08, height / 4)
        bevel.segments = 3
        return part

    lens = cylinder("Lens", 0, 0.08, radius * 0.85, glass)
    cylinder("Head", 0.08, 2.3, radius, teal)
    cylinder("Bumper", 0.08, 0.49, radius + 0.08, ink)
    cylinder("Amber stripe", 2.1, 0.18, radius + 0.025, amber)
    cylinder("Handle", 2.38, length - 3.08, 0.78 * radius, teal)
    cylinder("Cap", length - 0.7, 0.7, 0.83 * radius, ink)
    for index in range(7):
        cylinder("Grip", 5.4 + index * 0.49, 0.34, 0.83 * radius, ink)
    switch = box("Switch", (0, -0.78 * radius, 3.8), (1.05, 0.38, 1.45), amber, 0.18)
    switch.parent = torch
    bpy.ops.object.light_add(type="SPOT", location=(0, 0, -0.005))
    lamp = bpy.context.object
    lamp.parent = torch
    lamp.data.energy = 3500
    lamp.data.color = (1, 0.71, 0.32)
    lamp.data.shadow_soft_size = 0.12
    lamp.data.spot_size = radians(d["beam_degrees"])
    lamp.data.spot_blend = 0.67
    return torch, lens, lamp


def _bounds(obj):
    """Measure world extents of the finished mesh, including rounded edges."""
    mesh = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    points = [mesh.matrix_world @ vertex.co for vertex in mesh.data.vertices]
    return [(min(axis), max(axis)) for axis in zip(*points, strict=True)]


def assemble() -> None:
    """Check all heights, leaving the middle trial in the studio."""
    d = dimensions()
    ink = material("Midnight blue", (0.006, 0.027, 0.066), (16, 16, 16), 0.02)
    white = material("Matt paper", (0.88, 0.88, 0.89), (12, 12, 12), 0.004)
    maple = material("Maple", (0.97, 0.58, 0.13), (11, 8, 0.3), 0.013)
    desk = material("Blue desk", (0.045, 0.16, 0.29), (0.25, 8, 9), 0.02)
    thickness = d["paper"][2]
    box("Table", (0, 0, -1 - thickness), (200, 200, 2), desk, 0)
    sheet = box("A4 paper", (0, 0, -thickness / 2), tuple(d["paper"]), white, 0)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.16, depth=0.004, location=(0, 0, 0.002))
    bpy.context.object.data.materials.append(ink)
    x, w, h = d["ruler_offset"], d["ruler_width"], d["ruler_height"]
    ruler = box("Ruler", (x, 0, h / 2), (w, 0.28, h), maple, 0.04)
    for half_cm in range(1, h * 2):
        width = 1.7 if half_cm % 10 == 0 else (0.94 if half_cm % 2 == 0 else 0.55)
        box("Graduation", (x - w / 2 + width / 2, -0.14, half_cm / 2), (width, 0.02, 0.07), ink, 0)
    torch, lens, lamp = _torch(d, ink)
    bpy.context.view_layer.update()
    (left, right), (near, far), (_, top) = _bounds(sheet)
    (inner, outer), _, (zero, end) = _bounds(ruler)
    if not (isclose(zero, top, abs_tol=1e-5) and 0 < inner < outer <= right and end - zero >= 15):
        raise ValueError("Stand the ruler on the paper with zero at the surface and room for the highest trial")
    if d["heights"] != [5, 10, 15] or d["extra_height"] != 12:
        raise ValueError("Check heights against the card and the extra challenge")
    low, middle, high = d["heights"]
    for height in (low, high, d["extra_height"], middle):
        torch.location.z = height
        bpy.context.view_layer.update()
        (xmin, xmax), (ymin, ymax), (front, _) = _bounds(lens)
        gap = front - top
        if not (isclose(gap, height, abs_tol=1e-5) and abs(xmin + xmax) < 1e-5 and abs(ymin + ymax) < 1e-5):
            raise ValueError("Centre the lens over the dot at the marked height")
        # Use the outer cone for clearance. Its soft edge may be hard to locate by eye.
        radius = gap * tan(lamp.data.spot_size / 2)
        margin = min(-left, right, -near, far, inner) - radius
        if radius <= 0 or margin <= 0:
            raise ValueError("The light must fit on the page and miss the ruler")
        print(f"Lens {gap:.2f} cm, cone width {2 * radius:.2f} cm, minimum clearance {margin:.2f} cm")
    light((-20, -22, 38), (0, 0, 10), 1500, 18)
    light((10, 18, 30), (0, 0, 14), 1250, 12)
