"""Stage the masked sticker and white torch.

Purpose: Check the flap's coverage and motion inside the shoebox.
Scope: Model representative sizes in centimetres and the open-top setup.
Usage: Run make model glow-in-dark or make render glow-in-dark.
Outputs: Draw the setup before exposure and report checked clearances.
Failure: Raise ValueError if the flap or light position would obstruct the trial.
Used by: Standalone, chapter and book builds through the shared studio.
"""

from math import hypot, pi

import bpy
from studio import box, dimensions, light, material


def assemble() -> None:
    """Check that the flap divides the sticker at its centre and can open."""
    d = dimensions()
    width, length, height, wall = (d[k] for k in ("width", "length", "height", "wall"))
    radius, sticker = d["sticker_radius"], d["sticker_thickness"]
    flap_w, flap_l, flap_t = (d[f"flap_{axis}"] for axis in ("width", "length", "thickness"))
    torch_z = d["torch_height"]
    if not (
        radius < flap_w
        and 2 * flap_w + 2 * wall < width
        and 2 * radius < flap_l < length - 2 * wall
        and hypot(flap_w, flap_t) + wall + sticker < torch_z
        and height < torch_z
    ):
        raise ValueError("The mask must cover only one complete half and lift below the torch.")

    kraft = material("Brown shoebox", (0.45, 0.28, 0.13), (19, 19, 19), 0.004)
    pale = material("Unlit sticker", (0.58, 0.72, 0.30), (8, 8, 8), 0.001)
    card = material("Opaque grey card", (0.15, 0.21, 0.23), (20, 20, 20), 0.003)
    tape = material("Yellow tape hinge", (0.72, 0.45, 0.09), (13, 13, 13), 0.001)
    desk = material("Dusty blue tabletop", (0.08, 0.20, 0.24), (10, 10, 10), 0.011)
    box("Table", (0, 0, -1), (64, 64, 2), desk, 0.03)
    box("Box floor", (0, 0, wall / 2), (width, length, wall), kraft, 0.08)
    for sign in (-1, 1):
        box("Side", (sign * (width - wall) / 2, 0, height / 2), (wall, length, height), kraft, 0.04)
        box("End", (0, sign * (length - wall) / 2, height / 2), (width - 2 * wall, wall, height), kraft, 0.04)

    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=radius, depth=sticker, location=(0, 0, wall + sticker / 2))
    disc = bpy.context.object
    disc.name = "Sticker"
    disc.data.materials.append(pale)
    box("Flap", (flap_w / 2, 0, wall + sticker + flap_t / 2), (flap_w, flap_l, flap_t), card, 0)
    box("Tape hinge", (flap_w, 0, wall + sticker + flap_t + 0.01), (0.65, flap_l, 0.022), tape, 0.02)

    # Show the torch resting along the open box edge before the test.
    torch_r, torch_l = d["torch_radius"], d["torch_length"]
    torch_x = -width / 2 + wall + torch_r
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=48, radius=torch_r, depth=torch_l, location=(torch_x, -length / 2 + torch_l / 2 + wall, wall + torch_r)
    )
    torch = bpy.context.object
    torch.name = "White LED torch"
    torch.rotation_euler.x = pi / 2
    torch.data.materials.append(card)
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=48, radius=torch_r * 0.85, depth=0.07, location=(torch_x, -length / 2 + torch_l + wall, wall + torch_r)
    )
    face = bpy.context.object
    face.name = "Torch lens"
    face.rotation_euler.x = pi / 2
    face.data.materials.append(tape)
    light((-8, -8, 23), (0, 0, 0), 1150, 12)
    light((10, 9, 20), (0, 0, 0), 650, 16)
    print(f"Mask covers one nominal half of the {2 * radius:g} cm sticker; trial light is {torch_z:g} cm above it.")
