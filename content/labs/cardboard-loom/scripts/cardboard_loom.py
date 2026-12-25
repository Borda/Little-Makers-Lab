"""Weave three contrasting rows on a notched cardboard loom with two raised bars.

Purpose: Let readers trace a single missed dip across the middle of the bottom row.
    The opening leaves the third strand on the shuttle, so the result stays open.
Scope: Make a static assembly in centimetres from the studio's out/geometry.json. One blue yarn
    runs through all notches and over both bars. Smooth bends account for the orange yarn used
    at crossings. The model omits fibre compression, tension and glue strength.
Usage: Run make model cardboard-loom or make render cardboard-loom at the repository root.
Outputs: Add the notched card, two bars, the wound yarn, two woven wefts, the loaded shuttle,
    tape, table and lights to Blender. Report the checked yarn length, the room for the shuttle
    and the crossings of all three rows to the build log.
Failure: Raise ValueError before export when the yarn is too short, the shuttle does not fit,
    a bar covers a notch or a row has the wrong weave.
Used by: tools/studio.py during preparation of the model and both illustrated views.
"""

from itertools import pairwise
from math import cos, dist, isclose, pi, sqrt

import bpy
from studio import box, dimensions, light, material

BACKING = 0.02
TAIL = 4
# Centimetres a slightly tilted yarn section may differ from an upright one.
PLAY = 0.004
COLUMNS = range(-3, 4)
# The orange weft goes above the fourth blue strand only in the reversed middle row and the
# altered bottom row. Rows run from the far edge to the near one.
OVER = ["+-+-+-+", "-+-+-+-", "+-+++-+"]


def _prism(name, outline, low, high, surface) -> None:
    """Raise a flat outline, listed anticlockwise, to a sheet between two heights."""
    n = len(outline)
    vertices = [(x, y, z) for z in (low, high) for x, y in outline]
    sides = [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], [tuple(reversed(range(n))), tuple(range(n, 2 * n)), *sides])
    sheet = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(sheet)
    sheet.data.materials.append(surface)


def _strand(name, points, diameter, colour):
    """Lay yarn along points and return its surface vertices for checking the passes."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = diameter / 2
    curve.use_fill_caps = True
    spline = curve.splines.new("POLY")
    spline.points.add(len(points) - 1)
    for point, place in zip(spline.points, points, strict=True):
        point.co = (*place, 1)
    yarn = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(yarn)
    yarn.data.materials.append(colour)
    evaluated = yarn.evaluated_get(bpy.context.evaluated_depsgraph_get())
    mesh = evaluated.to_mesh()
    vertices = [v.co.copy() for v in mesh.vertices]
    evaluated.to_mesh_clear()
    return vertices


def _length(points) -> float:
    """Add up the straight pieces of a path."""
    return sum(dist(a, b) for a, b in pairwise(points))


def _heights(vertices, axis, x, y, reach):
    """Read the bottom and top of one yarn where it crosses another at x, y."""
    spot = (x, y)
    found = [
        v.z
        for v in vertices
        if isclose(v[axis], spot[axis], abs_tol=PLAY) and abs(v[1 - axis] - spot[1 - axis]) < reach
    ]
    if not found:
        raise ValueError(f"Missing strand at {x}, {y} cm")
    return min(found), max(found)


def _card_outline(d):
    """List the card edge with a narrow notch at every mark, anticlockwise from the near left corner."""
    width, height, _ = d["card"]
    half, depth = d["slit_width"] / 2, d["slit"]
    near = [(-width / 2, -height / 2)]
    for i in COLUMNS:
        x = i * d["spacing"]
        near += [
            (x - half, -height / 2),
            (x - half, depth - height / 2),
            (x + half, depth - height / 2),
            (x + half, -height / 2),
        ]
    near.append((width / 2, -height / 2))
    return near + [(-x, -y) for x, y in near]


def _wound(d, back, front, raised):
    """Follow the blue yarn from its first taped end to the last one behind the card."""
    hold = d["card"][1] / 2 - d["slit"] + d["diameter"] / 2
    outer = d["card"][1] / 2 - d["bar_inset"]
    ys = [hold, hold, outer, outer - d["bar"][1], d["spacing"], 0, -d["spacing"]]
    ys += [d["bar"][1] - outer, -outer, -hold, -hold]
    zs = [back, front, *[raised] * 7, front, back]
    points = [(COLUMNS[0] * d["spacing"], hold - TAIL, back)]
    for i in COLUMNS:
        run = [(i * d["spacing"], y, z) for y, z in zip(ys, zs, strict=True)]
        points += run if (i - COLUMNS[0]) % 2 == 0 else run[::-1]
    points.append((COLUMNS[-1] * d["spacing"], TAIL - hold, back))
    return points


def _woven(d, y, pattern, low, high):
    """Bend a weft over and under the straight blue strands and let both free ends sink."""
    step = d["spacing"]
    levels = [low, *(high if mark == "+" else low for mark in pattern), low]
    points = []
    for (i, a), b in zip(enumerate(levels), levels[1:], strict=False):
        points += [((i - 4 + t / 16) * step, a + (b - a) * (1 - cos(pi * t / 16)) / 2) for t in range(16)]
    points.append((4 * step, low))
    edge = d["card"][0] / 2 + d["diameter"]
    points = [(-edge, low), *points, (edge, low)]
    spare = (d["weft_length"] - _length(points)) / 2
    if spare < 1:
        raise ValueError(f"Only {spare:.1f} cm of orange yarn hangs over the side")
    drop = low - d["diameter"]
    reach = edge + sqrt(spare**2 - drop**2)
    return [(x, y, z) for x, z in [(-reach, low - drop), *points, (reach, low - drop)]]


def _check_parts(d, points) -> float:
    """Return the spare blue yarn after checking notches, bars and the shuttle."""
    spare = d["warp_length"] - _length(points)
    if spare < 5:
        raise ValueError(f"Blue yarn needs {_length(points):.1f} cm and some spare")
    if d["slit_width"] >= d["diameter"]:
        raise ValueError("The notch is too wide to grip the yarn")
    if d["bar_inset"] < d["slit"] + d["diameter"]:
        raise ValueError("A bar would cover the notches")
    length, width, thickness = d["shuttle"]
    if thickness + d["diameter"] / 2 >= d["bar"][2]:
        raise ValueError("The shuttle does not slide under the blue yarn")
    if length < 6 * d["spacing"] + 2 or width > d["spacing"] - d["diameter"]:
        raise ValueError("The shuttle must span all strands and pass between two rows")
    opening = d["card"][1] - 2 * (d["bar_inset"] + d["bar"][1])
    if opening < 2 * d["spacing"] + width:
        raise ValueError("Three rows do not fit between the bars")
    return spare


def _load_shuttle(d, thin, orange) -> None:
    """Lay the shuttle in front of the card with the third strand caught in its slit."""
    length, width, thick = d["shuttle"]
    left, y, half = -length / 2, -d["card"][1] / 2 - 1.5, width / 2
    slit = left + d["shuttle_slit"]
    tip = [(length / 2 - 1 + cos(a * pi / 16), y - half * cos(pi / 2 - a * pi / 16) * -1) for a in range(-8, 9)]
    outline = [(left, y - half), *tip, (left, y + half), (left, y + 0.03), (slit, y + 0.03), (slit, y - 0.03)]
    _prism("Shuttle", [*outline, (left, y - 0.03)], 0, thick, thin)
    r = d["diameter"] / 2
    turn = 0.6
    points = [(slit, y, thick + r), (left - 0.2, y, thick + r)]
    points += [
        (left - 0.2 - turn * cos(a * pi / 12), y - turn - turn * -1 * cos(pi / 2 - a * pi / 12), r)
        for a in range(5, -7, -1)
    ]
    rest = d["weft_length"] - _length(points)
    points.append((points[-1][0] + rest, points[-1][1], r))
    _strand("Weft", points, d["diameter"], orange)


def assemble() -> None:
    """Check the parts and all twenty-one crossings, then show two rows and the loaded shuttle."""
    d = dimensions()
    _, height, thick = d["card"]
    step, diameter = d["spacing"], d["diameter"]
    r = diameter / 2
    kraft = material("Kraft board", (0.65, 0.38, 0.17), (9, 18, 30), 0.036)
    pale = material("Pale board", (0.8, 0.56, 0.31), (9, 18, 30), 0.036)
    thin = material("Cream board", (0.93, 0.86, 0.7), (4, 8, 12), 0.01)
    blue = material("Blue wool", (0.008, 0.083, 0.37), (38, 15, 38), 0.055)
    orange = material("Tangerine wool", (1, 0.145, 0.006), (15, 38, 38), 0.055)
    yellow = material("Masking tape", (1, 0.75, 0.23), (22, 22, 22), 0.008)

    # The card rests on the yarn that crosses its back from notch to notch.
    under = BACKING + diameter
    face = under + thick
    raised = face + d["bar"][2]
    _prism("Loom", _card_outline(d), under, face, kraft)
    for side in (-1, 1):
        y = side * (height / 2 - d["bar_inset"] - d["bar"][1] / 2)
        box("Bar", (0, y, face + d["bar"][2] / 2), tuple(d["bar"]), pale, 0.03)

    path = _wound(d, BACKING + r, face + r, raised + r)
    spare = _check_parts(d, path)
    warp = _strand("Warp", path, diameter, blue)
    length, depth = d["tape"]
    for side in (-1, 1):
        centre = side * (height / 2 - d["slit"] - 1 - depth / 2)
        if TAIL < 1 + depth + r:
            raise ValueError("The tape does not cover the yarn end")
        box("Tape", (-side * 3 * step, centre, BACKING / 2), (length, depth, BACKING), yellow, 0)

    # A dipping weft touches the card and a passing one lies on the blue strand.
    low, high = raised - r, raised + diameter + r
    rows = [step, 0, -step]
    for y, pattern in zip(rows, OVER, strict=True):
        weft = _strand("Check", _woven(d, y, pattern, low, high), diameter, orange)
        found = ""
        for i in COLUMNS:
            a = _heights(warp, 1, i * step, y, diameter)
            b = _heights(weft, 0, i * step, y, diameter)
            lower, upper = sorted((a, b))
            if not isclose(lower[1], upper[0], abs_tol=PLAY) or b[0] < face - PLAY:
                raise ValueError(f"Check yarn contact at {i * step}, {y} cm")
            found += "+" if b == upper else "-"
        if found != pattern:
            raise ValueError(f"Unexpected orange passes {found}")
    for obj in [o for o in bpy.data.objects if o.name.startswith("Check")]:
        bpy.data.objects.remove(obj)
    runs = [max(len(run) for run in pattern.split("-")) for pattern in OVER]
    print(
        f"Loom: orange above (+) or below (-) from top {OVER}, longest runs {runs}, "
        f"{raised - face:.2f} cm under the blue yarn for a {d['shuttle'][2]} cm shuttle, "
        f"{d['warp_length'] - spare:.1f} of {d['warp_length']} cm blue yarn used in 14 notches"
    )

    for y, pattern in list(zip(rows, OVER, strict=True))[:2]:
        _strand("Weft", _woven(d, y, pattern, low, high), diameter, orange)
    _load_shuttle(d, thin, orange)
    table = material("Blue tabletop", (0.14, 0.38, 0.57), (4, 4, 4), 0.015)
    box("Table", (0, 0, -1), (100, 100, 2), table, 0)
    light((-12, -9, 21), (0, 0, 0), 3600, 12)
    light((10, 6, 18), (0, 0, 0), 1500, 16)
