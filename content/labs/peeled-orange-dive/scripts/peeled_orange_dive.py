"""Model a whole and a peeled orange waiting on a towel beside a clear bowl of water.

Purpose: Check that the water is deep enough to tell a floating orange from a sunken one and that the bowl does not spill.
Scope: Blender revolves a tapered plastic bowl, fills it and rests both oranges on the towel, so the opening keeps the
    result hidden. The scene uses centimetres. Where each orange settles needs a physical trial.
Usage: Run make model peeled-orange-dive or make render peeled-orange-dive from the repository root.
Outputs: Populate the shared studio with the bowl, its water, two oranges, the towel and a table.
Failure: Shallow water, a spilling level, a tight bowl or parts that touch or leave the towel raise ValueError.
Used by: The local studio workflow for the peeled-orange-dive lab's illustrated opening.
"""

from math import atan2, cos, pi, sin, tau

import bpy
from geometry import check_length, mesh_object
from liquids import clear_wall, liquid
from studio import box, dimensions, light, material


def _revolve(name: str, rings: list, finish: bpy.types.Material) -> None:
    """Revolve a closed profile that starts and ends with a flat disc."""
    n = 96
    points = [(r * cos(tau * j / n), r * sin(tau * j / n), z) for r, z in rings for j in range(n)]
    last = (len(rings) - 1) * n
    faces: list[tuple[int, ...]] = [tuple(reversed(range(n))), tuple(range(last, last + n))]
    faces += [(k + j, k + (j + 1) % n, k + (j + 1) % n + n, k + j + n) for k in range(0, last, n) for j in range(n)]
    for face in mesh_object(name, points, faces, finish).data.polygons:
        face.use_smooth = abs(face.normal.z) < 0.5


def _orange(name: str, x: float, radius: float, floor: float, segments: bool, finish: bpy.types.Material) -> None:
    """Rest one orange on the towel, with grooves between its segments once it is peeled."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=160, ring_count=80, radius=radius)
    fruit = bpy.context.object
    fruit.name = name
    for vertex in fruit.data.vertices:
        p = vertex.co
        dip = 0.07 * (1 - abs(sin(5 * atan2(p.y, p.x)))) ** 4 if segments else 0
        dimple = 0.05 * max(0.0, p.z / radius) ** 40
        vertex.co = p * (1 - dip - dimple)
    for face in fruit.data.polygons:
        face.use_smooth = True
    fruit.data.materials.append(finish)
    fruit.rotation_euler = (0.55, 0, 0.3)
    bpy.context.view_layer.update()
    fruit.location = (x, 0, floor - min((fruit.matrix_world @ v.co).z for v in fruit.data.vertices))


def assemble() -> None:
    """Check water depth, level, free width and spacing before placing the scene."""
    d = dimensions()
    whole, bare, depth = d["orange"], d["orange"] - 2 * d["peel"], d["water_depth"]
    low, high = d["bowl_floor"] / 2, d["bowl_top"] / 2
    inside = d["height"] - d["base"]

    def reach(z: float) -> float:
        return low + (high - low) * z / inside

    level = depth + pi * whole**3 / 6 / (pi * reach(depth) ** 2)
    litres = pi * depth * (low**2 + low * reach(depth) + reach(depth) ** 2) / 3000
    if depth < whole + 5:
        raise ValueError("Leave at least 5 cm of water under a floating orange so that a sunken one looks different")
    if inside - level < 3:
        raise ValueError("Leave at least 3 cm below the rim when the orange goes in")
    if 2 * low < 2 * whole:
        raise ValueError("The floor must leave a hand room beside the orange")
    left, right = d["centres"]
    check_length("Oranges lie equally far from the bowl", -left, right)
    gap = right - whole / 2 - high - d["wall"]
    if gap < 2 or right + whole / 2 >= d["towel_width"] / 2 or high + d["wall"] >= d["towel_depth"] / 2:
        raise ValueError("The bowl and both oranges must lie apart and wholly on the towel")

    plastic = material("Clear plastic", (0.87, 0.95, 1), (1, 1, 1), 0, 0.09)
    clear_wall(plastic)
    water = material("Water", (0.6, 0.85, 0.96), (1, 1, 1), 0, 0.04)
    liquid(water, tint=(0.72, 0.91, 0.98), ripple=0.005)
    for finish in (plastic, water):
        finish.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.0
    wall, base = d["wall"], d["base"]
    shell = [(low + wall, 0), (high + wall, d["height"]), (high, d["height"]), (low, base)]
    _revolve("Clear bowl", shell, plastic)
    _revolve("Water", [(low - 0.006, base + 0.004), (reach(depth) - 0.006, base + depth)], water)
    peel = material("Orange peel", (0.93, 0.27, 0.015), (7, 7, 7), 0.03, 0.42, finish="plain")
    flesh = material("Orange flesh", (0.95, 0.47, 0.11), (2, 2, 2), 0.02, 0.5, finish="plain")
    _orange("Whole orange", left, whole / 2, 0, False, peel)
    _orange("Peeled orange", right, bare / 2, 0, True, flesh)

    thick = d["towel"]
    cloth = material("Turquoise fabric towel", (0.16, 0.6, 0.54), (5, 5, 5), 0.02)
    box("Towel", (0, 0, -thick / 2), (d["towel_width"], d["towel_depth"], thick), cloth, 0.2)
    maple = material("Maple table", (0.8, 0.56, 0.33), (0.2, 9, 6), 0.009)
    box("Table", (0, 0, -thick - 1), (220, 130, 2), maple, 0.2)
    light((-38, -55, 62), (0, 0, 6), 34000, 30)
    light((35, 35, 55), (0, 0, 7), 10000, 25)
    print(
        f"Oranges {whole:g} and {bare:g} cm, water {depth:g} to {level:.1f} cm ({litres:.1f} l), "
        f"rim {inside - level:.1f} cm higher, gap {gap:.1f} cm"
    )
