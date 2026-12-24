"""Construct the flat closed stack of a paper trihexaflexagon.

Purpose: Check the six sectors, matching glue surfaces, triangle size and the corners that can open before preparing the opening illustration.
Scope: The strip and folds are modelled in centimetres. Fold locations map the paper to its final planar arrangement.
    Layer spacing is illustrative. The model does not exercise friction, paper bending, repeated creases or pinching.
Usage: Run make model paper-flexagon or make render paper-flexagon from the repository root.
Outputs: Add the paper layers, printed numbers and drawn rings to the shared studio and report the checked overlap.
Failure: Raise an error on unmatched ends, missing hexagon sectors or unexpected triangle dimensions.
Used by: The tabletop render of the finished paper flexagon and local geometry verification.
"""

from collections import Counter
from math import cos, pi, sin, sqrt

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
    # Triangle 10 is glued onto triangle 1, so either of them counts as the top layer there.
    layers = (1, 0, 0, 1, 0, 0, 1, 0, 0, 2)
    tops = [layer + 1 == overlap[sector] for layer, sector in zip(layers, sectors, strict=True)]
    tops[0] = True
    hinges = [index for index in range(1, count) if index not in data["folds"]]
    held = [index for index in hinges if tops[index - 1] and tops[index]]
    if held != [1, 4, 7] or len(hinges) != len(overlap):
        raise ValueError(f"Expected creases 1, 4 and 7 to hold the top layer, got {held}")
    printed = material("Printed side", (0.55, 0.78, 0.93), (4, 4, 4), 0.008)
    blank = material("White side", (0.93, 0.93, 0.90), (4, 4, 4), 0.008)
    crayon = material("Drawn rings", (0.62, 0.20, 0.05), (3, 3, 3), 0.001)
    ink = material("Pencil labels", (0.06, 0.13, 0.21), (3, 3, 3), 0.001)
    for index, (triangle, layer) in enumerate(zip(triangles, layers, strict=True)):
        for vertex, other in zip(triangle, triangle[1:] + triangle[:1], strict=True):
            check_length("Triangle edge", abs(vertex - other), 4)
        z = (layer + 1) * thickness
        number_up = sum(index >= crease for crease in data["folds"]) % 2 == 0
        mesh_object(
            "Paper triangle",
            [(p.real - cx, p.imag - cy, height) for height in (z - thickness, z) for p in triangle],
            [(0, 2, 1), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)],
            printed if number_up else blank,
        )
        if layer + 1 != overlap[sectors[index]]:
            continue
        centroid = sum(triangle) / 3
        x, y, steps = centroid.real - cx, centroid.imag - cy, 48
        ring = [
            (x + radius * cos(2 * pi * i / steps), y + radius * sin(2 * pi * i / steps), z + 0.002)
            for radius in (0.86, 0.96)
            for i in range(steps)
        ]
        quads = [(i, (i + 1) % steps, (i + 1) % steps + steps, i + steps) for i in range(steps)]
        mesh_object("Drawn ring", ring, [quad[::-1] for quad in quads], crayon)
        if number_up:
            face = bpy.data.curves.new("Triangle number", "FONT")
            face.body = str(index + 1)
            face.align_x = "CENTER"
            face.align_y = "CENTER"
            face.size = 0.95
            face.materials.append(ink)
            caption = bpy.data.objects.new(face.name, face)
            bpy.context.collection.objects.link(caption)
            caption.location = (x, y, z + 0.002)
    print("10 triangles, 4 cm sides; six closed sectors; full overlap of triangles 1 and 10.")
    print("A crease holds the top layer at three corners. The top layer is free at the other three.")
    worktop = material("Table surface", (0.52, 0.38, 0.25), (0.25, 4, 4), 0.008)
    box("Table surface", (0, 0, -0.5), (120, 120, 1), worktop, 0)
    light((-5, -8, 14), (0, 0, 0), 950, 10)
    light((8, 7, 17), (0, 0, 0), 730, 13)
