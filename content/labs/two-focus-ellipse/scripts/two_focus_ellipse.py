"""Check three ellipse traces and show the taut loop around capped markers.

Purpose: Model how changing the gap between the same two foci changes the oval drawn by a pencil.
Scope: Dimensions are in centimetres. The marker barrels and pencil shaft have equal round cross sections at cord
    height. The looping string runs along the outside perimeter of those three cross sections.
Usage: Run make model two-focus-ellipse or make render two-focus-ellipse from the repository root.
Outputs: Log each assembled loop length and its trace widths and stage the A4 sheet, markers, pencil and cord.
Failure: Raise an error if the measured loop changes length, a pencil position leaves its trace, or an oval leaves the sheet.
Used by: The local Blender workflow for the standalone two-focus ellipse card and its cover.
"""

from itertools import pairwise
from math import atan2, cos, isclose, sin, sqrt, tau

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


def _taut_loop(centres, contact_radius):
    """Follow outside tangents and round contacts between three equal-radius shafts."""
    normals = []
    for left, right in pairwise([*centres, centres[0]]):
        delta = right - left
        normals.append(atan2(-delta.x, delta.y))
    points = []
    for i, centre in enumerate(centres):
        start = normals[i - 1]
        sweep = (normals[i] - start) % tau
        for step in range(33):
            angle = start + sweep * step / 32
            points.append(centre + contact_radius * Vector((cos(angle), sin(angle), 0)))
    return points


def _shaft(name, centre, bottom, top, radius, finish, *, tip_radius=None, sides=32):
    """Place an upright cylindrical or tapered component with known end heights."""
    bpy.ops.mesh.primitive_cone_add(
        vertices=sides,
        radius1=radius if tip_radius is None else tip_radius,
        radius2=radius,
        depth=top - bottom,
        location=(centre.x, centre.y, (bottom + top) / 2),
    )
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(finish)


def _draw_installation(d, foci, tip, finishes, paper_top):
    """Stage two capped markers and a pencil on the checked focus and trace points."""
    teal, cap, ochre, cedar, lead = finishes
    radius = d["shaft_radius"]
    height = d["marker_height"]
    for centre in foci:
        _shaft("Flat-bottomed marker", centre, paper_top, paper_top + height - 1.65, radius, teal)
        _shaft("Marker cap", centre, paper_top + height - 1.65, paper_top + height, radius + 0.045, cap)
    # The taper lies below the cord plane, so the string touches the full shaft radius.
    _shaft("Graphite point", tip, paper_top, paper_top + 0.12, radius * 0.23, lead, tip_radius=0.005)
    _shaft("Cedar taper", tip, paper_top + 0.12, paper_top + 0.53, radius, cedar, tip_radius=radius * 0.23, sides=6)
    _shaft("Drawing pencil", tip, paper_top + 0.53, paper_top + d["pencil_height"], radius, ochre)


def assemble() -> None:
    """Check all focus gaps and render the widest-gap setup with all three traces."""
    d = dimensions()
    paper = d["paper"]
    top = paper[2]
    backdrop = material("Dark moss tabletop", (0.073, 0.20, 0.17), (8, 8, 12), 0.014)
    sheet = material("Cream drawing paper", (0.9, 0.87, 0.74), (31, 31, 30), 0.003)
    string = material("Scarlet cotton", (0.73, 0.071, 0.035), (40, 35, 18), 0.007)
    teal = material("Marker barrel", (0.03, 0.39, 0.31), (22, 18, 8), 0.007)
    cap = material("Marker cap", (0.037, 0.20, 0.24), (18, 16, 8), 0.008)
    ochre = material("Pencil lacquer", (0.94, 0.44, 0.014), (12, 12, 7), 0.005)
    cedar = material("Cedar", (0.69, 0.42, 0.24), (31, 22, 12), 0.01)
    graphite = material("Graphite pencil", (0.043, 0.049, 0.062), (14, 14, 12), 0.002)
    traces = [
        material("Dark blue trace", (0.047, 0.078, 0.16), (11, 12, 15), 0.002),
        material("Slate trace", (0.10, 0.17, 0.29), (11, 12, 15), 0.002),
        material("Grey trace", (0.21, 0.25, 0.34), (11, 12, 15), 0.002),
    ]
    box("Drawing paper", (0, 0, top / 2), paper, sheet, 0)
    box("Table", (0, 0, -0.5), (115, 100, 1), backdrop, 0.1)
    contact = d["shaft_radius"] + d["cord_radius"]
    skeleton = d["loop_length"] - tau * contact
    for gap, finish in zip(d["gaps"], traces):
        semi_major = (skeleton - gap) / 2
        if semi_major - gap / 2 <= 2 * d["shaft_radius"]:
            raise ValueError(f"{gap:g} cm focus gap leaves no space for the drawing pencil")
        semi_minor = sqrt(semi_major**2 - (gap / 2) ** 2)
        points = [Vector((semi_major * cos(i * tau / 160), semi_minor * sin(i * tau / 160), top)) for i in range(160)]
        x_extent = max(abs(p.x) for p in points) + 0.033
        y_extent = max(abs(p.y) for p in points) + 0.033
        if x_extent >= paper[0] / 2 or y_extent >= paper[1] / 2:
            raise ValueError(f"Trace at {gap:g} cm focus gap leaves the A4 sheet")
        _path(f"Trace for {gap} cm focus gap", points, 0.033, finish)
        tip = points[124]
        h = top + d["cord_height"]
        left, right = Vector((-gap / 2, 0, h)), Vector((gap / 2, 0, h))
        loop = _taut_loop([left, Vector((tip.x, tip.y, h)), right], contact)
        measured = sum((b - a).length for a, b in pairwise([*loop, loop[0]]))
        if not isclose(measured, d["loop_length"], abs_tol=0.004):
            raise ValueError(f"Expected {d['loop_length']:g} cm loop at {gap:g} cm gap; measured {measured:.3f} cm")
        print(
            f"{gap:g} cm focus gap: taut loop {measured:.3f} cm, widths {2 * semi_major:.2f} × {2 * semi_minor:.2f} cm"
        )
        if gap == d["gaps"][0]:
            _path("Taut scarlet loop", loop, d["cord_radius"], string)
            _draw_installation(d, (left, right), tip, (teal, cap, ochre, cedar, graphite), top)
    light((-20, -14, 33), (0, 0, 0), 17500, 25)
    light((17, 14, 22), (0, 0, 0), 8600, 20)
