"""Model a paper helicopter with a centred clip and reversible blades.

Purpose: Check the card's two fold directions against the same measured strip.
Scope: Read centimetres from out/geometry.json. The front of the strip faces negative Y. Each half
    of its slit end folds flat at right angles to the body. The clip has one loop on each face.
    Static geometry cannot establish grip, air forces, spin or the drop height needed to see a turn.
Usage: Run make model paper-helicopter or make render paper-helicopter from the repository root.
Outputs: Add the original folds, pencil mark, wire clip and a softly lit backdrop to the scene.
Failure: Raise ValueError before saving if the cut, clip or folded parts do not fit.
Used by: The shared Blender studio for standalone cards and chapter illustrations.
"""

from math import cos, isclose, pi, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _clip(d):
    """Bend one continuous wire around the lower edge with the short loop facing the reader."""
    wire = d["wire_diameter"] / 2
    radius = d["clip_width"] / 2 - wire
    depth = d["thickness"] / 2 + wire
    height = d["clip_length"] - 2 * (radius + wire) + 1.5 * wire
    if radius <= 6 * wire or height <= 3 * radius:
        raise ValueError("The clip needs room for two separate loops")

    points = [(-radius, depth, radius)]
    # Only the bottom bend passes from one face to the other, below the paper.
    for i in range(33):
        a = i * pi / 32
        points.append((-radius * cos(a), depth, height + radius * sin(a)))
    bend = radius - 1.5 * wire
    for i in range(33):
        a = i * pi / 32
        points.append((radius - bend + bend * cos(a), depth * cos(a), -bend * sin(a)))
    inner = radius - 3 * wire
    for i in range(33):
        a = i * pi / 32
        points.append((-inner * cos(a), -depth, 0.75 * height + inner * sin(a)))
    points.append((inner, -depth, radius))

    curve = bpy.data.curves.new("Bent wire", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = wire
    curve.bevel_resolution = 12
    curve.use_fill_caps = True
    path = curve.splines.new("POLY")
    path.points.add(len(points) - 1)
    for vertex, point in zip(path.points, points):
        vertex.co = (*point, 1)
    clip = bpy.data.objects.new("Paper clip", curve)
    bpy.context.collection.objects.link(clip)
    curve.materials.append(material("Blue enamel", (0.008, 0.047, 0.23), (12, 12, 12), 0.001, 0.29))
    return clip


def _check_fit(d, body, blades, clip, direction):
    """Check the evaluated geometry against the cut size, chosen fold and lower edge."""
    graph = bpy.context.evaluated_depsgraph_get()

    def bounds(obj):
        """Read the actual extremal coordinates after Blender evaluates the wire profile."""
        item = obj.evaluated_get(graph)
        # Curve bounds include a control-point radius, so measure the bevelled mesh itself.
        mesh = item.to_mesh()
        vertices = [item.matrix_world @ vertex.co for vertex in mesh.vertices]
        item.to_mesh_clear()
        return [(min(axis), max(axis)) for axis in zip(*vertices)]

    def check(label, actual, expected, tolerance=0.00001):
        """Allow for single-precision coordinates and the polygonal wire cross-section."""
        if not isclose(actual, expected, abs_tol=tolerance):
            raise ValueError(f"{label}: measured {actual:g} cm, expected {expected:g} cm")

    (left, right), (front, back), (base, top) = bounds(body)
    check("Strip width", right - left, d["width"])
    check("Body height", top - base, d["length"] - d["slit"])
    tips = []
    for side, blade in zip((-1, 1), blades):
        (x0, x1), (y0, y1), (z0, z1) = bounds(blade)
        check("Outer edge", x0 if side < 0 else x1, left if side < 0 else right)
        check("Blade width", x1 - x0, d["width"] / 2)
        check("Crease contact", z0, top)
        check("Blade thickness", z1 - z0, back - front)
        check("Unfolded length", top - base + y1 - y0, d["length"])
        tips.append(y1 if side * direction > 0 else y0)
        check("Signed tip position", tips[-1], side * direction * d["slit"])

    (x0, x1), (y0, y1), (z0, z1) = bounds(clip)
    if not left < x0 < x1 < right or not z0 < base < z1 < top:
        raise ValueError("The clip must straddle the lower edge and stay clear of both folds")
    check("Clip width", x1 - x0, d["clip_width"], 0.001)
    check("Clip centre", (x0 + x1) / 2, (left + right) / 2, 0.001)
    check("Clip length", z1 - z0, d["clip_length"], 0.001)
    check("Front loop", y0 + d["wire_diameter"], front, 0.001)
    check("Rear loop", y1 - d["wire_diameter"], back, 0.001)
    print(f"Fold {direction:+d}: body {right - left:g} × {top - base:g} cm, tips {tips} cm, clip {z1 - z0:.3f} cm")


def assemble() -> None:
    """Check both arrangements, leaving the left blade facing the viewer for the opening."""
    d = dimensions()
    width, length, thickness = d["width"], d["slit"], d["thickness"]
    height = d["length"] - length
    if min(width, length, height, thickness, d["wire_diameter"]) <= 0:
        raise ValueError("Use positive dimensions and stop the slit before the lower edge")
    paper = material("Golden paper", (1, 0.48, 0.012), (24, 24, 24), 0.005)
    body = box("Body", (0, 0, height / 2), (width, thickness, height), paper, 0)
    blades = []
    for side, name in ((-1, "Left"), (1, "Right")):
        centre = (side * width / 4, side * length / 2, height + thickness / 2)
        blades.append(box(name, centre, (width / 2, length, thickness), paper, 0))
    clip = _clip(d)
    for direction in (-1, 1):
        for blade, side in zip(blades, (-1, 1)):
            blade.location.y = direction * side * length / 2
        _check_fit(d, body, blades, clip, direction)

    bpy.ops.mesh.primitive_cylinder_add(
        radius=0.31, depth=0.002, location=(0, -thickness / 2 - 0.001, height - 1), rotation=(pi / 2, 0, 0)
    )
    dot = bpy.context.object
    dot.name = "Front mark"
    dot.data.materials.append(material("Graphite", (0.012, 0.014, 0.023), (18, 18, 18), 0.001))
    surface = material("Blue tabletop", (0.035, 0.24, 0.37), (9, 9, 9), 0.005)
    box("Backdrop", (0, 0, -3), (180, 180, 2), surface, 0)
    light((10, -16, 20), Vector((0, 0, 3)), 6200, 12)
    light((-12, 8, 14), Vector((0, 0, 3)), 2600, 16)
