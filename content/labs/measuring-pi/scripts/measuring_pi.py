"""Measure how much of a paper strip follows one turn around each lid.

Purpose: Model the outside edge that a child measures across and around.
Scope: Make three circular plastic lids in centimetres from out/geometry.json. Treat the strip as
    a thin surface touching the lid, with a straight tail past the pencil mark. Paper thickness,
    slack, grip and an uneven rim are outside the fit check.
Usage: Run make model measuring-pi or make render measuring-pi at the project root.
Outputs: Report the mesh diameters, distances around the rims and remaining paper. Leave the strip
    on the largest lid in the shared studio scene.
Failure: Raise ValueError for invalid sizes, an open wrap or an unreachable mark.
Used by: tools/studio.py during local builds of the model and illustrated editions.
"""

from itertools import pairwise
from math import atan2, isclose, pi, tau

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _measure(lid, diameter, paper, d):
    """Fit a strip to the lower outer rim and measure its length to the seam."""
    bpy.context.view_layer.update()
    rim = [point.co for point in lid.data.vertices if point.co.z < 0]
    width = max(v.x for v in rim) - min(v.x for v in rim)
    if not isclose(width, diameter, abs_tol=1e-5) or any(
        not isclose(v.xy.length, diameter / 2, abs_tol=1e-5) for v in rim
    ):
        raise ValueError("The measuring edge must match the circular outside diameter")

    # Begin at the front. The unused paper leaves the rim along its tangent.
    half_step = pi / len(rim)
    rim.sort(key=lambda v: (atan2(v.x, -v.y) + half_step) % tau)
    path = [v.xy for v in rim] + [rim[0].xy]
    length = sum((b - a).length for a, b in pairwise(path))
    spare = d["strip_length"] - length
    if spare < 1 or length > d["ruler"] or not 0 < d["strip_width"] < lid.dimensions.z:
        raise ValueError("A strip must fit the side and leave room to mark a measurable turn")
    path.append(path[-1] + Vector((spare, 0)))
    half = d["strip_width"] / 2
    mesh = bpy.data.meshes.new("Paper")
    mesh.from_pydata(
        [(p.x, p.y, z) for p in path for z in (-half, half)],
        [],
        [(i, i + 2, i + 3, i + 1) for i in range(0, 2 * len(path) - 2, 2)],
    )
    mesh.update()
    strip = bpy.data.objects.new("Measuring strip", mesh)
    bpy.context.collection.objects.link(strip)
    strip.location = lid.location
    mesh.materials.append(paper)
    edge = [point.co for point in mesh.vertices][::2]
    measured = sum((b - a).length for a, b in pairwise(edge[:-1]))
    if (edge[0] - edge[-2]).length > 1e-5 or not isclose(measured, pi * diameter, abs_tol=0.001):
        raise ValueError("The mark must meet the start after one full circumference")
    if not isclose(measured + (edge[-1] - edge[-2]).length, d["strip_length"], abs_tol=1e-5):
        raise ValueError("The paper length changed during wrapping")
    print(f"Lid {width:.2f} cm across, {measured:.3f} cm around, {spare:.3f} cm spare")
    return strip


def assemble() -> None:
    """Display three smooth lids with the largest marked for unwrapping."""
    d = dimensions()
    small, middle, large = d["diameters"]
    if not 5 <= small < middle < large <= 9:
        raise ValueError("Choose three increasing lid diameters between 5 and 9 cm")
    paper = material("Lemon paper", (1, 0.79, 0.22), (15, 15, 15), 0.003)
    height = d["height"]
    for diameter, x, y, colour in (
        (small, -7, -3.2, (0.008, 0.48, 0.34)),
        (middle, -4.7, 3.2, (1, 0.17, 0.035)),
        (large, 4.3, -0.75, (0.02, 0.19, 0.68)),
    ):
        plastic = material("Plastic", colour, (5, 5, 5), 0.001, 0.32)
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=256, radius=diameter / 2, depth=height, location=(x, y, height / 2)
        )
        lid = bpy.context.object
        lid.name = f"Lid {diameter} cm"
        lid.data.materials.append(plastic)
        bevel = lid.modifiers.new("Soft edges", "BEVEL")
        bevel.width = 0.06
        bevel.segments = 4
        bpy.ops.mesh.primitive_torus_add(
            major_radius=diameter / 2 - 0.38, minor_radius=0.07, major_segments=128, location=(x, y, height)
        )
        bpy.context.object.data.materials.append(plastic)
        strip = _measure(lid, diameter, paper, d)
        if diameter != large:
            bpy.data.objects.remove(strip, do_unlink=True)

    # Offset the visible paper outwards to keep its inner face against the rim.
    solid = strip.modifiers.new("Paper thickness", "SOLIDIFY")
    solid.thickness = 0.012
    solid.offset = 1
    graphite = material("Pencil", (0.03, 0.02, 0.04), (9, 9, 9), 0.002)
    box("One turn", (x, y - large / 2 - 0.014, height / 2), (0.08, 0.005, d["strip_width"]), graphite, 0)
    stone = material("Stone", (0.68, 0.72, 0.75), (4, 4, 4), 0.006)
    box("Table", (0, 0, -1), (80, 80, 2), stone, 0.1)
    light((-12, -9, 21), (0, 0, 0), 3500, 14)
    light((14, 5, 15), (0, 0, 0), 1800, 11)
