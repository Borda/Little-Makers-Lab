"""Stage the small glass in the tub before the oil goes in.

Purpose: Check both liquid levels, their volumes, the clearances and the footprint on the tray.
Scope: The render shows the water layer only, so it keeps the result secret. Model parts in centimetres.
Usage: Run make model glass-in-oil or make render glass-in-oil.
Outputs: Draw the nested vessels and report the volume of each layer inside and around the glass.
Failure: Raise ValueError if either vessel or either liquid level fails to fit.
Used by: Standalone, chapter and book builds through the shared studio.
"""

from math import cos, pi, sin, tau

import bpy
from geometry import mesh_object, smooth_cylinder
from liquids import clear_wall, liquid
from studio import box, dimensions, light, material


def assemble() -> None:
    """Place the cup on the tub's floor and fill both to the water mark."""
    d = dimensions()
    width, length, height, wall, floor = (d[f"outer_{axis}"] for axis in ("width", "length", "height", "wall", "base"))
    radius, cup_height, cup_wall, cup_floor = (d[f"inner_{axis}"] for axis in ("radius", "height", "wall", "base"))
    water_mark, oil_mark = d["water_height"], d["oil_height"]
    level = water_mark - floor
    tray_x, tray_y = d["tray_width"], d["tray_length"]
    if not (
        cup_floor < level < oil_mark - floor < min(cup_height, height - floor)
        and 2 * radius < min(width, length) - 2 * wall
        and width < tray_x
        and length < tray_y
    ):
        raise ValueError("Both layers must stay below the rims, within the spill tray.")

    tray = material("Spill tray", (0.05, 0.42, 0.39), (18, 18, 18), 0.003)
    bench = material("Blue tabletop", (0.065, 0.135, 0.18), (13, 14, 14), 0.008)
    paper = material("Striped paper", (0.93, 0.93, 0.90), (15, 15, 15), 0.003)
    tape = material("Yellow tape", (0.95, 0.66, 0.05), (15, 15, 15), 0.002)
    ink = material("Dark stripes", (0.035, 0.065, 0.082), (10, 10, 10), 0.001)
    glass = bpy.data.materials.new("Clear glass")
    glass.use_nodes = True
    clear_wall(glass)
    water = bpy.data.materials.new("Plain water")
    water.use_nodes = True
    liquid(water, (0.50, 0.80, 0.95), ripple=0)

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

    # A ground rim and a thick foot look darker than the clear wall, so the glass stands out from the paper.
    edge = material("Glass edge", (0.10, 0.24, 0.32), (0.10, 0.24, 0.32), 0)
    for ring_z in (base + cup_height, base + 0.06):
        bpy.ops.mesh.primitive_torus_add(
            major_radius=radius - cup_wall / 2, minor_radius=0.07, major_segments=sides, location=(0, 0, ring_z)
        )
        bpy.context.object.name = "Glass edge"
        bpy.context.object.data.materials.append(edge)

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
    sheet, tall, spacing = d["paper_width"], d["paper_height"], d["stripe_spacing"]
    back, front = length / 2 + 0.03, -length / 2 - 0.02
    box("Striped paper", (0, back, tray_base + tall / 2), (sheet, 0.03, tall), paper, 0)
    for index in range(1, round(sheet / spacing)):
        at = index * spacing - sheet / 2
        box("Drawn stripe", (at, back - 0.02, tray_base + tall / 2), (0.5, 0.01, tall), ink, 0)
    strip, rise = d["tape_width"], d["tape_height"]
    left = -width / 2 + 0.1 + strip / 2
    box("Tape strip", (left, front, tray_base + rise / 2), (strip, 0.02, rise), tape, 0)
    for mark in (water_mark, oil_mark):
        box("Level mark", (left, front - 0.015, tray_base + mark), (0.8 * strip, 0.01, 0.12), ink, 0)
    light((-8, -12, 17), (0, 0, 3), 1900, 14)
    light((9, 3, 16), (0, 0, 2), 1100, 14)
    ring = (width - 2 * wall) * (length - 2 * wall) - pi * radius**2
    bore = pi * (radius - cup_wall) ** 2
    layer = oil_mark - water_mark
    print(
        f"Water to {water_mark:g} cm: {ring * level:.0f} ml around the glass, {bore * (level - cup_floor):.0f} ml inside."
    )
    print(f"Oil to {oil_mark:g} cm: {ring * layer:.0f} ml around the glass, {bore * layer:.0f} ml inside.")
    print(f"The rim stands {floor + cup_height - oil_mark:.1f} cm above the oil.")
    print(f"The gap between glass and tub is {width / 2 - wall - radius:.1f} cm at the sides.")
