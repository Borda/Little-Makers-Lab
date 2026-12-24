"""Build the paper-lung pouch and the hand-operated bag bellows.

Purpose: Check the air conduit and show the two bag shapes on the same worktop.
Scope: Read centimetres from the prepared out/geometry.json. The three pairs of bag heights are display geometry.
    The meshes do not predict the pressure, airflow, seam leakage or paper stiffness.
Usage: Run make model paper-lungs or make render paper-lungs at the repository root.
Outputs: Populate the shared Blender scene with the starting arrangement, a full bellows and flat lungs. Report the fit of each connection
    and the silhouette at each stroke before saving the preview.
Failure: Raise ValueError when bag sizes, the conduit or the contact with the worktop are inconsistent.
Used by: The lab builder and its illustrated opening workflow.
"""

from math import cos, isclose, pi, sin

import bpy
from studio import box, dimensions, light, material


def _pouch(name, edge, side, width, depth, height, port_height, finish):
    """Mesh two curved paper or film surfaces meeting along the sealed outline."""
    steps = 20
    vertices = []
    # The inlet lip rises just enough to wrap around the tube on the tabletop.
    for top in (False, True):
        for row in range(steps + 1):
            v = row / steps
            for col in range(steps + 1):
                u = col / steps
                dome = sin(pi * u) * sin(pi * v)
                lip = port_height * max(0, 1 - u * 5) * max(0, 1 - abs(v - 0.5) * 8)
                z = lip + (height - 0.03) * dome + 0.03 if top else lip * 0.05
                vertices.append((edge + side * width * u, depth * (v - 0.5), z))

    stride = steps + 1
    layer = stride**2
    faces = []
    for row in range(steps):
        for col in range(steps):
            i = row * stride + col
            quad = (i, i + 1, i + stride + 1, i + stride)
            faces.extend((quad[::-1], tuple(j + layer for j in quad)))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    part.data.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = True
    return part


def _verify(pouch, width, depth, height, side, edge):
    """Check extents from the finished bag mesh and identify the inner lip."""
    points = [v.co for v in pouch.data.vertices]
    for axis, expected in enumerate((width, depth, height)):
        values = [point[axis] for point in points]
        if not isclose(max(values) - min(values), expected, abs_tol=0.00001):
            raise ValueError(f"{pouch.name} does not match the assembled envelope")
    port = max((point for point in points if abs(point.x - edge) < 0.00001), key=lambda point: point.z)
    if not isclose(port.y, 0, abs_tol=0.00001) or not any(side * (p.x - edge) > 0 for p in points):
        raise ValueError("The bag port must face the straw")


def _lung_marks(edge, width, depth, height):
    """Trace two hand-drawn lobes and a windpipe pointing at the straw."""
    ink = material("Dark red pencil", (0.32, 0.045, 0.055), (14, 14, 14), 0.006)
    curve = bpy.data.curves.new("Two drawn lung lobes", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = 0.075
    curve.bevel_resolution = 2
    for side in (-1, 1):
        outline = curve.splines.new("POLY")
        outline.points.add(47)
        outline.use_cyclic_u = True
        for index, point in enumerate(outline.points):
            angle = 2 * pi * index / len(outline.points)
            u = 0.52 + 0.25 * cos(angle)
            v = 0.5 + side * (0.18 + (0.11 - 0.03 * cos(angle)) * sin(angle))
            z = (height - 0.03) * sin(pi * u) * sin(pi * v) + 0.08
            point.co = (edge + width * u, depth * (v - 0.5), z, 1)
    for tip in (0.4, 0.6):
        pipe = curve.splines.new("POLY")
        pipe.points.add(12)
        for index, point in enumerate(pipe.points):
            u = 0.1 + 0.025 * index
            v = 0.5 + (tip - 0.5) * max(0, index - 6) / 6
            z = (height - 0.03) * sin(pi * u) * sin(pi * v) + 0.08
            point.co = (edge + width * u, depth * (v - 0.5), z, 1)
    item = bpy.data.objects.new("Pencil marks on paper lungs", curve)
    bpy.context.collection.objects.link(item)
    curve.materials.append(ink)


def assemble() -> None:
    """Check all three stroke shapes and leave the starting arrangement on the worktop."""
    d = dimensions()
    radius = d["straw_diameter"] / 2
    length, insertion = d["straw_length"], d["insertion"]
    gap = length - 2 * insertion
    if not 0.06 < radius < insertion / 2 < gap / 2:
        raise ValueError("Each end of the tube needs room for a sleeve of tape")

    cream = material("Cream thin paper", (0.90, 0.82, 0.66), (18, 24, 19), 0.015)
    green = material("Mint zip bag", (0.10, 0.50, 0.42), (10, 11, 18), 0.003, 0.31)
    blue = material("Blue paper straw", (0.05, 0.26, 0.63), (15, 20, 19), 0.009)
    seal = material("Dark green zip", (0.01, 0.16, 0.13), (10, 11, 18), 0.003)
    tape = material("Yellow masking tape", (0.86, 0.55, 0.10), (18, 22, 23), 0.008)
    # Four rings retain an open bore throughout the two taped necks.
    steps = 32
    rings = [(end, wall) for end in (-length / 2, length / 2) for wall in (radius, radius - 0.06)]
    vertices = [
        (end, wall * cos(angle), radius + wall * sin(angle))
        for end, wall in rings
        for angle in (2 * pi * index / steps for index in range(steps))
    ]
    faces = []
    for index in range(steps):
        next_index = (index + 1) % steps
        for first, second in ((0, 1), (1, 3), (3, 2), (2, 0)):
            faces.append(
                (first * steps + index, first * steps + next_index, second * steps + next_index, second * steps + index)
            )
    mesh = bpy.data.meshes.new("Open paper straw")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    tube = bpy.data.objects.new("Paper straw air path", mesh)
    bpy.context.collection.objects.link(tube)
    tube.data.materials.append(blue)
    extents = [abs((tube.matrix_world @ v.co).x) for v in tube.data.vertices]
    if not isclose(max(extents) - gap / 2, insertion, abs_tol=0.00001):
        raise ValueError("The straw must enter each sleeve")

    for press, (bellows_height, paper_height) in enumerate(zip(d["bellows_heights"], d["paper_heights"])):
        # The flat bag keeps a local inlet bulge around the straw.
        bellows_height = max(bellows_height, 2 * radius + 0.03)
        for name, side, size, height, finish in (
            ("Bellows", -1, d["bellows"], bellows_height, green),
            ("Paper lungs", 1, d["paper_bag"], paper_height, cream),
        ):
            depth, width = size
            pouch = _pouch(name, side * gap / 2, side, width, depth, height, 2 * radius, finish)
            _verify(pouch, width, depth, height, side, side * gap / 2)
            if press != 0:
                bpy.data.objects.remove(pouch, do_unlink=True)
        print(f"Stroke {press}: meshes {bellows_height:g} cm / {paper_height:g} cm, {insertion:g} cm straw overlap")
    paper_depth, paper_width = d["paper_bag"]
    _lung_marks(gap / 2, paper_width, paper_depth, d["paper_heights"][0])
    for side in (-1, 1):
        center = side * (gap / 2 + insertion / 4)
        box("Tape at bag neck", (center, 0, radius), (insertion, 2.4, 2 * radius + 0.12), tape, 0.11)
    mouth = gap / 2 + insertion / 4
    for height in (0.03, 0.22):
        box("Tape across the paper mouth", (mouth, 0, height), (insertion, paper_depth + 0.2, 0.05), tape, 0.01)
    for offset in (0.40, 0.68):
        box(
            "Zip track",
            (-gap / 2 - d["bellows"][1] + offset, 0, 0.19),
            (0.15, d["bellows"][0] - 0.4, 0.18),
            seal,
            0.04,
        )
    table = material("Matte sand", (0.50, 0.43, 0.34), (11, 11, 11), 0.006)
    box("Desk", (0, 0, -0.5), (95, 80, 1), table, 0.05)
    light((-8, -11, 23), (0, 0, 0), 4900, 15)
    light((10, 9, 17), (0, 0, 0), 2350, 11)
