"""Build a grid and a fixed paper compass rose for the tabletop route trials.

Purpose: Let the illustrator verify where a fixed route ends on the grid as the grid turns.
Scope: Dimensions are centimetres. The card defines north as a fixed direction across the table, with a separate
    compass rose beside the grid. Only the paper grid is rotated between the trial models.
Usage: Run make model compass-route or make render compass-route from the repository root.
Outputs: Provide the shared Blender studio with the grid, rose and wooden game piece, and report all four landings.
Failure: Incorrectly placed compass arrows, a route beyond the grid or a pawn outside its cell stop the build.
Used by: The workspace model and PDF builders.
"""

from math import hypot, isclose, radians

import bpy
from garden import picnic_table
from mathutils import Vector
from studio import box, dimensions, material


def _rose(center, size, arrow_length, paper, north, other):
    """Build the four flat arrow shapes on an independent scrap of paper."""
    x, y = center
    width, length, base = size
    box("Paper compass rose card", (x, y, base / 2), size, paper, 0)
    directions = ((0, 1), (1, 0), (0, -1), (-1, 0))
    limit = min(width, length) / 2
    for direction, ink in zip(directions, (north, other, other, other), strict=True):
        dx, dy = direction
        length = arrow_length
        neck = length * 0.63
        shape = [(0, -0.16), (neck, -0.16), (neck, -0.6), (length, 0), (neck, 0.6), (neck, 0.16), (0, 0.16)]
        points = [(x + dx * along - dy * side, y + dy * along + dx * side, base + 0.003) for along, side in shape]
        mesh = bpy.data.meshes.new("Compass rose arrow")
        mesh.from_pydata(points, [], [tuple(range(7))])
        mesh.update()
        if any(abs(point.co.x - x) >= limit or abs(point.co.y - y) >= limit for point in mesh.vertices):
            raise ValueError("An arrow extends off the rose")
        arrow = bpy.data.objects.new("Fixed compass arrow", mesh)
        bpy.context.collection.objects.link(arrow)
        mesh.materials.append(ink)


def _grid(center, count, step, base, inks):
    """Make individual measurable cell faces for the page grid."""
    radius = count // 2
    coords = [(column, row) for row in range(-radius, radius + 1) for column in range(-radius, radius + 1)]
    vertices = []
    for column, row in coords:
        for horizontal, vertical in ((-0.48, -0.48), (0.48, -0.48), (0.48, 0.48), (-0.48, 0.48)):
            vertices.append(((column + horizontal) * step, (row + vertical) * step, 0))
    mesh = bpy.data.meshes.new("Numbered grid cells")
    mesh.from_pydata(vertices, [], [tuple(range(start, start + 4)) for start in range(0, len(vertices), 4)])
    mesh.update()
    board = bpy.data.objects.new("Paper grid cells", mesh)
    bpy.context.collection.objects.link(board)
    board.location = center[0], center[1], base + 0.004
    for ink in inks:
        mesh.materials.append(ink)
    for face, (x, y) in zip(mesh.polygons, coords, strict=True):
        face.material_index = int((x, y) == (-radius, radius))
    return board, coords


def _labels(center, count, step, sheet, size, ink):
    """Write the column letters above the grid and the row numbers beside it, inside the paper margin."""
    x, y = center
    width, _, base = sheet
    reach = (count * step + width) / 4
    places = [(chr(65 + index), (x + (index - count // 2) * step, y + reach)) for index in range(count)]
    places += [(str(index + 1), (x - reach, y + (count // 2 - index) * step)) for index in range(count)]
    for value, (across, along) in places:
        bpy.ops.object.text_add()
        mark = bpy.context.object
        mark.name = f"Grid label {value}"
        mark.data.body = value
        mark.data.size = size
        mark.data.materials.append(ink)
        bpy.ops.object.convert(target="MESH")
        bpy.ops.object.origin_set(type="ORIGIN_GEOMETRY", center="BOUNDS")
        if max(mark.dimensions.x, mark.dimensions.y) >= (width - count * step) / 2:
            raise ValueError(f"Label {value} does not fit the paper margin")
        mark.location = (across, along, base + 0.006)


def _walk(board, coords, turns, expected, route, step):
    """Resolve each fixed compass movement against the positions of the measured cells."""
    bearings = []
    for turn, target in zip(turns, expected, strict=True):
        board.rotation_euler.z = radians(-turn)
        bpy.context.view_layer.update()
        cells = {
            (x, y): board.matrix_world @ face.center for face, (x, y) in zip(board.data.polygons, coords, strict=True)
        }
        station = cells[0, 0]
        for east, north in route:
            movement = Vector((east * step, north * step, 0))
            displacement = movement.normalized() * step
            for _ in range(abs(east) + abs(north)):
                station = station + displacement
                if all((actual - station).length > 0.00001 for actual in cells.values()):
                    raise ValueError(f"Trial at {turn}° leaves the paper grid")
        if (cells[tuple(target)] - station).length > 0.00001:
            raise ValueError(f"Trial at {turn}° does not land at {target}")
        bearings.append(f"{turn}° → {chr(67 + target[0])}{3 - target[1]}")
    print(f"Compass route verified: {', '.join(bearings)}")
    board.rotation_euler.z = 0


def assemble() -> None:
    """Place the reference rose and check the route through all four grid orientations."""
    d = dimensions()
    paper = material("Warm white drawing paper", (0.97, 0.94, 0.86), (18, 18, 18), 0.007)
    plain_cell = material("Plain paper squares", (0.97, 0.94, 0.86), (16, 16, 16), 0.004)
    corner_cell = material("Red pencil corner square", (0.69, 0.19, 0.09), (16, 16, 16), 0.004)
    north = material("Red north arrow", (0.69, 0.19, 0.09), (13, 13, 13), 0.004)
    other = material("Blue compass arrows", (0.055, 0.22, 0.38), (13, 13, 13), 0.004)
    wood = material("Oiled maple game piece", (0.57, 0.28, 0.10), (2, 9, 12), 0.012)
    center = d["grid_center"]
    step = d["cell_width"]
    width, length, base = d["paper_board"]
    if d["cell_count"] * step >= min(width, length) or d["cell_count"] % 2 == 0:
        raise ValueError("A centred odd grid must fit on the paper")
    # Only the grid rotates. Its corners sweep a circle, which must stay clear of the separate compass card.
    clearance = d["rose_center"][0] - d["rose_card"][0] / 2 - center[0] - hypot(width, length) / 2
    if clearance <= 0:
        raise ValueError("The turning grid sheet would hit the fixed rose")
    print(f"Turning clearance verified: {clearance:.2f} cm between the sheet corner and the rose card")
    box("Squared paper board", (*center, base / 2), d["paper_board"], paper, 0)
    board, coords = _grid(center, d["cell_count"], step, base, (plain_cell, corner_cell))
    _rose(d["rose_center"], d["rose_card"], d["rose_arrow"], paper, north, other)
    _labels(center, d["cell_count"], step, d["paper_board"], d["label_size"], other)
    _walk(board, coords, d["turns"], d["landings"], d["route"], step)

    # Dark pencil edges separate the cells throughout the opening view.
    grid_width = d["cell_count"] * step
    for index in range(d["cell_count"] + 1):
        offset = index * step - grid_width / 2
        box("Column rule", (center[0] + offset, center[1], base + 0.003), (0.055, grid_width, 0.006), other, 0)
        box("Row rule", (center[0], center[1] + offset, base + 0.003), (grid_width, 0.055, 0.006), other, 0)

    # In the opening view, position a small counter at the start square.
    x, y = center
    radius, height = d["pawn_radius"], d["pawn_height"]
    bpy.ops.mesh.primitive_cone_add(
        vertices=64, radius1=radius, radius2=radius * 0.61, depth=height, location=(x, y, base + 0.004 + height / 2)
    )
    pawn = bpy.context.object
    pawn.name = "Beech counter"
    pawn.data.materials.append(wood)
    bevel = pawn.modifiers.new("Smooth counter edges", "BEVEL")
    bevel.width = 0.12
    bevel.segments = 4
    bpy.context.view_layer.update()
    test_face = board.data.polygons[coords.index((0, 0))]
    cell_points = [board.matrix_world @ board.data.vertices[index].co for index in test_face.vertices]
    cell_width = max(point.x for point in cell_points) - min(point.x for point in cell_points)
    pads = [pawn.matrix_world @ vertex.co for vertex in pawn.data.vertices]
    diameter = max(point.x for point in pads) - min(point.x for point in pads)
    if diameter >= cell_width or not isclose(min(point.z for point in pads), base + 0.004, abs_tol=0.00001):
        raise ValueError("The game piece must fit inside the cell and rest on the paper")
    print(f"Compass counter fit verified: {diameter:g} cm across inside a {cell_width:g} cm inked cell")
    picnic_table(0, 18)
