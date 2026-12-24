"""Lay a soft toy with its ear on a wooden table beside a board and a folded towel.

Purpose: Check that the toy shows the listening pose and that the scratching place is within reach.
Scope: Dimensions are in centimetres. Sound, the force of the scratch and the comfort of the ear need a real trial.
Usage: Run make model table-listening or make render table-listening from the repository root.
Outputs: Populate the shared studio with the table, the toy, the board and the towel.
Failure: Raise ValueError if the toy floats or sinks, the place is out of reach or a part does not fit.
Used by: The shared Blender studio and the illustrated opening for this lab.
"""

import bpy
from studio import box, dimensions, light, material


def _soft_part(name: str, location: tuple, size: tuple, finish: bpy.types.Material) -> None:
    """Add one ellipsoid of a plush toy."""
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=location, segments=32, ring_count=16)
    part = bpy.context.object
    part.name = name
    part.scale = size
    part.data.materials.append(finish)
    for face in part.data.polygons:
        face.use_smooth = True


def _lying_toy(length: float, half: float) -> dict[str, float]:
    """Lay the toy on its side with the crown to the left and return the lowest point of each part."""
    fur = material("Brown toy fabric", (0.42, 0.2, 0.08), (30, 30, 30), 0.05)
    pale = material("Tan toy fabric", (0.78, 0.6, 0.38), (30, 30, 30), 0.05)
    dark = material("Stitched details", (0.03, 0.02, 0.02), (22, 22, 22), 0.008)
    # Each part is given for a sitting toy as sideways, forward and up, then turned on its side.
    parts: list[tuple[str, tuple, tuple, bpy.types.Material]] = [
        ("Teddy body", (0, 0, 4.6), (4.4, 3.6, 4.6), fur),
        ("Tummy", (0, -2.4, 4.6), (2.7, 1.6, 3), pale),
        ("Teddy head", (0, -0.6, 11.4), (4.2, 3.4, 3.4), fur),
        ("Muzzle", (0, -3.6, 10.8), (1.9, 1.3, 1.2), pale),
        ("Nose", (0, -4.8, 11.3), (0.6, 0.4, 0.4), dark),
    ]
    for side in (-1, 1):
        parts += [
            ("Ear", (side * 2.9, -0.4, 14.5), (1.5, 1, 1.5), fur),
            ("Eye", (side * 1.45, -3.6, 12.5), (0.36, 0.3, 0.42), dark),
            ("Arm", (side * 2.8, -2.6, 6), (1.6, 1.8, 2.5), fur),
            ("Foot", (side * 2.7, -4.2, 1.6), (1.7, 2.6, 1.6), fur),
        ]
    lowest: dict[str, float] = {}
    for name, (across, forward, up), (wide, deep, tall), finish in parts:
        height = half + across
        _soft_part(name, (length / 2 - up, forward, height), (tall, deep, wide), finish)
        lowest[name] = min(lowest.get(name, height), height - wide)
    return lowest


def assemble() -> None:
    """Check the contacts, the reach and the spare parts, then set the table."""
    d = dimensions()
    length, depth, thickness = d["table_length"], d["table_depth"], d["table_thickness"]
    toy = d["toy_length"]
    if not d["toy_length"] < d["ear_to_scratch"] <= d["child_reach"] < min(length, depth):
        raise ValueError("The scratching place must lie on the table within the reach of the child")

    lowest = _lying_toy(toy, 4.4)
    if min(lowest.values()) < -0.01 or max(lowest["Ear"], lowest["Teddy body"]) > 0.01:
        raise ValueError("The ear and the body of the toy must both rest on the table")

    towel_width, towel_depth = d["towel"]
    board_width, board_depth, board_height = d["board"]
    towel_x, board_x = 23, -24
    if min(d["towel"]) < 2 * d["ear_width"] or towel_depth < board_depth:
        raise ValueError("The folded towel must hold the whole ear and carry the board")
    if board_x + board_width / 2 >= -toy / 2 - 1 or towel_x - towel_width / 2 <= toy / 2 + 1:
        raise ValueError("The board or the towel touches the toy")

    wood = material("Light beech tabletop", (0.8, 0.6, 0.38), (0.2, 9, 6), 0.006, finish="wood")
    box("Table", (0, 6, -thickness / 2), (length, depth, thickness), wood, 0.3)
    dark_wood = material("Oiled walnut board", (0.42, 0.22, 0.1), (0.3, 8, 6), 0.006, finish="wood")
    box("Wooden board", (board_x, 0, board_height / 2), (board_width, board_depth, board_height), dark_wood, 0.4)
    terry = material("Teal towel fabric", (0.05, 0.45, 0.42), (14, 14, 14), 0.05)
    layer = d["towel_layer"]
    for k in range(d["towel_layers"]):
        size = (towel_width - 0.4 * k, towel_depth - 0.4 * k, layer)
        box("Folded towel", (towel_x, 0, (k + 0.5) * layer), size, terry, 0.75)
    light((-35, -45, 60), (0, 0, 3), 42000, 36)
    light((40, 10, 50), (0, 0, 3), 15000, 30)
    print(
        f"Toy ear and body touch the table, scratch {d['ear_to_scratch']} cm from the ear within {d['child_reach']} cm"
    )
