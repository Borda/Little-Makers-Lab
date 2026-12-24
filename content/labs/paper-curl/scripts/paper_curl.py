"""Build equal paper strips and measure the geometry of the illustrated bends.

Purpose: Model the dry comparison and both curl directions with paper strips cut side by side out of one sheet.
Scope: Read centimetres from out/geometry.json. Curved poses illustrate which face is outside the curl, with angles
    selected for legibility. After the comparison the bent strips stand on their long edges on the tray, beside the
    dry strip and the brush.
Usage: Run make model paper-curl or make render paper-curl from the repository root.
Outputs: Save a lit, editable Blender scene and report mesh dimensions, face orientation and distances.
Failure: Raise ValueError if bending changes the sample size, a strip bends to the wrong side or a strip crosses the tray.
Used by: Standalone model checks and the illustrated openings for the paper curl lab.
"""

from itertools import pairwise
from math import cos, isclose, sin

import bpy
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material

SEGMENTS = 48


def _paper(d, centre, bend, paper, ink):
    """Sweep a strip of fixed length, with the dot on its straight held end.

    A bent strip stands on its long edge with the dotted face toward the camera. A dry strip lies flat, dot up.
    """
    width, length, grip = d["strip_width"], d["strip_length"], d["grip"]
    angle = d["curl_angle"] * bend
    # The local plane holds the distance along the strip and the height over the dotted face.
    local = [Vector((-grip, 0))]
    for i in range(SEGMENTS + 1):
        fraction = i / SEGMENTS
        distance = (length - grip) * fraction
        if angle:
            radius = (length - grip) / angle
            distance, normal = radius * sin(angle * fraction), radius * (1 - cos(angle * fraction))
        else:
            normal = 0
        local.append(Vector((distance, normal)))
    turn = Matrix.Rotation(-angle / 2, 2)
    local = [turn @ point for point in local]
    middle = Vector([(min(axis) + max(axis)) / 2 for axis in zip(*local)])
    local = [point - middle for point in local]

    x, y = centre
    lift = d["paper_thickness"] / 2

    def place(point, across):
        if bend:
            return Vector((x + point.x, y - point.y, width / 2 + across))
        return Vector((x + point.x, y + across, lift + point.y))

    vertices = [place(point, side * width / 2) for point in local for side in (-1, 1)]
    faces = [(i, i + 1, i + 3, i + 2) for i in range(0, len(vertices) - 2, 2)]
    mesh = bpy.data.meshes.new("Paper surface")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    strip = bpy.data.objects.new("Marked tracing paper", mesh)
    bpy.context.collection.objects.link(strip)
    strip.data.materials.append(paper)
    for face in strip.data.polygons:
        face.use_smooth = True
    sheet = strip.modifiers.new("Paper thickness", "SOLIDIFY")
    sheet.thickness = d["paper_thickness"]
    sheet.offset = 0

    along = (local[1] - local[0]).normalized()
    normal = Vector((-along.y, along.x))
    seat = local[0] + along * d["dot_distance"]
    spot = place(seat + normal * (lift + 0.002), 0)
    outward = (place(seat + normal, 0) - place(seat, 0)).normalized()
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.2, depth=0.004, location=spot)
    dot = bpy.context.object
    dot.name = "Pencil dot on front face"
    dot.rotation_euler = outward.to_track_quat("Z", "Y").to_euler()
    dot.data.materials.append(ink)
    return strip, dot, outward


def _check_fit(d, tray, strip, outward, bend):
    """Measure width, arc length, bend side and footprint from the built scene."""
    vertices = [vertex.co for vertex in strip.data.vertices]
    mids = [(a + b) / 2 for a, b in zip(vertices[::2], vertices[1::2])]
    length = sum((end - start).length for start, end in pairwise(mids))
    if not isclose(length, d["strip_length"], abs_tol=0.003):
        raise ValueError(f"Arc length of {length:g} cm differs from the cut strip length")
    if any(
        not isclose((b - a).length, d["strip_width"], abs_tol=0.00001) for a, b in zip(vertices[::2], vertices[1::2])
    ):
        raise ValueError("Both edges must retain the cut strip width")
    if bend and (mids[-1] - mids[0]).dot(outward) * bend <= 0:
        raise ValueError("The free end must swing toward the dry face in each illustrated wet trial")
    if bend and not isclose(min(point.z for point in vertices), 0, abs_tol=0.00001):
        raise ValueError("A bent strip must stand on the tray along its whole edge")
    if d["dot_distance"] >= d["grip"]:
        raise ValueError("The reference dot must stay on the straight held end")
    w, h = (extent / 2 for extent in tray.dimensions.xy)
    if any(abs(point.x) >= w or abs(point.y) >= h for point in vertices):
        raise ValueError("Keep the full strip over the tray")
    print(f"Paper fit verified: {d['strip_width']:g} cm width, {length:.3f} cm length, bend side {bend:+d}")


def assemble() -> None:
    """Stage flat and curled samples with a contrasting brush and tray."""
    d = dimensions()
    paper = material("Frosted tracing paper", (0.86, 0.89, 0.86), (18, 19, 20), 0.008, 0.65)
    ink = material("Graphite", (0.025, 0.03, 0.03), (6, 6, 6), 0.003)
    wood = material("Painted brush handle", (0.82, 0.23, 0.05), (20, 2, 20), 0.01, 0.36)
    steel = material("Brushed aluminium", (0.61, 0.63, 0.67), (16, 5, 16), 0.002, 0.27)
    steel.node_tree.nodes.get("Principled BSDF").inputs["Metallic"].default_value = 0.78
    bristles = material("Brush hair", (0.36, 0.17, 0.06), (40, 4, 10), 0.016)
    enamel = material("Teal tray", (0.02, 0.16, 0.21), (3, 3, 3), 0.009, 0.45)
    counter = material("Sand worktop", (0.50, 0.38, 0.28), (5, 5, 6), 0.007, 0.73)
    tray = box("Tray", (0, 0, -0.3), (*d["tray_size"], 0.6), enamel, 0.2)
    box("Table", (0, 0, -1.1), (200, 200, 1), counter, 0.1)
    for centre, bend in (((-5.3, -4.2), 0), ((-5.7, 3), -1), ((5.7, 3), 1)):
        strip, _, outward = _paper(d, centre, bend, paper, ink)
        _check_fit(d, tray, strip, outward, bend)

    box("Broad brush handle", (7.8, -4.2, 0.32), (6.4, 0.82, 0.64), wood, 0.30)
    box("Flat ferrule", (4.1, -4.2, 0.22), (1.35, 1.42, 0.44), steel, 0.18)
    box("Flat bristles", (2.91, -4.2, 0.15), (1.14, 1.39, 0.30), bristles, 0.13)
    for position, power in [((-8, -15, 24), 5000), ((13, 8, 24), 4200)]:
        light(position, (0, 0, 1.5), power, 16)
