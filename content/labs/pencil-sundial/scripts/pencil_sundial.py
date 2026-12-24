"""Build a tabletop sundial with the pencil point buried in modelling clay.

Purpose: Let the family see an upright pencil, the first traced shadow, its zero dot and a guess cross on one sheet.
Scope: Work in centimetres from the isolated lab's out/geometry.json. The light illustrates the start of the
    test. Later marks are only checked for room on the sheet, with no geographic or time model.
Usage: Run make model pencil-sundial or make render pencil-sundial at the repository root.
Outputs: Add the table, paper, pencil, clay, markings and directional light to the shared studio scene.
Failure: Reject parts that miss the paper, insufficient clay coverage and marks outside the usable page before
    the studio saves the scene. Blender and input failures propagate to the build.
Used by: tools/studio.py when preparing the illustrated pencil sundial.
"""

from itertools import combinations
from math import atan2, dist, isclose, pi

import bpy
from geometry import mesh_bounds
from mathutils import Vector
from studio import box, dimensions, material


def _check_fit(d, sheet, clay, pencil, dot):
    """Check the contact heights and clearance for the entire trail on the paper."""
    (left, right), (front, back), (base, paper) = mesh_bounds(sheet)
    (x0, x1), (y0, y1), (floor, crown) = mesh_bounds(clay)
    point, shaft, collar, eraser = map(mesh_bounds, pencil)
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

    (a, b), (c, e), (bottom, _) = mesh_bounds(dot)
    if not isclose(bottom, paper, abs_tol=0.00001):
        raise ValueError("The zero dot must lie on the paper")
    if dist(((a + b) / 2, (c + e) / 2), d["marks"][0]) > 0.001:
        raise ValueError("The zero dot must sit at the tip of the first shadow")
    half = (b - a) / 2
    for x, y in (*d["marks"], d["guess"]):
        if not (x1 < x - half < x + half < right and front < y - half < y + half < back):
            raise ValueError("Each mark must lie on the exposed paper")
    if len(d["marks"]) != 4 or any(dist(p, q) <= 0.3 for p, q in combinations(d["marks"], 2)):
        raise ValueError("Leave room for the starting dot and three separate readings")
    print(
        f"Sheet {right - left:g} x {back - front:g} cm, pencil {height:g} cm, clay {x1 - x0:g} x {crown - floor:g} cm"
    )
    print("Example distances from zero (cm):", [round(dist(d["marks"][0], xy), 3) for xy in d["marks"][1:]])


def assemble() -> None:
    """Place the pencil near a short edge and light the first shadow along the sheet."""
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
    ink = material("Teal ink", (0.003, 0.1, 0.09), (12, 12, 12), 0.005)
    end, offset = d["marks"][0]
    dot = cylinder("Dot", (end, offset, z + 0.006), 0.25, 0.012, ink)
    bpy.ops.mesh.primitive_torus_add(location=(end, offset + 1.3, z + 0.004), major_radius=0.55, minor_radius=0.12)
    zero = bpy.context.object
    zero.name = "Written zero"
    zero.scale = (0.75, 1.1, 0.03)
    zero.data.materials.append(ink)
    for turn in (-1, 1):
        stroke = box("Guess cross", (*d["guess"], z + 0.002), (1.7, 0.16, 0.004), ink, 0)
        stroke.rotation_euler.z = turn * pi / 4
    # Draw the outline of the first shadow. The later dots stay hidden, because they are the child's result.
    angle = atan2(offset, end - x)
    span = dist((x, 0), (end, offset))
    for side in (-1, 1):
        centre = ((x + end) / 2, offset / 2 + side * radius, z + 0.002)
        line = box("Trace", centre, (span, 0.1, 0.004), ink, 0)
        line.rotation_euler.z = angle
    box("Trace end", (end, offset, z + 0.002), (0.065, radius * 2, 0.004), ink, 0)
    _check_fit(d, sheet, clay, pencil, dot)

    bpy.ops.object.light_add(type="SUN", location=(x - 20, 0, 12))
    sun = bpy.context.object
    sun.rotation_euler = Vector((end - x - radius, offset, -height)).to_track_quat("-Z", "Y").to_euler()
    sun.data.energy = 5
    sun.data.angle = 0.009
