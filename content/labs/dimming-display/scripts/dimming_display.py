"""Stage the calculator, marked sheet and glasses.

Purpose: Check the nominal display field, the three marks and the rotation clearances.
Scope: Model household parts at representative sizes in centimetres.
Usage: Run make model dimming-display or make render dimming-display.
Outputs: Draw the parts before the test and report the lens coverage and mark directions.
Failure: Raise ValueError if the rig has insufficient clearance or coverage.
Used by: Standalone, chapter and book builds through the shared studio.
"""

from math import atan2, cos, degrees, hypot, pi, sin

import bpy
from studio import box, dimensions, light, material

#: Seven-segment strokes of the shown number, each as (x, y, upright) in units of half a digit.
SEGMENTS = {
    "a": (0, 1, False),
    "b": (0.5, 0.5, True),
    "c": (0.5, -0.5, True),
    "d": (0, -1, False),
    "e": (-0.5, -0.5, True),
    "f": (-0.5, 0.5, True),
    "g": (0, 0, False),
}
DIGITS = {"2": "abged", "7": "abc", "4": "fgbc"}


def check(d: dict) -> None:
    """Verify the coverage and the clearances for all three directions."""
    diagonal = hypot(d["display_width"], d["display_depth"])
    if diagonal >= min(d["lens_width"], d["lens_depth"]):
        raise ValueError("The number needs to fit under the lens throughout the turn.")
    half = d["sheet_length"] / 2
    if d["calculator_length"] / 2 + d["display_offset"] >= half or d["calculator_width"] >= 2 * d["mark_offset"]:
        raise ValueError("The calculator needs to leave the marks and both creases visible.")
    angle = degrees(atan2(half, d["mark_offset"]))
    if abs(angle - 60) > 1:
        raise ValueError("The marks need to be about 60 degrees apart.")
    reach = d["lens_spacing"] + d["lens_width"] / 2
    if reach >= hypot(half, d["mark_offset"]):
        raise ValueError("The outer lens hides a mark.")
    print(f"Display diagonal {diagonal:.2f} cm; nominal clear lens depth {d['lens_depth']:g} cm.")
    print(f"Marks at 0, {angle:.1f} and {180 - angle:.1f} degrees; outer lens reaches {reach:.1f} cm.")


def rod(name: str, start: tuple, end: tuple, thickness: float, surface: bpy.types.Material) -> None:
    """Join two points in the plane with a slim rounded bar."""
    length = hypot(end[0] - start[0], end[1] - start[1])
    middle = tuple((a + b) / 2 for a, b in zip(start, end, strict=True))
    bar = box(name, middle, (length, thickness, thickness), surface, thickness * 0.3)
    bar.rotation_euler.z = atan2(end[1] - start[1], end[0] - start[0])


def rim(name: str, center: tuple, d: dict, frame: bpy.types.Material, glass: bpy.types.Material) -> None:
    """Build one lens inside an open oval frame."""
    x, y, z = center
    points = []
    for index in range(48):
        turn = 2 * pi * index / 48
        c, s = cos(turn), sin(turn)
        points.append(
            (
                x + d["lens_width"] / 2 * abs(c) ** 0.6 * (1 if c > 0 else -1),
                y + d["lens_depth"] / 2 * abs(s) ** 0.6 * (1 if s > 0 else -1),
            )
        )
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = 0.2
    curve.bevel_resolution = 4
    spline = curve.splines.new("POLY")
    spline.points.add(len(points) - 1)
    for point, (px, py) in zip(spline.points, points, strict=True):
        point.co = (px, py, z, 1)
    spline.use_cyclic_u = True
    curve.materials.append(frame)
    bpy.context.collection.objects.link(bpy.data.objects.new(name, curve))
    mesh = bpy.data.meshes.new(f"{name} glass")
    mesh.from_pydata([(px, py, z) for px, py in points], [], [tuple(range(len(points)))])
    mesh.materials.append(glass)
    bpy.context.collection.objects.link(bpy.data.objects.new(f"{name} glass", mesh))


def letter(value: str, x: float, y: float, z: float, ink: bpy.types.Material) -> None:
    """Write one mark on the sheet."""
    bpy.ops.object.text_add(location=(x, y, z))
    mark = bpy.context.object
    mark.name = f"Mark {value}"
    mark.data.body = value
    mark.data.size = 2.6
    mark.data.align_x = "CENTER"
    mark.data.align_y = "CENTER"
    mark.data.offset = 0.03
    mark.data.extrude = 0.004
    mark.data.materials.append(ink)


def assemble() -> None:
    """Lay the glasses beside the lit calculator, ready for the test."""
    d = dimensions()
    check(d)
    width, length, height = (d[f"calculator_{axis}"] for axis in ("width", "length", "height"))
    half_w, half_l = d["sheet_width"] / 2, d["sheet_length"] / 2

    charcoal = material("Dark blue plastic", (0.055, 0.10, 0.14), (12, 12, 12), 0.002)
    frame = material("Black frame plastic", (0.02, 0.025, 0.03), (12, 12, 12), 0)
    glass = material("Sunglass lens", (0.09, 0.11, 0.10), (8, 8, 8), 0, 0.12)
    green = material("Display plastic", (0.50, 0.62, 0.40), (8, 8, 8), 0)
    keys = material("Grey button", (0.62, 0.67, 0.70), (8, 8, 8), 0.001)
    paper = material("White paper", (0.86, 0.86, 0.83), (18, 18, 18), 0.004)
    crease = material("Crease ink", (0.52, 0.56, 0.58), (8, 8, 8), 0)
    ink = material("Pencil ink", (0.05, 0.06, 0.08), (8, 8, 8), 0)
    table = material("Blue tabletop", (0.22, 0.42, 0.48), (7, 7, 8), 0.01)

    box("Table", (0, 0, -1), (64, 64, 2), table, 0.05)
    box("Sheet", (0, 0, 0.02), (d["sheet_width"], d["sheet_length"], 0.04), paper, 0)
    top = 0.045
    box("Upright crease", (0, 0, top), (0.07, d["sheet_length"], 0.01), crease, 0)
    box("Level crease", (0, 0, top), (d["sheet_width"], 0.07, 0.01), crease, 0)
    for x in (-d["mark_offset"], d["mark_offset"]):
        box("Edge mark", (x, half_l - 0.55, top), (0.14, 1.1, 0.012), ink, 0)
    box("Edge mark", (half_w - 0.55, 0, top), (1.1, 0.14, 0.012), ink, 0)
    for value, x, y in (("A", 12.9, 2.1), ("B", 8.4, 8.5), ("C", -8.4, 8.5)):
        letter(value, x, y, top + 0.005, ink)

    middle = -d["display_offset"]
    box("Calculator", (0, middle, 0.04 + height / 2), (width, length, height), charcoal, 0.22)
    face = 0.04 + height
    box("Display", (0, 0, face), (d["display_width"], d["display_depth"], 0.05), green, 0.02)
    for index, digit in enumerate("274"):
        for name in DIGITS[digit]:
            x, y, upright = SEGMENTS[name]
            size = (0.12, 0.46, 0.01) if upright else (0.52, 0.12, 0.01)
            box("Digit", (-0.94 + index * 0.94 + x * 0.56, y * 0.5, face + 0.03), size, ink, 0)
    for row in range(4):
        for column in range(3):
            box("Key", ((column - 1) * 1.6, -2.1 - row * 1.5, face + 0.05), (1.2, 0.95, 0.2), keys, 0.09)

    # The glasses rest on their folded arms with the lenses facing up.
    left, y, z = 7.4, -5.4, 0.75
    for offset in (0, d["lens_spacing"]):
        rim("Lens rim", (left + offset, y, z), d, frame, glass)
    rod("Bridge", (left + 2.5, y + 0.8, z), (left + d["lens_spacing"] - 2.5, y + 0.8, z), 0.34, frame)
    outer = left + d["lens_spacing"] + 2.7
    rod("Folded arm", (left - 2.7, y + 1.2, 0.42), (outer - 1.6, y + 0.4, 0.42), 0.34, frame)
    rod("Folded arm", (outer, y + 1.2, 0.24), (left - 1.1, y + 0.2, 0.24), 0.34, frame)
    for x in (left - 2.65, outer - 0.05):
        box("Hinge", (x, y + 1.2, 0.5), (0.4, 0.5, 0.75), frame, 0.1)

    light((-12, -9, 20), (0, 0, 0), 2600, 11)
    light((9, 4, 17), (0, 0, 0), 1200, 10)
    bpy.context.view_layer.update()
