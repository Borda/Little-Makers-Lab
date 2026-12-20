"""Stage the paired-immersion sample and striped background.

Purpose: Check the nominal liquid levels, clearances and contained footprint.
Scope: The rendered state is the water reference. Model parts in centimetres.
Usage: Run make model glass-in-oil or make render glass-in-oil.
Outputs: Draw the nested vessels and report the two liquid levels.
Failure: Raise ValueError if either vessel or either liquid level fails to fit.
Used by: Standalone, chapter and book builds through the shared studio.
"""

from math import cos, sin, tau

import bpy
from geometry import mesh_object, smooth_cylinder
from liquids import clear_wall, liquid
from studio import box, dimensions, light, material


def assemble() -> None:
    """Place the cup on the tub's floor and stage both contents at one level."""
    d = dimensions()
    width, length, height, wall, floor = (d[f"outer_{axis}"] for axis in ("width", "length", "height", "wall", "base"))
    radius, cup_height, cup_wall, cup_floor = (d[f"inner_{axis}"] for axis in ("radius", "height", "wall", "base"))
    level = d["fill_height"]
    tray_x, tray_y = d["tray_width"], d["tray_length"]
    if not (
        cup_floor < level < min(cup_height, height - floor)
        and 2 * radius < min(width, length) - 2 * wall
        and width < tray_x
        and length < tray_y
    ):
        raise ValueError("Both baths must share a height below their rims, within the spill tray.")

    tray = material("Spill tray", (0.25, 0.35, 0.43), (18, 18, 18), 0.003)
    bench = material("Blue tabletop", (0.065, 0.135, 0.18), (13, 14, 14), 0.008)
    paper = material("Striped card", (0.80, 0.80, 0.72), (15, 15, 15), 0.003)
    ink = material("Dark stripes", (0.035, 0.065, 0.082), (10, 10, 10), 0.001)
    glass = bpy.data.materials.new("Clear glass")
    glass.use_nodes = True
    clear_wall(glass)
    water = bpy.data.materials.new("Plain water")
    water.use_nodes = True
    liquid(water, (0.90, 0.97, 0.99), ripple=0)

    tray_base = 0.25
    box("Bench", (0, 0, -1), (64, 64, 2), bench, 0.04)
    box("Spill tray base", (0, 0, tray_base / 2), (tray_x, tray_y, tray_base), tray, 0.06)
    for sign in (-1, 1):
        box("Tray side", (sign * (tray_x - 0.2) / 2, 0, 0.33), (0.2, tray_y, 0.62), tray, 0.05)
        box("Tray end", (0, sign * (tray_y - 0.2) / 2, 0.33), (tray_x, 0.2, 0.62), tray, 0.05)
        box(
            "Clear tub side",
            (sign * (width - wall) / 2, 0, tray_base + height / 2),
            (wall, length, height),
            glass,
            0.015,
        )
        box(
            "Clear tub end",
            (0, sign * (length - wall) / 2, tray_base + height / 2),
            (width - 2 * wall, wall, height),
            glass,
            0.015,
        )
    box("Tub floor", (0, 0, tray_base + floor / 2), (width, length, floor), glass, 0)
    base = tray_base + floor
    rings = [
        (radius, base),
        (radius, base + cup_height),
        (radius - cup_wall, base + cup_height),
        (radius - cup_wall, base + cup_floor),
    ]
    sides = 80
    angles = [tau * index / sides for index in range(sides)]
    vertices = [(r * cos(a), r * sin(a), z) for r, z in rings for a in angles]
    faces = [tuple(reversed(range(sides))), tuple(range(3 * sides, 4 * sides))]
    for ring in range(3):
        for i in range(sides):
            a, b = ring * sides + i, ring * sides + (i + 1) % sides
            faces.append((a, b, b + sides, a + sides))
    cup = mesh_object("Borosilicate cup", vertices, faces, glass)
    for face in cup.data.polygons[2:]:
        face.use_smooth = face.index <= 81 or face.index >= 162

    # Cut the glass and its contents out of the bath to avoid overlapping optical media.
    bath = box(
        "Water around cup",
        (0, 0, base + level / 2),
        (width - 2 * wall - 0.01, length - 2 * wall - 0.01, level),
        water,
        0,
    )
    cutter = smooth_cylinder("Cutter", (0, 0, base + level / 2), radius + 0.003, level + 0.05, water, sides=sides)
    bpy.context.view_layer.objects.active = bath
    hole = bath.modifiers.new("Exclude the submerged cup", "BOOLEAN")
    hole.operation = "DIFFERENCE"
    hole.object = cutter
    bpy.ops.object.modifier_apply(modifier=hole.name)
    bpy.data.objects.remove(cutter, do_unlink=True)
    depth = level - cup_floor - 0.003
    smooth_cylinder(
        "Water inside cup", (0, 0, base + level - depth / 2), radius - cup_wall - 0.004, depth, water, sides=sides
    )
    box("Stripe card", (0, tray_y / 2 - 0.65, tray_base + 4.2), (12, 0.10, 8.4), paper, 0.04)
    box("Folded foot", (0, tray_y / 2 - 1.65, tray_base + 0.05), (12, 2, 0.10), paper, 0)
    for x in range(-5, 6, 2):
        box("Vertical stripe", (x, tray_y / 2 - 0.708, tray_base + 4.2), (0.55, 0.015, 8), ink, 0)
    light((-8, -12, 17), (0, 0, 3), 1100, 14)
    light((9, 3, 16), (0, 0, 2), 650, 14)
    print(f"Matched levels {level:g} cm; cup rim remains {cup_height - level:g} cm above the bath.")
