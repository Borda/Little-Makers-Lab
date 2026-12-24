"""Show the coloured solutions and the three yellow bases just before the blue is poured.

Purpose: Check the vessel and liquid geometry of the sugar-layering comparison without revealing its result.
Scope: Stand four mixing cups behind three narrow glasses. Each glass holds one 10 ml yellow dose. The checks add the
    second, blue dose and confirm that both fit below the rim. Solution volumes are estimates for level teaspoons.
Usage: Run make model sugar-layers or make render sugar-layers from the project root.
Outputs: Add the vessels, solutions, tape labels, table and lights to the shared studio. Log fills and clearances.
Failure: Raise ValueError when a mixing cup or a pair of doses does not fit, the yellow runs out or vessels touch.
Used by: tools/studio.py for standalone geometry checks and the illustrated opening views.
"""

from itertools import combinations
from math import cos, hypot, isclose, pi, sin, tau

import bpy
from liquids import clear_wall, liquid
from playroom import kitchen_table
from studio import dimensions, light, material


def _turned(name: str, profile: list[tuple[float, float]], place: tuple[float, float], finish) -> bpy.types.Object:
    """Turn a closed radius and height profile around the vertical axis."""
    count = 96
    verts = [(r * cos(tau * i / count), r * sin(tau * i / count), z) for r, z in profile for i in range(count)]
    faces = [tuple(reversed(range(count))), tuple(range(len(verts) - count, len(verts)))]
    for start in range(0, len(verts) - count, count):
        for i in range(count):
            a, b = start + i, start + (i + 1) % count
            faces.append((a, b, b + count, a + count))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = abs(face.normal.z) < 0.01
    part = bpy.data.objects.new(name, mesh)
    part.location = (*place, 0)
    bpy.context.collection.objects.link(part)
    return part


def _vessel(kind: str, shape: dict, place: tuple[float, float], volume: float, finishes: tuple) -> tuple[float, float]:
    """Build one clear vessel with its liquid and return the outer radius and the liquid depth."""
    clear, colour = finishes
    radius, height, base = shape["radius"], shape["height"], shape["base"]
    outer = radius + shape["wall"]
    # A hair of space between the wall and the liquid keeps the two clear surfaces apart in the render.
    inner = radius + 0.002
    _turned(kind, [(outer, 0), (outer, height), (inner, height), (inner, base - 0.002)], place, clear)
    depth = volume / (pi * radius**2)
    fill = _turned(f"{kind} fill", [(radius, base), (radius, base + depth)], place, colour)
    bpy.context.view_layer.update()
    measured = pi * (fill.dimensions.x / 2) ** 2 * fill.dimensions.z
    if not isclose(measured, volume, abs_tol=0.01) or base + depth >= height:
        raise ValueError(f"The {volume:g} ml dose does not fit the {kind.lower()}")
    return outer, depth


def _label(number: int, place: tuple[float, float], outer: float, top: float, size: dict, finishes: tuple) -> None:
    """Wrap a piece of paper tape round the front of a vessel and write its number of teaspoons on it."""
    tape, ink = finishes
    reach, half = outer + 0.02, size["width"] / 2 / outer
    angles = [-pi / 2 - half + 2 * half * i / 12 for i in range(13)]
    levels = (top - size["height"], top)
    verts = [(reach * cos(a), reach * sin(a), z) for z in levels for a in angles]
    mesh = bpy.data.meshes.new("Paper tape label")
    mesh.from_pydata(verts, [], [(i, i + 1, i + 14, i + 13) for i in range(12)])
    mesh.update()
    mesh.materials.append(tape)
    part = bpy.data.objects.new("Paper tape label", mesh)
    part.location = (*place, 0)
    bpy.context.collection.objects.link(part)
    curve = bpy.data.curves.new(f"Number {number}", type="FONT")
    curve.body = str(number)
    curve.size = 1.7
    curve.offset = 0.035
    curve.align_x = "CENTER"
    curve.align_y = "CENTER"
    curve.materials.append(ink)
    text = bpy.data.objects.new(f"Number {number}", curve)
    text.location = (place[0], place[1] - reach - 0.03, top - size["height"] / 2)
    text.rotation_euler = (pi / 2, 0, 0)
    bpy.context.collection.objects.link(text)


def assemble() -> None:
    """Set the solutions in the back row and the yellow bases in the front row."""
    d = dimensions()
    glass, cup, layer = d["glass"], d["mixing_cup"], d["layer_ml"]
    plastic = material("Clear plastic", (0.90, 0.96, 0.98), (1, 1, 1), 0, 0.10)
    clear_wall(plastic)
    yellow = material("Yellow water", (0.93, 0.68, 0.03), (1, 1, 1), 0, 0.14)
    blue = material("Blue water", (0.035, 0.32, 0.72), (1, 1, 1), 0, 0.14)
    liquid(yellow, (1.0, 0.74, 0.04), transmission=0.4)
    liquid(blue, (0.03, 0.36, 0.86), transmission=0.45)
    writing = (
        material("Paper tape", (0.93, 0.88, 0.74), (9, 9, 9), 0.001),
        material("Black pen", (0.01, 0.015, 0.03), (1, 1, 1), 0),
    )

    def solution(teaspoons: int) -> float:
        return float(d["water_ml"] + teaspoons * d["sugar_ml_per_teaspoon"])

    pitch, back, front = d["pitch"], d["row_gap"] / 2, -d["row_gap"] / 2
    placed = []
    for i, sugar in enumerate(d["blue_teaspoons"]):
        place = ((i - 1.5) * pitch, back)
        outer, depth = _vessel("Mixing cup", cup, place, solution(sugar), (plastic, blue))
        _label(sugar, place, outer, cup["height"] - 0.6, d["label"], writing)
        placed.append((*place, outer))
        print(f"Blue with {sugar} tsp: about {solution(sugar):.1f} ml, {depth:.2f} cm deep in the mixing cup")
    place = (1.5 * pitch, back)
    outer, depth = _vessel("Mixing cup", cup, place, solution(d["yellow_teaspoons"]), (plastic, yellow))
    placed.append((*place, outer))
    spare = solution(d["yellow_teaspoons"]) - layer * len(d["blue_teaspoons"])
    if spare < layer:
        raise ValueError("The yellow water does not cover three glasses and one more try")
    print(f"Yellow: about {spare:.1f} ml left after three doses")
    for i, sugar in enumerate(d["blue_teaspoons"]):
        place = ((i - 1) * pitch, front)
        outer, depth = _vessel("Narrow glass", glass, place, layer, (plastic, yellow))
        headroom = glass["height"] - glass["base"] - 2 * depth
        top = glass["height"] - 0.4
        if headroom <= 1 or top - d["label"]["height"] <= glass["base"] + 2 * depth:
            raise ValueError("Two doses must stay below the label and well below the rim")
        _label(sugar, place, outer, top, d["label"], writing)
        placed.append((*place, outer))
        print(f"Glass {sugar}: {depth:.2f} cm per dose, {2 * depth:.2f} cm after both, {headroom:.2f} cm to the rim")
    gap = min(hypot(a[0] - b[0], a[1] - b[1]) - a[2] - b[2] for a, b in combinations(placed, 2))
    if gap <= 0.5:
        raise ValueError("Leave finger room between the vessels")
    print(f"Smallest gap between vessels: {gap:.2f} cm")

    table = material("Cool slate laminate", (0.48, 0.61, 0.65), (1.4, 1.4, 6), 0.009)
    kitchen_table(44, 24, table)
    light((-12, -14, 20), (0, 0, 2), 4600, 12)
    light((14, 10, 16), (0, 0, 2), 2800, 12)
