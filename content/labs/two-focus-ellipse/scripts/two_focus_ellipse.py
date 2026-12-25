"""Check the ellipse traces and show one finished oval on its board with two pegs and the loop.

Purpose: Model how changing the gap between the same two foci changes the oval drawn by a pencil.
Scope: Dimensions are in centimetres. The skewer pegs are thinner than the pencil shaft. The looping string runs along
    the outside perimeter of those three round cross sections. Trace points are solved from its fixed length.
Usage: Run make model two-focus-ellipse or make render two-focus-ellipse from the repository root.
Outputs: Log each loop length and its trace widths and stage the taped board, A4 sheet, two pegs, resting pencil and
    relaxed cord. The opening shows the widest gap only, so it does not give away how the oval changes.
Failure: Raise an error if the loop length cannot be met, a peg is too short, or an oval leaves the sheet.
Used by: The local Blender workflow for the standalone two-focus ellipse card and its cover.
"""

from itertools import pairwise
from math import cos, dist, isclose, sin, tau

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _path(name, points, radius, finish):
    """Build a closed curve from the sampled trace or string centreline."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 2
    spline = curve.splines.new("POLY")
    spline.points.add(len(points) - 1)
    for vertex, point in zip(spline.points, points):
        vertex.co = (*point, 1)
    spline.use_cyclic_u = True
    obj = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(obj)
    curve.materials.append(finish)


def _taut_loop(shafts):
    """Follow the string round the outside of three round shafts given as x, y and contact radius."""
    cloud = sorted((x + r * cos(i * tau / 120), y + r * sin(i * tau / 120)) for x, y, r in shafts for i in range(120))
    outline = []
    for points in (cloud, cloud[::-1]):
        chain = []
        for p in points:
            while len(chain) > 1:
                (ax, ay), (bx, by) = chain[-2:]
                if (bx - ax) * (p[1] - ay) - (by - ay) * (p[0] - ax) > 0:
                    break
                chain.pop()
            chain.append(p)
        outline += chain[:-1]
    return outline


def _loop_length(shafts):
    """Measure the string round the three shafts."""
    outline = _taut_loop(shafts)
    return sum(dist(a, b) for a, b in pairwise([*outline, outline[0]]))


def _trace(gap, d):
    """Solve where the pencil stands in every direction while the loop keeps its length."""
    peg = d["peg_radius"] + d["cord_radius"]
    pencil = d["pencil_radius"] + d["cord_radius"]
    pegs = [(-gap / 2, 0, peg), (gap / 2, 0, peg)]
    points = []
    for i in range(160):
        x, y = cos(i * tau / 160), sin(i * tau / 160)
        low, high = 0.0, d["loop_length"]
        for _ in range(26):
            reach = (low + high) / 2
            if _loop_length([*pegs, (reach * x, reach * y, pencil)]) < d["loop_length"]:
                low = reach
            else:
                high = reach
        points.append(Vector((low * x, low * y, 0)))
    measured = _loop_length([*pegs, (*points[124][:2], pencil)])
    if not isclose(measured, d["loop_length"], abs_tol=0.004):
        raise ValueError(f"Expected {d['loop_length']:g} cm loop at {gap:g} cm gap; measured {measured:.3f} cm")
    if points[40].length <= d["pencil_radius"] + d["peg_radius"]:
        raise ValueError(f"{gap:g} cm focus gap leaves no space for the drawing pencil")
    widths = [2 * max(abs(p[axis]) for p in points) for axis in (0, 1)]
    if widths[0] + 0.07 >= d["paper"][0] or widths[1] + 0.07 >= d["paper"][1]:
        raise ValueError(f"Trace at {gap:g} cm focus gap leaves the A4 sheet")
    print(f"{gap:g} cm focus gap: taut loop {measured:.3f} cm, widths {widths[0]:.2f} × {widths[1]:.2f} cm")
    return points


def _relaxed_loop(length, half_width, height):
    """Lay the untensioned loop flat as an oval with the measured string length."""
    low, high = 0.0, half_width
    points = []
    for _ in range(40):
        depth = (low + high) / 2
        points = [Vector((half_width * cos(i * tau / 160), depth * sin(i * tau / 160), height)) for i in range(160)]
        if sum((b - a).length for a, b in pairwise([*points, points[0]])) < length:
            low = depth
        else:
            high = depth
    return points


def _shaft(name, start, end, radius, finish, *, start_radius=None, sides=32):
    """Place a cylindrical or tapered component between two points on its axis."""
    axis = end - start
    bpy.ops.mesh.primitive_cone_add(
        vertices=sides,
        radius1=radius if start_radius is None else start_radius,
        radius2=radius,
        depth=axis.length,
        location=(start + end) / 2,
        rotation=axis.to_track_quat("Z", "Y").to_euler(),
    )
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(finish)


def _add_board(d, top):
    """Stack two corrugated layers with taped edges under the sheet."""
    width, depth, thick = d["board"]
    if width < d["paper"][0] or depth < d["paper"][1]:
        raise ValueError("The sheet must lie fully on the board")
    card = material("Corrugated cardboard", (0.62, 0.42, 0.22), (20, 24, 8), 0.02)
    tape = material("Masking tape", (0.88, 0.73, 0.35), (24, 22, 12), 0.008)
    layer = thick / 2
    for i in range(2):
        box(f"Cardboard layer {i + 1}", (0, 0, layer * (i + 0.5)), (width, depth, layer - 0.02), card, 0.02)
    # Tape folds over every edge and covers one centimetre of both faces.
    for side in (-1, 1):
        box("Edge tape", (side * (width / 2 - 0.47), 0, thick / 2), (1, depth + 0.06, thick + 0.012), tape, 0.02)
        box("Edge tape", (0, side * (depth / 2 - 0.47), thick / 2), (width + 0.06, 1, thick + 0.012), tape, 0.02)
    sheet = material("Cream drawing paper", (0.9, 0.87, 0.74), (31, 31, 30), 0.003)
    box("Drawing paper", (0, 0, top - d["paper"][2] / 2), d["paper"], sheet, 0)


def _add_tools(d, gap, top):
    """Stand two pegs in the outer holes and rest the pencil on the sheet."""
    wood = material("Skewer wood", (0.72, 0.52, 0.30), (12, 10, 3), 0.012)
    ochre = material("Pencil lacquer", (0.94, 0.44, 0.014), (12, 12, 7), 0.005)
    cedar = material("Cedar", (0.69, 0.42, 0.24), (31, 22, 12), 0.01)
    lead = material("Graphite pencil", (0.043, 0.049, 0.062), (14, 14, 12), 0.002)
    free = d["peg_length"] - top
    if free < 2:
        raise ValueError(f"Only {free:.1f} cm of the peg stands above the paper, too little to pull it out")
    print(f"Peg {d['peg_length']:g} cm: {d['board'][2]:g} cm in the board, {free:.1f} cm above the paper")
    for side in (-1, 1):
        x = side * gap / 2
        _shaft("Skewer peg", Vector((x, 0, 0.01)), Vector((x, 0, d["peg_length"])), d["peg_radius"], wood)
    radius = d["pencil_radius"]
    tip = Vector((-3.5, -8.2, top + radius))
    along = Vector((cos(0.06), sin(0.06), 0))
    _shaft("Graphite point", tip, tip + 0.25 * along, radius * 0.23, lead, start_radius=0.005)
    _shaft("Cedar taper", tip + 0.25 * along, tip + 1.3 * along, radius, cedar, start_radius=radius * 0.23)
    _shaft("Drawing pencil", tip + 1.3 * along, tip + d["pencil_height"] * along, radius, ochre)


def assemble() -> None:
    """Check all focus gaps and render the widest-gap oval."""
    d = dimensions()
    # The sheet rests on the tape, a hair above the bare board.
    top = d["board"][2] + 0.006 + d["paper"][2]
    _add_board(d, top)
    box(
        "Table",
        (0, 0, -0.5),
        (115, 100, 1),
        material("Dark moss tabletop", (0.073, 0.20, 0.17), (8, 8, 12), 0.014),
        0.1,
    )
    ink = material("Dark blue trace", (0.047, 0.078, 0.16), (11, 12, 15), 0.002)
    string = material("Scarlet cotton", (0.73, 0.071, 0.035), (40, 35, 18), 0.007)
    box("Guide line", (0, 0, top + 0.002), (20, 0.06, 0.006), ink, 0)
    traces = {gap: _trace(gap, d) for gap in (*d["gaps"], d["challenge_gap"])}
    widest = d["gaps"][0]
    _path("Traced oval", [p + Vector((0, 0, top)) for p in traces[widest]], 0.05, ink)
    for spacing in d["gaps"][1:]:
        for side in (-1, 1):
            spot = Vector((side * spacing / 2, 0, top))
            _shaft("Pierced point", spot, spot + Vector((0, 0, 0.012)), 0.14, ink)
    relaxed = _relaxed_loop(d["loop_length"], widest / 2 + 0.5, top + d["cord_radius"])
    _path("Scarlet loop", relaxed, d["cord_radius"] * 1.5, string)
    _add_tools(d, widest, top)
    light((-20, -14, 33), (0, 0, 0), 17500, 25)
    light((17, 14, 22), (0, 0, 0), 8600, 20)
