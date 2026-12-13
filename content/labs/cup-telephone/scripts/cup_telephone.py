"""Build two paper telephone cups joined by a cotton cord.

Purpose: Show the contact between the cup bottoms, cord and paper-clip anchors in a compact tabletop view.
Scope: Dimensions are in centimetres. The opening uses the full cord coiled on the table. Straight and sagging
    trial spans are measured separately. These geometry checks place the parts and do not estimate speech clarity.
Usage: Run make model cup-telephone or make render cup-telephone from the repository root.
Outputs: Add the cups, cord, anchors, table and lighting to the shared studio scene.
Failure: Reject a cord that cannot pass through the holes, anchors that cannot rest against the bases and cord
    geometry that disagrees with the trial dimensions.
Used by: The model and render workflow for the cup telephone lab.
"""

from itertools import pairwise
from math import cos, isclose, pi, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _wire(name, points, radius, finish):
    """Make a round strand following the checked centreline."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 4
    trace = curve.splines.new("POLY")
    trace.points.add(len(points) - 1)
    for point, position in zip(trace.points, points):
        point.co = (*position, 1)
    strand = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(strand)
    strand.data.materials.append(finish)
    return trace.calc_length()


def _cup(d, base, direction, finish, steel):
    """Revolve the cup shell and fit the clip inside the central hole."""
    radial = Vector((-direction.y, direction.x, 0))
    up = Vector((0, 0, 1))
    base_radius, rim_radius, height = (d[key] for key in ("base_radius", "rim_radius", "cup_height"))
    wall, floor, hole = (d[key] for key in ("paper", "base", "hole_radius"))
    profile = [
        (hole, 0),
        (base_radius, 0),
        (rim_radius, height),
        (rim_radius + 0.06, height + 0.06),
        (rim_radius, height + 0.13),
        (rim_radius - 0.10, height + 0.08),
        (rim_radius - wall, height - 0.14),
        (base_radius - wall, floor),
        (hole, floor),
    ]
    segment_count = 64
    angles = [2 * pi * index / segment_count for index in range(segment_count)]
    vertices = [
        base + level * direction + radius * (cos(angle) * radial + sin(angle) * up)
        for radius, level in profile
        for angle in angles
    ]
    faces = []
    for ring in range(len(profile)):
        inner = ring * segment_count
        outer = (ring + 1) % len(profile) * segment_count
        for step in range(segment_count):
            following = (step + 1) % segment_count
            faces.append((inner + step, outer + step, outer + following, inner + following))
    mesh = bpy.data.meshes.new("Paper cup shell")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    cup = bpy.data.objects.new("Paper cup", mesh)
    bpy.context.collection.objects.link(cup)
    cup.data.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = True

    # A laid-flat clip crosses the paper opening and leaves room inside the bottom.
    clip_radius = 0.055
    clip_points = [
        base
        + (floor + clip_radius) * direction
        + d["clip_width"] / 2 * cos(angle) * radial
        + d["clip_length"] / 2 * sin(angle) * up
        for angle in [index * pi / 40 for index in range(83)]
    ]
    _wire("Paper clip", clip_points, clip_radius, steel)
    measured_hole = min((vertex.co - base).length for vertex in mesh.vertices)
    if not d["cord_radius"] < measured_hole < d["clip_width"] / 2:
        raise ValueError(f"Cord and clip do not fit measured hole radius {measured_hole:g} cm")
    clip_extent = max((point - base - (floor + clip_radius) * direction).length for point in clip_points)
    if clip_extent + clip_radius >= base_radius - wall:
        raise ValueError("Paper clip protrudes past the cup bottom")
    return base + (floor + clip_radius) * direction


def assemble() -> None:
    """Check all spans, then stage the actual cord with both complete cups."""
    d = dimensions()
    length, slack = d["length"], d["slack_span"]
    if not 0 < slack < length:
        raise ValueError("A sagging cord needs a shorter span than the taut cord")

    blue = material("Ocean-blue paper", (0.036, 0.43, 0.66), (8, 8, 10), 0.003)
    orange = material("Apricot paper", (0.91, 0.30, 0.11), (8, 8, 10), 0.003)
    cotton = material("Indigo cotton", (0.12, 0.07, 0.26), (10, 10, 25), 0.012)
    steel = material("Clip steel", (0.50, 0.52, 0.55), (21, 21, 21), 0.002, 0.27)
    directions = [Vector((-0.81, -0.59, 0)).normalized(), Vector((0.81, -0.59, 0)).normalized()]
    bases = [Vector((-11, 0, 4.06)), Vector((11, 0, 4.06))]
    anchors = [
        _cup(d, base, direction, finish, steel) for base, direction, finish in zip(bases, directions, (orange, blue))
    ]

    # Use the same free length in both trial layouts. A sampled parabola represents sag only.
    taut = (Vector((length, 0, 0)) - Vector((0, 0, 0))).length
    sag_min, sag_max = 0.0, length / 2
    for _ in range(28):
        sag = (sag_min + sag_max) / 2
        trial = [Vector((slack * t, 0, -4 * sag * t * (1 - t))) for t in (i / 80 for i in range(81))]
        measured = sum((right - left).length for left, right in pairwise(trial))
        if measured < length:
            sag_min = sag
        else:
            sag_max = sag
    if not isclose(measured, taut, abs_tol=0.001):
        raise ValueError(f"Sagging cord: {measured:.3f} cm, expected {taut:.3f} cm")

    # Stage a readable coil between the cups, with measured leads to both bases.
    inner, outer = 1.0, 9.0
    for _ in range(28):
        radius = (inner + outer) / 2
        coil = [
            Vector((radius * cos(angle), -0.5 + radius * 0.94 * sin(angle), 0.13 + 0.0024 * index))
            for index in range(361)
            for angle in (pi - 11 * pi * index / 360,)
        ]
        free_cord = [bases[0], *coil, bases[1]]
        coiled = sum((right - left).length for left, right in pairwise(free_cord))
        if coiled < length:
            inner = radius
        else:
            outer = radius
    coiled = _wire("Cotton cord", [anchors[0], *free_cord, anchors[1]], d["cord_radius"], cotton)
    expected = length + sum((anchor - base).length for anchor, base in zip(anchors, bases))
    if not isclose(coiled, expected, abs_tol=0.002):
        raise ValueError(f"Finished cord: {coiled:.3f} cm, expected {expected:.3f} cm")
    print(
        f"Cup fit verified: {taut:g} cm taut span, sagging span {slack:g} cm with {sag:.1f} cm drop, matching returned taut trial."
    )

    surface = material("Warm ivory tabletop", (0.74, 0.65, 0.47), (12, 12, 12), 0.011)
    box("Table", (0, 0, -1), (250, 140, 2), surface, 0.18)
    light((-20, -8, 33), (0, 0, 2), 17500, 25)
    light((17, 12, 27), (0, 0, 2), 10500, 24)
