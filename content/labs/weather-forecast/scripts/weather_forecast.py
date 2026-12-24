"""Build the forecast worksheet and a folded cover for the observed values.

Purpose: Check that the practice forecast comparison works with a movable paper strip.
Scope: Build the printed table with three forecast rows and one observation row, a note folded three times into a cover
    strip and a hexagonal pencil. Read dimensions in centimetres and copy the worked temperature data from the lab inputs.
Usage: Run make model weather-forecast or make render weather-forecast from the repository root.
Outputs: Populate the shared Blender studio and report the strip's clearance from the forecast row above it and
    its fit over all three printed observations.
Failure: Raise an error before writing the scene if a neighbouring forecast is hidden or an observed value remains visible.
Used by: Standalone builds and the illustrated book and chapter editions.
"""

from math import isclose, pi

import bpy
from studio import box, dimensions, light, material


def _number(body, x, y, z, size, ink):
    """Place a printed symbol or numeric temperature on the face of the sheet."""
    font = bpy.data.curves.new(f"Printed {body}", "FONT")
    font.body = str(body)
    font.size = size
    font.align_x = "CENTER"
    font.align_y = "CENTER"
    obj = bpy.data.objects.new(f"Printed {body}", font)
    bpy.context.collection.objects.link(obj)
    obj.location = x, y, z
    obj.data.materials.append(ink)
    return obj


def _pencil(x, y, paint, wood, graphite):
    """Show a short hexagonal pencil resting alongside the page."""
    for name, offset, length, radius, tip_radius, surface in (
        ("Pencil body", -0.45, 4.40, 0.27, 0.27, paint),
        ("Sharpened wood", 2.10, 0.70, 0.27, 0.08, wood),
        ("Graphite tip", 2.55, 0.20, 0.08, 0.01, graphite),
    ):
        bpy.ops.mesh.primitive_cone_add(
            vertices=6,
            radius1=radius,
            radius2=tip_radius,
            depth=length,
            location=(x, y + offset, 0.27),
            rotation=(-pi / 2, 0, 0),
        )
        obj = bpy.context.object
        obj.name = name
        obj.data.materials.append(surface)


def _strip(d, y, z):
    """Lay the folded note with its fold upwards and its open edges towards the reader."""
    paper = material("Saffron folded paper", (0.93, 0.49, 0.11), (20, 10, 25), 0.004)
    half = d["strip_thickness"] / 2
    lower = box("Lower layers", (0, y, z + half / 2), (d["strip_width"], d["strip_depth"], half), paper, 0.01)
    box("Upper layers", (0, y + 0.03, z + 1.5 * half), (d["strip_width"], d["strip_depth"] - 0.06, half), paper, 0.01)
    return lower


def assemble() -> None:
    """Check that the folded strip covers all three observations in the printed table."""
    d = dimensions()
    width, z = d["table_width"], d["page_thickness"]
    row_pitch, pitch = d["row_pitch"], d["column_pitch"]
    page = material("White page", (0.93, 0.92, 0.88), (19, 19, 20), 0.005)
    ground = material("Cream table", (0.90, 0.83, 0.68), (19, 19, 20), 0.003)
    ink = material("Graphite printing ink", (0.025, 0.045, 0.085), (17, 17, 21), 0.002)
    red = material("Calendar red", (0.80, 0.16, 0.10), (12, 12, 20), 0.002)
    box("Page", (0, -0.1, z / 2), (d["page_width"], d["page_depth"], z), page, 0.005)
    box("Printed table", (0, 0, z + 0.002), (width, d["table_depth"], 0.004), ground, 0.001)
    columns = [(i - 0.847) * pitch for i in range(3)]
    for x, day in zip(columns, d["dates"], strict=True):
        box("Calendar leaf", (x, 1.50, z + 0.006), (0.72, 0.62, 0.006), page, 0.001)
        box("Calendar band", (x, 1.75, z + 0.010), (0.72, 0.13, 0.006), red, 0.001)
        _number(day, x, 1.44, z + 0.014, 0.48, ink)
    _number("°C", -3.25, 1.50, z + 0.012, 0.44, ink)
    colors = [(0.56, 0.78, 0.65), (0.67, 0.63, 0.88), (0.88, 0.68, 0.49), (0.59, 0.73, 0.85)]
    readings = []
    y = 0.0
    for row, (values, rgb) in enumerate(zip(d["daily_highs"], colors, strict=True)):
        y = (1.09 - row) * row_pitch
        tone = material(f"Printed band {row + 1}", rgb, (12, 12, 20), 0.003)
        box("Temperature row", (0, y, z + 0.006), (width - 0.27, d["row_depth"], 0.006), tone, 0.001)
        if row < 3:
            _number("ABC"[row], -3.25, y, z + 0.014, 0.50, ink)
        readings = [_number(value, x, y, z + 0.014, 0.54, ink) for x, value in zip(columns, values, strict=True)]
    gap = row_pitch - d["row_depth"]
    top = y + d["row_depth"] / 2 + gap / 2
    base = z + 0.016
    strip = _strip(d, top - d["strip_depth"] / 2, base)
    bpy.context.view_layer.update()
    if not isclose(strip.location.z - strip.dimensions.z / 2, base, abs_tol=0.00001):
        raise ValueError("Cover strip must rest on the printed row")
    for reading in readings:
        if not (
            abs(reading.location.x - strip.location.x) + reading.dimensions.x / 2 < strip.dimensions.x / 2
            and reading.location.y + reading.dimensions.y / 2 < top
            and reading.location.y - reading.dimensions.y / 2 > top - strip.dimensions.y
        ):
            raise ValueError(f"{reading.name} is too close to the edge of the cover strip")
    clearing = y + row_pitch - d["row_depth"] / 2 - top
    if clearing <= 0 or strip.dimensions.x <= width:
        raise ValueError("Cover strip must span the table and leave the preceding row clear")
    print(f"Cover strip: all three observations hidden, {clearing:.3f} cm to forecast C band")
    paint = material("Yellow pencil lacquer", (0.90, 0.56, 0.06), (18, 8, 24), 0.004)
    wood = material("Pencil cedar", (0.62, 0.36, 0.18), (18, 4, 20), 0.008)
    _pencil(d["page_width"] / 2 + 0.75, -0.1, paint, wood, ink)
    desk = material("Warm maple desk", (0.66, 0.49, 0.34), (2, 9, 15), 0.01)
    box("Table", (0, 0, -1), (80, 60, 2), desk, 0.2)
    light((-26, 14, 20), (0, 0, 0), 9000, 14)
    light((24, 16, 20), (0, 0, 0), 4500, 14)
