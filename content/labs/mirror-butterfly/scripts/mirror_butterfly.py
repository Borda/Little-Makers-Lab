"""Draw one spotted butterfly wing and stand a flat mirror on the front of a box.

Purpose: Check that the box carries the mirror upright and that each stop shows the right spots.
Scope: Read centimetres from the isolated lab's geometry file. The paper carries a single
    coloured wing. Cycles supplies the reflections in a polished vertical face.
Usage: Run make model mirror-butterfly or make render mirror-butterfly from the project root.
Outputs: Populate the shared Blender scene with the drawing, box, mirror and table. Print measured
    spot clearances and the visible height at each stop, then set the box aside for the opening.
Failure: Raise ValueError if the mirror misses the paper or the box, cuts through a spot, exposes
    the wrong number of spots to the shiny side or is too low for the whole second wing.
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


def _check_fit(d, paper, outline, body, spots, mirror, carton):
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
    for x, expected in zip(d["mirror_x"], (0, 1, 2), strict=True):
        mirror.location.x = x + d["mirror_thickness"] / 2
        carton.location.x = x + d["mirror_thickness"] + d["box_depth"] / 2
        bpy.context.view_layer.update()
        (face, back), (start, end), (base, rim) = bounds(mirror)
        if not (left < face < back < right and near < start < tail < head < end < far):
            raise ValueError("Mirror must span the wing and rest fully on the sheet")
        if not isclose(base, top, abs_tol=1e-5) or not isclose(rim - base, d["mirror_height"], abs_tol=1e-5):
            raise ValueError("The long edge must lie flat on the paper")
        (front, _), (side, other), (foot, lid) = bounds(carton)
        if not isclose(back, front, abs_tol=1e-5) or not isclose(base, foot, abs_tol=1e-5):
            raise ValueError("The mirror must lie against the box with both lower edges on the paper")
        if side > start + 1e-5 or other < end - 1e-5 or lid < rim - 1e-5:
            raise ValueError("The box must back the whole mirror")
        if not isclose(face, x, abs_tol=1e-5) or (expected == 2 and not isclose(face, root, abs_tol=1e-5)):
            raise ValueError("Start with the reflecting face at the body")
        edges = [bounds(spot)[0] for spot in spots]
        clearance = min(max(face - high, low - back) for low, high in edges)
        count = sum(high < face for low, high in edges)
        if clearance <= 0 or count != expected:
            raise ValueError("Move the mirror clear of both spots and check the trial order")
        print(f"Mirror at {face:g} cm: {count} spots facing mirror, minimum clearance {clearance:.2f} cm")
    # A sight line from the eye to the far tip of the image crosses the mirror below its top edge.
    reach = -tip
    needed = d["eye_height"] * reach / (d["eye_distance"] + reach)
    if needed >= d["mirror_height"]:
        raise ValueError("The mirror is too low to show the whole second wing")
    print(f"At the body the whole second wing needs {needed:.1f} cm of the {d['mirror_height']:g} cm mirror")


def _lay_pencil(place) -> None:
    """Lay one coloured pencil in front of the mirror so its reflection shows what the shiny face is."""
    x, y = place
    radius, length, tip = 0.4, 7, 1.4
    parts = [
        ("Yellow painted wood", (1, 0.5, 0.02), length, 0, radius, radius),
        ("Bare wood", (0.85, 0.62, 0.36), tip * 0.7, length / 2 + tip * 0.35, radius, radius * 0.3),
        ("Orange pencil lead", (0.9, 0.2, 0.02), tip * 0.3, length / 2 + tip * 0.85, radius * 0.3, 0.02),
    ]
    for name, colour, size, shift, thick, thin in parts:
        bpy.ops.mesh.primitive_cone_add(
            vertices=6 if thick == thin else 32,
            radius1=thick,
            radius2=thin,
            depth=size,
            location=(x, y + shift, radius * 0.87),
            rotation=(-tau / 4, 0, 0),
        )
        bpy.context.object.name = name
        bpy.context.object.data.materials.append(material(name, colour, (3, 3, 3), 0))


def assemble() -> None:
    """Check each trial, then set the box beside the sheet so the opening keeps the answer hidden."""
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
    silver = material("Polished silver", (0.92, 0.95, 0.97), (1, 1, 1), 0, 0, finish="metal")
    # A mirror keeps the room sharp, so drop the grain that dulls ordinary metal.
    for link in list(silver.node_tree.links):
        if link.to_node.name == "Principled BSDF":
            silver.node_tree.links.remove(link)
    shader = silver.node_tree.nodes["Principled BSDF"]
    shader.inputs["Base Color"].default_value = (0.92, 0.95, 0.97, 1)
    shader.inputs["Metallic"].default_value = 1
    mirror.data.materials.append(silver)
    for face in mirror.data.polygons:
        if face.normal.x < -0.99:
            face.material_index = 1
    carton = box(
        "Tea box",
        (0, 0, d["box_height"] / 2),
        (d["box_depth"], d["box_width"], d["box_height"]),
        material("Green cardboard", (0.05, 0.42, 0.17), (12, 12, 12), 0.004),
        0,
    )
    _check_fit(d, paper, wing, body, spots, mirror, carton)
    x, y = d["opening"]
    mirror.location = (x + d["mirror_thickness"] / 2, y, d["mirror_height"] / 2 - d["paper_thickness"])
    carton.location = (
        x + d["mirror_thickness"] + d["box_depth"] / 2,
        y,
        d["box_height"] / 2 - d["paper_thickness"],
    )
    _lay_pencil(d["pencil"])
    wood = material("Pale blue table", (0.3, 0.5, 0.6), (1, 10, 10), 0.01)
    box("Table", (0, 0, -1 - d["paper_thickness"]), (120, 120, 2), wood, 0.1)
    light((-20, -12, 31), (0, 0, 0), 9500, 24)
    light((-8, 16, 20), (0, 0, 0), 3500, 16)
