"""Construct the flat closed stack of a paper trihexaflexagon.

Purpose: Check the six sectors, matching glue surfaces and correct triangle size before preparing the opening illustration.
Scope: The strip and folds are modelled in centimetres. Fold locations map the paper to its final planar arrangement.
    Layer spacing is illustrative. The model does not exercise friction, paper bending, repeated creases or pinching.
Usage: Run make model paper-flexagon or make render paper-flexagon from the repository root.
Outputs: Add the paper layers and inked orientation labels to the shared studio and report the checked overlap.
Failure: Raise an error on unmatched ends, missing hexagon sectors or unexpected triangle dimensions.
Used by: The tabletop render of the finished paper flexagon and local geometry verification.
"""

from collections import Counter
from math import sqrt

import bpy
from geometry import check_length, mesh_object
from studio import box, dimensions, light, material


def assemble() -> None:
    """Reflect the tail at each crease and measure the resulting stack."""
    data = dimensions()
    side, count, thickness = data["side"], data["triangles"], data["paper_thickness"]
    points = [side * complex(i / 2, sqrt(3) / 2 * (i % 2)) for i in range(count + 2)]
    for crease in data["folds"]:
        first, second = points[crease : crease + 2]
        axis = (second - first) / abs(second - first)
        points[crease + 2 :] = [first + axis * ((p - first) / axis).conjugate() for p in points[crease + 2 :]]
    triangles = [points[index : index + 3] for index in range(count)]
    sectors = [frozenset((round(p.real, 5), round(p.imag, 5)) for p in triangle) for triangle in triangles]
    overlap = Counter(sectors)
    if sectors[0] != sectors[-1] or sorted(overlap.values()) != [1, 1, 1, 2, 2, 3]:
        raise ValueError(f"Incorrect folded sectors: {overlap}")
    centre_points = set.intersection(*(set(sector) for sector in overlap))
    if len(centre_points) != 1:
        raise ValueError("The folded triangles have no unique common centre")
    cx, cy = centre_points.pop()
    paper = material("Thin paper", (0.50, 0.77, 0.93), (4, 4, 4), 0.008)
    shaded = material("Paper folds", (0.67, 0.83, 0.95), (4, 4, 4), 0.008)
    ink = material("Pencil labels", (0.06, 0.13, 0.21), (3, 3, 3), 0.001)
    # The tucked triangles go below the first panel; double packets elsewhere fold tail over head.
    layers = (2, 0, 0, 1, 0, 0, 1, 0, 0, 1)
    for index, (triangle, layer) in enumerate(zip(triangles, layers, strict=True)):
        for vertex, other in zip(triangle, triangle[1:] + triangle[:1], strict=True):
            check_length("Triangle edge", abs(vertex - other), 2.8)
        z = (layer + 1) * thickness
        mesh_object(
            "Paper triangle",
            [(p.real - cx, p.imag - cy, height) for height in (z - thickness, z) for p in triangle],
            [(0, 2, 1), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)],
            shaded if index in (1, 4, 7) else paper,
        )
        if layer + 1 == overlap[sectors[index]]:
            face = bpy.data.curves.new("Triangle number", "FONT")
            face.body = str(index + 1)
            face.align_x = "CENTER"
            face.align_y = "CENTER"
            face.size = 0.40
            face.materials.append(ink)
            caption = bpy.data.objects.new(face.name, face)
            bpy.context.collection.objects.link(caption)
            centroid = sum(triangle) / 3
            caption.location = (centroid.real - cx, centroid.imag - cy, z + 0.002)
    print("10 triangles, 2.8 cm sides; six closed sectors; full overlap of triangles 1 and 10.")
    worktop = material("Table surface", (0.23, 0.18, 0.14), (0.25, 4, 4), 0.008)
    box("Table surface", (0, 0, -0.5), (120, 120, 1), worktop, 0)
    light((-5, -8, 14), (0, 0, 0), 950, 10)
    light((8, 7, 17), (0, 0, 0), 730, 13)
