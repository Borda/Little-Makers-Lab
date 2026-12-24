"""Measure miniature calibration and test lanes for step-based distance estimates.

Purpose: Give the illustrator a model of ten measured steps and of a test stretch walked with the same step.
Scope: Dimensions are centimetres, with site spans shown at 1:20. Stylised flat rubber sole meshes model each
    footfall with the toe facing along the route.
Usage: Run make model pace-distance or make render pace-distance from the repository root.
Outputs: Populate the shared Blender studio with marked lanes and two examples of regular steps.
Failure: Spans, footprints or spacing outside the specified lane geometry stop the build.
Used by: The workspace model and lab builders. Toes start at the near edge of the start tape. The last counted
    step is the first one whose toe reaches the near edge of the finish tape.
"""

from math import ceil, isclose

import bpy
from garden import garden_path
from studio import box, dimensions, material


def _bounds(obj):
    """Measure a mesh's world-space bounding rectangle."""
    points = [obj.matrix_world @ vertex.co for vertex in obj.data.vertices]
    return tuple((min(axis), max(axis)) for axis in zip(*points, strict=True))[:2]


def _sole(x, y, side, base, size, rubber):
    """Make a low-profile footprint pad with a round heel, a waist and a wide toe.

    The toe touches x.
    """
    length, width = size
    profile = [
        (-1.0, 0.0), (-0.97, 0.2), (-0.88, 0.32), (-0.76, 0.32), (-0.6, 0.24), (-0.45, 0.26), (-0.3, 0.38),
        (-0.15, 0.42), (-0.04, 0.3), (0.0, 0.08), (-0.04, -0.2), (-0.15, -0.42), (-0.32, -0.56), (-0.5, -0.5),
        (-0.68, -0.36), (-0.86, -0.32), (-0.96, -0.2),
    ]  # fmt: skip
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


def _lane(base, length, y, stride, mark_size, sole_size, shown, tape, rubber):
    """Tape both ends, walk the stretch and check where the last counted toe lands."""
    mark_width, mark_length = mark_size
    marks = [
        box(name, (x + mark_width / 2, y, base + 0.01), (mark_width, mark_length, 0.02), tape, 0)
        for name, x in (("Start tape", -length / 2), ("Finish tape", length / 2))
    ]
    bpy.context.view_layer.update()
    first, last = [_bounds(mark) for mark in marks]
    start, finish = first[0][0], last[0][0]
    if not isclose(finish - start, length, abs_tol=0.00001):
        raise ValueError(f"Tape span measured {finish - start} cm, expected {length} cm")
    steps = ceil(length / stride - 0.00001)
    # Left and right steps land on separate tracks.
    pads = [
        _sole(start + stride * (index + 1), y + side * 0.5, side, base, sole_size, rubber)
        for index in range(steps)
        for side in (-1 if index % 2 == 0 else 1,)
    ]
    bpy.context.view_layer.update()
    edges = [_bounds(pad) for pad in pads]
    toes = [along[1] for along, _ in edges]
    if toes[-1] < finish - 0.00001 or (steps > 1 and toes[-2] >= finish):
        raise ValueError("The last counted toe should be the first one to reach the finish")
    if any(near < first[1][0] or far > first[1][1] for _, (near, far) in edges):
        raise ValueError("Footprint extends past the marked lane")
    if any(after[0][0] < before[0][1] for before, after in zip(edges, edges[2:], strict=False)):
        raise ValueError("Footprints overlap on one track")
    print(f"Pace fit verified: {steps} footfalls of {stride:g} cm for a {length:g} cm stretch")
    if not shown:
        for part in pads + marks:
            bpy.data.objects.remove(part, do_unlink=True)


def assemble() -> None:
    """Place the two marked lanes and verify all scaled spans."""
    d = dimensions()
    tile = material("Slate sample", (0.075, 0.105, 0.13), (9, 9, 14), 0.035)
    tape = material("Golden masking tape", (0.85, 0.40, 0.03), (13, 13, 10), 0.012)
    rubber = material("Chalk footfalls", (0.90, 0.92, 0.88), (9, 9, 9), 0.018)
    steel = material("Yellow tape measure", (0.90, 0.68, 0.05), (9, 9, 9), 0.006)
    case = material("Blue tape measure case", (0.055, 0.22, 0.50), (9, 9, 9), 0.012)
    base = d["base"][2]
    box("Miniature practice surface", (0, 0, base / 2), d["base"], tile, 0.12)
    garden_path(d["base"], d["scale"])
    scale, half = d["scale"], d["lane_separation"] / 2
    stride = d["stride"] / scale
    marks, sole = (d["mark_width"], d["mark_length"]), (d["sole_length"], d["sole_width"])
    ten = stride * d["calibration_steps"]
    _lane(base, ten, half, stride, marks, sole, True, tape, rubber)
    for tested in d["test_strides"]:
        _lane(base, d["test_length"] / scale, -half, tested / scale, marks, sole, tested == d["stride"], tape, rubber)
    # The tape measure lies beside the ten steps, from one near edge to the other.
    side = half - 1.05
    box("Tape measure blade", (0.2, side, base + 0.035), (ten + 0.4, 0.16, 0.02), steel, 0)
    box("Tape measure case", (ten / 2 + 0.75, side, base + 0.18), (0.7, 0.5, 0.36), case, 0.08)
