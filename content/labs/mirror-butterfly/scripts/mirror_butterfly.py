"""Draw one spotted butterfly wing and reflect it in a flat upright mirror.

Purpose: Let an illustrator check what the child sees from the side with the drawing.
Scope: Read centimetres from the isolated lab's geometry file. The paper carries a single
    coloured wing. Cycles supplies the reflected wing through a polished vertical face.
Usage: Run make model mirror-butterfly or make render mirror-butterfly from the project root.
Outputs: Populate the shared Blender scene with the drawing, mirror and table. Print measured
    spot clearances for each position before saving the mirror along the body.
Failure: Raise ValueError if the mirror misses the paper, cuts through a spot or exposes
    the wrong number of spots to the shiny side.
Used by: The studio in tools/studio.py for the mirror symmetry card and its chapter.
"""

from math import cos, isclose, sin, tau

import bpy
from mathutils import Vector
from mathutils.geometry import interpolate_bezier
from studio import box, dimensions, light, material


def _draw(d):
    """Layer flat pencil marks just above the paper so the two sides can meet at the mirror."""
    navy = material("Ink", (0.008, 0.019, 0.055), (42, 42, 42), 0.001)
    orange = material("Tangerine", (1, 0.22, 0.012), (55, 55, 55), 0.002)
    yellow = material("Golden yellow", (1, 0.68, 0.015), (55, 55, 55), 0.002)
    teal = material("Turquoise", (0.02, 0.57, 0.65), (55, 55, 55), 0.002)

    def mark(name, points, pigment, layer):
        """Create a flat patch from the outline of one coloured area."""
        mesh = bpy.data.meshes.new(name)
        mesh.from_pydata([(x, y, layer * 0.001) for x, y in points], [], [list(range(len(points)))])
        mesh.update()
        obj = bpy.data.objects.new(name, mesh)
        bpy.context.collection.objects.link(obj)
        mesh.materials.append(pigment)
        return obj

    def lobe(start, curves, pigment, layer):
        """Join cubic arcs into the rounded outline of a wing lobe."""
        points = []
        for a, b, end in curves:
            segment = interpolate_bezier(*(Vector((x, y, 0)) for x, y in (start, a, b, end)), 24)
            points.extend((v.x, v.y) for v in segment[:-1])
            start = end
        return mark("Wing", points, pigment, layer)

    outline = lobe(
        (0, 0.75),
        [
            ((-1.6, 3.3), (-5.1, 5.2), (-4.95, 2.45)),
            ((-4.9, 0.8), (-4.25, 0.15), (-3.15, -0.15)),
            ((-5.0, -1.65), (-3.2, -4.25), (-1.9, -3.4)),
            ((-0.8, -2.95), (-0.3, -1.85), (0, -0.55)),
            ((0, -0.15), (0, 0.2), (0, 0.75)),
        ],
        navy,
        1,
    )
    lobe(
        (-0.15, 0.55),
        [
            ((-1.85, 3.15), (-4.8, 4.65), (-4.63, 2.35)),
            ((-4.45, 0.2), (-3.3, -0.25), (-0.15, 0.05)),
            ((-0.15, 0.2), (-0.15, 0.35), (-0.15, 0.55)),
        ],
        orange,
        2,
    )
    lobe(
        (-0.18, -0.18),
        [
            ((-4.6, 0.1), (-3.92, -2.85), (-2.62, -3.18)),
            ((-1.65, -3.55), (-0.62, -1.9), (-0.18, -0.18)),
        ],
        teal,
        3,
    )
    lobe(
        (-0.55, -0.53),
        [((-3.9, -0.25), (-2.9, -3.15), (-2, -2.39)), ((-1.47, -2.05), (-1, -1.24), (-0.55, -0.53))],
        yellow,
        4,
    )
    body = mark("Body", [(0, -2.75), (0, 2.8), (-0.23, 2.8), (-0.23, -2.75)], navy, 5)
    spots = []
    for x in d["spot_x"]:
        for radius, colour, layer in [(d["spot_radius"] + 0.13, yellow, 3), (d["spot_radius"], navy, 4)]:
            circle = [(x + radius * cos(i * tau / 48), d["spot_y"] + radius * sin(i * tau / 48)) for i in range(48)]
            spot = mark("Spot", circle, colour, layer)
        spots.append(spot)
    return outline, body, spots


def _check_fit(d, paper, outline, body, spots, mirror):
    """Measure the reflective face relative to the sheet and both spots in each trial."""

    def bounds(obj):
        """Return world-space limits from the Blender mesh after moving the mirror."""
        vertices = [obj.matrix_world @ v.co for v in obj.data.vertices]
        return [(min(axis), max(axis)) for axis in zip(*vertices)]

    bpy.context.view_layer.update()
    (left, right), (near, far), (_, top) = bounds(paper)
    (tip, root), (tail, head), _ = bounds(outline)
    if not (left < tip < root < right and near < tail < head < far and isclose(root, bounds(body)[0][1])):
        raise ValueError("The wing must fit on the paper and touch the body")
    for x, expected in zip(d["mirror_x"], (2, 1, 0), strict=True):
        mirror.location.x = x + d["mirror_thickness"] / 2
        bpy.context.view_layer.update()
        (face, back), (start, end), (base, rim) = bounds(mirror)
        if not (left < face < back < right and near < start < tail < head < end < far):
            raise ValueError("Mirror must span the wing and rest fully on the sheet")
        if not isclose(base, top, abs_tol=1e-5) or not isclose(rim - base, d["mirror_height"], abs_tol=1e-5):
            raise ValueError("The long edge must lie flat on the paper")
        if not isclose(face, x, abs_tol=1e-5) or (expected == 2 and not isclose(face, root, abs_tol=1e-5)):
            raise ValueError("Start with the reflecting face at the body")
        edges = [bounds(spot)[0] for spot in spots]
        clearance = min(max(face - high, low - back) for low, high in edges)
        count = sum(high < face for low, high in edges)
        if clearance <= 0 or count != expected:
            raise ValueError("Move the mirror clear of both spots and check the trial order")
        print(f"Mirror at {face:g} cm: {count} spots facing mirror, minimum clearance {clearance:.2f} cm")
    mirror.location.x = d["mirror_thickness"] / 2


def assemble() -> None:
    """Place the reflective surface at the edge of the body after checking each trial."""
    d = dimensions()
    paper = box(
        "Postcard",
        (0, 0, -d["paper_thickness"] / 2),
        (d["paper_width"], d["paper_length"], d["paper_thickness"]),
        material("Ivory card", (0.91, 0.87, 0.75), (24, 24, 24), 0.007),
        0,
    )
    wing, body, spots = _draw(d)
    backing = material("Blue backing", (0.01, 0.12, 0.3), (5, 5, 5), 0.003)
    mirror = box(
        "Mirror",
        (0, 0, d["mirror_height"] / 2),
        (d["mirror_thickness"], d["mirror_width"], d["mirror_height"]),
        backing,
        0,
    )
    silver = material("Polished silver", (0.92, 0.95, 1), (1, 1, 1), 0, 0.01)
    silver.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value = 1
    mirror.data.materials.append(silver)
    for face in mirror.data.polygons:
        if face.normal.x < -0.99:
            face.material_index = 1
    _check_fit(d, paper, wing, body, spots, mirror)
    wood = material("Blue table", (0.06, 0.23, 0.34), (1, 10, 10), 0.018)
    box("Table", (0, 0, -1 - d["paper_thickness"]), (120, 120, 2), wood, 0.1)
    light((-20, -12, 31), (0, 0, 0), 9500, 24)
    light((-8, 16, 20), (0, 0, 0), 3500, 16)
