"""Assemble three equally long yarn strands between two tape tabs.

Purpose: Give the lab opening a recognisable three-colour rope and check that all turn settings fit the same strands.
Scope: Read centimetres from out/geometry.json and model the working length between the inner tape edges. Colour
    distinguishes the three paths. The helix represents an idealised even twist of yarn held straight on the table.
    The finished tag folds the same rope in half. Its two windings show the shape only. How far a real rope winds
    round itself depends on the yarn.
Usage: Run make model yarn-rope or make render yarn-rope from the repository root.
Outputs: Add the middle trial, the finished tag, tape tabs, tabletop, and lighting to the shared Blender scene.
Failure: Invalid dimensions or disagreement between tab positions and sampled strand centres raises an error.
Used by: The local Blender workflow for the yarn rope lab.
"""

from itertools import pairwise
from math import cos, isclose, pi, sin, sqrt

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _strands(length, radius, turns, materials, name):
    """Build the three centre lines and return their axial span and endpoints."""
    helix_radius = 2 * radius / sqrt(3)
    span = sqrt(length**2 - (2 * pi * turns * helix_radius) ** 2)
    height = radius + helix_radius
    divisions = max(30, turns * 80)
    ends = []
    for index, yarn in enumerate(materials):
        phase = pi / 6 + index * 2 * pi / 3
        curve = bpy.data.curves.new(f"Strand {index + 1}", "CURVE")
        curve.dimensions = "3D"
        curve.bevel_depth = radius
        curve.bevel_resolution = 4
        curve.materials.append(yarn)
        spline = curve.splines.new("POLY")
        spline.points.add(divisions)
        for step, point in enumerate(spline.points):
            ratio = step / divisions
            angle = phase + 2 * pi * turns * ratio
            y = helix_radius * cos(angle)
            z = height + helix_radius * sin(angle)
            if turns == 0:
                y, z = (index - 1) * 2 * radius, height
            point.co = (span * (ratio - 0.5), y, z, 1)
        measured = sum((b.co.xyz - a.co.xyz).length for a, b in zip(spline.points, spline.points[1:]))
        if not isclose(measured, length, abs_tol=0.005):
            raise ValueError(f"{turns} turns: strand length {measured:g} cm differs from {length:g} cm")
        ends.extend((spline.points[0].co.xyz, spline.points[-1].co.xyz))
        obj = bpy.data.objects.new(f"{name} strand {index + 1}", curve)
        bpy.context.collection.objects.link(obj)
    return span, ends, height


def _yarn(name, points, radius, yarn):
    """Lay one yarn along the points."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 4
    curve.materials.append(yarn)
    spline = curve.splines.new("POLY")
    spline.points.add(len(points) - 1)
    for spot, point in zip(spline.points, points, strict=True):
        spot.co = (*point, 1)
    bpy.context.collection.objects.link(bpy.data.objects.new(name, curve))


def _length(points):
    """Measure a line through the points."""
    return sum((b - a).length for a, b in pairwise(points))


def _folded_line(rope, windings, offset):
    """Return the centre line of a rope folded in half whose halves wind round each other, and the wound length."""
    eye = [
        Vector((1.3 * sin(pi * u / 40), offset * cos(pi * u / 40) + 0.35 * sin(pi * u / 20), 0)) for u in range(1, 40)
    ]
    half = (rope - _length([Vector((0, offset, 0)), *eye, Vector((0, -offset, 0))])) / 2
    span = sqrt(half**2 - (2 * pi * windings * offset) ** 2)
    winding = []
    for step in range(121):
        angle = 2 * pi * windings * (step / 120 - 1)
        winding.append(Vector((span * (step / 120 - 1), offset * cos(angle), offset * sin(angle))))
    back = [Vector((point.x, -point.y, -point.z)) for point in reversed(winding)]
    line = [*winding, *eye, *back]
    if not isclose(_length(line), rope, abs_tol=0.02):
        raise ValueError("The tag must use the whole length of the twisted rope")
    return line, span


def _tag(d, rope, turns, yarns, tape, place) -> None:
    """Add the rope folded in half, its tape cap and the tie with two free ends."""
    radius = d["strand_radius"]
    helix = 2 * radius / sqrt(3)
    bundle = helix + radius
    line, span = _folded_line(rope, d["tag_windings"], bundle)
    base = place + Vector((0, 0, 2 * bundle))
    # Carry one sideways direction along the line, so the three strands turn evenly round it.
    side, walked = Vector((0, 0, 1)), 0.0
    paths: tuple[list, list, list] = ([], [], [])
    for index, point in enumerate(line):
        ahead = (line[min(index + 1, len(line) - 1)] - line[max(index - 1, 0)]).normalized()
        side = (side - ahead * side.dot(ahead)).normalized()
        across = ahead.cross(side)
        walked += (point - line[index - 1]).length if index else 0
        for number, path in enumerate(paths):
            angle = 2 * pi * (number / 3 - turns * walked / rope)
            path.append(base + point + (side * cos(angle) + across * sin(angle)) * helix)
    for number, path in enumerate(paths):
        _yarn(f"Tag strand {number + 1}", path, radius, yarns[number])
    end = base.x - span
    width = d["tape_width"]
    box("Tape round both ends", (end - width / 2 + 0.3, base.y, base.z), (width, 1.7, 1.5), tape, 0.25)
    ring = 2 * bundle + radius
    wraps = [
        Vector((end + 0.6 + a / 48 * 2 * radius, base.y + ring * cos(pi * a / 24), base.z + ring * sin(pi * a / 24)))
        for a in range(48 * d["tie_wraps"] + 1)
    ]
    _yarn("Tie", wraps, radius, yarns[0])
    free = (d["tie_length"] - _length(wraps)) / 2
    if free < 8:
        raise ValueError("The tie needs two ends of at least 8 cm for a double knot and the bag")
    for sign in (-1, 1):
        x, y = end + 1.05, base.y + sign * 0.1
        points = [Vector((x, y + sign * ring * sin(a * pi / 16), base.z + ring * cos(a * pi / 16))) for a in range(9)]
        points += [
            Vector((x - 0.55 * a, points[8].y + sign * (0.25 + 0.5 * sin(a / 2.5)), max(radius, base.z - 0.35 * a)))
            for a in range(1, 11)
        ]
        _yarn("Free end of the tie", points, radius, yarns[0])
    if min(point.z for path in paths for point in path) - radius < -1e-6:
        raise ValueError("The tag must lie on the table")
    print(f"Tag verified: {rope:.2f} cm of rope folded, {span + 1.3:.1f} cm long without tape, tie ends {free:.1f} cm")


def assemble() -> None:
    """Check all spans against the tape and light the middle trial."""
    d = dimensions()
    length, radius = d["strand_length"], d["strand_radius"]
    tape_width, tape_depth, thickness = d["tape_width"], d["tape_depth"], d["tape_thickness"]
    materials = [
        material("Turquoise wool", (0.024, 0.52, 0.58), (18, 19, 21), 0.03),
        material("Coral wool", (0.89, 0.19, 0.075), (19, 19, 20), 0.03),
        material("Ivory wool", (0.88, 0.78, 0.58), (19, 20, 20), 0.03),
    ]
    tape = material("Masking tape", (0.78, 0.55, 0.22), (15, 15, 15), 0.011)
    ink = material("Ruler marks", (0.06, 0.04, 0.02), (1, 1, 1), 0)
    spans = []
    for turns in d["turns"]:
        visible = turns == d["turns"][1]
        name = f"{turns} turns"
        span, ends, height = _strands(length, radius, turns, materials, name)
        spans.append(span)
        # Match the visible tape inner edges to the checked endpoints.
        for endpoint in ends:
            if not isclose(abs(endpoint.x), span / 2, abs_tol=0.00001) or abs(endpoint.y) + radius >= tape_depth / 2:
                raise ValueError(f"{name}: strand misses its tape tab")
        print(f"Yarn fit verified: {name}, {length:g} cm per strand, tab span {span:.2f} cm")
        if visible:
            tab_height = height + radius + thickness
            for side in (-1, 1):
                x = side * (span + tape_width) / 2
                box("Tape over the strands", (x, 0, tab_height / 2), (tape_width, tape_depth, tab_height), tape, 0.02)
            # The fixed tape continues flat on the table on both sides of the strands.
            left = -(span + tape_width) / 2
            box("Tape on the table", (left, 0, thickness / 2), (tape_width, d["tape_length"], thickness), tape, 0.01)
            box("Dot", (span / 2 + 1.4, 0, tab_height + 0.005), (0.45, 0.45, 0.01), ink, 0)
            wood = material("Beech ruler", (0.66, 0.43, 0.20), (1, 15, 15), 0.02)
            # The ruler lies aside, so the opening does not give the result away.
            zero = -7.5
            box("Ruler", (zero + 10, -5.4, 0.13), (21, 2.4, 0.26), wood, 0.04)
            for mark in range(21):
                depth = 1.0 if mark % 5 == 0 else 0.5
                box("Centimetre mark", (zero + mark, -4.3 - depth / 2, 0.265), (0.045, depth, 0.01), ink, 0)
        else:
            for obj in tuple(bpy.context.collection.objects):
                if obj.name.startswith(f"{name} strand"):
                    bpy.data.objects.remove(obj, do_unlink=True)
    if not isclose(spans[0], length) or not spans[0] > spans[1] > spans[2]:
        raise ValueError("The three turn counts must shorten the axial span in sequence")
    _tag(d, spans[-1], d["turns"][-1], materials, tape, Vector((3.5, -8.6, 0)))
    surface = material("Blue slate", (0.09, 0.14, 0.22), (6, 6, 8), 0.008)
    box("Table", (0, 0, -1), (80, 65, 2), surface, 0.1)
    target = Vector((0, 0, 0))
    light((-12, -9, 24), target, 5600, 16)
    light((10, 4, 17), target, 3300, 12)
