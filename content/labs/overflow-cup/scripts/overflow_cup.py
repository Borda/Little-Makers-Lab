"""Build the brim-full bowl, overflow tray and sample stones for the displacement card.

Purpose: Check the size of the three sample stones against the plastic bowl and the capacity of the overflow tray.
Scope: Read centimetres from out/geometry.json and show sample stones around the apparatus. Water is static geometry.
Usage: Run make model overflow-cup or make render overflow-cup from the project root.
Outputs: Add the bowl, graduated cup, tray and stones to the studio and print the available clearance and capacity.
Failure: Raise ValueError when a stone does not fit submerged or the measuring cup or tray lacks space for the overflow.
Used by: The shared Blender studio for geometry checks and illustrated editions of the overflow measure.
"""

from math import pi

import bpy
from basin import molded_basin
from liquids import clear_wall, liquid
from studio import box, dimensions, light, material


def _vessel(name, x, r, h, z, wall, floor, finish):
    """Make an open plastic vessel from an outer cylinder and a recessed opening."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=r, depth=h, location=(x, 0, z + h / 2))
    vessel = bpy.context.object
    vessel.name = name
    vessel.data.materials.append(finish)
    bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=r - wall, depth=h, location=(x, 0, z + h / 2 + floor))
    cutter = bpy.context.object
    pocket = vessel.modifiers.new("Interior", "BOOLEAN")
    pocket.object = cutter
    bpy.context.view_layer.objects.active = vessel
    bpy.ops.object.modifier_apply(modifier=pocket.name)
    bpy.data.objects.remove(cutter, do_unlink=True)
    bevel = vessel.modifiers.new("Rounded molded edges", "BEVEL")
    bevel.width = wall * 0.4
    bevel.segments = 4
    for face in vessel.data.polygons:
        face.use_smooth = abs(face.normal.z) < 0.01
    return vessel


def assemble() -> None:
    """Check fit and display the dry tray with the bowl filled to its rim."""
    d = dimensions()
    length, width, rim = d["tray"]
    wall, floor = d["wall"], d["bowl_floor"]
    bowl_r, bowl_h = d["bowl_diameter"] / 2, d["bowl_height"]
    cup_r, cup_h = d["cup_diameter"] / 2, d["cup_height"]
    stones = d["stones"]
    tray_x, bowl_x, cup_x = -1.5, -4.5, 16
    volumes = [pi * a * b * c / 6 for a, b, c in stones]
    water_clearance = bowl_h - floor - max(c for _, _, c in stones)
    horizontal_gap = bowl_r - wall - max(a for a, _, _ in stones) / 2
    corner = 1.2
    tray_area = (length - 2 * wall) * (width - 2 * wall) - (4 - pi) * corner**2
    tray_capacity = (tray_area - pi * bowl_r**2) * (rim - wall)
    cup_capacity = pi * (cup_r - 0.15) ** 2 * (cup_h - 0.25)
    if min(water_clearance, horizontal_gap, width / 2 - wall - bowl_r) <= 0:
        raise ValueError("The stones must fit underwater and the bowl must sit inside the tray")
    if abs(bowl_x - tray_x) + bowl_r >= length / 2 - wall or min(cup_capacity, tray_capacity) < max(volumes):
        raise ValueError("Keep the bowl in the tray and leave room for the largest overflow")
    if cup_capacity < sum(volumes[:2]):
        raise ValueError("The cup must also fit the first two samples together")

    teal = material("Molded teal plastic", (0.057, 0.35, 0.33), (1, 1, 1), 0, 0.18)
    ivory = material("Cream molded plastic", (0.91, 0.87, 0.69), (1, 1, 1), 0, 0.19)
    measure = material("Clear measuring cup", (0.85, 0.95, 1), (1, 1, 1), 0)
    clear_wall(measure)
    water = material("Clear water", (0.19, 0.61, 0.78), (1, 1, 1), 0)
    liquid(water)
    tray = molded_basin(length - 2 * wall, width - 2 * wall, wall, wall / 2, rim - wall, corner, teal)
    tray.location.x = tray_x

    bowl = _vessel("Brim-full plastic bowl", bowl_x, bowl_r, bowl_h, wall, wall, floor, ivory)
    if abs(max(v.co.z for v in bowl.data.vertices) - bowl_h / 2) > 0.001:
        raise ValueError("The rim mesh must meet the specified bowl height")
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=96,
        radius=bowl_r - wall - 0.002,
        depth=bowl_h - floor - 0.002,
        location=(bowl_x, 0, wall + (bowl_h + floor + 0.002) / 2),
    )
    bpy.context.object.name = "Water to the brim"
    bpy.context.object.data.materials.append(water)
    _vessel("Plastic measuring cup", cup_x, cup_r, cup_h, 0, 0.15, 0.25, measure)
    ink = material("Cup scale", (0.18, 0.12, 0.08), (1, 1, 1), 0)
    for volume in range(5, 85, 5):
        height = 0.25 + volume / (pi * (cup_r - 0.15) ** 2)
        box("Five millilitre mark", (cup_x, -cup_r, height), (0.8 if volume % 10 == 0 else 0.42, 0.06, 0.045), ink, 0)

    finishes = [(0.56, 0.35, 0.21), (0.52, 0.57, 0.43), (0.41, 0.32, 0.26)]
    for (a, b, c), (x, y), colour in zip(stones, [(4.5, 4.5), (8.5, 0.5), (4.8, -4.7)], finishes):
        stone = material("Smooth stone", colour, (5, 5, 5), 0.10)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, location=(x, y, wall + c / 2))
        sample = bpy.context.object
        sample.name = "Sample stone"
        sample.dimensions = (a, b, c)
        sample.data.materials.append(stone)
        for face in sample.data.polygons:
            face.use_smooth = True

    surface = material("Matte sand tabletop", (0.76, 0.62, 0.46), (5, 5, 5), 0.008)
    box("Table", (0, 0, -0.5), (300, 300, 1), surface, 0)
    light((-20, -35, 43), (0, 0, 2), 12800, 27)
    light((26, 12, 34), (0, 0, 2), 6800, 20)
    print(
        f"Stone volumes {[round(v, 1) for v in volumes]} ml; top clearance {water_clearance:.1f} cm; "
        f"catch capacity {tray_capacity:.0f} ml; cup capacity {cup_capacity:.0f} ml."
    )
