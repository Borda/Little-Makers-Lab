"""Arrange a spinach leaf beside two impressions made from its opposite sides.

Purpose: Give the opening image a consistent leaf outline for the specimen and both paper impressions.
Scope: Build a folded sheet marked with a sun and a moon, two illustrative impressions, a fresh leaf and a brush.
    Both impressions use the same marks and paint, so the opening does not favour either side.
    The impression lines show how transferred veins can look and do not supply a result for the activity.
Usage: Run make model leaf-prints or make lab leaf-prints from the repository root.
Outputs: Add the leaf, brush, printing paper and tabletop to the shared studio and report the checked footprint.
Failure: Raise ValueError when a leaf footprint overlaps a neighbouring one, crosses the fold or extends beyond the paper.
Used by: tools/studio.py for the preview and lab opening rendered in Blender.
"""

from math import cos, pi, sin

import bpy
from studio import box, dimensions, light, material


def _stroke(name, points, radius, pigment, taper=0.75):
    """Draw a tapered raised vein or an ink trace along a series of points."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 3
    spline = curve.splines.new("POLY")
    spline.points.add(len(points) - 1)
    for index, (point, xyz) in enumerate(zip(spline.points, points, strict=True)):
        point.co = (*xyz, 1)
        point.radius = 1 - taper * index / (len(points) - 1)
    obj = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(obj)
    curve.materials.append(pigment)


def _leaf(centre, length, width, base, face, ink, blade):
    """Give each impression the same bounds and a recognisable leaf outline."""

    def point(t, across):
        """Locate a point across the blade, including the fresh leaf's shallow relief."""
        half_width = width * sin(pi * t) ** 0.8 / 2
        height = 0.25 * sin(pi * t) * (1 - 0.65 * across**2) if face == "Fresh leaf" else 0
        return (centre + across * half_width, length * (t - 0.5) + 0.45, base + height)

    left = [point(i / 30, -1) for i in range(31)]
    right = [point(i / 30, 1) for i in range(31)]
    vertices = [*left, *[point(i / 30, 0) for i in range(31)], *right]
    faces = [(i, i + 1, i + 32, i + 31) for i in range(30)]
    faces += [(i + 31, i + 32, i + 63, i + 62) for i in range(30)]
    mesh = bpy.data.meshes.new(face)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    shape = bpy.data.objects.new(face, mesh)
    bpy.context.collection.objects.link(shape)
    mesh.materials.append(blade)
    for polygon in mesh.polygons:
        polygon.use_smooth = True

    _stroke("Central vein", [(centre, -length / 2 - 0.55, base), *[point(i / 30, 0) for i in range(31)]], 0.061, ink)
    for side in (-1, 1):
        for start in (0.18, 0.34, 0.5, 0.64, 0.76):
            _stroke("Side vein", [point(start + 0.11 * i / 8, side * 0.90 * i / 8) for i in range(9)], 0.037, ink)
    return shape


def _marks(offset, height, base, pencil):
    """Draw the sun and the moon that name the two halves of the sheet."""

    def ring(centre, radius, start, stop):
        """Return points along an arc, with angles in turns."""
        angles = [2 * pi * (start + (stop - start) * i / 32) for i in range(33)]
        return [(centre + radius * cos(a), height + radius * sin(a), base) for a in angles]

    def line(points):
        """Lay a pencil line with an even width on the paper."""
        _stroke("Pencil mark", points, 0.045, pencil, taper=0)

    line(ring(-offset, 0.55, 0, 1))
    for k in range(8):
        c, s = cos(k * pi / 4), sin(k * pi / 4)
        line([(-offset + r * c, height + r * s, base) for r in (0.85, 1.2)])
    line(ring(offset, 0.95, 0.17, 0.83))
    inner = [
        (offset + 0.35 + 0.98 * cos(a), height + 0.98 * sin(a), base)
        for a in (pi * (0.65 + 0.7 * i / 32) for i in range(33))
    ]
    line(inner)


def assemble() -> None:
    """Check all three measured silhouettes and stage the completed comparison."""
    d = dimensions()
    paper_width, paper_depth, thickness = d["paper"]
    table = material("Quiet rose worktop", (0.57, 0.31, 0.28), (5, 5, 5), 0.015)
    paper = material("Drawing paper", (0.87, 0.84, 0.76), (12, 12, 12), 0.008)
    wash = material("Ink on paper", (0.17, 0.43, 0.34), (11, 12, 13), 0.005)
    ink = material("Teal paint", (0.018, 0.18, 0.14), (9, 11, 12), 0.006)
    fresh = material("Spinach", (0.065, 0.27, 0.024), (9, 9, 9), 0.017)
    ribs = material("Spinach ribs", (0.32, 0.53, 0.091), (12, 12, 12), 0.008)
    box("Table", (0, 0, -1), (76, 64, 2), table, 0)
    box("Printing paper", (0, 0, thickness / 2), tuple(d["paper"]), paper, 0)
    previous = -paper_width / 2
    limits = ((-paper_width / 2, 0), (0, paper_width / 2), (paper_width / 2, paper_width))
    for centre, name, marks, blade, (low, high) in zip(
        d["leaf_centres"],
        ("Print by the sun", "Print by the moon", "Fresh leaf"),
        (ink, ink, ribs),
        (wash, wash, fresh),
        limits,
        strict=True,
    ):
        shape = _leaf(
            centre,
            d["leaf_length"],
            d["leaf_width"],
            (0 if name == "Fresh leaf" else thickness) + 0.016,
            name,
            marks,
            blade,
        )
        xmin, xmax = min(v.co.x for v in shape.data.vertices), max(v.co.x for v in shape.data.vertices)
        if xmin <= max(previous, low) or xmax >= high or d["leaf_length"] + 1.1 >= paper_depth:
            raise ValueError(f"{name} must stay on its own half of the sheet or beside it")
        print(f"{name}: measured width {xmax - xmin:.2f} cm, gap at left {xmin - previous:.2f} cm")
        previous = xmax

    pencil = material("Pencil line", (0.12, 0.15, 0.18), (9, 9, 9), 0.004)
    fold = material("Fold", (0.5, 0.52, 0.53), (9, 9, 9), 0.004)
    _stroke("Fold", [(0, y * paper_depth / 2, thickness) for y in (-0.99, 0.99)], 0.03, fold, taper=0)
    _marks(5.25, 6, thickness + 0.02, pencil)
    wood = material("Brush handle", (0.64, 0.31, 0.092), (3, 10, 12), 0.01)
    silver = material("Brush ferrule", (0.58, 0.63, 0.67), (5, 5, 5), 0.004)
    box("Brush handle", (19, 1.3, 0.26), (0.48, 5.2, 0.42), wood, 0.17)
    box("Brush ferrule", (19, -1.7, 0.23), (0.66, 1.2, 0.36), silver, 0.1)
    box("Painted bristles", (19, -2.57, 0.18), (0.62, 0.57, 0.26), ink, 0.1)
    light((-15, -12, 28), (0, 0, 0), 6600, 14)
    light((10, 9, 22), (0, 0, 0), 3200, 14)
