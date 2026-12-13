"""Assemble the folded paper kite and check its three string positions.

Purpose: Give the card an editable view of the curved wings, reinforced fold and hand-held cotton line.
Scope: Import dimensions from the builder's prepared centimetre data. The paper curl is representative and the
    line lies partly coiled to show its connection without expanding the camera to the full 1.5 metre length.
Usage: Run make model short-kite to check the geometry or make render short-kite to inspect the two views.
Outputs: Add the paper surfaces, perforated seam, staple, line and lighting to the studio before it saves.
Failure: Raise an error before publishing if the paper tips miss the staple, the holes interfere or the line does not fit.
Used by: The studio loader for the short-string kite experiment. The model describes placement and does not simulate flight.
"""

from itertools import pairwise
from math import cos, isclose, pi, sin, sqrt

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _mesh(name, points, faces, surface, thickness):
    """Add paper mesh with a small but visible edge thickness."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.update()
    paper = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(paper)
    paper.data.materials.append(surface)
    shell = paper.modifiers.new("Paper thickness", "SOLIDIFY")
    shell.thickness = thickness
    return paper


def _wing(d, side, surface):
    """Curve the near corner to the staple without replacing the nose with a sharp crease."""
    width, length = d["sheet_length"] / 2, d["sheet_width"]
    staple = d["staple_at"]
    segments = 32
    # Fit the near edge arc to one original A5 panel while preserving its two join points.
    unit_t = [index / segments for index in range(segments + 1)]
    height = 3.2
    tail_x = sqrt(width * width - height * height)
    low, high = 0.0, width
    for _ in range(26):
        bulge = (low + high) / 2
        edge = [Vector((side * bulge * sin(pi * t), staple * t, height * sin(pi * t))) for t in unit_t]
        if sum((end - start).length for start, end in pairwise(edge)) < width:
            low = bulge
        else:
            high = bulge
    if not isclose(sum((end - start).length for start, end in pairwise(edge)), width, abs_tol=0.00001):
        raise ValueError("Curved front edge must match the folded sheet width")
    if (edge[-1] - Vector((0, staple, 0))).length > 0.00001:
        raise ValueError("Both corners must reach the staple on the centre fold")

    points = []
    for u in unit_t:
        for t, front in zip(unit_t, edge, strict=True):
            rear = Vector((side * t * tail_x, length, height * t))
            coord = front.lerp(rear, u)
            points.append((coord.x, coord.y - length / 2, coord.z + 0.25))
    faces = [
        (low_corner, low_corner + 1, low_corner + segments + 2, low_corner + segments + 1)
        for row in range(segments)
        for col in range(segments)
        for low_corner in (row * (segments + 1) + col,)
    ]
    paper = _mesh("Curved paper wing", points, faces, surface, 0.035)
    for face in paper.data.polygons:
        face.use_smooth = True
    return paper


def _perforated_fold(d, tape):
    """Form real holes in the reinforced fold and measure their available line clearance."""
    diameter = 2 * d["hole_radius"]
    x = d["hole_edge_distance"]
    radius = d["hole_radius"]
    fold_y = d["sheet_width"] / 2
    holes = [position - fold_y for position in d["holes_at"]]
    if radius >= x or any(second - first <= diameter for first, second in pairwise(holes)):
        raise ValueError("Holes need paper margins between them and at the fold edge")
    # Narrow patches around each hole leave the circular opening empty in both paper layers.
    margin = 0.5
    radii = [Vector((cos(index * pi / 8), sin(index * pi / 8), 0)) for index in range(16)]
    start, stop = holes[0] - margin, holes[-1] + margin
    for middle in holes:
        centre = Vector((x, middle, 0.25))
        opening = [centre + direction * radius for direction in radii]
        outline = [centre + direction * (margin / max(abs(direction.x), abs(direction.y))) for direction in radii]
        _mesh(
            "Reinforced tow hole",
            [*opening, *outline],
            [(i, (i + 1) % 16, (i + 1) % 16 + 16, i + 16) for i in range(16)],
            tape,
            0.10,
        )
        measured = (opening[0] - opening[8]).length
        if not isclose(measured, diameter, abs_tol=0.00001) or measured <= 2 * d["line_radius"]:
            raise ValueError("The line must pass through each measured tow hole")
    box(
        "Tape near staple",
        (x, (d["staple_at"] - fold_y + start) / 2, 0.21),
        (1, start - d["staple_at"] + fold_y, 0.1),
        tape,
        0,
    )
    return [Vector((x, hole, 0.28)) for hole in holes], stop


def _punch_wings(wings, holes, radius):
    """Continue each opening through the paper overlapped by the tape."""
    for wing in wings:
        with bpy.context.temp_override(object=wing):
            bpy.ops.object.modifier_apply(modifier="Paper thickness")
    for position in holes:
        centre = (position.x, position.y, 3)
        bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=radius, depth=10, location=centre)
        cutter = bpy.context.object
        for wing in wings:
            cut = wing.modifiers.new("Punch through paper", "BOOLEAN")
            cut.object = cutter
            with bpy.context.temp_override(object=wing):
                bpy.ops.object.modifier_apply(modifier=cut.name)
            hit, *_ = wing.ray_cast(Vector(centre), Vector((0, 0, -1)))
            if hit:
                raise ValueError(f"Paper blocks tow hole at {position.y:g} cm")
        bpy.data.objects.remove(cutter, do_unlink=True)


def _loose_line(tie, length, radius, twine):
    """Store the full tow line in a loose tabletop spiral with its tied end visible."""
    start = Vector((12.5, -12, radius))
    turns = 5
    spiral = []
    for step in range(201):
        t = step / 200
        angle = 2 * pi * turns * t
        r = 1.3 + 4.5 * t
        spiral.append(Vector((r * cos(angle) - 1.3, r * sin(angle), 0)))
    coil_length = sum((p - q).length for p, q in pairwise(spiral))
    scale = (length - (start - tie).length) / coil_length
    points = [tie, *(start + point * scale for point in spiral)]
    if scale <= 0 or not isclose(sum((p - q).length for p, q in pairwise(points)), length, abs_tol=0.0001):
        raise ValueError("Coiled line must still have the full tow length")
    curve = bpy.data.curves.new("Full tow line", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    path = curve.splines.new("POLY")
    path.points.add(len(points) - 1)
    for vertex, point in zip(path.points, points, strict=True):
        vertex.co = (*point, 1)
    cord = bpy.data.objects.new("Cotton line", curve)
    bpy.context.collection.objects.link(cord)
    cord.data.materials.append(twine)


def assemble() -> None:
    """Check the staple, reinforced holes and same line used in all three trials."""
    d = dimensions()
    yellow = material("Saffron paper", (0.95, 0.52, 0.026), (16, 16, 16), 0.009)
    tape = material("Pale reinforced fold", (0.99, 0.74, 0.33), (13, 13, 13), 0.006)
    twine = material("Dark teal cotton line", (0.026, 0.20, 0.18), (30, 30, 30), 0.005)
    steel = material("Staple", (0.42, 0.45, 0.48), (22, 22, 22), 0.004)
    wings = [_wing(d, side, yellow) for side in (-1, 1)]
    holes, end_tape = _perforated_fold(d, tape)
    if not d["staple_at"] < d["holes_at"][0] or end_tape >= d["sheet_width"] / 2:
        raise ValueError("The three tow holes must lie behind the staple and before the trailing edge")
    _punch_wings(wings, holes, d["hole_radius"])
    staple = d["staple_at"] - d["sheet_width"] / 2
    box("Staple crown", (0, staple, 0.37), (0.40, 0.10, 0.10), steel, 0.035)
    _loose_line(holes[1], d["line_length"], d["line_radius"], twine)
    print(f"Staple {d['staple_at']:g} cm; holes {d['holes_at']} cm from nose; line {d['line_length']:g} cm")
    worktop = material("Blue craft table", (0.36, 0.56, 0.65), (8, 8, 8), 0.007)
    box("Table", (0, 0, -1), (160, 150, 2), worktop, 0.12)
    light((-30, -22, 36), (0, 0, 1), 17000, 32)
    light((25, 16, 28), (0, 0, 1), 8500, 25)
