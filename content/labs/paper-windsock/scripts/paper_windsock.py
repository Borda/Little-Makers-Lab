"""Build the hanging paper windsock and measure the space for the cardboard fan.

Purpose: Check the open ends of the tube, the cord under the upper band and both approaches of the fan.
Scope: Work in centimetres from the prepared geometry. Treat the paper as round and the cotton as taut.
    The bands follow one turn around the paper. Spare tape overlaps the seam and is not drawn twice.
    The view freezes the start of a stroke. It does not simulate airflow, grip, tape adhesion or motion.
Usage: Run make model paper-windsock or make render paper-windsock from the project root.
Outputs: Print measurements and leave the left-hand setup in the shared Blender studio.
Failure: Reject insufficient material, a misplaced attachment or a wrong starting gap before saving.
Used by: The studio for the windsock card and the chapter preview.
"""

from math import cos, dist, isclose, sin, sqrt, tau

import bpy
from studio import box, dimensions, light, material


def _check(label, measured, expected):
    """Allow for Blender's single-precision coordinates."""
    if not isclose(measured, expected, abs_tol=0.00001):
        raise ValueError(f"{label}: measured {measured:g} cm, expected {expected:g} cm")


def _wrap(name, radius, bottom, height, finish, thickness, ridge=0):
    """Roll a strip around the vertical axis and leave both ends open."""
    vertices = []
    count = 192
    for i in range(count):
        angle = tau * i / count
        # The upper tape rises over the cord at two opposite points.
        r = radius + ridge * max(0, 1 - abs(sin(angle)) * 10)
        vertices.extend((r * cos(angle), r * sin(angle), z) for z in (bottom, bottom + height))
    faces = [(i, (i + 2) % len(vertices), (i + 2) % len(vertices) + 1, i + 1) for i in range(0, len(vertices), 2)]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = True
    part.modifiers.new("Layer", "SOLIDIFY").thickness = thickness
    return part


def _hang(d):
    """Measure the open paper cylinder, both bands and the suspended length of string."""
    red = material("Vermilion paper", (0.95, 0.069, 0.018), (16, 16, 16), 0.011)
    gold = material("Golden tape", (1.0, 0.67, 0.029), (12, 12, 12), 0.008)
    radius = d["circumference"] / tau
    base, height, width = d["clearance"], d["height"], d["tape_width"]
    if not 0 < 2 * width < height or base <= 0:
        raise ValueError("Leave a visible paper section between the bands and room below the tail")
    paper = _wrap("Sleeve", radius, base, height, red, d["paper_thickness"])
    top = base + height
    cord = d["cord_radius"]
    tape = d["paper_thickness"]
    lower = _wrap("Tail", radius + tape, base, width, gold, tape)
    upper = _wrap("Hanger band", radius + tape, top - width, width, gold, tape, 2 * cord)

    # Read the actual strip edges. The polygonal approximation shortens the paper by about 0.001 cm.
    for obj in (paper, lower, upper):
        edge = [v.co for v in obj.data.vertices][::2]
        length = sum(dist(a, b) for a, b in zip(edge, edge[1:] + edge[:1]))
        if obj == paper:
            if abs(length - d["circumference"]) > 0.002:
                raise ValueError("The short sides of the sheet must meet without overlap")
        elif length >= d["tape_length"]:
            raise ValueError("Each tape strip must reach beyond the seam")
        print(f"{obj.name}: one turn {length:.3f} cm")
    _check("Tail band at foot", lower.data.vertices[0].co.z, paper.data.vertices[0].co.z)
    _check("Top band at rim", upper.data.vertices[1].co.z, paper.data.vertices[1].co.z)
    _check("Paper height", upper.data.vertices[1].co.z - lower.data.vertices[0].co.z, height)
    reach = radius + cord
    free = d["string"] / 2 - width
    if free <= reach:
        raise ValueError("Allow enough string to lift the midpoint above the tube")
    rise = sqrt(free**2 - reach**2)
    curve = bpy.data.curves.new("Cotton", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = cord
    path = curve.splines.new("POLY")
    path.points.add(4)
    path.points[2].co = (0, 0, top + rise, 1)
    for side in (-1, 1):
        path.points[2 + side].co = (side * reach, 0, top, 1)
        path.points[2 + 2 * side].co = (side * reach, 0, top - width, 1)
    curve.materials.append(material("Blue cotton", (0.015, 0.04, 0.088), (11, 11, 11), 0.015))
    bpy.context.collection.objects.link(bpy.data.objects.new("String", curve))
    _check("String length", path.calc_length(), d["string"])
    for point in (path.points[0], path.points[4]):
        x, _, z, _ = point.co
        rim = max(upper.data.vertices, key=lambda v: x * v.co.x)
        _check("Cord touches paper", abs(x) - cord, radius)
        _check("Cord under tape", abs(x) + cord, abs(rim.co.x) - tape)
        _check("End at tape edge", z, upper.data.vertices[0].co.z)
    print(f"Grip {rise:.2f} cm above rim, tail {base:g} cm above table")
    return lower


def assemble() -> None:
    """Check the still reference, then set the same fan on either side at each trial distance."""
    d = dimensions()
    tail = _hang(d)
    card = material("Teal card", (0.003, 0.32, 0.35), (17, 15, 15), 0.017)
    size, thickness = d["fan_size"], d["fan_thickness"]
    centre = d["clearance"] + d["height"] / 2
    fan = box("Cardboard fan", (0, 0, centre), (thickness, size, size), card, 0.045)
    for gap in reversed(d["starting_gaps"]):
        for side in (1, -1):
            fan.location.x = side * (d["circumference"] / tau + d["paper_thickness"] + gap + thickness / 2)
            graph = bpy.context.evaluated_depsgraph_get()
            mesh = fan.evaluated_get(graph)
            vertices = [mesh.matrix_world @ v.co for v in mesh.data.vertices]
            near = min(side * v.x for v in vertices)
            edge = max(side * v.co.x for v in tail.evaluated_get(graph).data.vertices)
            bottom, top = min(v.z for v in vertices), max(v.z for v in vertices)
            if near <= edge or bottom <= 0:
                raise ValueError("Keep the card clear of the sleeve and table")
            _check("Gap to lower rim", near - edge, gap)
            _check("Fan height", top - bottom, size)
            _check("Fan width", max(v.y for v in vertices) - min(v.y for v in vertices), size)
            _check("Fan centre", (top + bottom) / 2, centre)
            print(f"Fan on {'left' if side < 0 else 'right'}: {near - edge:.2f} cm to tail")
    table = material("Pale limestone", (0.65, 0.73, 0.77), (4, 4, 4), 0.012)
    box("Table", (0, 0, -1), (250, 300, 2), table, 0.15)
    for pos, power, size in [((19, -24, 39), 13500, 25), ((-24, 10, 32), 8500, 24)]:
        light(pos, (-10, 0, 9), power, size)
