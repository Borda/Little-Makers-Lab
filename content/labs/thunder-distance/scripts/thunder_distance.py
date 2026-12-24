"""Build a lightning timeline with paper event markers.

Purpose: Model the physical placement of flash and thunder markers that represent delayed arrivals at a listener.
Scope: Make a paper timeline based on local centimetre dimensions. Labels and simulated arrivals are given in
    seconds, independently from the centimetre spacing drawn on the sheet. Use a single scale for all three trials.
Usage: Run make model thunder-distance or make render thunder-distance from the repository root.
Outputs: Add the drawn timeline, paper markers and tabletop to the shared studio. Log the spacing and clearances
    from the marks and paper edges for each trial, then save the opening with thunder beside the sheet.
Failure: Raise an error before publishing invalid markers, overlaps, or a marker position outside the timeline.
Used by: Standalone builds and the illustrated book and chapter editions.
"""

from math import cos, isclose, pi, sin

import bpy
from studio import box, dimensions, light, material


def _bolt(marker, height, ink):
    """Add the drawn lightning symbol to the paper marker."""
    outline = [(0.04, 0.65), (-0.52, -0.02), (-0.08, -0.02), (-0.24, -0.63), (0.50, 0.17), (0.06, 0.17), (0.29, 0.65)]
    mesh = bpy.data.meshes.new("Lightning symbol")
    mesh.from_pydata([(x, y, height) for x, y in outline], [], [tuple(range(len(outline)))])
    mesh.update()
    shape = bpy.data.objects.new("Lightning ink", mesh)
    bpy.context.collection.objects.link(shape)
    shape.parent = marker
    shape.data.materials.append(ink)


def _sound(marker, height, ink):
    """Draw three sound arcs facing right."""
    curve = bpy.data.curves.new("Sound arcs", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = 0.035
    for radius in (0.33, 0.58, 0.83):
        path = curve.splines.new("POLY")
        path.points.add(18)
        for i, point in enumerate(path.points):
            angle = (i - 9) * pi / 36
            point.co = -0.30 + radius * cos(angle), radius * sin(angle), height, 1
    shape = bpy.data.objects.new("Thunder ink", curve)
    bpy.context.collection.objects.link(shape)
    shape.parent = marker
    shape.data.materials.append(ink)


def _number(body, x, y, z, ink):
    """Add a printed time label under the axis."""
    label = bpy.data.curves.new(f"Time {body}", "FONT")
    label.body = str(body)
    label.size = 0.78
    label.align_x = "CENTER"
    label.align_y = "CENTER"
    obj = bpy.data.objects.new(f"Time {body}", label)
    bpy.context.collection.objects.link(obj)
    obj.location = x, y, z
    obj.data.materials.append(ink)


def assemble() -> None:
    """Check all three placements without moving the zero marker."""
    d = dimensions()
    pitch, ticks = d["tick_pitch"], d["tick_seconds"]
    width, depth = d["sheet_width"], d["sheet_depth"]
    z, t = d["sheet_thickness"], d["marker_thickness"]
    side = d["marker_side"]
    paper = material("Warm paper", (0.91, 0.85, 0.69), (17, 17, 24), 0.005)
    ink = material("Indigo ink", (0.027, 0.04, 0.11), (20, 20, 24), 0.002)
    yellow = material("Ochre marker", (0.89, 0.55, 0.15), (16, 20, 24), 0.006)
    lavender = material("Lilac marker", (0.57, 0.48, 0.79), (20, 17, 24), 0.006)
    start_x, axis_y = -1.5 * pitch, 0
    sheet = box("Drawn timeline", (0, 0, z / 2), (width, depth, z), paper, 0.015)
    box("Timeline axis", (0, axis_y, z + 0.005), (3 * pitch + 0.8, 0.05, 0.01), ink, 0)
    for i, seconds in enumerate(ticks):
        x = start_x + i * pitch
        box(f"Tick {seconds} s", (x, axis_y, z + 0.007), (0.06, 0.47, 0.014), ink, 0)
        _number(seconds, x, axis_y - 0.81, z + 0.015, ink)
    _number("s", 5.51, axis_y - 0.81, z + 0.015, ink)
    # Position both markers above the tick tips so the time labels remain visible.
    y = axis_y + 0.235 + d["marker_forward"] + side / 2
    flash = box("Flash marker", (start_x, y, z + t / 2), (side, side, t), yellow, 0.018)
    thunder = box("Sound marker", (0, y, z + t / 2), (side, side, t), lavender, 0.018)
    _bolt(flash, t / 2 + 0.004, ink)
    _sound(thunder, t / 2 + 0.018, ink)
    for marker in (flash, thunder):
        if not isclose(marker.location.z - marker.dimensions.z / 2, sheet.dimensions.z, abs_tol=0.00001):
            raise ValueError(f"{marker.name} must rest flat on the sheet")
        if marker.location.y + marker.dimensions.y / 2 >= sheet.dimensions.y / 2:
            raise ValueError(f"{marker.name} extends beyond the back of the sheet")
    for letter, delay in zip("ABC", d["trial_seconds"], strict=True):
        thunder.location.x = start_x + ticks.index(delay) * pitch
        separation = thunder.location.x - flash.location.x - (thunder.dimensions.x + flash.dimensions.x) / 2
        if not (
            separation > 0
            and abs(flash.location.x) + flash.dimensions.x / 2 < sheet.dimensions.x / 2
            and abs(thunder.location.x) + thunder.dimensions.x / 2 < sheet.dimensions.x / 2
        ):
            raise ValueError(f"The paper markers overlap or do not fit in trial {letter}")
        print(f"Trial {letter}: {delay} s, {separation:g} cm paper clearance at {pitch:g} cm between ticks")
    # The opening must not give away a result, so thunder waits on the table beside the sheet.
    thunder.location.x = (width + side) / 2 + 0.9
    thunder.location.z = t / 2
    table = material("Slate tabletop", (0.24, 0.34, 0.48), (5, 6, 6), 0.010)
    box("Table", (0, 0, -1), (80, 60, 2), table, 0.20)
    light((-8, -8, 25), (0, 0, 0), 5200, 13)
    light((10, 9, 19), (0, 0, 0), 2100, 12)
