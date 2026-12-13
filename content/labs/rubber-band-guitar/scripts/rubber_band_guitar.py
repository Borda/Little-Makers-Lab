"""Build the open box guitar and check the three playing spans.

Purpose: Give the lab a dimensioned tabletop scene of the three plucked loops.
Scope: Read the box and band dimensions in centimetres from out/geometry.json. Model the bands at rest on a rigid
    box, with one continuous rectangular cross-section loop for each width.
Usage: Run make model rubber-band-guitar or make render rubber-band-guitar from the repository root.
Outputs: Populate the Blender scene for the shared studio and report the measured playing spans and clearances.
Failure: Raise if any loop misses the box, overlaps a neighbouring loop or lacks a clear playing span.
Used by: The rubber-band-guitar model and render workflow. The scene does not calculate tension, pitch or audibility.
"""

from math import isclose

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _loop(name, centre, width, thickness, left, right, bottom, top, rubber):
    """Wrap a continuous flat strip over the two ends and beneath the carton."""
    inner = [(left, bottom), (right, bottom), (right, top), (left, top)]
    outer = [
        (left - thickness, bottom - thickness),
        (right + thickness, bottom - thickness),
        (right + thickness, top + thickness),
        (left - thickness, top + thickness),
    ]
    vertices = [(x, y, z) for y in (centre - width / 2, centre + width / 2) for x, z in outer + inner]
    faces = []
    for i in range(4):
        j = (i + 1) % 4
        # Close the inner and outer walls and both edges of the ribbon.
        faces.extend(
            [
                (i, i + 8, j + 8, j),
                (i + 4, j + 4, j + 12, i + 12),
                (i, j, j + 4, i + 4),
                (i + 8, i + 12, j + 12, j + 8),
            ]
        )
    mesh = bpy.data.meshes.new(f"{name} mesh")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    band = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(band)
    band.data.materials.append(rubber)
    return band


def _bounds(obj):
    """Read world-space extents of the evaluated geometry."""
    measured = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    points = [measured.matrix_world @ Vector(vertex) for vertex in measured.bound_box]
    return [(min(axis), max(axis)) for axis in zip(*points)]


def _verify(band, width, ends, floor, opening, thickness):
    """Check both rim contacts and the uninterrupted top span between them."""
    left, right = ends
    y0, y1 = opening
    (start, end), (near, far), (bottom, top) = _bounds(band)
    height = left[2][1]
    if not y0 < near < far < y1:
        raise ValueError(f"{band.name} meets a long wall")
    for actual, expected in (
        (start + thickness, left[0][0]),
        (end - thickness, right[0][1]),
        (bottom + thickness, floor[2][0]),
        (top - thickness, height),
        (top - thickness, right[2][1]),
        (far - near, width),
    ):
        if not isclose(actual, expected, abs_tol=0.00001):
            raise ValueError(f"{band.name} measures {actual:g} cm, expected {expected:g} cm")
    span = right[0][0] - left[0][1]
    clearance = height - floor[2][1]
    if min(span, clearance) <= 0:
        raise ValueError(f"{band.name} needs a clear playing span")
    print(f"{band.name} fits: width {far - near:.2f} cm, clear span {span:.2f} cm, floor gap {clearance:.2f} cm")
    return near, far


def assemble() -> None:
    """Build the carton, fit each band and light the finished guitar."""
    d = dimensions()
    length, width, height, wall = (d[key] for key in ("length", "width", "height", "wall"))
    thickness = d["band_thickness"]
    cardboard = material("Brown kraft carton", (0.63, 0.32, 0.13), (18, 19, 37), 0.016)
    floor = box("Carton base", (0, 0, wall / 2), (length, width, wall), cardboard, 0.025)
    walls = [
        box(
            "End rim",
            (sign * (length - wall) / 2, 0, (height + wall) / 2),
            (wall, width, height - wall),
            cardboard,
            0.024,
        )
        for sign in (-1, 1)
    ]
    sides = [
        box(
            "Side rim",
            (0, sign * (width - wall) / 2, (height + wall) / 2),
            (length - 2 * wall, wall, height - wall),
            cardboard,
            0.024,
        )
        for sign in (-1, 1)
    ]
    if 2 * d["relaxed_flat_length"] >= 2 * (length + height):
        raise ValueError("The example loops must be shorter than the wrap path")
    ends = tuple(map(_bounds, walls))
    opening = (_bounds(sides[0])[1][1], _bounds(sides[1])[1][0])
    last_edge = opening[0]
    colours = [(0.025, 0.25, 0.69), (0.019, 0.44, 0.26), (0.94, 0.22, 0.065)]
    for label, centre, band_width, colour in zip("ABC", d["band_centres"], d["band_widths"], colours, strict=True):
        rubber = material(f"Matte rubber {label}", colour, (5, 5, 5), 0.004)
        band = _loop(f"Band {label}", centre, band_width, thickness, -length / 2, length / 2, 0, height, rubber)
        near, far = _verify(band, band_width, ends, _bounds(floor), opening, thickness)
        if near <= last_edge:
            raise ValueError("The playing bands must have space between them")
        last_edge = far

    surface = material("Blue tabletop", (0.19, 0.32, 0.45), (9, 9, 9), 0.013, 0.83)
    box("Table", (0, 0, -1 - thickness), (140, 110, 2), surface, 0.2)
    target = Vector((0, 0, 1.2))
    light((-20, -12, 24), target, 6200, 21)
    light((10, 12, 16), target, 3600, 17)
