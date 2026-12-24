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


def _torch(d: dict, x: float, floor: float) -> None:
    """Rest the switched-off torch on the box floor beside the sticker."""
    radius, grip, length = d["torch_radius"], d["torch_grip_radius"], d["torch_length"]
    if length > d["length"] - 2 * d["wall"] or x + radius > -d["sticker_radius"]:
        raise ValueError("The resting torch must fit beside the sticker.")
    yellow = material("Yellow plastic grip", (0.90, 0.50, 0.06), (9, 15, 19), 0.004)
    teal = material("Teal plastic head", (0.05, 0.42, 0.38), (9, 15, 19), 0.004)
    lens = material("Frosted plastic lens", (0.80, 0.86, 0.87), (21, 21, 23), 0.002, 0.27)
    front = length / 2
    for name, start, end, size, finish in (
        ("Torch grip", -front, front - 2.6, grip, yellow),
        ("Torch head", front - 2.6, front - 0.14, radius, teal),
        ("Torch lens", front - 0.14, front, radius * 0.94, lens),
    ):
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=96,
            radius=size,
            depth=end - start,
            location=(x, (start + end) / 2, floor + radius),
            rotation=(pi / 2, 0, 0),
        )
        part = bpy.context.object
        part.name = name
        part.data.materials.append(finish)
        for polygon in part.data.polygons:
            polygon.use_smooth = len(polygon.vertices) == 4
    red = material("Red plastic switch", (0.72, 0.06, 0.04), (9, 15, 19), 0.002)
    box("Torch switch", (x, front - 5, floor + radius + grip), (0.6, 1.2, 0.26), red, 0.10)


def assemble() -> None:
    """Check that the flap divides the sticker at its centre and can open."""
    d = dimensions()
    width, length, height, wall = (d[k] for k in ("width", "length", "height", "wall"))
    radius, sticker = d["sticker_radius"], d["sticker_thickness"]
    flap_w, flap_l, flap_t = (d[f"flap_{axis}"] for axis in ("width", "length", "thickness"))
    torch_z = d["torch_height"]
    if not (
        radius < flap_w
        and 4 * flap_w + 2 * wall < width
        and 2 * radius < flap_l < length - 2 * wall
        and hypot(flap_w, flap_t) + wall + sticker < torch_z
        and height < torch_z
    ):
        raise ValueError("The mask must cover only one complete half and lift below the torch.")

    kraft = material("Thin cereal-box cardboard", (0.62, 0.40, 0.20), (19, 19, 19), 0.004)
    pale = material("Unlit sticker", (0.72, 0.83, 0.42), (8, 8, 8), 0.001)
    card = material("Opaque grey card", (0.10, 0.20, 0.28), (20, 20, 20), 0.003)
    tape = material("Yellow tape hinge", (0.93, 0.68, 0.08), (13, 13, 13), 0.001)
    desk = material("Pale tabletop", (0.62, 0.74, 0.78), (10, 10, 10), 0.004)
    box("Table", (0, 0, -1), (90, 90, 2), desk, 0.03)
    box("Box floor", (0, 0, wall / 2), (width, length, wall), kraft, 0.08)
    for sign in (-1, 1):
        box("Side", (sign * (width - wall) / 2, 0, height / 2), (wall, length, height), kraft, 0.04)
        box("End", (0, sign * (length - wall) / 2, height / 2), (width - 2 * wall, wall, height), kraft, 0.04)

    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=radius, depth=sticker, location=(0, 0, wall + sticker / 2))
    disc = bpy.context.object
    disc.name = "Sticker"
    disc.data.materials.append(pale)
    box("Flap", (flap_w / 2, 0, wall + sticker + flap_t / 2), (flap_w, flap_l, flap_t), card, 0)
    box("Tape hinge", (flap_w + 0.25, 0, wall + sticker + flap_t + 0.01), (1.5, flap_l, 0.022), tape, 0.01)
    _torch(d, -7.4, wall)
    light((-10, -14, 34), (0, 0, 0), 5200, 14)
    light((14, 12, 30), (0, 0, 0), 2600, 18)
    print(f"Mask covers one nominal half of the {2 * radius:g} cm sticker; trial light is {torch_z:g} cm above it.")
