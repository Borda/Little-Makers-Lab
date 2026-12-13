"""Check the movable pointer on a paper thermometer scaled across zero.

Purpose: Model how a paper marker lines up with a degree tick without covering the scale.
Scope: Read the sheet, pointer and tick spacing in centimetres from out/geometry.json.
    Signs and degree labels lie flat on the paper. The pointer travels along the marks
    from +5 to −5. The scene shows +3 as the starting reading for all three comparisons.
Usage: Run make model negative-bridge or make render negative-bridge from the project root.
Outputs: Add the scale, pointer, tabletop and lighting to the studio. Log the measured
    tick spacing and the narrowest clearance with the pointer at any allowed setting.
Failure: Raise ValueError when marks sit outside the sheet or the pointer obscures a tick.
Used by: The shared Blender studio for the local model and realistic opening illustration.
"""

from math import atan2, hypot, isclose

import bpy
from studio import box, dimensions, light, material


def _bounds(obj):
    """Measure the evaluated mesh in tabletop coordinates."""
    part = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    corners = [part.matrix_world @ vertex.co for vertex in part.data.vertices]
    return [(min(axis), max(axis)) for axis in zip(*corners)]


def _label(text, x, y, z, size, ink):
    """Place a glyph centred on the tick so positive and negative readings line up."""
    bpy.ops.object.text_add()
    obj = bpy.context.object
    obj.name = f"Label {text}"
    obj.data.body = text
    obj.data.size = size
    obj.data.materials.append(ink)
    bpy.ops.object.convert(target="MESH")
    bpy.ops.object.origin_set(type="ORIGIN_GEOMETRY", center="BOUNDS")
    obj.location = (x, y, z)
    return obj


def assemble() -> None:
    """Check all eleven pointer positions and show the shared +3 °C start."""
    d = dimensions()
    width, height, thickness = d["width"], d["height"], d["thickness"]
    interval = d["interval"]
    pw, ph, pt = d["pointer_width"], d["pointer_height"], d["pointer_thickness"]
    if min(width, height, thickness, interval, pw, ph, pt) <= 0:
        raise ValueError("Use positive sheet, interval and pointer dimensions")
    stock = material("Warm white paper", (0.95, 0.85, 0.66), (27, 27, 27), 0.007)
    gold = material("Golden pointer", (0.97, 0.56, 0.03), (21, 21, 21), 0.006)
    ink = material("Pencil lines", (0.021, 0.038, 0.059), (30, 30, 30), 0.002)
    cool = material("Blue pencil", (0.044, 0.30, 0.60), (30, 30, 30), 0.002)
    warm = material("Brick pencil", (0.64, 0.13, 0.055), (30, 30, 30), 0.002)
    sheet = box("A5 paper", (0, 0, thickness / 2), (width, height, thickness), stock, 0)
    (left, right), (low, high), (bottom, top) = _bounds(sheet)
    for actual, expected in ((bottom, 0), (top, thickness), (right - left, width), (high - low, height)):
        if not isclose(actual, expected, abs_tol=1e-5):
            raise ValueError("The A5 sheet must match the stated dimensions and rest on the table")

    x = -0.25
    tick_length = 1.3
    box("Thermometer stem", (x, -0.22, top + 0.001), (0.14, 11 * interval, 0.001), ink, 0)
    bpy.ops.mesh.primitive_circle_add(
        vertices=48, radius=0.46, fill_type="NGON", location=(x, -5 * interval - 0.78, top + 0.002)
    )
    bulb = bpy.context.object
    bulb.name = "Thermometer bulb"
    bulb.data.materials.append(cool)
    _label("°C", 2.7, 5 * interval, top + 0.002, 1.24, ink)

    pointer_left = x + tick_length + 0.16
    pointer = box("Movable paper pointer", (pointer_left + pw / 2, 0, top + pt / 2), (pw, ph, pt), gold, 0)
    previous = None
    sheet_margins = []
    tick_margins = []
    for value in range(-5, 6):
        y = value * interval
        # The zero mark is thicker, but ends at the same place as all other marks.
        tick = box(
            f"Tick {value:+}",
            (x + tick_length / 2, y, top + 0.001),
            (tick_length, 0.13 if value == 0 else 0.065, 0.001),
            ink,
            0,
        )
        color = warm if value > 0 else cool if value < 0 else ink
        label = f"{value:+}" if value else "0"
        numeral = _label(label, x - 1.9, y, top + 0.002, 0.92, color)
        (_, tick_right), (tick_low, tick_high), _ = _bounds(tick)
        (a, b), (c, e), _ = _bounds(numeral)
        if min(a - left, x - b, c - low, high - e) <= 0 or e - c >= interval:
            raise ValueError(f"{label} must fit in the allotted space to the left of the scale")
        mark_y = (tick_low + tick_high) / 2
        if previous is not None and not isclose(mark_y - previous, interval, abs_tol=1e-5):
            raise ValueError(f"Tick {label} must follow the previous mark by one degree")
        previous = mark_y
        pointer.location.y = mark_y
        (p0, p1), (q0, q1), (z, _) = _bounds(pointer)
        edge = min(p0 - left, right - p1, q0 - low, high - q1)
        if min(edge, p0 - tick_right) <= 0 or not isclose(z, top, abs_tol=1e-5):
            raise ValueError(f"The pointer must stay beside tick {label} and flat on the sheet")
        sheet_margins.append(edge)
        tick_margins.append(p0 - tick_right)

    # Draw a left-facing arrow on the same loose slip at the starting mark.
    pointer.location.y = 3 * interval
    tip = pointer_left + pw * 0.13
    end = pointer_left + pw * 0.83
    y = pointer.location.y
    z = top + pt + 0.001
    box("Arrow shaft", ((tip + end) / 2, y, z), (end - tip, 0.11, 0.001), ink, 0)
    for lift in (-ph * 0.32, ph * 0.32):
        wing = pw * 0.21
        arrow = box("Arrow wing", (tip + wing / 2, y + lift / 2, z), (hypot(wing, lift), 0.11, 0.001), ink, 0)
        arrow.rotation_euler.z = atan2(lift, wing)
        (a, b), (c, e), _ = _bounds(arrow)
        if min(a - pointer_left, pointer_left + pw - b, c - (y - ph / 2), (y + ph / 2) - e) <= 0:
            raise ValueError("The arrow must fit on the paper pointer")

    print(
        f"11 ticks: {interval:.2f} cm pitch; pointer: {min(tick_margins):.2f} cm from tick, {min(sheet_margins):.2f} cm from edge"
    )
    desk = material("Blue-grey desk", (0.035, 0.16, 0.22), (0.13, 8, 8), 0.011)
    box("Desk", (0, 0, -1), (100, 100, 2), desk, 0.1)
    light((-20, 15, 30), (0, 0, 0), 11600, 20)
    light((24, -23, 36), (0, 0, 0), 9400, 24)
