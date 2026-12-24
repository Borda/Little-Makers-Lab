"""Build a reference model of an almost open household zip.

Purpose: Show the two zip tapes and the change in tooth spacing at the moving slider.
Scope: Interpret a schematic 14 cm moulded-tooth reference in centimetres from the staged lab dimensions.
    Individual household fasteners can have different construction, pitch and tooth shapes.
Usage: Run make model zipper-teeth to check the reference or make render zipper-teeth to render it.
Outputs: Populate the shared Blender scene with the tapes, alternating tooth tips, slider and table.
Failure: Raise an error on inconsistent spacing or observation positions before saving the scene.
Used by: The shared studio preparation and illustrated opening for the zipper-teeth lab.
"""

from math import isclose

import bpy
from studio import box, dimensions, light, material


def _prism(name, outline, bottom, top, finish):
    """Extrude a flat shape to make the tape or slider profile."""
    vertices = [(x, y, z) for z in (bottom, top) for x, y in outline]
    count = len(outline)
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(
        vertices,
        [],
        [tuple(reversed(range(count))), tuple(range(count, 2 * count))]
        + [(i, (i + 1) % count, (i + 1) % count + count, i + count) for i in range(count)],
    )
    mesh.update()
    shape = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(shape)
    shape.data.materials.append(finish)
    return shape


def assemble() -> None:
    """Set the staggered rows on their tapes and measure the three observation zones."""
    d = dimensions()
    half = d["length"] / 2
    middle = d["slider_position"]
    tail, nose = middle - d["slider_length"] / 2, middle + d["slider_length"] / 2
    pitch = d["tooth_pitch"]
    closed, opened = d["closed_root"], d["open_root"]
    width = d["tape_width"]
    cloth = material("Teal woven tape", (0.012, 0.33, 0.35), (62, 16, 20), 0.022)
    polymer = material("Ochre moulded teeth", (0.88, 0.48, 0.1), (12, 12, 12), 0.003, 0.32)
    enamel = material("Plum enamel", (0.31, 0.06, 0.26), (14, 14, 14), 0.004, 0.29)
    top_z = d["tape_thickness"]
    rows = []
    for side, stagger in ((-1, 0), (1, pitch / 2)):
        roots = [(-half, closed), (tail, closed), (nose, opened), (half, opened)]
        outline = [(x, side * y) for x, y in roots]
        outline += [(x, side * (y + width)) for x, y in reversed(roots)]
        if side < 0:
            outline.reverse()
        _prism("Woven tape", outline, 0, top_z, cloth)
        teeth = []
        for index in range(-19, 20):
            x = index * pitch + stagger
            fraction = min(1.0, max(0.0, (x - tail) / (nose - tail)))
            root = closed + (opened - closed) * fraction
            center = (x, side * (root - d["tooth_width"] / 2), top_z + 0.035)
            tooth = box("Moulded tooth", center, (d["tooth_length"], d["tooth_width"], 0.15), polymer, 0.035)
            teeth.append(tooth)
        rows.append(teeth)
    box("Bottom stop", (-6.77, 0, top_z + 0.035), (0.19, 0.72, 0.16), enamel, 0.035)
    for side in (-1, 1):
        box("Top stop", (6.85, side * opened, top_z + 0.035), (0.21, 0.44, 0.17), enamel, 0.032)
    mouth = d["slider_mouth"] / 2
    outline = [(tail, -0.46), (nose, -mouth), (nose, mouth), (tail, 0.46)]
    slider = _prism("Slider plate", outline, top_z + 0.13, top_z + 0.35, enamel)
    bevel = slider.modifiers.new("Smooth plate edges", "BEVEL")
    bevel.width = 0.055
    bevel.segments = 4
    box("Pull hinge", (middle - 0.10, 0, top_z + 0.42), (0.32, 0.36, 0.18), enamel, 0.05)
    box("Pull tab", (middle - 0.88, 0, top_z + 0.46), (1.45, 0.52, 0.13), enamel, 0.05)

    # Positions 1 and 3 are measured from opposite physical ends of the slider.
    offset = d["observation_offset"]
    start, end = tail - offset, nose + offset
    if not -half < start < tail < nose < end < half:
        raise ValueError("Both outer observations must land on the tapes")
    left, right = rows
    if not isclose(right[0].location.x - left[0].location.x, pitch / 2, abs_tol=0.00001):
        raise ValueError("The closed teeth must alternate")
    if left[0].dimensions.x + right[0].dimensions.x >= pitch:
        raise ValueError("The closed teeth overlap along the zip")
    closed_overlap = left[0].dimensions.y + left[0].location.y - right[0].location.y
    open_gap = right[-1].location.y - left[-1].location.y - right[-1].dimensions.y
    if closed_overlap <= 0 or open_gap <= 0 or slider.dimensions.y / 2 < opened:
        raise ValueError("The rows must mesh behind the slider and separate through the mouth")
    print(f"Zip fit: observation offsets {offset:g} cm; tooth stagger {pitch / 2:g} cm; open gap {open_gap:g} cm")
    desk = material("Warm maple", (0.74, 0.52, 0.32), (0.6, 12, 19), 0.011)
    box("Table", (0, 0, -0.5), (68, 54, 1), desk, 0.15)
    for position, power, size in (((-10, 5, 14), 1400, 12), ((9, -6, 9), 450, 9)):
        light(position, (0, 0, 0), power, size)
