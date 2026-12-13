"""Build the paper triangles and fit their detached corner pieces together.

Purpose: Give the publication three dimensioned paper samples and verify the assembled corner geometry.
Scope: Read planar coordinates and thickness in centimetres from out/geometry.json. The tested edges are the
    original triangle sides and the torn boundaries stay away from their tips.
Usage: Run make model triangle-angles or make render triangle-angles from the repository root.
Outputs: Add the three paper shapes to the shared studio. Report each set of measured angles and save the scene.
Failure: Raise an error before publishing if a piece is degenerate, changes its angle or fails to join its neighbours.
Used by: The isolated Blender studio workflow for the triangle angles lab.
"""

from math import atan2, degrees, isclose

import bpy
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material


def _paper(name, outline, thickness, pigment):
    """Lower the extrusion onto the table while keeping the top edges available for measurement."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata([(*point, thickness) for point in outline], [], [tuple(range(len(outline)))])
    mesh.update()
    paper = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(paper)
    paper.data.materials.append(pigment)
    layer = paper.modifiers.new("Paper thickness", "SOLIDIFY")
    layer.thickness = thickness
    return paper


def _corners(vertices, fraction):
    """Reuse each jagged tear boundary for both the corner and the paper it leaves."""
    corners = []
    for i, tip in enumerate(vertices):
        first = tip.lerp(vertices[(i + 1) % 3], fraction)
        last = tip.lerp(vertices[i - 1], fraction)
        across = last - first
        ripple = Vector((-across.y, across.x)) * 0.027
        tear = [
            first,
            first + across * 0.24 + ripple,
            first + across * 0.51 - ripple,
            first + across * 0.77 + ripple,
            last,
        ]
        corners.append([tip, *tear])
    return corners


def _check_fit(corners, thickness, pigment):
    """Fit the meshes starting at one ray and advancing from edge to edge around a common tip."""
    ray = Vector((1, 0))
    angles = []
    for corner in corners:
        tip, first, *_, last = corner
        start = first - tip
        rotation = atan2(ray.y, ray.x) - atan2(start.y, start.x)
        turn = Matrix.Rotation(rotation, 2)
        assembled = _paper("Corner fit", [turn @ (p - tip) for p in corner], thickness, pigment)
        vertices = assembled.data.vertices
        common, inner, outer = (vertices[i].co.xy for i in (0, 1, len(vertices) - 1))
        left, right = inner - common, outer - common
        angle = degrees(atan2(left.cross(right), left.dot(right)))
        original = degrees(atan2(start.cross(last - tip), start.dot(last - tip)))
        if common.length > 0.00001 or (left.normalized() - ray).length > 0.00001:
            raise ValueError("The corner must start at the common tip and meet the previous edge")
        if not (0 < angle < 180 and isclose(angle, original, abs_tol=0.0001)):
            raise ValueError("The fitted corner must preserve its positive interior angle")
        angles.append(angle)
        ray = right.normalized()
        bpy.data.objects.remove(assembled, do_unlink=True)
    if (ray - Vector((-1, 0))).length > 0.00001 or not isclose(sum(angles), 180, abs_tol=0.0001):
        raise ValueError("The outer edges must make one straight line")
    return angles


def assemble() -> None:
    """Verify three profiles and keep the torn obtuse triangle next to two whole examples."""
    d = dimensions()
    thickness = d["paper_thickness"]
    fraction = d["corner_fraction"]
    if thickness <= 0 or not 0 < fraction < 0.5:
        raise ValueError("Each tear must fit entirely inside its corner")
    graphite = material("Graphite labels", (0.045, 0.045, 0.045), (12, 12, 12), 0.001)
    colours = [(0.96, 0.48, 0.075), (0.32, 0.58, 0.86), (0.92, 0.31, 0.27)]
    for index, (shape, offset, colour) in enumerate(zip(d["triangles"], d["offsets"], colours, strict=True), 1):
        pigment = material(f"Paper {index}", colour, (18, 18, 10), 0.004)
        vertices = [Vector(point) + Vector(offset) for point in shape]
        corners = _corners(vertices, fraction)
        angles = _check_fit(corners, thickness, pigment)
        base = (vertices[1] - vertices[0]).length
        print(f"Triangle {index}: {base:g} cm base, " + " + ".join(f"{angle:.3f}°" for angle in angles) + " = 180°")
        centre = sum(vertices, Vector((0, 0))) / len(vertices)
        glyph = bpy.data.curves.new(f"Number {index}", "FONT")
        glyph.body = str(index)
        glyph.align_x = "CENTER"
        glyph.size = 1.22
        glyph.materials.append(graphite)
        label = bpy.data.objects.new(glyph.name, glyph)
        bpy.context.collection.objects.link(label)
        label.location = (centre.x, centre.y - 0.45, thickness + 0.002)
        if index < len(colours):
            _paper(f"Triangle {index}", vertices, thickness, pigment)
            continue

        # Each torn outline is shared by the centre and the scrap before the scraps are spread apart.
        remainder = [point for corner in corners for point in reversed(corner[1:])]
        _paper("Triangle after tearing", remainder, thickness, pigment)
        for corner in corners:
            shift = (corner[0] - centre).normalized() * d["tear_gap"]
            _paper("Removed corner", [point + shift for point in corner], thickness, pigment)

    tabletop = material("Slate blue worktop", (0.12, 0.27, 0.32), (3, 3, 10), 0.014)
    box("Tabletop", (0, 0, -0.5), (95, 55, 1), tabletop, 0.1)
    target = Vector((0, 0, 0))
    light((-12, -9, 20), target, 4600, 18)
    light((10, 8, 15), target, 1800, 15)
