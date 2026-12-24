"""Build two closed jars of water, each with one sheet of paper, before the first shake.

Purpose: Check that both papers have the same size, fit under water and have room to move.
Scope: Geometry comes from the lab dimensions in centimetres. Each sheet is folded once and rippled so that its length
    along the surface stays within a fifth of the listed size. The model does not simulate shaking or claim which paper lasts.
Usage: Run make model paper-storm-jar or make render paper-storm-jar from the repository root.
Outputs: Add two lidded jars with water, a plain and a dotted sheet and a lit tabletop to Blender.
Failure: Raise ValueError when a size, contact or clearance would spoil the comparison.
Used by: The shared studio renderer that prepares the opening for the paper storm card.
"""

from math import cos, isclose, pi, sin, tau

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material

COLUMNS, ROWS = 160, 192


def _turned(name: str, profile: list, finish: bpy.types.Material, x: float) -> bpy.types.Object:
    """Revolve a profile of radius and height around a vertical axis at x."""
    n = 96
    points = [(r * cos(tau * j / n), r * sin(tau * j / n), z) for r, z in profile for j in range(n)]
    faces = [
        (k + j, k + (j + 1) % n, k + (j + 1) % n + n, k + j + n) for k in range(0, len(points) - n, n) for j in range(n)
    ]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.update()
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    part.location.x = x
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = abs(face.normal.z) < 0.2
    return part


def _clear(name: str, color: tuple, bend: float) -> bpy.types.Material:
    """Let light through a tinted part with the given refractive index."""
    finish = material(name, color, (6, 6, 6), 0.0002, 0.06)
    shader = finish.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Transmission Weight"].default_value = 1
    shader.inputs["IOR"].default_value = bend
    return finish


def _sheet(name: str, x: float, floor: float, phase: float, finishes: list) -> bpy.types.Object:
    """Fold one sheet across its width and ripple it as wet paper."""
    points = []
    for row in range(ROWS + 1):
        v = row / ROWS
        # The front layer hangs from the top to the fold and a shorter layer rises behind it.
        front = v < 0.45
        t = v / 0.45 if front else (v - 0.45) / 0.55
        z = floor + 0.35 + 4.7 * (1 - t if front else 0.9 * t)
        y = -0.55 + 0.35 * sin(3 * t + phase) if front else -0.55 + 0.35 * sin(3 + phase) + 1.7 * sin(pi / 2 * t) ** 0.4
        for column in range(COLUMNS + 1):
            u = column / COLUMNS
            wave = 0.62 * sin(tau * 2.8 * u + phase + 1.1 * sin(2.6 * v + phase))
            wave += 0.24 * sin(tau * 4 * v + phase)
            sag = 0.3 * sin(tau * 1.1 * u + 2 * phase)
            points.append(
                (x + 6.2 * (u - 0.5) + 0.25 * sin(5 * v + phase), y + wave, z + sag * (0.4 + 0.6 * (z - floor) / 5))
            )
    wide = COLUMNS + 1
    faces = [
        (r * wide + c, r * wide + c + 1, (r + 1) * wide + c + 1, (r + 1) * wide + c)
        for r in range(ROWS)
        for c in range(COLUMNS)
    ]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.update()
    for finish in finishes:
        mesh.materials.append(finish)
    size = dimensions()["sheet"]
    for face in mesh.polygons:
        face.use_smooth = True
        if len(finishes) > 1:
            across = ((face.index % COLUMNS + 0.5) / COLUMNS * size[0]) % 2 - 1
            down = ((face.index // COLUMNS + 0.5) / ROWS * size[1]) % 2 - 1
            face.material_index = int(across**2 + down**2 < 0.36**2)
    sheet = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(sheet)
    return sheet


def _check_sheet(sheet: bpy.types.Object, x: float, d: dict) -> None:
    """Measure one sheet along its surface and its clearance from the jar and the water surface."""
    points = [v.co for v in sheet.data.vertices]
    wide = COLUMNS + 1
    across = sum((points[c + 1] - points[c]).length for c in range(COLUMNS))
    down = sum((points[(r + 1) * wide] - points[r * wide]).length for r in range(ROWS))
    for measured, listed in zip((across, down), d["sheet"]):
        if abs(measured - listed) > 0.2 * listed:
            raise ValueError(f"{sheet.name} measures {measured:.1f} cm instead of {listed} cm along its surface")
    if max(Vector((p.x - x, p.y)).length for p in points) > d["jar_radius"] - 0.1:
        raise ValueError(f"{sheet.name} must stay clear of the wall")
    if min(p.z for p in points) < d["wall"] or max(p.z for p in points) > d["wall"] + d["water_height"]:
        raise ValueError(f"{sheet.name} must lie under water")
    print(f"{sheet.name}: {across:.1f} × {down:.1f} cm along the surface")


def assemble() -> None:
    """Stage both closed jars side by side with whole papers in the water."""
    d = dimensions()
    r, wall, height, water = d["jar_radius"], d["wall"], d["jar_height"], d["water_height"]
    rim, outside, cap = wall + height, r + wall, r + wall + 0.3
    if not isclose(water, height / 2, abs_tol=0.01):
        raise ValueError("Fill half of the jar so that the water can splash")
    if d["jar_x"] < cap + 1:
        raise ValueError("The jars must stand clear of each other")

    plastic = _clear("Clear rigid plastic", (0.99, 0.995, 1), 1.03)
    liquid = _clear("Clear blue water", (0.72, 0.91, 1), 1.01)
    red = material("Red plastic lid", (0.72, 0.12, 0.07), (9, 9, 9), 0.005, 0.3)
    white = material("White tissue paper", (1, 0.99, 0.96), (9, 9, 9), 0.004)
    teal = material("Turquoise printed paper", (0.02, 0.42, 0.42), (9, 9, 9), 0.006)
    skirt, top = rim - 0.65 * d["lid_height"], rim + 0.35 * d["lid_height"]

    for x, name, phase, finishes in (
        (-d["jar_x"], "Toilet paper", 0.4, [white]),
        (d["jar_x"], "Kitchen towel", 1.3, [white, teal]),
    ):
        _turned("Clear jar", [(0, 0), (outside, 0), (outside, rim), (r, rim), (r, wall), (0, wall)], plastic, x)
        fill = r + 0.01
        surface = wall + water
        _turned("Water", [(0, wall + 0.01), (fill, wall + 0.01), (fill, surface), (0, surface)], liquid, x)
        profile = [(0, rim), (outside + 0.02, rim), (outside + 0.02, skirt), (cap, skirt), (cap, top - 0.1)]
        lid = _turned("Screw lid", [*profile, (cap - 0.1, top), (0, top)], red, x)
        seat = min(v.co.z for v in lid.data.vertices if v.co.x**2 + v.co.y**2 < 0.01)
        if not isclose(seat, rim, abs_tol=0.001):
            raise ValueError("The lid must sit on the rim")
        _check_sheet(_sheet(name, x, wall, phase, finishes), x, d)

    print(f"Each jar holds about {pi * r**2 * water:.0f} ml of water")
    table = material("Pale blue tabletop", (0.72, 0.84, 0.88), (2, 14, 14), 0.005, 0.56)
    box("Table", (0, 0, -1), (110, 100, 2), table, 0.15)
    light((-14, -22, 28), (0, 0, 5), 13000, 16)
    light((18, 8, 24), (0, 0, 5), 7500, 14)
