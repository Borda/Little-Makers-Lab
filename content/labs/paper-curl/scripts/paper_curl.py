"""Build equal paper strips and measure the geometry of the illustrated bends.

Purpose: Model the dry comparison and both curl directions with paper strips cut side by side out of one sheet.
Scope: Read centimetres from out/geometry.json. Curved poses illustrate which face is outside the curl, with angles
    selected for legibility. The visible scene presents the strips on their tray with the brush after the comparison.
Usage: Run make model paper-curl or make render paper-curl from the repository root.
Outputs: Save a lit, editable Blender scene and report mesh dimensions, face orientation and distances.
Failure: Raise ValueError if bending changes the sample size, the dot is on the wrong side, or a strip crosses the tray.
Used by: Standalone model checks and the illustrated openings for the paper curl lab.
"""

from itertools import pairwise
from math import cos, isclose, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material

SEGMENTS = 48


def _paper(d, x, angle, paper, ink):
    """Sweep a strip of fixed length and place the dot on its unbent grip."""
    width, length = d["strip_width"], d["strip_length"]
    grip = 1.0
    start = -length / 2
    centres = [Vector((x, start, 0))]
    # A straight grip preserves the face mark while the rest bends in either direction.
    for i in range(SEGMENTS + 1):
        fraction = i / SEGMENTS
        distance = (length - grip) * fraction
        if angle:
            radius = (length - grip) / angle
            y, z = radius * sin(angle * fraction), radius * (1 - cos(angle * fraction))
        else:
            y, z = distance, 0
        centres.append(Vector((x, start + grip + y, z)))

    lift = d["paper_thickness"] / 2 - min(point.z for point in centres)
    vertices = [(point.x + side * width / 2, point.y, point.z + lift) for point in centres for side in (-1, 1)]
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

    bpy.ops.mesh.primitive_cylinder_add(
        vertices=32, radius=0.15, depth=0.004, location=(x, start + grip / 2, lift + d["paper_thickness"] / 2 + 0.002)
    )
    dot = bpy.context.object
    dot.name = "Pencil dot on front face"
    dot.data.materials.append(ink)
    return strip, dot


def _check_fit(d, tray, strip, dot, bend):
    """Measure width, arc length, marked face and footprint from the built scene."""
    vertices = [vertex.co for vertex in strip.data.vertices]
    mids = [(a + b) / 2 for a, b in zip(vertices[::2], vertices[1::2])]
    length = sum((end - start).length for start, end in pairwise(mids))
    if not isclose(length, d["strip_length"], abs_tol=0.001):
        raise ValueError(f"Arc length of {length:g} cm differs from the cut strip length")
    if any(
        not isclose((b - a).length, d["strip_width"], abs_tol=0.00001) for a, b in zip(vertices[::2], vertices[1::2])
    ):
        raise ValueError("Both edges must retain the cut strip width")
    if (mids[-1].z - mids[0].z) * bend <= 0 and bend:
        raise ValueError("The paper must curl toward the dry face in each illustrated wet trial")
    if dot.location.z <= mids[0].z or not mids[0].y < dot.location.y < mids[1].y:
        raise ValueError("The reference dot must appear on the front face on the grip")
    if d["strip_spacing"] <= d["strip_width"]:
        raise ValueError("The strips need a gap between adjacent edges")
    w, h = (extent / 2 for extent in tray.dimensions.xy)
    if any(abs(point.x) >= w or abs(point.y) >= h for point in vertices):
        raise ValueError("Keep the full strip over the tray")
    print(f"Paper fit verified: {d['strip_width']:g} cm width, {length:.3f} cm length, pose {bend:+.2f} rad")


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
    for slot, angle in enumerate((0, -d["curl_angle"], d["curl_angle"])):
        strip, dot = _paper(d, (slot - 1.5) * d["strip_spacing"], angle, paper, ink)
        _check_fit(d, tray, strip, dot, angle)

    box("Broad brush handle", (8.5, 1.1, 0.32), (0.82, 9.2, 0.64), wood, 0.30)
    box("Flat ferrule", (8.5, -3.76, 0.22), (1.42, 1.35, 0.44), steel, 0.18)
    box("Flat bristles", (8.5, -4.95, 0.15), (1.39, 1.14, 0.30), bristles, 0.13)
    for position, power in [((-8, -15, 24), 5000), ((13, 8, 24), 4200)]:
        light(position, (0, 0, 1.5), power, 16)
