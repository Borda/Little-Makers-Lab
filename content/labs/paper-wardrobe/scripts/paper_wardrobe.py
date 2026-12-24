"""Lay out a paper doll and check every shirt and trouser pairing.

Purpose: Check that the clothing cards cover the body and legs of a rectangular paper doll and
    illustrate one finished outfit with the three other cards lying beside it.
Scope: Work in centimetres from the isolated lab's geometry file. Each garment is drawn on
    a rectangular card. The drawn shapes and colours are examples.
Usage: Run make model paper-wardrobe or make render paper-wardrobe from the repository root.
Outputs: Add the wardrobe, tabletop and lighting to the shared scene and print fit measurements.
Failure: Raise ValueError before saving if a card misses the strip, two cards
    fail to meet or the grid does not fit the sheet. The checks cannot establish whether a child can cut or handle the pieces.
Used by: The local Blender studio for the paper wardrobe card and its chapter opening.
"""

from itertools import product
from math import cos, isclose, sin, tau

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _patch(parent, outline, pigment, z, thickness=0):
    """Cut out a paper silhouette or lay a pencil mark on its parent piece."""
    mesh = bpy.data.meshes.new(pigment.name)
    mesh.from_pydata([(x, y, z) for x, y in outline], [], [list(range(len(outline)))])
    mesh.update()
    if mesh.polygons[0].normal.z < 0:
        mesh.flip_normals()
    piece = bpy.data.objects.new(pigment.name, mesh)
    bpy.context.collection.objects.link(piece)
    piece.parent = parent
    mesh.materials.append(pigment)
    if thickness:
        edge = piece.modifiers.new("Cut edge", "SOLIDIFY")
        edge.thickness = thickness
        edge.offset = -1
    return piece


def _disc(x, y, radius):
    """Trace a circle in the plane of the paper."""
    return [(x + radius * cos(i * tau / 48), y + radius * sin(i * tau / 48)) for i in range(48)]


def _face(strip, z, ink):
    """Draw the smiling face in the top third of the card."""
    peach = material("Peach", (1, 0.53, 0.26), (24, 24, 24), 0.001)
    pink = material("Rose", (1, 0.17, 0.09), (24, 24, 24), 0.001)
    hair = material("Chestnut", (0.12, 0.034, 0.014), (30, 30, 30), 0.001)
    _patch(strip, _disc(0, 5, 2.12), hair, z)
    for sign in (-1, 1):
        _patch(strip, _disc(sign * 1.94, 4.54, 0.41), peach, z + 0.001)
    _patch(strip, _disc(0, 4.6, 1.99), peach, z + 0.002)
    for sign in (-1, 1):
        _patch(strip, _disc(sign * 0.77, 4.8, 0.18), ink, z + 0.003)
        _patch(strip, _disc(sign * 1.26, 4.26, 0.27), pink, z + 0.003)
    for i, x in enumerate((-1.4, -0.5, 0.4, 1.32)):
        _patch(strip, _disc(x, 6.1 - 0.15 * x * x, 0.76), hair, z + 0.003 + i * 0.001)
    _patch(strip, [(-0.74, 4.1), (0.74, 4.1), (0.48, 3.64), (0, 3.5), (-0.48, 3.64)], ink, z + 0.003)


def _check_fit(d, strip, shirts, trousers):
    """Measure each assembled combination before moving spare clothes to the table."""
    graph = bpy.context.evaluated_depsgraph_get()

    def bounds(obj):
        """Measure the solidified mesh in world coordinates."""
        obj = obj.evaluated_get(graph)
        points = [obj.matrix_world @ v.co for v in obj.data.vertices]
        return [(min(axis), max(axis)) for axis in zip(*points)]

    def check(label, actual, expected):
        """Allow for single-precision positions in the evaluated mesh."""
        if not isclose(actual, expected, abs_tol=0.00001):
            raise ValueError(f"{label}: measured {actual:g} cm, expected {expected:g} cm")

    (left, right), (foot, head), (_, top) = bounds(strip)
    check("Strip width", right - left, d["width"])
    check("Strip height", head - foot, d["height"])
    for shirt, pair in product(shirts, trousers):
        (a, b), (hem, shoulder), (base, _) = bounds(shirt)
        (c, e), (cuff, belt), (back, _) = bounds(pair)
        check("Shirt left edge", a, left)
        check("Shirt right edge", b, right)
        check("Trouser left edge", c, left)
        check("Trouser right edge", e, right)
        check("Shirt contact", base, top)
        check("Trouser contact", back, top)
        check("Shirt height", shoulder - hem, d["garment_height"])
        check("Trouser height", belt - cuff, d["garment_height"])
        check("Waist seam", hem, belt)
        check("Lower edge", cuff, foot)
        check("Face space", head - shoulder, d["garment_height"])
        print(f"{shirt.name} + {pair.name}: seam gap {hem - belt:g} cm, face {head - shoulder:g} cm")
    across, down = d["columns"] * d["width"], d["height"]
    if across > d["sheet"][0] or down > d["sheet"][1]:
        raise ValueError(f"The {across:g} x {down:g} cm grid does not fit the sheet")
    print(f"Grid {across:g} x {down:g} cm on a sheet of {d['sheet'][0]:g} x {d['sheet'][1]:g} cm")


def assemble() -> None:
    """Dress the paper doll and arrange the three spare pieces around it."""
    d = dimensions()
    w, h, waist = d["width"] / 2, d["garment_height"] / 2, 1.6
    t = d["paper_thickness"]
    paper = material("Ivory", (1, 0.94, 0.77), (30, 30, 30), 0.002)
    ink = material("Ink", (0.009, 0.018, 0.045), (40, 40, 40), 0.001)
    strip = box("Paper doll", (0, 0, t / 2), (2 * w, d["height"], t), paper, 0)
    _face(strip, t / 2 + 0.001, ink)

    outline = [(-w, h), (w, h), (w, -h), (-w, -h)]
    span, neck = w - 0.4, h - 0.4
    sleeve = [
        (-span, neck),
        (span, neck),
        (span, 0.4),
        (waist, 0.4),
        (waist, -h),
        (-waist, -h),
        (-waist, 0.4),
        (-span, 0.4),
    ]
    shirts = []
    for name, colour, symbol in [
        ("Circle", (1, 0.55, 0.015), _disc(0, -0.4, 0.9)),
        ("Triangle", (0.98, 0.12, 0.08), [(-1, -1.2), (0, 0.6), (1, -1.2)]),
        ("Square", (0.02, 0.64, 0.49), [(-0.8, -1.2), (0.8, -1.2), (0.8, 0.4), (-0.8, 0.4)]),
    ]:
        shirt = _patch(None, outline, paper, t, t)
        shirt.name = name
        shirt.location.z = t
        _patch(shirt, sleeve, material(name, colour, (35, 35, 35), 0.004), t + 0.001)
        _patch(shirt, symbol, ink, t + 0.002)
        _patch(shirt, [(-0.8, neck), (0.8, neck), (0.45, neck - 0.6), (-0.45, neck - 0.6)], paper, t + 0.002)
        shirts.append(shirt)

    cuff, crotch = -h + 0.4, h - 1.3
    legs = [
        (-waist, h),
        (waist, h),
        (waist, cuff),
        (0.3, cuff),
        (0.3, crotch),
        (-0.3, crotch),
        (-0.3, cuff),
        (-waist, cuff),
    ]
    trousers = []
    for name, colour in [("Plain", (0.06, 0.28, 0.86)), ("Striped", (0.2, 0.086, 0.56))]:
        pair = _patch(None, outline, paper, t, t)
        pair.name = name
        pair.location = (0, -2 * h, t)
        _patch(pair, legs, material(name, colour, (35, 35, 35), 0.004), t + 0.001)
        trousers.append(pair)
    for y in (-1.5, -0.5, 0.5, 1.5):
        halves = [(-waist, waist)] if y > crotch else [(-waist, -0.3), (0.3, waist)]
        for x, end in halves:
            _patch(trousers[1], [(x, y), (end, y), (end, y + 0.4), (x, y + 0.4)], paper, t + 0.002)

    _check_fit(d, strip, shirts, trousers)
    for piece, x, y, angle in [
        (shirts[1], -8.2, 3.68, 0.16),
        (shirts[2], -8.1, -3.4, -0.11),
        (trousers[1], 7.65, 0, -0.16),
    ]:
        piece.location = (x, y, 0)
        piece.rotation_euler.z = angle

    table = material("Sea blue", (0.085, 0.26, 0.34), (2, 14, 14), 0.008)
    box("Table", (0, 0, -1), (90, 90, 2), table, 0)
    light((-20, 12, 26), Vector((0, 0, 0)), 8400, 12)
    light((22, -15, 20), Vector((0, 0, 0)), 2800, 14)
