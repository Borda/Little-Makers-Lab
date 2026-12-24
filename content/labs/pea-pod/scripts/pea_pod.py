"""Lay three closed garden pea pods on a plate before the child opens them.

Purpose: Give the lab opening a clear view of plump pods without showing where the peas attach.
Scope: Illustrate three pods of one example shape in centimetres. Seven peas fit inside each pod and
    hang alternately from its two halves. Real garden pea pods may look different.
Usage: Run make model pea-pod or make render pea-pod from the project root.
Outputs: Add pod skins with seam ribs, caps and stems, a plate, a table and lighting. Report the pea
    clearance, the stalk lengths and the gap between neighbouring pods.
Failure: Raise ValueError if a pea does not fit in the pod, a stalk disappears, or the pods collide or miss the plate.
Used by: tools/studio.py prepares the baked lab view and preview in Blender.
"""

from itertools import pairwise
from math import cos, exp, hypot, pi, sin

import bpy
from studio import box, dimensions, light, material


def _taper(x, d):
    """Narrow the pod towards the cap and the tip."""
    return max(0.0, sin(pi * (x / d["pod_length"] + 0.5))) ** 0.45


def _mesh(name, vertices, faces, skin):
    """Add one smooth surface to the scene."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(skin)
    for face in mesh.polygons:
        face.use_smooth = True
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    return part


def _tube(name, points, radii, skin):
    """Draw a rounded cord through the given points."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = 1
    curve.bevel_resolution = 6
    line = curve.splines.new("NURBS")
    line.points.add(len(points) - 1)
    line.use_endpoint_u = True
    for knot, place, radius in zip(line.points, points, radii, strict=True):
        knot.co = (*place, 1)
        knot.radius = radius
    curve.materials.append(skin)
    cord = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(cord)


def _pod(centre_y, lift, d, skin, rib):
    """Form one closed pod lying on its side with a bump over every pea."""
    length, along, around = d["pod_length"], 161, 48
    vertices = []
    for i in range(along):
        x = length * (i / (along - 1) - 0.5)
        size = max(0.012, _taper(x, d))
        bump = max(exp(-(((x - p) / 0.36) ** 2)) for p in d["pea_centres"])
        for j in range(around):
            turn = 2 * pi * j / around
            thick = d["half_thickness"] * size * (0.80 + 0.20 * bump * abs(sin(turn)))
            vertices.append((x, centre_y + d["half_width"] * size * cos(turn), lift + thick * sin(turn)))
    faces = [
        (i * around + j, i * around + (j + 1) % around, (i + 1) * around + (j + 1) % around, (i + 1) * around + j)
        for i in range(along - 1)
        for j in range(around)
    ]
    _mesh("Closed pod", vertices, faces, skin)
    for side in (-1, 1):
        xs = [length * (k / 24 - 0.5) for k in range(25)]
        edge = [(x, centre_y + side * d["half_width"] * _taper(x, d), lift + 0.03) for x in xs]
        _tube("Seam rib", edge, [0.055] * 25, rib)
    left, right = -length / 2, length / 2
    _tube(
        "Pod tip",
        [(right - 0.12, centre_y, lift), (right + 0.18, centre_y, lift), (right + 0.4, centre_y + 0.16, lift)],
        [0.09, 0.05, 0.02],
        rib,
    )
    _tube(
        "Pod stem",
        [(left + 0.1, centre_y, lift), (left - 0.4, centre_y, lift), (left - 0.9, centre_y + 0.3, lift)],
        [0.13, 0.11, 0.12],
        rib,
    )
    for turn in (-0.9, -0.3, 0.3, 0.9):
        reach = (left + 0.75 * cos(turn), centre_y + 0.62 * sin(turn), lift + 0.26)
        middle = (left + 0.3 * cos(turn), centre_y + 0.36 * sin(turn), lift + 0.24)
        _tube("Cap leaf", [(left - 0.1, centre_y, lift), middle, reach], [0.13, 0.13, 0.015], rib)


def _plate(d, glaze):
    """Turn a shallow plate and return the height of its flat middle."""
    flat, rim, height = d["plate"]
    top = 0.35
    profile = [(0, top), (flat - 0.5, top), (flat, top + 0.06), (flat + 0.6, top + 0.45), (rim, height)]
    profile += [(rim + 0.08, height - 0.08), (rim, height - 0.2), (flat + 0.6, 0.35), (flat - 0.4, 0), (0, 0)]
    around = 128
    vertices = [
        (r * cos(2 * pi * j / around), r * sin(2 * pi * j / around), z) for r, z in profile for j in range(around)
    ]
    faces = [
        (i * around + j, i * around + (j + 1) % around, (i + 1) * around + (j + 1) % around, (i + 1) * around + j)
        for i in range(len(profile) - 1)
        for j in range(around)
    ]
    _mesh("White plate", vertices, faces, glaze)
    return top


def _check_peas(d):
    """Measure the free room around seven alternating peas and their stalks."""
    centres, stalks, room = d["pea_centres"], [], []
    for index, x in enumerate(centres):
        radius = d["end_pea_radius"] if index in (0, len(centres) - 1) else d["pea_radius"]
        room.append(d["half_thickness"] * _taper(x, d) - d["wall"] / 2 - radius)
        stalks.append(d["half_width"] * _taper(x, d) - d["wall"] - radius)
        if index and x - centres[index - 1] <= radius + d["pea_radius"]:
            raise ValueError("Neighbouring peas must not touch")
    if min(room) <= 0 or min(stalks) < 0.1:
        raise ValueError("Every pea must fit in the closed pod and leave its stalk visible")
    return min(room), stalks


def assemble() -> None:
    """Set three closed pods on the plate and check the peas inside them."""
    d = dimensions()
    room, stalks = _check_peas(d)
    rows, reach = d["pod_rows"], d["pod_length"] / 2 + 0.9
    gap = min(a - b for a, b in pairwise(rows)) - 2 * d["half_width"]
    if gap <= 0 or max(hypot(reach, y) for y in rows) >= d["plate"][0]:
        raise ValueError("Three separate pods must lie on the flat part of the plate")
    skin = material("Pod skin", (0.15, 0.40, 0.055), (7, 9, 3), 0.012, 0.35)
    rib = material("Seam and cap skin", (0.085, 0.27, 0.04), (9, 9, 9), 0.008, 0.4)
    glaze = material("White ceramic plate", (0.84, 0.86, 0.85), (2, 2, 2), 0)
    table = material("Beech table", (0.60, 0.39, 0.21), (0.2, 14, 10), 0.02)
    box("Table", (0, 0, -0.5), (70, 70, 1), table, 0)
    top = _plate(d, glaze)
    for y in rows:
        _pod(y, top + d["half_thickness"], d, skin, rib)
    print(
        f"Closed pod {d['pod_length']:g} cm; gap between pods {gap:.2f} cm; {len(stalks)} peas inside each; "
        f"smallest pea clearance {room:.2f} cm; stalks {min(stalks):.2f}–{max(stalks):.2f} cm"
    )
    light((-6, 5, 16), (0, 0, 0.5), 1700, 9)
    light((7, -8, 12), (0, 0, 0.5), 900, 8)
