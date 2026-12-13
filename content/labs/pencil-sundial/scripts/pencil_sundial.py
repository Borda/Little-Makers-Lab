"""Build a tabletop sundial with the pencil point buried in modelling clay.

Purpose: Let the family see an upright pencil, a traced shadow and four example tip marks on one sheet.
Scope: Work in centimetres from the isolated lab's out/geometry.json. The light illustrates the last position
    only. Earlier marks are drawing coordinates, with no geographic or time model.
Usage: Run make model pencil-sundial or make render pencil-sundial at the repository root.
Outputs: Add the table, paper, pencil, clay, markings and directional light to the shared studio scene.
Failure: Reject parts that miss the paper, insufficient clay coverage and marks outside the usable page before
    the studio saves the scene. Blender and input failures propagate to the build.
Used by: tools/studio.py when preparing the illustrated pencil sundial.
"""

from itertools import combinations
from math import atan2, dist, isclose

import bpy
from mathutils import Vector
from studio import box, dimensions, material


def _bounds(obj):
    """Measure finished mesh vertices along world axes, including bevels."""
    mesh = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    points = [mesh.matrix_world @ vertex.co for vertex in mesh.data.vertices]
    return [(min(axis), max(axis)) for axis in zip(*points)]


def _check_fit(d, sheet, clay, pencil, marks):
    """Check the contact heights and clearance for the entire trail on the paper."""
    (left, right), (front, back), (base, paper) = _bounds(sheet)
    (x0, x1), (y0, y1), (floor, crown) = _bounds(clay)
    point, shaft, collar, eraser = map(_bounds, pencil)
    height = eraser[2][1] - point[2][0]
    if not (left < x0 < x1 < right and front < y0 < y1 < back):
        raise ValueError("The clay must sit entirely on the sheet")
    if not paper < shaft[2][0] < crown < shaft[2][1]:
        raise ValueError("The pointed end must stay inside the clay")
    for actual, expected in (
        (base, 0),
        (paper, floor),
        (point[2][0], paper),
        (point[2][1], shaft[2][0]),
        (crown - floor, d["clay_height"]),
        (shaft[2][1], collar[2][0]),
        (collar[2][1], eraser[2][0]),
        (height, d["pencil_length"]),
    ):
        if not isclose(actual, expected, abs_tol=0.00001):
            raise ValueError(f"Sundial fit: measured {actual:g} cm, expected {expected:g} cm")
    for part in (point, shaft, collar, eraser):
        if not (x0 < part[0][0] < part[0][1] < x1 and y0 < part[1][0] < part[1][1] < y1):
            raise ValueError("Keep the pencil within the footprint of its base")

    centres = []
    for mark in marks:
        (a, b), (c, e), (bottom, _) = _bounds(mark)
        if not (x1 < a < b < right and front < c < e < back and isclose(bottom, paper, abs_tol=0.00001)):
            raise ValueError("Each mark must lie on the exposed paper")
        centres.append(((a + b) / 2, (c + e) / 2))
    if len(centres) != 4 or any(dist(a, b) <= 0.3 for a, b in combinations(centres, 2)):
        raise ValueError("Show the starting dot and three separate readings")
    print(
        f"Sheet {right - left:g} x {back - front:g} cm, pencil {height:g} cm, clay {x1 - x0:g} x {crown - floor:g} cm"
    )
    print("Example distances from zero (cm):", [round(dist(centres[0], xy), 3) for xy in centres[1:]])


def assemble() -> None:
    """Place the pencil near a short edge and light the final mark along the sheet."""
    d = dimensions()
    length, width, z = d["paper"]
    x, radius, height = d["pencil_x"], d["pencil_radius"], d["pencil_length"]
    table = material("Teal wood", (0.014, 0.15, 0.21), (0.12, 4, 3), 0.025)
    paper = material("Warm white", (0.92, 0.91, 0.84), (22, 22, 22), 0.005)
    tape = material("Masking tape", (1, 0.67, 0.08), (5, 6, 6), 0.01)
    box("Desk", (0, 0, -1), (120, 110, 2), table, 0.1)
    sheet = box("A4", (0, 0, z / 2), d["paper"], paper, 0)
    for side in (-1, 1):
        box("Tape", (side * length / 2, side * width / 3, z + d["tape"][2] / 2), d["tape"], tape, 0)

    def cylinder(name, centre, r, depth, colour, sides=48):
        """Give each round part its own material and an editable local origin."""
        bpy.ops.mesh.primitive_cylinder_add(vertices=sides, radius=r, depth=depth, location=centre)
        part = bpy.context.object
        part.name = name
        part.data.materials.append(colour)
        return part

    blue = material("Soft clay", (0.02, 0.25, 0.72), (8, 8, 8), 0.055)
    h = d["clay_height"]
    clay = cylinder("Clay", (x, 0, z + h / 2), d["clay_radius"], h, blue)
    bevel = clay.modifiers.new("Hand pressed edge", "BEVEL")
    bevel.width = h * 0.44
    bevel.segments = 10
    yellow = material("Marigold lacquer", (1, 0.45, 0.008), (6, 6, 1), 0.005)
    silver = material("Ferrule", (0.44, 0.53, 0.64), (1, 1, 20), 0.01, 0.28)
    pink = material("Eraser", (0.84, 0.06, 0.12), (15, 15, 15), 0.02)
    bpy.ops.mesh.primitive_cone_add(vertices=6, radius1=0, radius2=radius, depth=1, location=(x, 0, z + 0.5))
    point = bpy.context.object
    point.name = "Buried point"
    top = z + height
    pencil = [
        point,
        cylinder("Pencil", (x, 0, z + height / 2), radius, height - 2, yellow, 6),
        cylinder("Ferrule", (x, 0, top - 0.7), radius, 0.6, silver),
        cylinder("Eraser", (x, 0, top - 0.2), radius, 0.4, pink),
    ]
    ink = material("Blue ink", (0.005, 0.04, 0.28), (12, 12, 12), 0.005)
    marks = [cylinder("Dot", (a, b, z + 0.006), 0.15, 0.012, ink) for a, b in d["marks"]]
    # Draw the outline of the first shadow, leaving the later dots visible below.
    end, offset = d["marks"][0]
    angle = atan2(offset, end - x)
    span = dist((x, 0), (end, offset))
    for side in (-1, 1):
        centre = ((x + end) / 2, offset / 2 + side * radius, z + 0.002)
        line = box("Trace", centre, (span, 0.065, 0.004), ink, 0)
        line.rotation_euler.z = angle
    box("Trace end", (end, offset, z + 0.002), (0.065, radius * 2, 0.004), ink, 0)
    _check_fit(d, sheet, clay, pencil, marks)

    last_x, last_y = d["marks"][-1]
    bpy.ops.object.light_add(type="SUN", location=(x - 20, 0, 12))
    sun = bpy.context.object
    sun.rotation_euler = Vector((last_x - x - radius, last_y, -height)).to_track_quat("-Z", "Y").to_euler()
    sun.data.energy = 5
    sun.data.angle = 0.009
