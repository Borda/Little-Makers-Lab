"""Pack equal cubes into the corner of a cardboard box.

Purpose: Check the nominal dimensions of three layers, then show the empty carton beside three loose cubes.
Scope: Read centimetres and integer layer counts from out/geometry.json. Use the actual model bounds to
    verify placement, contact between blocks and wall clearance. Slight render bevels round toy edges.
Usage: Run make model box-volume or make lab box-volume from the repository root.
Outputs: Add an open carton, three loose cubes, worktop and lights, and print counts and packed dimensions.
Failure: Raise ValueError if any block leaves its square cell or if the completed stack fails to fit the box.
Used by: tools/studio.py to verify the local geometry and render the opening and cover artwork.
"""

from itertools import product
from math import isclose

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _bounds(obj: bpy.types.Object) -> tuple[Vector, Vector]:
    """Recover the part's axis-aligned world bounds after placement."""
    corners = [obj.matrix_world @ Vector(corner) for corner in obj.bound_box]
    return Vector(tuple(map(min, zip(*corners, strict=True)))), Vector(tuple(map(max, zip(*corners, strict=True))))


def assemble() -> None:
    """Check that the stack fills the reference carton and set out the empty carton with loose cubes for viewing."""
    data = dimensions()
    edge, wall = data["edge"], data["wall"]
    columns, rows, layers = data["grid"]
    width, length, height = data["inside"]
    if min(columns, rows, layers, edge, wall) <= 0:
        raise ValueError("Use positive cube dimensions, layer counts and carton wall thickness")
    cardboard = material("Kraft cardboard", (0.50, 0.28, 0.12), (18, 19, 20), 0.016)
    surface = material("Dusty blue worktop", (0.09, 0.23, 0.31), (0.65, 16, 16), 0.014)
    tints = [
        material(name, color, (9, 20, 20), 0.014)
        for name, color in (
            ("Teal wooden blocks", (0.011, 0.31, 0.29)),
            ("Ochre wooden blocks", (0.76, 0.36, 0.035)),
            ("Coral wooden blocks", (0.72, 0.15, 0.089)),
        )
    ]
    box("Worktop", (0, 0, -1 - wall), (100, 100, 2), surface, 0)
    carton = [box("Cardboard base", (0, 0, -wall / 2), (width + 2 * wall, length + 2 * wall, wall), cardboard, 0)]
    for sign in (-1, 1):
        carton.append(
            box("Short wall", (sign * (width + wall) / 2, 0, height / 2), (wall, length, height), cardboard, 0)
        )
        carton.append(
            box(
                "Long wall", (0, sign * (length + wall) / 2, height / 2), (width + 2 * wall, wall, height), cardboard, 0
            )
        )
    bpy.context.view_layer.update()
    base, left, front, right, back = map(_bounds, carton)
    inner_start = Vector((left[1].x, front[1].y, base[1].z))
    inner_end = Vector((right[0].x, back[0].y, right[1].z))
    dimensions_from_mesh = inner_end - inner_start
    full_stack = Vector((columns * edge, rows * edge, layers * edge))
    if (dimensions_from_mesh - full_stack).length > 1e-5:
        raise ValueError("The reference carton must fit exactly the nominal dimensions of the complete stack")

    blocks = []
    for layer, row, column in product(range(layers), range(rows), range(columns)):
        cell_min = inner_start + edge * Vector((column, row, layer))
        cell_max = cell_min + Vector((edge, edge, edge))
        block = box(
            f"Cube at layer {layer + 1}, row {row + 1}, column {column + 1}",
            tuple((cell_min + cell_max) / 2),
            (edge, edge, edge),
            tints[layer % len(tints)],
            0.045,
        )
        blocks.append((block, cell_min, cell_max))

    bpy.context.view_layer.update()
    # Checking every corner against its cell makes neighbouring blocks meet without gaps in nominal dimensions.
    for block, expected_min, expected_max in blocks:
        low, high = _bounds(block)
        if max((low - expected_min).length, (high - expected_max).length) > 1e-5:
            raise ValueError(f"{block.name} leaves its cell")

    for layer in range(1, layers + 1):
        count = layer * rows * columns
        measured_height = max(_bounds(block)[1].z for block, _, _ in blocks[:count]) - inner_start.z
        if not isclose(measured_height, layer * edge, abs_tol=1e-6):
            raise ValueError(f"Check the height of {layer} layers")
        print(f"{layer} layer(s): {count} cubes, {measured_height:g} cm high, {count * edge**3:g} cm³")

    # The opening keeps the answer hidden: an empty carton and one loose cube from each checked layer.
    centre, spots = data["display_carton"], data["display_cubes"]
    if len(spots) != layers or min(x for x, _ in spots) - edge / 2 <= centre + width / 2 + wall:
        raise ValueError("Place one loose cube per layer clear of the carton")
    if any(max(abs(a[0] - b[0]), abs(a[1] - b[1])) <= edge for i, a in enumerate(spots) for b in spots[i + 1 :]):
        raise ValueError("Leave a visible gap between the loose cubes")
    for part in carton:
        part.location.x += centre
    per_layer = rows * columns
    for index, (block, _, _) in enumerate(blocks):
        if index % per_layer:
            bpy.data.objects.remove(block, do_unlink=True)
        else:
            block.location = (*spots[index // per_layer], edge / 2 - wall)
    light((-12, -16, 30), (0, 0, 5), 6800, 15)
    light((14, 6, 24), (0, 0, 5), 3200, 12)
