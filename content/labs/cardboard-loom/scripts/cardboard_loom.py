"""Weave three contrasting rows on a taped cardboard loom.

Purpose: Let readers trace a single missed dip across the middle of the bottom row.
    The opening leaves the third strand beside the card, so the result stays open.
Scope: Make a static assembly in centimetres from the studio's out/geometry.json. Smooth bends
    account for yarn used at crossings. The model omits fibre compression and tension.
Usage: Run make model cardboard-loom or make render cardboard-loom at the repository root.
Outputs: Add the card, seven warp strands, two woven wefts, one loose weft, tape, table and
    lights to Blender and report the checked crossings of all three rows to the build log.
Failure: Raise ValueError before export on an impossible cut length, missed tape contact or
    incorrect weave.
Used by: tools/studio.py during preparation of the model and both illustrated views.
"""

from itertools import pairwise
from math import cos, dist, isclose, pi

import bpy
from studio import box, dimensions, light, material


def _profile(centres, raised, spacing, height, length):
    """Allocate spare length to equal tails after bending over the crossing strands."""
    points = []
    for centre, lift in zip(centres, raised, strict=True):
        for i in range(-16, 16):
            z = height * (1 + cos(pi * i / 16)) / 2 if lift else 0
            points.append((centre + spacing * i / 32, z))
    points.append((centres[-1] + spacing / 2, 0))
    tail = (length - sum(dist(a, b) for a, b in pairwise(points))) / 2
    if tail <= 0:
        raise ValueError(f"{length} cm leaves no spare ends")
    return [(points[0][0] - tail, 0), *points, (points[-1][0] + tail, 0)]


def _strand(name, position, profile, base, diameter, colour):
    """Return the finished surface vertices for checking over and under passes."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = diameter / 2
    curve.use_fill_caps = True
    spline = curve.splines.new("POLY")
    spline.points.add(len(profile) - 1)
    for point, (offset, lift) in zip(spline.points, profile):
        x, y = (position, offset) if name == "Warp" else (offset, position)
        point.co = (x, y, base + diameter / 2 + lift, 1)
    yarn = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(yarn)
    yarn.data.materials.append(colour)
    evaluated = yarn.evaluated_get(bpy.context.evaluated_depsgraph_get())
    mesh = evaluated.to_mesh()
    vertices = [v.co.copy() for v in mesh.vertices]
    evaluated.to_mesh_clear()
    return vertices


def _section(vertices, axis, offset):
    """Read the top and bottom of one yarn cross-section in a perpendicular plane."""
    heights = [v.z for v in vertices if isclose(v[axis], offset, abs_tol=0.0001)]
    if not heights:
        raise ValueError(f"Missing strand at {offset} cm")
    return min(heights), max(heights)


def _show_two_rows(columns, rows, over, base, d, blue, orange) -> None:
    """Swap the checked weave for the opening, where the third strand lies in front of the card."""
    for obj in [o for o in bpy.data.objects if o.name.split(".")[0] in ("Warp", "Weft")]:
        bpy.data.objects.remove(obj)
    step, diameter = d["spacing"], d["diameter"]
    for i, x in enumerate(columns):
        raised = [j > 0 and not row[i] for j, row in enumerate(over)]
        _strand("Warp", x, _profile(rows, raised, step, diameter, d["warp_length"]), base, diameter, blue)
    for y, row in list(zip(rows, over, strict=True))[1:]:
        _strand("Weft", y, _profile(columns, row, step, diameter, d["weft_length"]), base, diameter, orange)
    half = d["weft_length"] / 2
    _strand("Weft", -d["card"][1] / 2 - 1.2, [(-half, 0), (half, 0)], 0, diameter, orange)


def assemble() -> None:
    """Check all twenty-one crossings and both strips holding the warp ends down."""
    d = dimensions()
    width, height, base = d["card"]
    step, diameter = d["spacing"], d["diameter"]
    kraft = material("Kraft board", (0.65, 0.38, 0.17), (9, 18, 30), 0.036)
    box("Loom", (0, 0, base / 2), (width, height, base), kraft, 0.048)
    blue = material("Blue wool", (0.008, 0.083, 0.37), (38, 15, 38), 0.055)
    orange = material("Tangerine wool", (1, 0.145, 0.006), (15, 38, 38), 0.055)
    yellow = material("Masking tape", (1, 0.75, 0.23), (22, 22, 22), 0.008)
    columns = [i * step for i in range(-3, 4)]
    rows = [-step, 0, step]
    # The orange weft goes above the fourth blue strand only in the altered
    # bottom row and the reversed middle row. Read rows from the near edge.
    over = [[i % 2 == j % 2 or (j == 0 and i == 3) for i in range(7)] for j in range(3)]
    warps = []
    for i, x in enumerate(columns):
        profile = _profile(rows, [not row[i] for row in over], step, diameter, d["warp_length"])
        warps.append(_strand("Warp", x, profile, base, diameter, blue))

    centres = [(min(v.x for v in warp) + max(v.x for v in warp)) / 2 for warp in warps]
    if any(not isclose(b - a, step, abs_tol=0.0001) for a, b in pairwise(centres)):
        raise ValueError("Check warp spacing")
    if centres[-1] + diameter / 2 > width / 2 or d["weft_length"] > width:
        raise ValueError("Yarn exceeds the card width")

    # Check the measured weave against the expected pattern, in reading order.
    patterns = []
    for y, row in zip(rows, over):
        profile = _profile(columns, row, step, diameter, d["weft_length"])
        weft = _strand("Weft", y, profile, base, diameter, orange)
        pattern = ""
        for x, warp in zip(columns, warps):
            a = _section(warp, 1, y)
            b = _section(weft, 0, x)
            lower, upper = sorted((a, b))
            if not isclose(lower[0], base, abs_tol=0.0001) or not isclose(lower[1], upper[0], abs_tol=0.0001):
                raise ValueError(f"Check yarn contact at {x}, {y} cm")
            pattern += "+" if b == upper else "-"
        patterns.append(pattern)
    if patterns[::-1] != ["+-+-+-+", "-+-+-+-", "+-+++-+"]:
        raise ValueError(f"Unexpected orange passes {patterns[::-1]}")

    length, depth = d["tape"]
    profile = _profile(columns, [True] * 7, step, diameter, length)
    for side in (-1, 1):
        centre = side * (height / 2 - depth / 2 - 0.2)
        vertices = [(x, centre + dy, base + z) for x, z in profile for dy in (-depth / 2, depth / 2)]
        mesh = bpy.data.meshes.new("Tape")
        mesh.from_pydata(vertices, [], [(i, i + 2, i + 3, i + 1) for i in range(0, len(vertices) - 2, 2)])
        tape = bpy.data.objects.new("Tape", mesh)
        bpy.context.collection.objects.link(tape)
        tape.data.materials.append(yellow)
        tape.modifiers.new("Backing", "SOLIDIFY").thickness = 0.012
        tape.modifiers[0].offset = 1
        for x, warp in zip(columns, warps):
            end = max(side * v.y for v in warp)
            underside, _ = _section([v.co for v in mesh.vertices], 0, x)
            if end < abs(centre) + depth / 2 or end > height / 2 or abs(x) + diameter / 2 > profile[-1][0]:
                raise ValueError("Check tape coverage at the warp ends")
            if not isclose(underside, _section(warp, 1, side * end)[1], abs_tol=0.0001):
                raise ValueError("Tape must rest on the yarn")
    print(f"Loom: orange above (+) or below (-) from top {patterns[::-1]}, 14 taped ends at {step} cm spacing")
    _show_two_rows(columns, rows, over, base, d, blue, orange)
    table = material("Blue tabletop", (0.14, 0.38, 0.57), (4, 4, 4), 0.015)
    box("Table", (0, 0, -1), (100, 100, 2), table, 0)
    light((-12, -9, 21), (0, 0, 0), 3600, 12)
    light((10, 6, 18), (0, 0, 0), 1500, 16)
