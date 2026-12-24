"""Frame a marked milk carton beside a dotted sheet and check four lens heights over the dot.

Purpose: Check the distance from the lens to the paper and the space between the light and the carton.
Scope: Read centimetres from out/geometry.json and illustrate a fixed beam angle. The ideal light patch
    checks placement only. Its edge and brightness are not measurements of a household torch.
Usage: Run make model star-brightness or make render star-brightness at the repository root.
Outputs: Populate the studio scene and print lens heights, patch widths and clearances for each trial.
Failure: Raise ValueError before export if the carton, sheet, beam or resting torch no longer fits.
Used by: tools/studio.py in an isolated copy of the lab prepared by tools/build.py.
"""

from math import asin, isclose, pi, radians, tan

import bpy
from geometry import mesh_bounds
from studio import box, dimensions, light, material

LENS_SHARE = 0.85
RIM_END = 1.26


def _torch(d):
    """Keep the lens at the local origin so the complete torch moves with it."""
    yellow = material("Yellow plastic", (0.96, 0.53, 0.08), (15, 15, 15), 0.01, 0.1)
    teal = material("Teal plastic", (0.06, 0.48, 0.41), (15, 15, 15), 0.01, 0.1)
    red = material("Red switch", (0.8, 0.07, 0.05), (9, 9, 9), 0.01)
    glass = material("Lens", (1, 0.93, 0.64), (1, 1, 1), 0)
    radius, head, length = d["torch_radius"], d["torch_head_radius"], d["torch_length"]
    bpy.ops.object.empty_add()
    torch = bpy.context.object
    torch.name = "Handheld torch"

    def cone(name, bottom, height, low, high, finish):
        """Stack short round parts along the torch axis from the lens upwards."""
        bpy.ops.mesh.primitive_cone_add(
            vertices=64, radius1=low, radius2=high, depth=height, location=(0, 0, bottom + height / 2)
        )
        part = bpy.context.object
        part.name = name
        part.parent = torch
        part.data.materials.append(finish)
        bevel = part.modifiers.new("Soft rim", "BEVEL")
        bevel.width = min(0.12, height / 4)
        bevel.segments = 3
        bevel.limit_method = "ANGLE"
        return part

    lens = cone("Lens", 0, 0.08, head * LENS_SHARE, head * LENS_SHARE, glass)
    cone("Rim", 0.06, RIM_END - 0.06, head, head, teal)
    cone("Head", 1.2, 2.6, head * 0.97, radius * 1.1, teal)
    cone("Handle", 3.7, length - 3.7, radius, radius, yellow)
    switch = box("Switch", (0, -radius, 6), (1.0, 0.4, 2.0), red, 0.18)
    switch.parent = torch
    return torch, lens


def _lay_down(torch, d, table):
    """Rest the torch on its rim and the end of its handle, with the light off."""
    drop = asin((d["torch_head_radius"] - d["torch_radius"]) / (d["torch_length"] - RIM_END))
    torch.rotation_euler = (0, -(pi / 2 + drop), radians(-32))
    torch.location = (-19.5, -3, 0)
    bpy.context.view_layer.update()
    lowest = min(mesh_bounds(part)[2][0] for part in torch.children)
    torch.location.z = table - lowest
    bpy.context.view_layer.update()
    rests = [mesh_bounds(part)[2][0] for part in torch.children if part.name in ("Rim", "Handle")]
    if max(rests) - table > 0.1:
        raise ValueError("Rest both ends of the torch on the table")


def _carton(d, ink):
    """Stand the carton against the longer edge of the sheet and mark the three heights on its front."""
    white = material("White carton", (0.86, 0.88, 0.9), (12, 12, 12), 0.004)
    blue = material("Blue carton top", (0.09, 0.27, 0.62), (12, 12, 12), 0.004)
    width, depth, height = d["carton"]
    left = d["paper"][0] / 2
    centre, top = left + width / 2, height + d["carton_top"]
    body = box("Milk carton", (centre, 0, height / 2), (width, depth, height), white, 0.12)
    fold = height + d["carton_top"] * 0.55
    points = [(x, y, height) for x in (left, left + width) for y in (-depth / 2, depth / 2)]
    points += [(left, 0, fold), (left + width, 0, fold)]
    mesh = bpy.data.meshes.new("Carton top")
    mesh.from_pydata(points, [], [(0, 2, 5, 4), (1, 4, 5, 3), (0, 4, 1), (2, 3, 5), (0, 1, 3, 2)])
    mesh.materials.append(blue)
    bpy.context.collection.objects.link(bpy.data.objects.new("Carton top", mesh))
    box("Carton fin", (centre, 0, (fold + top) / 2 - 0.1), (width, 0.3, top - fold + 0.2), white, 0.05)
    front = -depth / 2 - 0.01
    for mark in d["heights"]:
        box("Ink line", (centre, front, mark), (width, 0.02, 0.16), ink, 0)
        bpy.ops.object.text_add(location=(centre, front - 0.01, mark + 0.75), rotation=(pi / 2, 0, 0))
        number = bpy.context.object
        number.name = "Ink number"
        number.data.body = str(mark)
        number.data.align_x = "CENTER"
        number.data.size = 3.9
        number.data.offset = 0.05
        number.data.materials.append(ink)
        bpy.ops.object.convert(target="MESH")
    return body


def assemble() -> None:
    """Check all heights, then leave the station ready with the torch at rest."""
    d = dimensions()
    ink = material("Midnight ink", (0.006, 0.027, 0.066), (16, 16, 16), 0.0)
    white = material("Matt paper", (0.88, 0.88, 0.89), (12, 12, 12), 0.004)
    desk = material("Blue desk", (0.3, 0.52, 0.62), (0.25, 8, 9), 0.02)
    thickness = d["paper"][2]
    box("Table", (0, 0, -1 - thickness), (200, 200, 2), desk, 0)
    sheet = box("A4 paper", (0, 0, -thickness / 2), tuple(d["paper"]), white, 0)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.3, depth=0.004, location=(0, 0, 0.002))
    bpy.context.object.data.materials.append(ink)
    body = _carton(d, ink)
    torch, lens = _torch(d)
    bpy.context.view_layer.update()
    (left, right), (near, far), (_, top) = mesh_bounds(sheet)
    (inner, _), _, (_, end) = mesh_bounds(body)
    if not (isclose(inner, right, abs_tol=0.01) and end >= max(d["heights"]) + 1):
        raise ValueError("Stand the carton against the paper with room for the highest line")
    if d["heights"] != [5, 10, 15] or d["extra_height"] != 12:
        raise ValueError("Check heights against the card and the extra challenge")
    for height in (*d["heights"], d["extra_height"]):
        torch.location.z = height
        bpy.context.view_layer.update()
        (xmin, xmax), (ymin, ymax), (front, _) = mesh_bounds(lens)
        gap = front - top
        if not (isclose(gap, height, abs_tol=1e-5) and abs(xmin + xmax) < 1e-5 and abs(ymin + ymax) < 1e-5):
            raise ValueError("Centre the lens over the dot at the marked height")
        # The light leaves the whole lens, so its patch starts as wide as the lens. A real edge is softer.
        radius = xmax + gap * tan(radians(d["beam_degrees"]) / 2)
        margin = min(-left, inner, -near, far) - radius
        if radius <= 0 or margin <= 0:
            raise ValueError("The light must fit on the page and miss the carton")
        print(f"Lens {gap:.2f} cm, patch width {2 * radius:.2f} cm, minimum clearance {margin:.2f} cm")
    _lay_down(torch, d, -thickness)
    light((-20, -22, 38), (0, 0, 10), 12000, 18)
    light((10, 18, 30), (0, 0, 14), 5500, 12)
