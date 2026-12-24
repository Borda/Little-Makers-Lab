"""Build two matching sand slopes and check the buried yarn in the right tray.

Purpose: Give the child a view of the branching pattern and the shared collection boundary.
Scope: Use the centimetres prepared by the studio to measure both wedges and check the
    five-strand and ten-strand fans. Treat yarn as straight lengths and sand as a solid
    envelope, ignoring compaction and displacement. The model does not simulate runoff.
Usage: Run make model root-network or make render root-network from the repository root.
Outputs: Add trays with tape marks, sand, five strands, a tabletop and lights to the scene and log fit checks.
Failure: Raise ValueError if either tray, slope, yarn placement or water allowance fails.
Used by: tools/studio.py for the standalone model, chapter preview and lab opening.
"""

from math import isclose, sqrt

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _check(label, measured, expected):
    """Allow for Blender's single-precision coordinates."""
    if not isclose(measured, expected, abs_tol=0.00001):
        raise ValueError(f"{label}: measured {measured:g}, expected {expected:g}")


def _tray(d, x, glaze, sand):
    """Measure a sand wedge against its tray floor, rim and collection area."""
    width, length, height, wall = d["width"], d["length"], d["height"], d["wall"]
    half, run, rise = width / 2, length / 2, d["rise"]
    floor = box("Tray", (x, 0, -wall / 2), (width, length, wall), glaze, 0)
    z = (height - wall) / 2
    for side in (-1, 1):
        edge = x + side * (half + wall / 2)
        box("Side", (edge, 0, z), (wall, length, height + wall), glaze, wall / 3)
        end = side * (run + wall / 2)
        box("End", (x, end, z), (width + 2 * wall, wall, height + wall), glaze, wall / 3)

    vertices = [(u, y, h) for u in (x - half, x + half) for y, h in ((0, 0), (run, 0), (run, rise))]
    mesh = bpy.data.meshes.new("Sand wedge")
    mesh.from_pydata(vertices, [], [(2, 1, 0), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)])
    mesh.update()
    slope = bpy.data.objects.new("Slope", mesh)
    bpy.context.collection.objects.link(slope)
    slope.data.materials.append(sand)

    bpy.context.view_layer.update()
    xs, ys, zs = zip(*(floor.matrix_world @ v.co for v in floor.data.vertices))
    left, base, crest, right, _, far = [slope.matrix_world @ v.co for v in mesh.vertices]
    _check("Left wall", left.x, min(xs))
    _check("Right wall", right.x, max(xs))
    _check("Tray width", right.x - left.x, width)
    _check("Tray length", max(ys) - min(ys), length)
    _check("Toe at midpoint", left.y, (min(ys) + max(ys)) / 2)
    _check("Back wall", crest.y, max(ys))
    _check("Floor contact", base.z, max(zs))
    _check("Toe contact", left.z, max(zs))
    _check("Crest", far.z - max(zs), rise)
    volume = (right.x - left.x) * (base.y - left.y) * (crest.z - base.z) / 2
    _check("Sand volume in ml", volume, 200)
    area = (right.x - left.x) * (left.y - min(ys))
    if max(150 / area, rise) >= height:
        raise ValueError("The tray needs room for the slope and three pours")
    print(f"Sand {volume:g} ml, slope {rise:g} cm over {run:g} cm, front area {area:g} cm²")
    return crest.y, crest.z


def _marker(d, x, side, tape):
    """Fold one strip of tape over the rim at the middle of a long wall."""
    wall, size, film = d["wall"], d["tape"], 0.04
    rim = d["height"]
    centre = x + side * (d["width"] + wall) / 2
    top = box("Tape", (centre, 0, rim + film / 2), (wall + 4 * film, size, film), tape, 0)
    for offset in (-1, 1):
        box("Tape", (centre + offset * (wall + film) / 2, 0, rim - size / 2), (film, size, size), tape, 0)
    bpy.context.view_layer.update()
    ys = [(top.matrix_world @ v.co).y for v in top.data.vertices]
    _check("Tape at midpoint", (min(ys) + max(ys)) / 2, 0)


def _fan(d, x, crest, count, yarn):
    """Check the complete circumference of each buried strand against the sand plane."""
    run, rise = crest
    gradient = rise / run
    radius = d["diameter"] / 2
    strands = []
    for i in range(count):
        branch = (2 * i + 1 - count) / (count - 1)
        start = Vector((x + branch * count * radius * 1.25, run - 0.6, rise - 0.6 * gradient - d["burial"]))
        direction = Vector((branch * 0.6, -1, -gradient)).normalized()
        centre = start + direction * d["strand"] / 2
        bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=radius, depth=d["strand"], location=centre)
        strand = bpy.context.object
        strand.name = "Yarn"
        strand.rotation_euler = direction.to_track_quat("Z", "Y").to_euler()
        strand.data.materials.append(yarn)
        strands.append(strand)

    bpy.context.view_layer.update()
    clearance = rise
    for strand in strands:
        points = [strand.matrix_world @ v.co for v in strand.data.vertices]
        ends = [p.dot(strand.matrix_world.col[2].xyz) for p in points]
        _check("Strand length", max(ends) - min(ends), d["strand"])
        for p in points:
            if abs(p.x - x) >= d["width"] / 2 or p.y >= run or not 0 < p.z < p.y * gradient:
                raise ValueError(f"Strand outside the sand at {p}")
            clearance = min(clearance, (p.y * gradient - p.z) / sqrt(1 + gradient**2))
    print(f"{count} strands of {d['strand']:g} cm, minimum cover {clearance:.3f} cm")
    return strands


def assemble() -> None:
    """Check both networks, then reveal the five strands just before pressing them in."""
    d = dimensions()
    x = d["width"] / 2 + 1.2
    glaze = material("Teal plastic", (0.012, 0.27, 0.33), (4, 4, 4), 0.005, 0.31)
    sand = material("Damp sand", (0.76, 0.43, 0.14), (11, 11, 11), 0.13, 0.95)
    yarn = material("Berry yarn", (0.56, 0.005, 0.055), (14, 14, 14), 0.045)
    marker = material("Yellow tape", (0.9, 0.55, 0.02), (6, 6, 6), 0.002, 0.5)
    for centre in (-x, x):
        for side in (-1, 1):
            _marker(d, centre, side, marker)
    _tray(d, -x, glaze, sand)
    crest = _tray(d, x, glaze, sand)
    for strand in _fan(d, x, crest, 10, yarn):
        bpy.data.objects.remove(strand, do_unlink=True)
    for strand in _fan(d, x, crest, 5, yarn):
        # Raise the centreline by one normal radius above the slope for the placement view.
        strand.location.z += d["burial"] + d["diameter"] / 2 * sqrt(1 + (crest[1] / crest[0]) ** 2)
    table = material("Limestone", (0.73, 0.71, 0.66), (8, 8, 8), 0.01)
    box("Table", (0, 0, -1 - d["wall"]), (120, 120, 2), table, 0.1)
    light((-16, -12, 38), (0, 0, 2), 12500, 25)
    light((22, 16, 26), (0, 0, 2), 6200, 20)
