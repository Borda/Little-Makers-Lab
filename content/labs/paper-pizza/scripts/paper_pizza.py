"""Build the paper pizza and check that equal slices fill its reference circle.

Purpose: Model independently cut eighths and the same-sized paper circle they cover.
Scope: Read centimetres from out/geometry.json. Check the radial seams, surface contact, angular span and area of every slice against the reference circle. Measure coverage for a quarter, half and whole, then show one slice on the creased circle beside the seven loose slices, so the opening never shows how many cover half.
Usage: Run make model paper-pizza or make lab paper-pizza from the repository root.
Outputs: Provide the shared Blender studio with checked meshes of the paper shapes and their table.
Failure: Raise an error on inconsistent dimensions, off-centre pieces or unequal coverage.
Used by: tools/studio.py during model preparation and illustrated publication builds.
"""

from itertools import pairwise
from math import cos, isclose, pi, sin, tau

import bpy
from studio import box, dimensions, light, material

_ARC_STEPS = 16


def _paper(name, centre, radius, base, thickness, start, span, finish):
    """Add a flat paper sector with an explicit perimeter and finite thickness."""
    segments = round(span / tau * 8 * _ARC_STEPS)
    angle = span / segments
    arc = [(radius * cos(start + i * angle), radius * sin(start + i * angle)) for i in range(segments + 1)]
    outline = arc[:-1] if isclose(span, tau) else [(0, 0), *arc]
    vertices = [(x, y, z) for z in (0, thickness) for x, y in outline]
    count = len(outline)
    top = tuple(range(count, 2 * count))
    bottom = tuple(reversed(range(count)))
    sides = [(i, (i + 1) % count, (i + 1) % count + count, i + count) for i in range(count)]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], [top, bottom, *sides])
    mesh.update()
    paper = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(paper)
    paper.location = (*centre, base)
    paper.data.materials.append(finish)
    return paper


def _check_fit(wedges, reference, radius, base, thickness):
    """Read mesh perimeters and verify edge-to-edge coverage at the same centre."""
    top = next(face for face in reference.data.polygons if face.normal.z > 0.999)
    areas = []
    sizes = []
    for wedge in wedges:
        face = next(face for face in wedge.data.polygons if face.normal.z > 0.999)
        points = [wedge.matrix_world @ wedge.data.vertices[index].co for index in face.vertices]
        centre, *arc = points
        if not isclose(centre.z, base + thickness, abs_tol=0.00001):
            raise ValueError("A slice does not sit flat on the reference paper")
        if any(not isclose((point - centre).length, radius, abs_tol=0.00001) for point in arc):
            raise ValueError("Slice perimeter does not follow the circle")
        if not isclose(face.area, top.area / len(wedges), abs_tol=0.0001):
            raise ValueError("A slice does not cover exactly one eighth of the circle")
        areas.append(face.area)
        sizes.append((centre, arc[0], arc[-1]))
    for (centre, _, edge), (next_centre, next_edge, _) in pairwise([*sizes, sizes[0]]):
        if (centre - next_centre).length > 0.00001 or (edge - next_edge).length > 0.00001:
            raise ValueError("Adjacent slices must meet at the centre and share a radial edge")
    return areas, top.area


def assemble() -> None:
    """Measure three coverages and move seven slices aside for the opening image."""
    d = dimensions()
    thickness = d["paper_thickness"]
    radius, count = d["diameter"] / 2, d["piece_count"]
    if not (radius > 0 and thickness > 0 and count == 8 and d["checkpoints"] == [2, 4, 8]):
        raise ValueError("Expected eight equal slices and quarter, half and whole checkpoints")
    cream = material("Ivory reference paper", (0.95, 0.87, 0.72), (42, 42, 42), 0.006)
    yellow = material("Marigold paper", (0.99, 0.58, 0.09), (42, 42, 42), 0.006)
    gold = material("Marigold paper in the fold", (0.92, 0.43, 0.065), (42, 42, 42), 0.006)
    graphite = material("Soft crease shade", (0.40, 0.32, 0.23), (38, 38, 38), 0.002)
    centre = (-9.2, 0)
    circle = _paper("Uncut second paper circle", centre, radius, 0, thickness, 0, tau, cream)
    wedges = [
        _paper(f"Paper eighth {i + 1}", centre, radius, thickness, thickness, i * pi / 4, pi / 4, finish)
        for i, finish in enumerate((yellow, gold) * 4)
    ]
    bpy.context.view_layer.update()
    areas, whole = _check_fit(wedges, circle, radius, thickness, thickness)
    for count, fraction in zip(d["checkpoints"], (0.25, 0.5, 1.0), strict=True):
        covered = sum(areas[:count])
        if not isclose(covered, whole * fraction, abs_tol=0.0002):
            raise ValueError(f"{count} slices miss the target area")
        print(
            f"Paper pizza fit verified: {count} slices, {covered:.2f} cm², {fraction:.0%} of a {2 * radius:g} cm circle"
        )

    # Exposed graphite creases show the comparison quadrants on the paper beneath the slices.
    for turn in (0, pi / 2):
        crease = box("Crease", (*centre, thickness + 0.002), (2 * radius - 0.15, 0.035, 0.004), graphite, 0)
        crease.rotation_euler.z = turn
    for i, wedge in enumerate(wedges):
        if i == 4:
            continue
        direction = i * pi / 4 + pi / 8
        wedge.location = (9.2 + 0.4 * cos(direction), 0.4 * sin(direction), 0)

    tabletop = material("Matte slate blue", (0.13, 0.27, 0.39), (10, 10, 10), 0.009, 0.85)
    box("Table", (0, 0, -1), (160, 160, 2), tabletop, 0.18)
    light((-20, -8, 28), (0, 0, 0), 7900, 22)
    light((16, -14, 24), (0, 0, 0), 4900, 18)
