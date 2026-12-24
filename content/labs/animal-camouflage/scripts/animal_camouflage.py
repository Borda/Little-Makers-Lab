"""Lay out six lettuce leaves and six paper caterpillars before a game of hide-and-seek.

Purpose: Show the finished kit without giving away which colour is easier to spot on a leaf.
Scope: Make gently textured empty leaves with three green and three red cutouts waiting on the table.
    Centimetre dimensions specify the paper outlines and leaf footprint, independent of the search outcome.
Usage: Run make model animal-camouflage or make lab animal-camouflage from the project root.
Outputs: Add six leaves, the matched red and green cutouts and the tabletop to the shared studio.
Failure: Raise ValueError if a part is missing, leaves overlap, a cutout touches or overhangs a leaf or misses its fold.
Used by: tools/studio.py when it saves the Blender scene and renders the opening.
"""

from math import cos, pi, radians, sin

import bpy
from studio import box, dimensions, light, material


def _blade_width(x, length, width):
    """Measure the leaf half-width at a position along its central rib."""
    t = x / length + 0.5
    return width / 2 * max(0, sin(pi * t)) ** 0.56 * (0.94 + 0.06 * cos(15 * pi * t))


def _surface(name, vertices, faces, pigment):
    """Link one thin mesh to the studio with an assigned surface material."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    mesh.materials.append(pigment)
    return obj


def _vein(points, pigment, radius):
    """Add a small tapered rib following the leaf's locally curved surface."""
    curve = bpy.data.curves.new("Leaf vein", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 2
    spline = curve.splines.new("POLY")
    spline.points.add(len(points) - 1)
    for i, (point, position) in enumerate(zip(spline.points, points, strict=True)):
        point.co = (*position, 1)
        point.radius = 1 - 0.78 * i / (len(points) - 1)
    obj = bpy.data.objects.new("Leaf vein", curve)
    bpy.context.collection.objects.link(obj)
    curve.materials.append(pigment)


def _outline(size):
    """Trace the wavy paper caterpillar around its centre without repeating the tips."""
    length, width = size
    points = []
    for side in (-1, 1):
        for i in range(41) if side < 0 else range(39, 0, -1):
            t = i / 40
            half = width / 2 * max(0, sin(pi * t)) ** 0.38 * (0.89 + 0.11 * cos(10 * pi * (t - 0.5)))
            points.append(((t - 0.5) * length, side * half))
    return points


def _place_leaf(index, position, size, target_size, blade, rib):
    """Build one empty leaf and measure the margin around a centred paper cutout."""
    cx, cy, tilt = position
    length, width = size
    angle = radians(tilt)

    def point(x, y, lift=0.0):
        """Map local leaf axes to the tabletop and add shallow leaf relief."""
        z = 0.085 + 0.052 * cos(pi * x / length) + 0.017 * sin(1.7 * x + 1.4 * y) + 0.012 * abs(y)
        return (cx + cos(angle) * x - sin(angle) * y, cy + sin(angle) * x + cos(angle) * y, z + lift)

    vertices = []
    faces = []
    for i in range(41):
        x = (i / 40 - 0.5) * length
        half_width = _blade_width(x, length, width)
        for j in range(9):
            y = (j / 4 - 1) * half_width
            vertices.append(point(x, y))
            if i and j:
                k = len(vertices) - 1
                faces.append((k - 10, k - 1, k, k - 9))
    leaf = _surface(f"Lettuce {index}", vertices, faces, blade)
    for polygon in leaf.data.polygons:
        polygon.use_smooth = True

    _vein([point((i / 32 - 0.5) * length, 0, 0.021) for i in range(33)], rib, 0.075)
    for side in (-1, 1):
        for start in (-2.85, -1.72, -0.5, 0.74, 1.81):
            line = []
            for i in range(10):
                fraction = i / 9
                x = start + 0.61 * fraction
                y = side * 0.91 * _blade_width(x, length, width) * fraction
                line.append(point(x, y, 0.015))
            _vein(line, rib, 0.018)

    margin = min(_blade_width(x, length, width) - abs(y) for x, y in _outline(target_size))
    if margin <= 0:
        raise ValueError(f"A paper caterpillar would cross the edge of leaf {index}")
    print(f"Leaf {index}: a centred caterpillar keeps a side margin of {margin:.2f} cm")

    return (
        min(v.co.x for v in leaf.data.vertices),
        max(v.co.x for v in leaf.data.vertices),
        min(v.co.y for v in leaf.data.vertices),
        max(v.co.y for v in leaf.data.vertices),
    )


def assemble() -> None:
    """Place equal groups of paper caterpillars and check that all leaves fit apart."""
    d = dimensions()
    leaves = d["leaves"]
    if len(leaves) != 6 or len(d["waiting"]) != 6:
        raise ValueError("The scene needs six leaves and six caterpillars")
    fold = d["sheet"][1] / d["layers"]
    if d["caterpillar"][0] >= d["sheet"][0] or d["caterpillar"][1] >= fold:
        raise ValueError("The caterpillar does not fit on the folded sheet")
    table = material("Warm maple", (0.62, 0.42, 0.26), (3, 5, 5), 0.015)
    green_leaf = material("Lettuce green", (0.11, 0.33, 0.039), (13, 16, 13), 0.023, 0.5)
    pale_leaf = material("Young lettuce green", (0.15, 0.39, 0.046), (11, 16, 13), 0.025, 0.5)
    vein = material("Leaf veins", (0.38, 0.55, 0.11), (12, 12, 12), 0.009)
    paper = {
        "green": material("Green paper", (0.12, 0.35, 0.048), (19, 20, 20), 0.009),
        "red": material("Red paper", (0.60, 0.045, 0.024), (19, 20, 20), 0.009),
    }
    box("Table", (0, 0, -1), (76, 64, 2), table, 0)
    footprints: list[tuple[float, float, float, float]] = []
    for index, position in enumerate(leaves, start=1):
        blade = pale_leaf if index in (2, 4, 6) else green_leaf
        bounds = _place_leaf(index, position, d["leaf"], d["caterpillar"], blade, vein)
        x0, x1, y0, y1 = bounds
        if any(x0 < bx1 and bx0 < x1 and y0 < by1 and by0 < y1 for bx0, bx1, by0, by1 in footprints):
            raise ValueError("Leaves overlap")
        footprints.append(bounds)
    outline = _outline(d["caterpillar"])
    lowest_leaf = min(bounds[2] for bounds in footprints)
    for index, (cx, cy) in enumerate(d["waiting"]):
        if cy + d["caterpillar"][1] / 2 >= lowest_leaf:
            raise ValueError("A waiting caterpillar touches a leaf")
        corners = [(cx + x, cy + y, 0.04) for x, y in outline]
        colour = ("green", "red")[index % 2]
        _surface(f"Paper caterpillar {index + 1}", corners, [tuple(range(len(corners)))], paper[colour])
    light((-17, -13, 30), (0, 0, 0), 6700, 20)
    light((10, 13, 23), (0, 0, 0), 4000, 16)
