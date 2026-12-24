"""Arrange soap, solid wax and chalk under the edge of a coin.

Purpose: Show how a single coin moves across a short, repeatable part of each flat face at the same tilt.
Scope: Read centimetres and the prescribed illustration tilt from the local geometry input. The scene uses rounded
    sample blocks and checks the coin's actual mesh contact rather than depicting assumed scratch depths.
Usage: Run make model hardness-test for geometry or make render hardness-test to produce the cover and lab images.
Outputs: Three measured tabletop samples, the coin lying ready in front of them, a cutting board and studio lighting.
Failure: Report an error if a block overhangs its board, the scratch lane enters its bevel, or the tilted coin misses
    the sample face at the end of the lane.
Used by: The local Blender studio that builds the hardness-test model and its realistic openings.
"""

from math import radians

import bpy
from studio import box, dimensions, light, material


def assemble() -> None:
    """Check scratch lengths and contact, then light the whole test arrangement."""
    d = dimensions()
    _, board_y, board_height = d["board"]
    board = material("Birch board", (0.60, 0.40, 0.22), (2, 29, 10), 0.016)
    support = box("Board", (0, 0, board_height / 2), d["board"], board, 0.25)
    stroke = d["stroke"]
    soap_top = 0.0
    for name, x, color, roughness in zip(
        ("soap", "wax", "chalk"),
        d["centres"],
        ((0.12, 0.55, 0.44), (0.92, 0.52, 0.14), (0.88, 0.89, 0.90)),
        (0.48, 0.41, 0.82),
        strict=True,
    ):
        length, width, height = d[name]
        bevel = 0.27 if name == "soap" else 0.09
        sample = material(name.title(), color, (15, 17, 18), 0.014, roughness)
        obj = box(name.title(), (x, d["sample_row"], board_height + height / 2), d[name], sample, bevel)
        half_length = obj.dimensions.x / 2
        clearance = half_length - stroke / 2 - bevel
        if (
            clearance < d["minimum_end_clearance"]
            or abs(x) + half_length >= support.dimensions.x / 2
            or d["sample_row"] + width / 2 >= board_y / 2
        ):
            raise ValueError(f"{name}: stroke or sample exceeds its support")
        print(
            f"{name.title()}: {stroke:g} cm stroke, {clearance:.2f} cm to nearest bevel; face {length:g} × {width:g} cm"
        )
        if name == "soap":
            soap_top = obj.location.z + obj.dimensions.z / 2

    coin_surface = material("Brass coin", (0.53, 0.26, 0.052), (32, 32, 32), 0.006, 0.32)
    coin_surface.node_tree.nodes.get("Principled BSDF").inputs["Metallic"].default_value = 0.62
    # Position the rim using its transformed mesh. The contact point sits at the end of the soap lane.
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=96, radius=d["coin_radius"], depth=d["coin_thickness"], rotation=(radians(d["coin_tilt"]), 0, 0)
    )
    coin = bpy.context.object
    coin.name = "Coin rim"
    coin.data.materials.append(coin_surface)
    bpy.context.view_layer.update()
    rim = min((coin.matrix_world @ vertex.co for vertex in coin.data.vertices), key=lambda point: point.z)
    coin.location = (d["centres"][0] + stroke / 2 - rim.x, d["sample_row"] - rim.y, soap_top - rim.z)
    bpy.context.view_layer.update()
    contact = min((coin.matrix_world @ vertex.co for vertex in coin.data.vertices), key=lambda point: point.z)
    if abs(contact.z - soap_top) > 0.001 or abs(contact.x - d["centres"][0] - stroke / 2) > 0.001:
        raise ValueError(f"Coin misses the end of the scratch lane: {tuple(contact)}")
    print(f"Coin rim touches the soap at the lane end, {contact.z:.2f} cm above the table")
    # Nothing holds the coin in the opening, so it lies flat in front of the samples.
    rest_x, rest_y = d["coin_rest"]
    row_front = d["sample_row"] - max(d[name][1] for name in ("soap", "wax", "chalk")) / 2
    if rest_y + d["coin_radius"] >= row_front or rest_y - d["coin_radius"] <= -board_y / 2:
        raise ValueError("The resting coin meets a sample or overhangs the board")
    coin.rotation_euler = (0, 0, 0)
    coin.location = (rest_x, rest_y, board_height + d["coin_thickness"] / 2)
    table = material("Deep blue worktop", (0.065, 0.13, 0.23), (20, 21, 22), 0.009)
    box("Table", (0, 0, -0.5), (65, 50, 1), table, 0.08)
    light((-12, -9, 20), (0, 0, 0), 4700, 14)
    light((10, 5, 15), (0, 0, 0), 2700, 9)
