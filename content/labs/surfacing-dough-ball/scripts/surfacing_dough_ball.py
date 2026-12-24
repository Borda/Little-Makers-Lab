"""Model two clear cups of water, each with a ball of dough resting on the bottom.

Purpose: Check that a ball larger than the small-ball limit fits the cup, sinks well below the surface and has room to swell.
Scope: Blender revolves two straight plastic cups on a tray and seats two equal balls on their floors. The scene
    uses centimetres. How soon the yeast lifts its ball needs a physical trial.
Usage: Run make model surfacing-dough-ball or make render surfacing-dough-ball from the repository root.
Outputs: Populate the shared studio with the cups, their water, the dough, one star sticker, the tray and a table.
Failure: A small ball, a tight cup, a short rise, a spilling level or touching cups raise ValueError.
Used by: The local studio workflow for the surfacing-dough-ball lab's illustrated opening.
"""

from math import cos, pi, sin, sqrt, tau

import bpy
from geometry import check_length, mesh_object, smooth_cylinder
from liquids import clear_wall, liquid
from studio import box, dimensions, light, material

# 16 CFR 1500.18(a)(17) bans toy balls that pass a 4.44 cm hole for children under three.
SMALL_BALL = 4.44


def _cup(x: float, d: dict, plastic: bpy.types.Material) -> None:
    """Revolve one open cup with a solid floor."""
    inner, outer = d["inner_radius"], d["inner_radius"] + d["wall"]
    rings = [(outer, 0), (outer, d["height"]), (inner, d["height"]), (inner, d["base"])]
    n = 96
    points = [(x + r * cos(tau * j / n), r * sin(tau * j / n), z) for r, z in rings for j in range(n)]
    faces: list[tuple[int, ...]] = [tuple(reversed(range(n))), tuple(range(3 * n, 4 * n))]
    faces += [(k + j, k + (j + 1) % n, k + (j + 1) % n + n, k + j + n) for k in range(0, 3 * n, n) for j in range(n)]
    cup = mesh_object("Clear cup", points, faces, plastic)
    for face in cup.data.polygons:
        face.use_smooth = abs(face.normal.z) < 0.01


def _ball(x: float, d: dict, dough: bpy.types.Material) -> None:
    """Rest one slightly uneven ball of dough on the cup floor."""
    radius = d["ball"] / 2
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=radius)
    ball = bpy.context.object
    ball.name = "Dough ball"
    for vertex in ball.data.vertices:
        p = vertex.co
        vertex.co = p * (1 - 0.012 * (1 + sin(2.1 * p.x + 1.3 * p.z) * cos(1.7 * p.y)))
    for face in ball.data.polygons:
        face.use_smooth = True
    bottom = min(vertex.co.z for vertex in ball.data.vertices)
    ball.location = (x, 0, d["base"] - bottom)
    ball.data.materials.append(dough)


def _star(x: float, z: float, d: dict, paper: bpy.types.Material) -> None:
    """Wrap a flat star sticker around the front of one cup."""
    reach = d["inner_radius"] + d["wall"] + 0.03
    size = d["star"] / 2
    points = [(x, -reach, z)]
    for j in range(10):
        r = size if j % 2 == 0 else 0.45 * size
        dx = r * sin(tau * j / 10)
        points.append((x + dx, -sqrt(reach**2 - dx**2), z + r * cos(tau * j / 10)))
    mesh_object("Star sticker", points, [(0, j + 1, (j + 1) % 10 + 1) for j in range(10)], paper)


def assemble() -> None:
    """Check fit, visible rise, water level and spacing before placing the scene."""
    d = dimensions()
    ball, inner, depth = d["ball"], d["inner_radius"], d["water_depth"]
    outer = inner + d["wall"]
    volume = pi * ball**3 / 6
    level = depth + volume / (pi * inner**2)
    if ball <= SMALL_BALL:
        raise ValueError(f"A ball of {ball} cm counts as a small ball, a choking hazard")
    # Dough that has swollen enough to float must still pass the wall on its way up.
    if 2 * inner - ball * d["swelling"] ** (1 / 3) < 1:
        raise ValueError("The swollen ball needs at least 1 cm of free width in the cup")
    if level - ball < 3:
        raise ValueError("Leave at least 3 cm of water above the sunken ball so that a rise is easy to see")
    if d["base"] + depth + volume * d["swelling"] / (pi * inner**2) > d["height"] - 1:
        raise ValueError("Leave at least 1 cm below the rim when the ball swells")
    gap = d["centres"][1] - d["centres"][0] - 2 * outer
    if gap < 2 or d["centres"][1] + outer >= d["tray_width"] / 2 or outer >= d["tray_depth"] / 2:
        raise ValueError("Both cups must stand apart and wholly on the tray")
    check_length("Cups stand equally far from the middle", -d["centres"][0], d["centres"][1])

    plastic = material("Clear plastic", (0.87, 0.95, 1), (1, 1, 1), 0, 0.09)
    clear_wall(plastic)
    water = material("Water", (0.6, 0.85, 0.96), (1, 1, 1), 0, 0.04)
    liquid(water, tint=(0.72, 0.91, 0.98), ripple=0.005)
    for finish in (plastic, water):
        finish.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.0
    dough = material("Wheat dough", (0.86, 0.56, 0.24), (3, 3, 3), 0.05, 0.6)
    for x in d["centres"]:
        _cup(x, d, plastic)
        smooth_cylinder("Lukewarm water", (x, 0, d["base"] + level / 2), inner - 0.006, level, water, sides=96)
        _ball(x, d, dough)
    _star(d["centres"][0], 9.9, d, material("Yellow sticker", (0.98, 0.55, 0.01), (1, 1, 1), 0, 0.4))

    tray = material("Turquoise tray", (0.16, 0.6, 0.54), (5, 5, 5), 0.003)
    width, deep = d["tray_width"], d["tray_depth"]
    box("Tray", (0, 0, -0.2), (width + 1, deep + 1, 0.4), tray, 0.15)
    for side in (-1, 1):
        box("Tray rim", (side * width / 2, 0, 0.2), (0.5, deep + 0.5, 0.8), tray, 0.18)
        box("Tray rim", (0, side * deep / 2, 0.2), (width + 0.5, 0.5, 0.8), tray, 0.18)
    maple = material("Maple table", (0.8, 0.56, 0.33), (0.2, 9, 6), 0.009)
    box("Table", (0, 0, -1.4), (170, 100, 2), maple, 0.2)
    light((-28, -40, 45), (0, 0, 4), 17000, 22)
    light((25, 25, 40), (0, 0, 5), 5000, 18)
    print(f"Ball {ball:g} cm, water {depth:g} to {level:.1f} cm, rise {level - ball:.1f} cm, gap {gap:.1f} cm")
