"""Build the closed chalk tumbler and check the clearances in its initial state.

Purpose: Show the child where to see three angular chalk pieces through a latched plastic container.
Scope: Geometry comes from the lab dimensions in centimetres. This model checks free space around the starting
    pieces and the fit of the lid. It does not simulate abrasion or claim a result at either shake count.
Usage: Run make model pebble-rounding or make render pebble-rounding from the repository root.
Outputs: Add a clear container, overfitting lid, latches, chalk, fresh sample, contrasting paper and lit tabletop to Blender.
Failure: Raise an error for a chalk piece crossing a wall, overlapping another piece or having no headroom.
Used by: The shared studio renderer that prepares the opening for the chalk abrasion card.
"""

from math import isclose, radians

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _limits(piece):
    """Measure world bounds of the shaped pieces rather than their unrotated dimensions."""
    vertices = [piece.matrix_world @ vertex.co for vertex in piece.data.vertices]
    return [(min(axis), max(axis)) for axis in zip(*vertices, strict=True)]


def assemble() -> None:
    """Fit the lid over the container and measure free clearance around the chalk."""
    d = dimensions()
    width, depth, height = d["interior"]
    wall = d["wall"]
    if not 0 < wall < min(width, depth, height) / 6:
        raise ValueError("The wall thickness must leave an open interior")
    clear = bpy.data.materials.new("Clear molded plastic")
    clear.use_nodes = True
    surface = clear.node_tree.nodes.get("Principled BSDF")
    surface.inputs["Transmission Weight"].default_value = 1
    surface.inputs["Base Color"].default_value = (0.82, 0.94, 0.95, 1)
    surface.inputs["Roughness"].default_value = 0.10
    dark = material("Matte navy paper", (0.035, 0.09, 0.15), (22, 22, 22), 0.016)
    chalk = material("Powdery ivory chalk", (0.9, 0.86, 0.74), (13, 13, 13), 0.035)
    teal = material("Blue-green lid rim", (0.045, 0.47, 0.44), (8, 8, 8), 0.01)
    paper_z = 0.04
    floor_z = paper_z + wall
    ceiling = floor_z + height
    box("Contrast sheet", (0, 0, paper_z / 2), (*d["paper"], paper_z), dark, 0.02)
    box("Plastic floor", (0, 0, paper_z + wall / 2), (width + 2 * wall, depth + 2 * wall, wall), clear, wall / 4)
    for side in (-1, 1):
        x = side * (width + wall) / 2
        y = side * (depth + wall) / 2
        box("End wall", (x, 0, floor_z + height / 2), (wall, depth, height), clear, wall / 4)
        box("Long wall", (0, y, floor_z + height / 2), (width + 2 * wall, wall, height), clear, wall / 4)
        box("End rim", (x, 0, ceiling), (0.62, depth + 2 * wall, 0.40), teal, 0.14)
        box("Long rim", (0, y, ceiling), (width + 2 * wall, 0.62, 0.40), teal, 0.14)
        box("Latch", (x * 1.04, 0, ceiling - 0.48), (0.36, 2.9, 1.20), teal, 0.13)
    lid = box("Clear lid", (0, 0, ceiling + 0.08), (width + 2 * wall, depth + 2 * wall, 0.16), clear, 0.04)

    # Uneven ends and chipped corners make the angular baseline easy to recognise.
    previous: list[tuple[float, float, float, float]] = []
    length, thickness, chalk_height = d["chalk"]
    for index, center in enumerate(d["piece_centers"]):
        piece = box(f"Fresh chalk {index + 1}", (*center, floor_z + chalk_height / 2), d["chalk"], chalk, 0.045)
        piece.rotation_euler.z = radians((-19, 37, 15)[index])
        corners = [
            (length * x / 2, thickness * y / 2, chalk_height * z / 2) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)
        ]
        for vertex in piece.data.vertices:
            corner = min(corners, key=lambda point: (vertex.co - Vector(point)).length)
            if corner[0] > 0 and vertex.co.z > 0:
                vertex.co.x -= (0.09, 0.19, 0.13)[index] * (1 + vertex.co.y / thickness)
        bpy.context.view_layer.update()
        (left, right), (near, far), (bottom, top) = _limits(piece)
        if not (-width / 2 < left < right < width / 2 and -depth / 2 < near < far < depth / 2):
            raise ValueError("Chalk crosses the inside edge of the tub")
        if not isclose(bottom, floor_z, abs_tol=0.00001) or top >= _limits(lid)[2][0]:
            raise ValueError("Chalk must sit on the floor with space below the lid")
        if any(
            left < old_right and right > old_left and near < old_far and far > old_near
            for old_left, old_right, old_near, old_far in previous
        ):
            raise ValueError("Starting chalk pieces overlap")
        previous.append((left, right, near, far))
        print(f"Chalk {index + 1}: {ceiling - top:.2f} cm headroom, inside walls")
    sample = box("Fresh sample", (*d["sample_center"], chalk_height / 2), d["chalk"], chalk, 0.045)
    sample.rotation_euler.z = radians(15)
    bpy.context.view_layer.update()
    if _limits(sample)[0][0] <= d["paper"][0] / 2:
        raise ValueError("The fresh sample must lie clear of the paper")
    if not isclose(_limits(lid)[2][0], ceiling, abs_tol=0.00001):
        raise ValueError("Lid underside must meet the top of the tub")
    print(f"Lid seated at {ceiling:.2f} cm with latches on both ends")
    surface_mat = material("Pale clay tabletop", (0.56, 0.43, 0.31), (11, 11, 11), 0.014)
    box("Table", (0, 0, -0.5), (105, 95, 1), surface_mat, 0.08)
    light((-15, -12, 27), (0, 0, 0), 7900, 19)
    light((13, 11, 22), (0, 0, 0), 4900, 17)
