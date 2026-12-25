"""Check the sliding arrow of a standing thermometer at every mark across zero.

Purpose: Model a cereal box bottom that stands on its narrow side, with a paper scale and a captive arrow.
Scope: Read the box, scale, column and arrow in centimetres from out/geometry.json. The arrow is a strip folded
    round the glued card column, so it slides from +5 to -5 and cannot fall off. The scene shows the shared
    start at +3 degrees.
Usage: Run make model negative-bridge or make render negative-bridge from the project root.
Outputs: Add the thermometer, tabletop and lighting to the studio. Log the tick spacing, the free travel of the
    arrow, its largest droop and the angle at which the box would tip over.
Failure: Raise ValueError when a part leaves the paper, the arrow meets a glued end or hides a mark, or its play
    is large enough to point at the wrong degree.
Used by: The shared Blender studio for the local model and realistic opening illustration.
"""

from math import atan, degrees, pi

import bpy
from geometry import check_length, mesh_bounds, mesh_object
from studio import box, dimensions, light, material


def _label(text: str, x: float, y: float, z: float, size: float, ink) -> bpy.types.Object:
    """Place an upright glyph centred on the tick so positive and negative readings line up."""
    bpy.ops.object.text_add()
    obj = bpy.context.object
    obj.name = f"Label {text}"
    obj.data.body = text
    obj.data.size = size
    obj.data.offset = 0.012
    obj.data.materials.append(ink)
    bpy.ops.object.convert(target="MESH")
    bpy.ops.object.origin_set(type="ORIGIN_GEOMETRY", center="BOUNDS")
    obj.rotation_euler.x = pi / 2
    obj.location = (x, y, z)
    return obj


def _sheet(name: str, rows: list, finish) -> bpy.types.Object:
    """Join sections of x, back, front and half height into one thin upright sheet."""
    vertices = [
        (x, y, z)
        for x, back, front, half in rows
        for y, z in ((back, -half), (front, -half), (front, half), (back, half))
    ]
    faces = [
        (4 * i + a, 4 * i + b, 4 * i + 4 + b, 4 * i + 4 + a)
        for i in range(len(rows) - 1)
        for a, b in ((0, 1), (1, 2), (2, 3), (3, 0))
    ]
    end = 4 * len(rows)
    return mesh_object(name, vertices, [*faces, (3, 2, 1, 0), (end - 4, end - 3, end - 2, end - 1)], finish)


def _stand(d: dict) -> None:
    """Stand the cut-off bottom of the box on its narrow side, with its open side on the left."""
    printed = material("Teal printed cereal carton", (0.045, 0.33, 0.33), (27, 27, 27), 0.004)
    width, height, depth, t = d["cut_height"], d["box_width"], d["box_depth"], d["card_thickness"]
    parts = [
        box("Front of the box", (0, t / 2, height / 2), (width, t, height), printed, 0.02),
        box("Back of the box", (0, depth - t / 2, height / 2), (width, t, height), printed, 0.02),
        box("Lower side", (0, depth / 2, t / 2), (width, depth, t), printed, 0.02),
        box("Upper side", (0, depth / 2, height - t / 2), (width, depth, t), printed, 0.02),
        box("Box bottom", (width / 2 - t / 2, depth / 2, height / 2), (t, depth, height), printed, 0.02),
    ]
    limits = [mesh_bounds(part) for part in parts]
    for axis, expected in enumerate((width, depth, height)):
        low, high = (pick(limit[axis][i] for limit in limits) for i, pick in enumerate((min, max)))
        check_length("Standing box", high - low, expected)
    print(f"Box tips past {degrees(atan(depth / height)):.0f} degrees")


def _arrow(d: dict, right: float, stem: tuple, finish) -> list:
    """Fold a strip round the column and glue only its pointed ends together on the left."""
    t, half, reach = d["paper_thickness"], d["arrow_height"] / 2, d["arrow_strip"] / 2
    fold = right + d["arrow_play"]
    tip, shoulder = fold - reach, fold - reach + d["arrow_point"]
    left = right - d["column_width"] - d["arrow_play"]
    back, front = -t, stem[0] - t
    rear = [(tip, back - t, back, 0.02), (shoulder, back - t, back, half), (fold, back - t, back, half)]
    face = [
        (tip, back - 2 * t, back - t, 0.02),
        (shoulder, back - 2 * t, back - t, half),
        (left - 0.15, back - 2 * t, back - t, half),
        (left, front, stem[0], half),
        (fold, front, stem[0], half),
    ]
    crease = [(fold, front, back, half), (fold + t, front, back, half)]
    names = ("Arrow back layer", "Arrow front layer", "Arrow fold")
    return [_sheet(name, rows, finish) for name, rows in zip(names, (rear, face, crease), strict=True)]


def assemble() -> None:
    """Check all eleven arrow positions and show the shared +3 °C start."""
    d = dimensions()
    if min(d.values()) <= 0:
        raise ValueError("Use positive dimensions")
    white = material("Warm white paper", (0.93, 0.88, 0.76), (27, 27, 27), 0.004)
    grey = material("Grey cardboard", (0.46, 0.36, 0.25), (27, 27, 27), 0.004)
    gold = material("Golden paper", (0.97, 0.50, 0.03), (21, 21, 21), 0.004)
    ink = material("Pencil lines", (0.021, 0.038, 0.059), (30, 30, 30), 0.001)
    cool = material("Blue pencil", (0.03, 0.16, 0.55), (30, 30, 30), 0.001)
    warm = material("Red pencil", (0.62, 0.06, 0.035), (30, 30, 30), 0.001)
    _stand(d)

    t, step = d["paper_thickness"], d["interval"]
    pw, ph = d["paper_width"], d["paper_height"]
    low = (d["box_width"] - ph) / 2
    if low < 0 or pw > d["cut_height"]:
        raise ValueError("The scale must fit on the front of the box")
    box("Scale paper", (0, -t / 2, low + ph / 2), (pw, t, ph), white, 0)
    start = -pw / 2 + d["scale_margin"]
    zero = low + ph - d["scale_margin"] - 5 * step
    box("Scale line", (start, -t - 0.001, zero), (0.09, 0.002, 10 * step), ink, 0)
    _label("°C", start + 0.2, -t - 0.002, zero + 6.6 * step, 1.15, ink)

    # The arrow's back layer passes behind the column, and glue closes the same gap at both ends.
    right = pw / 2 - d["column_margin"]
    middle, radius = right - d["column_width"] / 2, d["bulb_diameter"] / 2
    base = low + (ph - d["column_length"]) / 2
    crown = base + d["column_length"]
    stem = (-2 * t - d["card_thickness"], -2 * t)
    depth, centre = d["card_thickness"], sum(stem) / 2
    column = box(
        "Cardboard column",
        (middle, centre, (base + radius + crown) / 2),
        (d["column_width"], depth, crown - base - radius),
        grey,
        0,
    )
    bulbs = []
    for name, thick, y, finish in (("Bulb", depth, centre, grey), ("Blue bulb face", 0.002, stem[0] - 0.001, cool)):
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=96, radius=radius, depth=thick, location=(middle, y, base + radius), rotation=(pi / 2, 0, 0)
        )
        bulbs.append(bpy.context.object)
        bulbs[-1].name = name
        bulbs[-1].data.materials.append(finish)
    box(
        "Glue at the top",
        (middle, -1.5 * t, crown - d["glue_length"] / 2),
        (d["column_width"], t, d["glue_length"]),
        grey,
        0,
    )
    box("Glue under the bulb", (middle, -1.5 * t, base + radius), (2 * radius * 0.7, t, 2 * radius * 0.7), grey, 0)
    check_length("Column", mesh_bounds(column)[2][1] - mesh_bounds(bulbs[0])[2][0], d["column_length"])
    if mesh_bounds(bulbs[0])[0][1] >= pw / 2:
        raise ValueError("The bulb must stay on the paper")

    arrow = _arrow(d, right, stem, gold)
    free = base + 2 * radius, crown - d["glue_length"]
    droop = d["arrow_strip"] / 2 * 2 * d["arrow_play"] / d["arrow_height"]
    if droop >= step / 2:
        raise ValueError("A loose arrow must still point at the right mark")
    previous, room, gaps = None, [], []
    for value in range(-5, 6):
        z = zero + value * step
        tick = box(
            f"Tick {value:+}",
            (start + d["tick_length"] / 2, -t - 0.001, z),
            (d["tick_length"], 0.002, 0.13 if value == 0 else 0.07),
            ink,
            0,
        )
        colour = warm if value > 0 else cool if value < 0 else ink
        # The built-in font has no true minus, and its hyphen is drawn wider here as a child would write it.
        numeral = _label(f"{value:+}" if value else "0", start - 1.25, -t - 0.002, z, 0.95, colour)
        (_, tick_end), _, (tick_low, tick_high) = mesh_bounds(tick)
        (a, b), _, (c, e) = mesh_bounds(numeral)
        if a <= -pw / 2 or b >= start or e - c >= step:
            raise ValueError(f"{value:+} must fit beside its tick")
        mark = (tick_low + tick_high) / 2
        if previous is not None:
            check_length("Tick spacing", mark - previous, step)
        previous = mark
        for part in arrow:
            part.location.z = mark
        bpy.context.view_layer.update()
        spans = [mesh_bounds(part) for part in arrow]
        lowest, highest = min(s[2][0] for s in spans), max(s[2][1] for s in spans)
        room.append(min(lowest - free[0], free[1] - highest))
        gaps.append(min(s[0][0] for s in spans) - tick_end)
        if room[-1] <= 0 or not 0 <= gaps[-1] < 0.3:
            raise ValueError(f"The arrow must slide freely and reach tick {value:+} without hiding it")
    for part in arrow:
        part.location.z = zero + 3 * step
    print(
        f"11 ticks: {step:.2f} cm pitch; arrow: {min(room):.2f} cm from a glued end, "
        f"{min(gaps):.2f} cm from the tick, droop at most {droop:.2f} cm"
    )

    desk = material("Blue-grey desk", (0.42, 0.55, 0.60), (0.13, 8, 8), 0.011)
    box("Desk", (0, 0, -1), (100, 100, 2), desk, 0.1)
    light((-24, -30, 34), (0, 0, 9), 11600, 20)
    light((28, -34, 22), (0, 0, 9), 7000, 24)
