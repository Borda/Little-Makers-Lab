"""Construct three labelled cubes and check exhaustive counts for a tabletop game.

Purpose: Ensure each die has six separate, readable number patches and confirm the comparison used by the printed guide.
Scope: Place ideal cubes and tape in centimetres. The rendered example depicts dice or toy cubes with paper labels.
    The count treats faces as equally likely and does not model rolling or predict the bias in an actual labelled cube.
Usage: Run make model dice-without-champion or make render dice-without-champion from the repository root.
Outputs: Add three six-faced objects to the studio and log the winner counts for all three combinations.
Failure: Raise an error on overlapping or missing patches or an unexpected tally.
Used by: The shared tabletop studio for the guide and the illustrated opening.
"""

from itertools import product

import bpy
from geometry import check_length, mesh_extent
from mathutils import Euler, Vector
from studio import box, dimensions, light, material


def assemble() -> None:
    """Check all face labels and render them on three tabletop cubes."""
    data = dimensions()
    side, label, tape = data["side"], data["label_side"], data["tape_thickness"]
    marks = data["faces"]
    normals = ((0, 0, 1), (0, 0, -1), (0, -1, 0), (0, 1, 0), (1, 0, 0), (-1, 0, 0))
    paint = material("Wooden block", (0.59, 0.37, 0.19), (0.2, 6, 6), 0.025)
    ink = material("Black pen", (0.018, 0.025, 0.044), (1, 1, 1), 0.001)
    if not 0 < label < side:
        raise ValueError(f"Tape patch {label} cm does not fit {side} cm face")
    for pos, (letter, colour) in enumerate(
        zip(marks, ((0.36, 0.66, 0.95), (1, 0.7, 0.16), (0.42, 0.76, 0.3)), strict=True)
    ):
        centre = Vector(((pos - 1) * (side + 1.15), 0, side / 2))
        block = box(f"Die {letter}", centre, (side,) * 3, paint, 0.05)
        patch = material(f"Patch {letter}", colour, (5, 5, 5), 0.004)
        for axis in range(3):
            lower, upper = mesh_extent(block, axis)
            check_length("Die edge", upper - lower, 3)
        for direction, face in zip(normals, marks[letter], strict=True):
            normal = Vector(direction)
            rotation = normal.to_track_quat("Z", "Y").to_euler() if direction != normals[0] else Euler((0, 0, 0))
            tile = box("Paper tape label", centre + normal * (side + tape) / 2, (label, label, tape), patch, 0)
            tile.rotation_euler = rotation
            text = bpy.data.curves.new(f"Face {letter}{face}", "FONT")
            text.body = f"{letter}{face}"
            text.align_x = "CENTER"
            text.align_y = "CENTER"
            text.size = label * 0.54
            text.materials.append(ink)
            caption = bpy.data.objects.new(text.name, text)
            bpy.context.collection.objects.link(caption)
            caption.location = centre + normal * (side / 2 + tape + 0.002)
            caption.rotation_euler = rotation
            bpy.context.view_layer.update()
            if max(caption.dimensions) >= label:
                raise ValueError(f"Mark {text.body} does not fit on the patch")
    for a, b in (("A", "B"), ("B", "C"), ("C", "A")):
        pairs = list(product(marks[a], marks[b]))
        wins = sum(left > right for left, right in pairs), sum(right > left for left, right in pairs)
        if wins != (20, 16):
            raise ValueError(f"Unexpected {a} versus {b} counts: {wins}")
        print(f"{a} versus {b}: {wins[0]} to {wins[1]}, no ties.")
    changed = [3 if face == 9 else face for face in marks["A"]]
    if sum(left > right for left, right in product(changed, marks["B"])) != 12:
        raise ValueError("Unexpected count after 9 changes to 3")
    worktop = material("Table surface", (0.58, 0.51, 0.43), (0.25, 4, 4), 0.008)
    box("Table surface", (0, 0, -0.5), (120, 120, 1), worktop, 0)
    light((-8, -9, 20), (0, 0, 0), 1600, 18)
    light((10, 7, 16), (0, 0, 0), 900, 12)
