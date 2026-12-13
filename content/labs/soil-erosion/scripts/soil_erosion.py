"""Build trays for comparing soil loss under simulated rain.

Purpose: Check the scale of three matching slopes, the leaf placement and the available
    room for each dose of water below a slope.
Scope: Build the starting arrangement in centimetres from the studio dimensions. The
    basins stay empty and the scene models neither soil loss nor water movement.
Usage: Run make model soil-erosion or make render soil-erosion from the repository root.
Outputs: Add trays, soil and leaves to the scene and print measured slope and basin sizes.
Failure: Raise ValueError when trays do not fit, leaf cover extends beyond its target or
    the basin could fill to the toe of the slope.
Used by: tools/studio.py for geometry verification and the illustrated lab opening.
"""

from math import isclose

import bpy
from studio import box, dimensions, light, material


def _surface(name, vertices, faces, finish):
    """Build a surface with vertices measured directly in scene coordinates."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(finish)
    return obj


def _slope(x, d, soil):
    """Fit a constant-width soil wedge between the tray sides."""
    left, right = x - d["tray_width"] / 2, x + d["tray_width"] / 2
    far = d["tray_length"] / 2
    toe = d["catch_length"] - far
    high, low = d["slope_high"], d["slope_low"]
    corners = [(left, toe), (right, toe), (right, far), (left, far)]
    vertices = [(*corner, 0) for corner in corners] + [
        (*corner, z) for corner, z in zip(corners, (low, low, high, high))
    ]
    faces = [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    return _surface("Moist soil", vertices, faces, soil)


def _leaf_cover(x, rows, d, leaves):
    """Lay overlapping oval leaves on successive bands starting at the toe."""
    width, length = d["tray_width"], d["tray_length"] - d["catch_length"]
    toe = d["catch_length"] - d["tray_length"] / 2
    band = length / d["leaf_rows"][-1]
    result = []
    for row in range(rows):
        for col in range(3):
            cx = x + (col - 1) * width / 3
            cy = toe + (row + 0.5) * band
            leaf_width = width / 3
            outline = [
                (0, -0.5),
                (0.36, -0.28),
                (0.38, -0.04),
                (0.35, 0.24),
                (0.13, 0.50),
                (-0.59, 0.23),
                (-0.49, -0.04),
                (-0.32, -0.27),
                (0, 0),
            ]
            # The raised centre gives the leaf its crease and a visible contact shadow.
            vertices = []
            for i, (u, v) in enumerate(outline):
                y = cy + v * band
                height = d["slope_low"] + (y - toe) / length * (d["slope_high"] - d["slope_low"])
                vertices.append((cx + u * leaf_width + leaf_width * 0.11, y, height + (0.25 if i == 8 else 0.04)))
            result.append(_surface("Leaf", vertices, [(i, (i + 1) % 8, 8) for i in range(8)], leaves[(row + col) % 3]))
    return result


def _check_fit(d, tray, slope, leaves, rows):
    """Measure the finished meshes and check that all treatments fit an identical tray."""
    xs, ys, zs = zip(*(tray.matrix_world @ v.co for v in tray.data.vertices))
    base = max(zs)
    low, high = min(v.co.z for v in list(slope.data.vertices)[4:]), max(v.co.z for v in slope.data.vertices)
    width = max(v.co.x for v in slope.data.vertices) - min(v.co.x for v in slope.data.vertices)
    toe = min(v.co.y for v in slope.data.vertices)
    catch = toe - min(ys)
    if not all(
        isclose(actual, expected, abs_tol=0.00001)
        for actual, expected in (
            (width, max(xs) - min(xs)),
            (base, 0),
            (catch, d["catch_length"]),
            (low - base, d["slope_low"]),
            (high - base, d["slope_high"]),
            (max(v.co.y for v in slope.data.vertices), max(ys)),
        )
    ):
        raise ValueError("Slope must fit the tray floor with the stated heights and collecting space")
    depth = d["dose_ml"] / (width * catch)
    if not 0 < depth < low < high < d["tray_rim"]:
        raise ValueError("A full dose must fit below the slope and the slope must fit below the rim")
    if leaves:
        points = [v.co for leaf in leaves for v in leaf.data.vertices]
        cover = max(p.y for p in points) - min(p.y for p in points)
        expected = (max(ys) - toe) * rows / d["leaf_rows"][-1]
        if not isclose(cover, expected, abs_tol=0.00001) or min(p.y for p in points) < toe - 0.00001:
            raise ValueError("Leaves must start at the foot and fit the stated coverage")
        if (
            min(p.x for p in points) < min(xs)
            or max(p.x for p in points) > max(xs)
            or max(p.z for p in points) >= d["tray_rim"]
        ):
            raise ValueError("Leaves extend outside the tray")
    print(
        f"Slope {width:g} × {max(ys) - toe:g} cm; heights {high:g} to {low:g} cm; leaf rows {rows}; basin {depth:g} cm deep at full dose"
    )


def assemble() -> None:
    """Build the three side-by-side treatments on a contrasting tabletop."""
    d = dimensions()
    width, length, rim = d["tray_width"], d["tray_length"], d["tray_rim"]
    bare, half, full = d["leaf_rows"]
    if not bare == 0 < half == full / 2 < full:
        raise ValueError("Set the three treatments to bare, half covered and fully covered")
    glaze = material("Ivory tray", (0.90, 0.88, 0.74), (5, 5, 5), 0.002, 0.30)
    soil = material("Damp loam", (0.30, 0.14, 0.065), (5, 5, 5), 0.09, 0.92)
    leaves = [
        material("Autumn leaf", color, (3, 7, 5), 0.025)
        for color in ((0.60, 0.28, 0.04), (0.69, 0.48, 0.10), (0.37, 0.16, 0.045))
    ]
    for x, rows in zip((-width - 1.8, 0, width + 1.8), d["leaf_rows"]):
        floor = box("Tray floor", (x, 0, -0.18), (width, length, 0.36), glaze, 0)
        for side in (-1, 1):
            box(
                "Tray side",
                (x + side * (width + 0.4) / 2, 0, rim / 2 - 0.18),
                (0.4, length + 0.8, rim + 0.36),
                glaze,
                0.16,
            )
            box("Tray end", (x, side * (length + 0.4) / 2, rim / 2 - 0.18), (width, 0.4, rim + 0.36), glaze, 0.16)
        slope = _slope(x, d, soil)
        _check_fit(d, floor, slope, _leaf_cover(x, rows, d, leaves), rows)
    table = material("Muted blue tabletop", (0.16, 0.33, 0.38), (1, 14, 12), 0.01)
    box("Table", (0, 0, -1.36), (140, 140, 2), table, 0.1)
    light((-20, -25, 45), (0, 0, 0), 14000, 25)
    light((25, 12, 35), (0, 0, 0), 9500, 18)
