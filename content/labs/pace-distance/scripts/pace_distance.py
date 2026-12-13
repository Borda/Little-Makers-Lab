"""Measure miniature calibration and test lanes for step-based distance estimates.

Purpose: Give the illustrator a model of measured endpoints and different numbers of footfalls.
Scope: Dimensions are centimetres, with site spans shown at 1:20. Stylised flat rubber sole meshes model each
    footfall with the toe facing along the route.
Usage: Run make model pace-distance or make render pace-distance from the repository root.
Outputs: Populate the shared Blender studio with marked lanes and two examples of regular steps.
Failure: Spans, footprints or spacing outside the specified lane geometry stop the build.
Used by: The workspace model and lab builders. This measures a miniature geometry where the final toe meets
    each finish line. A real user walks naturally and can land beyond the line.
"""

from math import isclose

import bpy
from garden import garden_path
from studio import box, dimensions, material


def _bounds(obj):
    """Measure a mesh's world-space bounding rectangle."""
    points = [obj.matrix_world @ vertex.co for vertex in obj.data.vertices]
    return tuple((min(axis), max(axis)) for axis in zip(*points, strict=True))[:2]


def _sole(x, y, side, base, size, rubber):
    """Make a low-profile footprint pad with a tapered heel and wide toe."""
    length, width = size
    profile = [
        (-0.5, -0.31),
        (-0.5, 0.29),
        (-0.18, 0.27),
        (0.17, 0.48),
        (0.37, 0.5),
        (0.5, 0.18),
        (0.5, -0.24),
        (0.30, -0.48),
        (0.03, -0.36),
    ]
    outline = [(x + dx * length, y + dy * side * width) for dx, dy in profile]
    vertices = [(px, py, z) for z in (base, base + 0.035) for px, py in outline]
    count = len(profile)
    top = tuple(range(count, 2 * count))
    bottom = tuple(reversed(range(count)))
    walls = [(i, (i + 1) % count, (i + 1) % count + count, i + count) for i in range(count)]
    faces = [bottom, top, *walls]
    mesh = bpy.data.meshes.new("Tapered sole")
    mesh.from_pydata(vertices, [], faces if side > 0 else [face[::-1] for face in faces])
    mesh.update()
    pad = bpy.data.objects.new("Footfall", mesh)
    bpy.context.collection.objects.link(pad)
    mesh.materials.append(rubber)
    return pad


def _lane(base, length, y, separation, mark_width, sole_size, counts, shown, tape, rubber):
    """Check all step variants against the physical endpoint marks."""
    endpoints = [
        box("Start tape" if x < 0 else "Finish tape", (x, y, base + 0.01), (mark_width, separation - 1, 0.02), tape, 0)
        for x in (-length / 2, length / 2)
    ]
    bpy.context.view_layer.update()
    first, last = [_bounds(mark) for mark in endpoints]
    start, finish = (sum(bounds[0]) / 2 for bounds in (first, last))
    if not isclose(finish - start, length, abs_tol=0.00001):
        raise ValueError(f"Tape span measured {finish - start} cm, expected {length} cm")

    sole_length, _ = sole_size
    for steps in counts:
        # Draw left and right steps on separate tracks, keeping every toe within the measured span.
        pads = [
            _sole(start + length * (index + 1) / steps - sole_length / 2, y + side * 0.9, side, base, sole_size, rubber)
            for index in range(steps)
            for side in (-1 if index % 2 == 0 else 1,)
        ]
        bpy.context.view_layer.update()
        edges = [_bounds(pad) for pad in pads]
        if not isclose(edges[-1][0][1], finish, abs_tol=0.00001):
            raise ValueError("Final toe should reach the finish")
        for index, ((heel, toe), (near, far)) in enumerate(edges):
            if heel < start - 0.00001 or toe > finish + 0.00001 or near < first[1][0] or far > first[1][1]:
                raise ValueError("Footprint extends past the marked lane")
            if index >= 2 and edges[index - 2][0][1] > heel:
                raise ValueError("Footprints overlap on one track")
        print(f"Pace fit verified: {steps} footfalls in {finish - start:g} cm, mean {length / steps:g} cm")
        if steps != shown:
            for pad in pads:
                bpy.data.objects.remove(pad, do_unlink=True)


def assemble() -> None:
    """Place the two marked lanes and verify all scaled spans."""
    d = dimensions()
    tile = material("Slate sample", (0.075, 0.105, 0.13), (9, 9, 14), 0.035)
    tape = material("Golden masking tape", (0.80, 0.42, 0.042), (13, 13, 10), 0.012)
    rubber = material("Chalk footfalls", (0.85, 0.90, 0.84), (9, 9, 9), 0.018)
    base = d["base"][2]
    box("Miniature practice surface", (0, 0, base / 2), d["base"], tile, 0.12)
    garden_path(d["base"], d["scale"])
    half_separation = d["lane_separation"] / 2
    sole_size = d["sole_length"], d["sole_width"]
    calibration = d["calibration_steps"]
    tests = d["test_steps"]
    for span, y, counts, shown in (
        (d["calibration_length"], half_separation, [calibration], calibration),
        (d["test_length"], -half_separation, tests, tests[-1]),
    ):
        _lane(base, span / d["scale"], y, d["lane_separation"], d["mark_width"], sole_size, counts, shown, tape, rubber)
    holder = material("Blue chalk holder", (0.055, 0.22, 0.36), (9, 9, 9), 0.018)
    box("Blue chalk holder", (9.6, 6, base + 0.22), (5.75, 0.55, 0.44), holder, 0.12)
    box("White chalk tip", (6.45, 6, base + 0.21), (0.72, 0.45, 0.42), rubber, 0.10)
