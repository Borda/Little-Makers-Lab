"""Check the staged bead-chain drop and render the initial configuration.

Purpose: Fit the storage tub, starting tail and catch tray at both test heights.
Scope: Dimensions are centimetres. The layout represents the initial packing
and an adult-held tail immediately before release. It does not simulate chain
motion, establish fountain height or model contact forces.
Usage: Run make model chain-over-rim or make render chain-over-rim from the repository root.
Outputs: Add the table, tub, chain, stepped catch setup, paper scale and studio lights.
Failure: Raise ValueError when the chain or tub does not fit, the tail meets
the table edge or the highest tray reaches the suspended end.
Used by: The shared Blender studio for this lab's geometry check and rendered cover.
"""

from itertools import pairwise

import bpy
from studio import box, dimensions, light, material


def assemble() -> None:
    """Check both catch positions and depict the raised tray before release."""
    d = dimensions()
    top = d["table_top"]
    length, width, height = d["dish"]
    wall = d["wall"]
    rim = top + height
    edge = d["dish_edge"]
    tail = d["tail"]
    tray_x, tray_y, tray_h = d["tray"]
    stand = d["stand"]
    r = d["bead"] / 2
    pitch = d["pitch"]
    count = int((d["chain_length"] - tail) / pitch)
    columns = int((length - 4 * wall) / pitch)
    rows = int((width - 4 * wall) / pitch)
    layers = (count + columns * rows - 1) // (columns * rows)
    if pitch <= 2 * r or min(columns, rows) < 2 or layers * 2 * r >= height - wall:
        raise ValueError("The folded chain needs room between the tub walls and below the rim")
    if min(tray_x, tray_y) <= 16 or edge <= r or rim - tail <= stand + tray_h:
        raise ValueError("The raised tray and the table must clear the initial tail")
    for top_tray in (wall, stand + wall):
        print(f"Rim to tray floor: {rim - top_tray:g} cm; initial tail gap: {rim - top_tray - tail:g} cm")

    wood = material("Table wood", (0.53, 0.30, 0.13), (3, 10, 12), 0.01)
    blue = material("Blue plastic", (0.08, 0.36, 0.58), (8, 8, 8), 0.01)
    clear = material("Clear tub", (0.66, 0.92, 0.96), (12, 12, 12), 0, 0.13)
    shader = clear.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Transmission Weight"].default_value = 0.96
    steel = material("Steel beads", (0.46, 0.51, 0.56), (8, 8, 8), 0, 0.27)
    steel.node_tree.nodes.get("Principled BSDF").inputs["Metallic"].default_value = 0.82
    paper = material("Grid paper", (0.91, 0.91, 0.86), (7, 7, 7), 0)
    ink = material("Grid ink", (0.22, 0.44, 0.54), (8, 8, 8), 0)
    tape = material("Tape", (0.92, 0.61, 0.11), (8, 8, 8), 0)
    box("Tabletop", (-34, 0, top - 1), (68, 52, 2), wood, 0.13)
    for x in (-62, -5):
        for y in (-22, 22):
            box("Table leg", (x, y, (top - 2) / 2), (4, 4, top - 2), wood, 0.12)
    box("Low stool", (edge, 0, stand / 2), (19, 19, stand), wood, 0.18)
    for name, x, y, bottom, size_x, size_y, high, finish in (
        ("Clear tub", edge - length / 2, 0, top, length, width, height, clear),
        ("Catch tray", edge + 1, 0, stand, tray_x, tray_y, tray_h, blue),
    ):
        box(f"{name} floor", (x, y, bottom + wall / 2), (size_x, size_y, wall), finish, 0.01)
        for side in (-1, 1):
            box(
                f"{name} end",
                (x + side * (size_x - wall) / 2, y, bottom + high / 2),
                (wall, size_y, high),
                finish,
                0.01,
            )
            box(
                f"{name} side",
                (x, y + side * (size_y - wall) / 2, bottom + high / 2),
                (size_x, wall, high),
                finish,
                0.01,
            )

    for y in (-width / 2, width / 2):
        box("Anchor tape", (edge - length / 2, 1.1 * y, top + 0.015), (4, 4, 0.03), tape, 0)
    box("Grid card", (0, 9.5, top + 7), (21, 0.18, 14), paper, 0.02)
    for i in range(-9, 10):
        box("Grid upright", (i, 9.395, top + 7), (0.035, 0.015, 14), ink, 0)
    for i in range(-5, 8):
        box("Rim zero" if i == 0 else "Grid line", (0, 9.39, rim + i), (20, 0.02, 0.11 if i == 0 else 0.035), ink, 0)

    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=r)
    bead = bpy.context.object
    bead.data.materials.append(steel)
    positions = []
    for i in range(count):
        layer, within = divmod(i, columns * rows)
        row, column = divmod(within, columns)
        if row % 2:
            column = columns - 1 - column
        positions.append(
            (
                edge - length + 2 * wall + column * pitch,
                -width / 2 + 2 * wall + row * pitch,
                top + wall + r + layer * 2 * r,
            )
        )
    # Stage a continuous route from the top layer to a point just over the edge.
    route = [positions[-1], (edge - pitch, 0, rim + r), (edge + r, 0, rim + r), (edge + r, 0, rim + r - tail)]
    for start, stop in pairwise(route):
        steps = round(sum((b - a) ** 2 for a, b in zip(start, stop, strict=True)) ** 0.5 / pitch)
        for k in range(1, steps + 1):
            positions.append(tuple(a + (b - a) * k / steps for a, b in zip(start, stop, strict=True)))
    for location in positions:
        copy = bead.copy()
        copy.location = location
        bpy.context.collection.objects.link(copy)
    bpy.data.objects.remove(bead, do_unlink=True)

    floor = material("Linoleum", (0.56, 0.67, 0.62), (8, 8, 11), 0.01)
    box("Floor", (-15, 0, -0.5), (180, 160, 1), floor, 0)
    for position, power in [((-16, -32, 99), 11000), ((38, -7, 94), 8000)]:
        light(position, (0, 0, 61), power, 29)
