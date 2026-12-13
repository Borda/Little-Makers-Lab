"""Build the loading ramp and check its three support positions.

Purpose: Give the family a side view of the box, pull loop and measuring marks on a movable ramp.
Scope: Use centimetres from out/geometry.json and place the box at the foot of the same board in each trial.
    The band is at rest. The model tests contact and clearances without predicting the force needed to start sliding.
Usage: Run make model loading-ramp or make render loading-ramp at the repository root.
Outputs: Add the middle pose, tabletop and lighting to the studio scene and print measured geometry.
Failure: Raise ValueError on inconsistent dimensions or measured contact errors before the studio saves the scene.
Used by: The shared Blender studio through the model entry in this lab's metadata.
"""

from math import asin, cos, isclose, pi, sin

import bpy
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material


def _bounds(obj, frame):
    """Measure finished mesh vertices in the tabletop or slope coordinate system."""
    mesh = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    transform = frame @ mesh.matrix_world
    vertices = [transform @ vertex.co for vertex in mesh.data.vertices]
    return [(min(axis), max(axis)) for axis in zip(*vertices)]


def _check(label, measured, expected):
    """Allow for Blender's single precision in centimetres."""
    if not isclose(measured, expected, abs_tol=0.00002):
        raise ValueError(f"{label}: measured {measured:g} cm, expected {expected:g} cm")


def _loop(start, z, length):
    """Form a flat resting loop from parallel sides and two half circles."""
    rubber = material("Berry rubber", (0.66, 0.008, 0.065), (18, 18, 18), 0.002)
    cord = bpy.data.curves.new("Pull loop", "CURVE")
    cord.dimensions = "3D"
    cord.bevel_depth = 0.09
    cord.bevel_resolution = 4
    path = cord.splines.new("POLY")
    path.points.add(33)
    path.use_cyclic_u = True
    radius = 0.66
    for side in range(2):
        x = start + (length - radius if side else radius) + (1 - 2 * side) * cord.bevel_depth
        for i in range(17):
            angle = pi * (i / 16 + 0.5 + side)
            path.points[17 * side + i].co = (x + radius * cos(angle), radius * sin(angle), z, 1)
    loop = bpy.data.objects.new("Thin rubber band", cord)
    bpy.context.collection.objects.link(loop)
    loop.data.materials.append(rubber)
    bpy.context.view_layer.objects.active = loop
    loop.select_set(True)
    bpy.ops.object.convert(target="MESH")
    return loop


def assemble() -> None:
    """Pivot the entire assembly around its foot and verify the book edge and start position."""
    d = dimensions()
    length, width, thick = d["ramp"]
    depth, breadth, rise = d["books"]
    size, across, height = d["box"]
    short, middle, long = d["spans"]
    if not rise < short < middle < long < length or not size + d["band"] < size + d["limit"] < short:
        raise ValueError("The measuring scale must fit before all three book marks")
    if not across + 2 < width <= breadth:
        raise ValueError("Leave a margin for the scale and support the full width")

    table = material("Pale blue table", (0.47, 0.69, 0.86), (4, 17, 15), 0.012)
    box("Table", (0, 0, -1), (250, 220, 2), table, 0)
    pages = material("Paper edges", (0.95, 0.84, 0.62), (0.3, 0.3, 26), 0.03)
    books = []
    for i, colour in enumerate([(0.027, 0.12, 0.32), (0.008, 0.32, 0.28)]):
        cloth = material("Cloth binding", colour, (15, 15, 15), 0.02)
        z = (i + 0.5) * rise / 2
        books.append(box("Pages", (0, 0, z), (depth - 0.4, breadth - 0.4, rise / 2 - 0.36), pages, 0.04))
        for sign in (-1, 1):
            books.append(box("Cover", (0, 0, z + sign * (rise / 4 - 0.09)), (depth, breadth, 0.18), cloth, 0))

    card = material("Kraft board", (0.65, 0.37, 0.15), (3, 17, 13), 0.025)
    ink = material("Dark pencil", (0.022, 0.018, 0.014), (12, 12, 12), 0.005)
    red = material("Vermilion carton", (0.87, 0.068, 0.019), (14, 14, 14), 0.009)
    yellow = material("Yellow tape", (1, 0.71, 0.01), (13, 13, 13), 0.004)
    board = box("Cardboard", (length / 2, 0, thick / 2), (length, width, thick), card, 0)
    cargo = box("Parcel", (size / 2, 0, thick + (height - 0.6) / 2), (size, across, height - 0.6), red, 0.05)
    lid = box("Lid", (size / 2, 0, thick + height - 0.3), (size, across, 0.6), red, 0.07)
    tape = box("Tape", (size + 0.1, 0, thick + height / 2), (0.2, 4, 1), yellow, 0.015)
    loop = _loop(size, thick + height / 2, d["band"])
    marks = [box("Book mark", (x, -width / 2, thick / 2), (0.24, 0.04, thick), ink, 0) for x in d["spans"]]
    ticks = []
    for cm in range(d["limit"] + 1):
        tick = 1.2 if cm % 5 == 0 else 0.65
        ticks.append(box("Scale", (size + cm, -2 - tick / 2, thick + 0.005), (0.09, tick, 0.01), ink, 0))
    bpy.context.view_layer.update()
    poses = [(obj, obj.matrix_world.copy()) for obj in [board, cargo, lid, tape, loop, *marks, *ticks]]

    # The underside rests on the near corner of the cover. The unused end rises above the books.
    world = Matrix.Identity(4)
    for span in (short, long, middle):
        angle = asin(rise / span)
        slope = Matrix.Rotation(-angle, 4, "Y")
        for obj, pose in poses:
            obj.matrix_world = slope @ pose
        for part in books:
            part.location.x = span * cos(angle) + depth / 2
        bpy.context.view_layer.update()
        local = slope.inverted()
        (edge, _), _, (_, top) = _bounds(books[-1], world)
        (start, end), _, (base, deck) = _bounds(board, local)
        _check("Foot on table", _bounds(board, world)[2][0], 0)
        _check("Board length", end - start, length)
        _check("Book height", top, rise)
        contact = local @ Vector((edge, 0, top))
        _check("Cover contact", contact.z, base)
        _check("Supported span", contact.x - start, span)
        _check("Book mark", sum(_bounds(marks[d["spans"].index(span)], local)[0]) / 2, contact.x)
        (rear, front), _, (bottom, _) = _bounds(cargo, local)
        _check("Box on ramp", bottom, deck)
        _check("Starting edge", rear, start)
        (left, right), _, _ = _bounds(loop, local)
        _check("Band attachment", left, front)
        _check("Resting length", right - left, d["band"])
        for cm, tick in enumerate(ticks):
            _check("Scale", sum(_bounds(tick, local)[0]) / 2 - front, cm)
        print(f"Ramp: span {contact.x:.2f} cm, rise {top:.2f} cm, box starts at {rear:.2f}, loop {right - left:.2f} cm")
    for pos, power, radius in [((-8, -24, 38), 15000, 25), ((46, 22, 32), 10500, 30)]:
        light(pos, (20, 0, 3), power, radius)
