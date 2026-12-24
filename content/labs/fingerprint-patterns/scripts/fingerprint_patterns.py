"""Model the printed sheet of six invented line patterns under clipped tracing paper.

Purpose: Show the pattern sheet, the tracing paper held by two clips, a ruler and a pencil on a table.
Scope: Read centimetres from out/geometry.json and place the same six line families as drawings/craft.svg.
    The line families are teaching shapes with no source in fingerprints from any person.
Usage: Run make model fingerprint-patterns or make render fingerprint-patterns from the repository root.
Outputs: Add the sheet, lines, start dots, letters, tracing paper, clips and tools to the shared studio scene.
Failure: Raise an error before publishing the model if frames overlap, a line leaves its frame or lines lie too close.
Used by: The Little Makers Lab Blender model and rendering workflow for the ridge pattern card.
"""

from itertools import combinations, pairwise
from math import cos, dist, pi, sin

import bpy
from studio import box, dimensions, material

Line = list[tuple[float, float]]

# The middle of each frame on the 170 × 215 mm sheet, which starts 20 mm from the left and 60 mm from the top.
CENTRES = {"A": (42, 35), "B": (128, 35), "C": (42, 107), "D": (128, 107), "E": (42, 179), "F": (128, 179)}


def _patterns() -> dict[str, tuple[list[Line], tuple[float, float]]]:
    """Return the lines of each pattern and its start dot in millimetres around the middle of the frame."""
    half = [pi * i / 30 for i in range(31)]
    legs = [-36.0 + 2 * i for i in range(37)]
    rings = [[(7 * k * cos(2 * a), 5.2 * k * sin(2 * a)) for a in half] for k in range(1, 6)]
    arches = [[(x, 22 * cos(pi * x / 72) ** 2 - 9 + 6 * (k - 2)) for x in legs] for k in range(5)]
    loops = [
        [(-36.0, 5.0 * k), *((8 + 5 * k * sin(a), 5 * k * cos(a)) for a in half), (-36.0, -5.0 * k)]
        for k in range(1, 6)
    ]
    upright = [
        [(-6.0 * k, -28.0), *((-6 * k * cos(a), 2 + 6 * k * sin(a)) for a in half), (6.0 * k, -28.0)]
        for k in range(1, 5)
    ]
    leaning = [[(x + 0.35 * y, y) for x, y in line] for line in upright]
    turns = [(21.5 - 4.6 * i / 40, pi + 2 * pi * i / 40) for i in range(171)]
    spiral = [(radius * cos(a), radius * sin(a)) for radius, a in turns]
    snakes = [
        [
            (-36.0, 10.0 + r),
            *((20 + r * sin(a), 10 + r * cos(a)) for a in half),
            *((-20 - (20 - r) * sin(a), -10 + (20 - r) * cos(a)) for a in half),
            (36.0, r - 30.0),
        ]
        for r in (5, 10, 15)
    ]
    return {
        "A": (rings, (28, 0)),
        "B": (arches, (-36, -15)),
        "C": (loops, (-36, 20)),
        "D": (leaning, (-27.8, -28)),
        "E": ([spiral], (-21.5, 0)),
        "F": (snakes, (-36, 20)),
    }


def _dense(line: Line) -> Line:
    """Add points along long straight parts so that gaps are measured everywhere."""
    points = []
    for (x1, y1), (x2, y2) in pairwise(line):
        count = max(1, round(dist((x1, y1), (x2, y2))))
        points += [(x1 + (x2 - x1) * i / count, y1 + (y2 - y1) * i / count) for i in range(count)]
    return [*points, line[-1]]


def _check(d: dict) -> float:
    """Check frames, line fit and spacing.

    Return the smallest gap between two lines in centimetres.
    """
    width, height = d["frame"]
    sizes = {name: (d["check_square"],) * 2 if name == "E" else (width, height) for name in CENTRES}
    for first, second in combinations(CENTRES, 2):
        apart = [abs(a - b) / 10 for a, b in zip(CENTRES[first], CENTRES[second], strict=True)]
        if all(gap < (sizes[first][i] + sizes[second][i]) / 2 for i, gap in enumerate(apart)):
            raise ValueError(f"The frames {first} and {second} overlap")
    gaps = []
    for name, (lines, _) in _patterns().items():
        reach = [max(abs(point[axis]) for line in lines for point in line) / 10 for axis in (0, 1)]
        if any(reach[axis] + 0.05 >= sizes[name][axis] / 2 for axis in (0, 1)):
            raise ValueError(f"A line of pattern {name} leaves its frame")
        for one, other in combinations([_dense(line) for line in lines], 2):
            gaps.append(min(dist(p, q) for p in one for q in other) / 10)
    if min(gaps) < d["line_gap"]:
        raise ValueError(f"Two lines lie only {min(gaps):.2f} cm apart, too close for a pencil")
    if tuple(d["overlay"][:2]) != tuple(d["sheet"][:2]):
        raise ValueError("The tracing paper must cover the whole sheet to reach the clips and every pattern")
    return min(gaps)


def _wire(name: str, lines: list, radius: float, finish: bpy.types.Material, closed: bool = False) -> None:
    """Draw several lines through three-dimensional points as one thin curve."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 3
    curve.materials.append(finish)
    for points in lines:
        spline = curve.splines.new("POLY")
        spline.points.add(len(points) - 1)
        for target, point in zip(spline.points, points, strict=True):
            target.co = (*point, 1)
        spline.use_cyclic_u = closed
    bpy.context.collection.objects.link(bpy.data.objects.new(name, curve))


def _print_sheet(top: float, ink: bpy.types.Material, red: bpy.types.Material, frame: bpy.types.Material) -> None:
    """Place the lines, dots, letters and frames of all six patterns on the sheet."""
    for name, (lines, start) in _patterns().items():
        x, y = (20 + CENTRES[name][0]) / 10 - 10.5, 14.85 - (60 + CENTRES[name][1]) / 10
        half_w, half_h = (2.5, 2.5) if name == "E" else (4, 3.3)
        _wire(f"Pattern {name}", [[(x + u / 10, y + v / 10, top) for u, v in line] for line in lines], 0.05, ink)
        corners = [(x + a * half_w, y + b * half_h, top) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        _wire(f"Frame {name}", [corners], 0.02, frame, closed=True)
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=32, radius=0.2, depth=0.02, location=(x + start[0] / 10, y + start[1] / 10, top + 0.05)
        )
        bpy.context.object.name = f"Start dot {name}"
        bpy.context.object.data.materials.append(red)
        label = bpy.data.curves.new(f"Letter {name}", "FONT")
        label.body, label.size, label.align_x, label.align_y = name, 0.95, "CENTER", "CENTER"
        label.offset = 0.02
        label.materials.append(ink)
        letter = bpy.data.objects.new(f"Letter {name}", label)
        bpy.context.collection.objects.link(letter)
        letter.location = (x + (2.05 if name == "E" else 3.5), y + (1.8 if name == "E" else 2.5), top + 0.01)


def _add_tools(d: dict, ink: bpy.types.Material) -> None:
    """Lay a ruler and a pencil on the table beside the sheet."""
    width, length, thickness = d["ruler"]
    yellow = material("Painted wood ruler", (0.95, 0.62, 0.12), (1, 1, 1), 0)
    box("Ruler", (-16, 0, thickness / 2), (width, length, thickness), yellow, 0.05)
    marks = [
        [(-16 - width / 2, y, thickness), (-16 - width / 2 + (1.1 if i % 5 == 0 else 0.6), y, thickness)]
        for i in range(1, int(length))
        for y in [length / 2 - i]
    ]
    _wire("Ruler marks", marks, 0.03, ink)
    thick, total = d["pencil"]
    radius, tip = thick / 2, 2.0
    teal = material("Painted wood pencil", (0.02, 0.36, 0.33), (1, 1, 1), 0)
    wood = material("Bare wood pencil tip", (0.85, 0.6, 0.36), (1, 1, 1), 0)
    for name, start, depth, wide, narrow, finish in (
        ("Pencil", -total / 2, total - tip, radius, radius, teal),
        ("Pencil tip", total / 2 - tip, tip * 0.75, radius, radius * 0.25, wood),
        ("Pencil lead", total / 2 - tip * 0.25, tip * 0.25, radius * 0.25, 0.01, ink),
    ):
        bpy.ops.mesh.primitive_cone_add(
            vertices=6 if name == "Pencil" else 32,
            radius1=wide,
            radius2=narrow,
            depth=depth,
            location=(16, start + depth / 2, radius),
            rotation=(-pi / 2, 0, 0),
        )
        bpy.context.object.name = name
        bpy.context.object.data.materials.append(finish)


def assemble() -> None:
    """Check the printed patterns and build the clipped sheet on the table."""
    d = dimensions()
    gap = _check(d)
    length, width, thickness = d["sheet"]
    paper = material("Cream drawing paper", (0.92, 0.88, 0.8), (16, 16, 18), 0.004)
    ink = material("Blue pencil", (0.015, 0.04, 0.084), (19, 19, 19), 0.002)
    red = material("Red printed dot", (0.6, 0.05, 0.02), (19, 19, 19), 0.002)
    frame = material("Grey printed frame", (0.35, 0.45, 0.5), (19, 19, 19), 0.002)
    table = material("Oak wooden tabletop", (0.62, 0.42, 0.22), (0.7, 0.7, 4), 0.016)
    box("Pattern sheet", (0, 0, thickness / 2), (length, width, thickness), paper, 0.008)
    _print_sheet(thickness, ink, red, frame)

    tracing_paper = material("Tracing paper", (0.9, 0.95, 1.0), (15, 15, 15), 0.002)
    tracing_paper.node_tree.nodes.get("Principled BSDF").inputs["Alpha"].default_value = 0.1
    level = thickness + 0.09
    box("Tracing paper on top", (0, 0, level), tuple(d["overlay"]), tracing_paper, 0)
    steel = material("Steel paper clip", (0.45, 0.5, 0.55), (1, 1, 1), 0)
    edge, half = width / 2, [pi * i / 12 for i in range(13)]
    for name, x in (("Left paper clip", -5.5), ("Right paper clip", 5.5)):
        z = level + 0.05
        loop = [
            (x - 0.3, edge - 2.2, z),
            *((x + 0.1 - 0.4 * cos(a), edge + 0.4 + 0.4 * sin(a), z) for a in half),
            *((x - 0.1 + 0.6 * cos(a), edge - 2.2 - 0.6 * sin(a), z) for a in half),
            (x - 0.7, edge + 0.1, z),
        ]
        _wire(name, [loop], 0.05, steel)
    _add_tools(d, ink)
    print(f"Pattern sheet verified: {length:g} × {width:g} cm, six frames apart, every line inside its frame")
    print(f"Smallest gap between two neighbouring lines: {gap:.2f} cm. Check square around E: {d['check_square']} cm")
    box("Tabletop", (0, 0, -0.5), (180, 160, 1), table, 0.2)
