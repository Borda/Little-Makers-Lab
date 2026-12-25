"""Lay out three fabric pairs beside an open paper bag.

Purpose: Show the child how each reference square matches a hidden sample before mixing.
Scope: The dimensions in out/geometry.json describe three rectangular offcuts, the thickness
    of each cloth and an illustrative bag in centimetres. The bag uses the colour-draw lab's
    pleated pattern. Flat swatches model the fabric footprint without simulating handling.
Usage: Run make model touch-pairs to measure the set or make render touch-pairs to see it.
Outputs: Add the table, bag, six swatches and lights to the studio and report the clearances.
Failure: Raise ValueError for uneven cuts, incorrect placement or insufficient space in the bag.
Used by: The shared Blender studio for the touch-pairs card and chapter illustrations.
"""

from math import hypot, isclose

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _pinked(vertices, i, j, end):
    """Add the zigzag edge of a shop paper bag from rim corner j back to i and return its vertices."""
    start, stop = Vector(vertices[j + 6]), Vector(vertices[i + 6])
    foot = Vector(vertices[j if end else i])
    teeth = round((stop - start).length / 1.3)
    first = len(vertices)
    for k in range(1, 2 * teeth):
        point = start.lerp(stop, k / (2 * teeth))
        if k % 2:
            point += 0.55 * (point - foot).normalized() if i not in (0, 3) else Vector((0, 0, 0.55))
        vertices.append(tuple(point))
    return range(first, len(vertices))


def _bag(d):
    """Fold both ends inward, leaving a flat base and a clear rectangular passage."""
    x, y = d["bag_width"] / 2, d["bag_depth"] / 2
    height, fold = d["bag_height"], d["pleat"]
    if not 0 < fold < x or min(y, height) <= 0:
        raise ValueError("The pleats must leave an open bag")
    vertices = []
    for z, inset in [(0, 0), (height, fold)]:
        for u, v in [(-x, -y), (x, -y), (x - inset, 0), (x, y), (-x, y), (-x + inset, 0)]:
            vertices.append((u, v, z))
    faces = [(5, 4, 3, 2, 1, 0)]
    for i in range(6):
        j = (i + 1) % 6
        rim = _pinked(vertices, i, j, 1 if i in (2, 5) else 0)
        # The diagonals at the base of each gusset run from a lower corner to the pleat.
        if i in (1, 4):
            faces.extend([(i, j, j + 6), (i, j + 6, *rim, i + 6)])
        elif i in (2, 5):
            faces.extend([(i, j, i + 6), (j, j + 6, *rim, i + 6)])
        else:
            faces.append((i, j, j + 6, *rim, i + 6))
    mesh = bpy.data.meshes.new("Folded kraft paper")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    bag = bpy.data.objects.new("Open bag", mesh)
    bpy.context.collection.objects.link(bag)
    bag.location.x = -x - 6
    mesh.materials.append(material("Kraft", (0.62, 0.32, 0.11), (8, 8, 14), 0.018))
    wall = bag.modifiers.new("Paper outside the opening", "SOLIDIFY")
    wall.thickness = 0.025
    wall.offset = 1
    bag.location.z = wall.thickness
    return bag


def _check_fit(d, bag, pairs):
    """Check all six cut pieces and the stack of three that returns to the bag after every draw."""
    graph = bpy.context.evaluated_depsgraph_get()
    # The six corners of the rim. The pinked teeth only rise above them.
    rim = [v.co for v in bag.data.vertices[6:12]]
    width = 2 * min(abs(v.x) for v in rim)
    depth = max(v.y for v in rim) - min(v.y for v in rim)
    height = min(v.z for v in rim)
    stack = 0
    for name, pair in pairs.items():
        for square in pair:
            part = square.evaluated_get(graph)
            corners = [part.matrix_world @ Vector(v) for v in part.bound_box]
            a, b, t = [max(axis) - min(axis) for axis in zip(*corners)]
            expected = (d["side"], d["length"] / 2, d[name])
            if any(not isclose(actual, target, abs_tol=1e-5) for actual, target in zip((a, b, t), expected)):
                raise ValueError(f"{name} must split into two equal squares")
            if not isclose(min(v.z for v in corners), 0, abs_tol=1e-5):
                raise ValueError(f"{name} must rest on the table")
            if hypot(a, b) >= min(width, depth):
                raise ValueError(f"{name} must pass flat through the opening at any angle")
        stack += pair[0].dimensions.z
        print(f"{name} pair: two {a:g} × {b:g} cm squares, {t:.2f} cm thick, diagonal {hypot(a, b):.2f} cm")
    if stack >= height:
        raise ValueError("The stack must sit below the rim")
    print(f"Three samples: stack {stack:.2f} cm, opening {width:g} × {depth:g} cm, height {height:g} cm")


def assemble() -> None:
    """Place a row for the table and another for the bag, matching each pair by colour."""
    d = dimensions()
    bag = _bag(d)
    fabrics = {
        "jersey": material("Coral jersey", (0.93, 0.075, 0.05), (28, 15, 15), 0.022),
        "denim": material("Indigo denim", (0.005, 0.039, 0.135), (24, 4, 10), 0.12),
        "terry": material("Golden terry", (1.0, 0.53, 0.012), (8, 8, 8), 0.24),
    }
    side = d["side"]
    pairs = {}
    for column, (name, fabric) in enumerate(fabrics.items()):
        thickness = d[name]
        x = -5 + side / 2 + column * (side + 1)
        pairs[name] = [
            box(name, (x, row * (side + 1) / 2, thickness / 2), (side, side, thickness), fabric, thickness * 0.45)
            for row in (-1, 1)
        ]
    _check_fit(d, bag, pairs)
    surface = material("Sea glass tabletop", (0.22, 0.51, 0.46), (0.8, 11, 12), 0.01)
    box("Table", (0, 0, -1), (160, 160, 2), surface, 0.1)
    light((-20, -14, 36), (0, 0, 4), 12500, 21)
    light((24, 6, 32), (0, 0, 4), 6600, 27)
