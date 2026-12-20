"""Build the hanging wire instrument before the first tap.

Purpose: Give the lab a model of its actual sounding object and its two listening cords,
    with both strings clear of the bar and the tabletop below the hanger.
Scope: Describe the wire frame, intact hook and paired support cords in centimetres.
    This is a geometric setup and does not simulate material vibration or hearing.
Usage: Run make model coat-hanger-bells for clearance evidence, or build the illustrated
    lab to render the same apparatus in the opening view.
Outputs: Add the hook, wire frame, cords, spoon and worktop to the current studio scene.
Failure: Raise ValueError if either suspension falls short or the hanger touches the table.
Used by: tools/studio.py for validation and rendering of the two opening views.
"""

from math import cos, isclose, pi, sin, sqrt

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _wire(name: str, points: list[tuple], radius: float, finish: bpy.types.Material) -> None:
    """Link one coated wire or cotton cord following a measured path."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 4
    curve.use_fill_caps = True
    spline = curve.splines.new("POLY")
    spline.points.add(len(points) - 1)
    for endpoint, point in zip(spline.points, points, strict=True):
        endpoint.co = (*point, 1)
    curve.materials.append(finish)
    bpy.context.collection.objects.link(bpy.data.objects.new(name, curve))


def assemble() -> None:
    """Check that the two suspension cords have equal spans and clear the table."""
    d = dimensions()
    half, bottom = d["width"] / 2, d["clearance"]
    top, hook = bottom + d["hanger_rise"], d["hook_radius"]
    radius, grip = 0.22, 8
    wire = material("Slate coating", (0.025, 0.06, 0.10), (9, 9, 9), 0.01, 0.31)
    cotton = material("Green cotton cords", (0.08, 0.40, 0.28), (17, 26, 17), 0.013)
    maple = material("Maple table", (0.64, 0.45, 0.28), (2, 10, 4), 0.007)
    beech = material("Beech spoon", (0.70, 0.49, 0.25), (2, 10, 4), 0.007)
    box("Table", (0, 0, -0.75), (110, 75, 1.5), maple, 0.15)
    profile = [(-half, 0, bottom), (-half, 0, bottom + 1), (0, 0, top), (half, 0, bottom + 1), (half, 0, bottom)]
    _wire("Lower frame", [*profile, profile[0]], radius, wire)
    arc = [(hook * cos(i * pi / 16), 0, top + hook + hook * sin(i * pi / 16)) for i in range(17)]
    _wire("Coated hook", [(0, 0, top), *arc], radius, wire)
    reach = half - d["tie_offset"]
    span = d["cord_cut"] - d["knot_and_grip"]
    fingers = material("Fingertips", (0.66, 0.31, 0.19), (9, 15, 11), 0.006)
    for sign in (-1, 1):
        start = (sign * reach, 0, bottom)
        end = (sign * grip, 0, bottom + sqrt(span**2 - (reach - grip) ** 2))
        if bottom <= radius or not isclose((Vector(end) - Vector(start)).length, span, abs_tol=0.001):
            raise ValueError("The hanger needs equal cords and a free lower bar.")
        _wire("Listening cord", [start, end], 0.125, cotton)
        box("Thumb holding cord", (end[0], -0.75, end[2]), (2.9, 1.5, 1.5), fingers, 0.65)
        box("Forefinger holding cord", (end[0], 0.66, end[2]), (3.4, 1.3, 1.3), fingers, 0.58)
    box("Spoon handle", (4, -11, 0.35), (24, 1.3, 0.7), beech, 0.3)
    box("Spoon bowl", (-11, -11, 0.45), (8, 4, 0.9), beech, 0.42)
    light((-22, -28, 63), (0, 0, 26), 5600, 22)
    light((30, 20, 54), (0, 0, 25), 4300, 25)
    print(f"Hanger span {2 * half:g} cm, matched cord spans {span:g} cm, tabletop clearance {bottom - radius:.2f} cm.")
