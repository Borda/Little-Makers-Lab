"""Check three ellipse traces and show one finished oval with its two markers and loop.

Purpose: Model how changing the gap between the same two foci changes the oval drawn by a pencil.
Scope: Dimensions are in centimetres. The marker barrels and pencil shaft have equal round cross sections at cord
    height. The looping string runs along the outside perimeter of those three cross sections.
Usage: Run make model two-focus-ellipse or make render two-focus-ellipse from the repository root.
Outputs: Log each assembled loop length and its trace widths and stage the A4 sheet, standing markers, resting pencil and relaxed cord.
    The opening shows the widest gap only, so it does not give away how the oval changes.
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


def _draw_tools(d, foci, finishes, paper_top):
    """Stand two capped markers on their points and rest the pencil on the sheet."""
    teal, cap, ochre, cedar, lead = finishes
    radius = d["shaft_radius"]
    height = d["marker_height"]
    for centre in foci:
        foot = Vector((centre.x, centre.y, paper_top))
        neck = foot + Vector((0, 0, height - 1.65))
        _shaft("Flat-bottomed marker", foot, neck, radius, teal)
        _shaft("Marker cap", neck, foot + Vector((0, 0, height)), radius + 0.045, cap)
    tip = Vector((-3.5, -7.4, paper_top + radius))
    along = Vector((cos(0.1), sin(0.1), 0))
    _shaft("Graphite point", tip, tip + 0.25 * along, radius * 0.23, lead, start_radius=0.005)
    _shaft("Cedar taper", tip + 0.25 * along, tip + 1.3 * along, radius, cedar, start_radius=radius * 0.23)
    _shaft("Drawing pencil", tip + 1.3 * along, tip + d["pencil_height"] * along, radius, ochre)


def assemble() -> None:
    """Check all focus gaps and render the widest-gap oval."""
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
    trace = material("Dark blue trace", (0.047, 0.078, 0.16), (11, 12, 15), 0.002)
    box("Drawing paper", (0, 0, top / 2), paper, sheet, 0)
    box("Guide line", (0, 0, top + 0.002), (20, 0.06, 0.006), trace, 0)
    box("Table", (0, 0, -0.5), (115, 100, 1), backdrop, 0.1)
    contact = d["shaft_radius"] + d["cord_radius"]
    skeleton = d["loop_length"] - tau * contact
    for gap in d["gaps"]:
        semi_major = (skeleton - gap) / 2
        if semi_major - gap / 2 <= 2 * d["shaft_radius"]:
            raise ValueError(f"{gap:g} cm focus gap leaves no space for the drawing pencil")
        semi_minor = sqrt(semi_major**2 - (gap / 2) ** 2)
        points = [Vector((semi_major * cos(i * tau / 160), semi_minor * sin(i * tau / 160), top)) for i in range(160)]
        x_extent = max(abs(p.x) for p in points) + 0.033
        y_extent = max(abs(p.y) for p in points) + 0.033
        if x_extent >= paper[0] / 2 or y_extent >= paper[1] / 2:
            raise ValueError(f"Trace at {gap:g} cm focus gap leaves the A4 sheet")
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
            _path("Traced oval", points, 0.05, trace)
            for spacing in d["gaps"][1:]:
                for side in (-1, 1):
                    spot = Vector((side * spacing / 2, 0, top))
                    _shaft("Marked point", spot, spot + Vector((0, 0, 0.012)), 0.12, trace)
            relaxed = _relaxed_loop(d["loop_length"], gap / 2 + 0.65, top + d["cord_radius"])
            _path("Scarlet loop", relaxed, d["cord_radius"] * 1.5, string)
            _draw_tools(d, (left, right), (teal, cap, ochre, cedar, graphite), top)
    light((-20, -14, 33), (0, 0, 0), 17500, 25)
    light((17, 14, 22), (0, 0, 0), 8600, 20)
