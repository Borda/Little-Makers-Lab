"""Model the backpack and its counterweight as a tabletop lever.

Purpose: Check the lever contact and the full set of load positions before illustrating the comparison.
Scope: A round pencil supports a level ruler. Two shallow cartons sit at equal distances on opposite sides.
    The foreground image shows one test load and its fixed counterweight, without simulating motion.
Usage: Run make model pack-balance or make render pack-balance at the repository root.
Outputs: Populate the shared studio with the measured lever, boxes, blocks and work surface.
Failure: Invalid placement, unequal lever supports or any block intersecting carton walls stops generation.
Used by: The local Blender model workflow and the illustrated opening for the pack-balance lab.
"""

from math import isclose, pi

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _carton(x: float, z: float, size: list[float], wall: float, finish: bpy.types.Material) -> None:
    """Build an opening, folded edges and a floor for the miniature pack."""
    length, width, height = size
    box("Carton floor", (x, 0, z + wall / 2), (length, width, wall), finish, 0.02)
    for side in (-1, 1):
        box(
            "Carton long wall",
            (x, side * (width - wall) / 2, z + height / 2),
            (length, wall, height),
            finish,
            0.02,
        )
        box(
            "Carton end",
            (x + side * (length - wall) / 2, 0, z + height / 2),
            (wall, width - 2 * wall, height),
            finish,
            0.02,
        )


def assemble() -> None:
    """Check all measured load locations and show the middle position."""
    d = dimensions()
    length, width, thickness = d["lever"]
    radius, pencil_length = d["pivot_radius"], d["pivot_length"]
    pack_length, pack_width, pack_height = d["pack"]
    wall, side = d["wall"], d["load_size"]
    positions = d["load_positions"]
    underside = 2 * radius
    deck = underside + thickness
    if not 0 < width < pencil_length or not pack_length < length / 2:
        raise ValueError("The ruler needs solid pivot support and room for both cartons")
    if min(pack_width - 2 * wall, pack_height - wall) <= side:
        raise ValueError("The load must fit inside the carton")
    if positions != sorted(set(positions)) or any(
        not wall + side / 2 < p < pack_length - wall - side / 2 for p in [*positions, abs(d["counterweight_position"])]
    ):
        raise ValueError("A load position intersects a carton end wall")

    bamboo = material("Bamboo ruler", (0.66, 0.36, 0.12), (0.2, 25, 30), 0.018)
    graphite = material("Dark tick marks", (0.08, 0.05, 0.025), (25, 25, 25), 0.002)
    pencil = material("Painted round pencil", (0.81, 0.53, 0.04), (12, 0.4, 9), 0.005)
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=64, radius=radius, depth=pencil_length, location=(0, 0, radius), rotation=(pi / 2, 0, 0)
    )
    pivot = bpy.context.object
    pivot.name = "Pencil across the ruler"
    pivot.data.materials.append(pencil)
    ruler = box("30 cm ruler", (0, 0, underside + thickness / 2), (length, width, thickness), bamboo, 0.045)
    bpy.context.view_layer.update()
    top = max((pivot.matrix_world @ Vector(corner)).z for corner in pivot.bound_box)
    bottom = min((ruler.matrix_world @ Vector(corner)).z for corner in ruler.bound_box)
    if not isclose(top, bottom, abs_tol=0.00001):
        raise ValueError("The ruler does not rest on the pivot")

    blue = material("Blue carton", (0.04, 0.26, 0.49), (10, 10, 10), 0.018)
    cream = material("Unpainted carton", (0.62, 0.39, 0.19), (10, 10, 10), 0.014)
    orange = material("Light foam block", (0.92, 0.24, 0.035), (12, 12, 12), 0.014)
    for x, finish in [(-pack_length / 2, cream), (pack_length / 2, blue)]:
        _carton(x, deck, d["pack"], wall, finish)
    for x in (-14, -13, -12, 12, 13, 14):
        box("Ruler tick", (x, -1.32, deck + 0.006), (0.05, 0.52, 0.012), graphite, 0.001)
    for p in positions:
        box("Load position tick", (p, -1.55, deck + wall + 0.006), (0.05, 0.47, 0.012), graphite, 0.001)
    x = positions[len(positions) // 2]
    base = deck + wall
    for index in range(2):
        box(
            "Counterweight block",
            (d["counterweight_position"], 0, base + (index + 0.5) * side),
            (side, side, side),
            orange,
            0.08,
        )
    box("Backpack load", (x, 0, base + side / 2), (side, side, side), orange, 0.08)

    worktop = material("Pale clay worktop", (0.71, 0.62, 0.47), (15, 15, 10), 0.007)
    box("Worktop", (0, 0, -0.75), (120, 110, 1.5), worktop, 0.12)
    light((-20, -13, 31), (0, 0, 2), 9600, 22)
    light((19, 12, 28), (0, 0, 2), 4900, 22)
    print(f"Load centres {positions} cm, opposite centre {d['counterweight_position']:g} cm, pivot contact {top:g} cm")
