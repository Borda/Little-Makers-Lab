"""Build the forecast worksheet and a folded cover for the observed values.

Purpose: Check that the practice forecast comparison works with a movable paper strip.
Scope: Build a flat printed sheet with three forecast rows and one observation row, a folded cover strip and a
    hexagonal pencil. Read dimensions in centimetres and copy the worked temperature data from the lab inputs.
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


def _pencil(x, paint, wood, graphite):
    """Show a short hexagonal pencil resting alongside the worksheet."""
    for name, y, length, radius, tip_radius, surface in (
        ("Pencil body", -0.40, 8.00, 0.34, 0.34, paint),
        ("Sharpened wood", 4.12, 1.04, 0.34, 0.11, wood),
        ("Graphite tip", 4.79, 0.30, 0.11, 0.012, graphite),
    ):
        bpy.ops.mesh.primitive_cone_add(
            vertices=6,
            radius1=radius,
            radius2=tip_radius,
            depth=length,
            location=(x, y, 0.34),
            rotation=(-pi / 2, 0, 0),
        )
        obj = bpy.context.object
        obj.name = name
        obj.data.materials.append(surface)


def assemble() -> None:
    """Check that the folded strip covers all three observations on the sheet."""
    d = dimensions()
    width, depth, z = d["sheet_width"], d["sheet_depth"], d["sheet_thickness"]
    row_pitch, pitch = d["row_pitch"], d["column_pitch"]
    paper = material("Off-white worksheet", (0.90, 0.85, 0.72), (19, 19, 20), 0.005)
    ink = material("Graphite printing ink", (0.025, 0.045, 0.085), (17, 17, 21), 0.002)
    strip_paper = material("Saffron folded paper", (0.93, 0.49, 0.11), (20, 10, 25), 0.004)
    sheet = box("Worksheet", (0, 0, z / 2), (width, depth, z), paper, 0.014)
    colors = [(0.56, 0.78, 0.65), (0.67, 0.63, 0.88), (0.88, 0.68, 0.49), (0.59, 0.73, 0.85)]
    for i, day in enumerate(d["dates"]):
        _number(f"{day}. 6.", (i - 0.6) * pitch, 3.72, z + 0.012, 0.74, ink)
    _number("°C", -7.4, 3.72, z + 0.012, 0.68, ink)
    readings = []
    for row, (readings_row, rgb) in enumerate(zip(d["daily_highs"], colors, strict=True)):
        y = (1.55 - row) * row_pitch
        tone = material(f"Printed band {row + 1}", rgb, (12, 12, 20), 0.003)
        box("Temperature row", (0, y, z + 0.005), (width - 0.8, row_pitch - 0.15, 0.01), tone, 0.004)
        _number("ABC●"[row], -7.4, y, z + 0.014, 0.76, ink)
        readings = [_number(value, (i - 0.6) * pitch, y, z + 0.014, 0.79, ink) for i, value in enumerate(readings_row)]
    thickness = d["strip_thickness"]
    strip = box(
        "Cover strip",
        (0.15, y, z + thickness / 2 + 0.01),
        (d["strip_width"], d["strip_depth"], thickness),
        strip_paper,
        0.027,
    )
    bpy.context.view_layer.update()
    if not isclose(strip.location.z - strip.dimensions.z / 2, sheet.dimensions.z + 0.01, abs_tol=0.00001):
        raise ValueError("Cover strip must rest on the printed row")
    for reading in readings:
        if not (
            abs(reading.location.x - strip.location.x) + reading.dimensions.x / 2 < strip.dimensions.x / 2
            and reading.dimensions.y < strip.dimensions.y
        ):
            raise ValueError(f"{reading.name} is too close to the edge of the cover strip")
    clearing = row_pitch - (strip.dimensions.y + row_pitch - 0.15) / 2
    if clearing <= 0 or abs(strip.location.x) + strip.dimensions.x / 2 >= width / 2:
        raise ValueError("Cover strip must leave the preceding row and the margins clear")
    print(f"Cover strip: all three observations hidden, {clearing:.3f} cm to forecast C band")
    paint = material("Green pencil lacquer", (0.05, 0.34, 0.24), (18, 8, 24), 0.004)
    wood = material("Pencil cedar", (0.62, 0.36, 0.18), (18, 4, 20), 0.008)
    _pencil(width / 2 + 1.15, paint, wood, ink)
    desk = material("Warm maple desk", (0.66, 0.49, 0.34), (2, 9, 15), 0.01)
    box("Table", (0, 0, -1), (80, 60, 2), desk, 0.2)
    light((-12, -9, 31), (0, 0, 0), 7200, 19)
    light((10, 14, 24), (0, 0, 0), 2900, 18)
