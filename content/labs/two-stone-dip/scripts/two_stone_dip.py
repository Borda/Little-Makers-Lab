"""Show a pumice stone and a pebble waiting beside a clear bowl of water.

Purpose: Check that both stones start alike and have room to move up or down when a child lets go.
Scope: Model a clear plastic bowl on a towel with an oval pumice foot stone and a smooth pebble of the same
    outside size. The stones stay dry, so the opening does not show where each one goes. Units are centimetres.
Usage: Run make model two-stone-dip or make render two-stone-dip from the repository root.
Outputs: Populate the shared studio with the bowl, its water, the towel, two stones and a kitchen table.
Failure: Raise ValueError when the stones are too small, unsupported or unequal, or the water leaves no room.
Used by: The local studio workflow for the two-stone-dip lab's illustrated opening.
"""

from math import cos, exp, isclose, pi, sin, tau
from random import Random

import bpy
from liquids import clear_wall
from mathutils import Vector, noise
from playroom import kitchen_table
from studio import box, dimensions, material


def _revolve(name: str, profile: list[tuple[float, float]], finish: bpy.types.Material) -> bpy.types.Object:
    """Turn a closed outline of radii and heights into a round vessel or fill."""
    n = 96
    points = [(r * cos(tau * i / n), r * sin(tau * i / n), z) for r, z in profile for i in range(n)]
    faces = [tuple(reversed(range(n))), tuple(range(len(points) - n, len(points)))]
    for start in range(0, len(points) - n, n):
        for i in range(n):
            a, b = start + i, start + (i + 1) % n
            faces.append((a, b, b + n, a + n))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    for face in mesh.polygons[2:]:
        face.use_smooth = True
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    return obj


def _stone(name: str, x: float, size: list[float], finish: bpy.types.Material, holes: int) -> bpy.types.Object:
    """Shape a rounded stone, dent it with the given number of bubble holes and rest it on the towel."""
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=7, radius=1)
    stone = bpy.context.object
    stone.name = name
    rng = Random(11)
    pits = []
    for _ in range(holes):
        z, turn = rng.uniform(-1, 1), rng.uniform(0, tau)
        flat = (1 - z * z) ** 0.5
        pits.append((Vector((flat * cos(turn), flat * sin(turn), z)), rng.uniform(0.022, 0.058)))
    power = 0.86 if holes else 1
    for vertex in stone.data.vertices:
        way = vertex.co.normalized()
        dent = sum(1.1 * r * exp(-(((way - centre).length / r) ** 4)) for centre, r in pits)
        swell = 1 + 0.035 * noise.noise(way * 1.3) - min(dent, 0.07)
        vertex.co = Vector([swell * (abs(c) ** power) * (1 if c > 0 else -1) for c in way])
    # Stretch the shaped stone to its measured outside size.
    for axis in range(3):
        low = min(v.co[axis] for v in stone.data.vertices)
        high = max(v.co[axis] for v in stone.data.vertices)
        for vertex in stone.data.vertices:
            vertex.co[axis] = ((vertex.co[axis] - low) / (high - low) - 0.5) * size[axis]
    stone.location = (x, 0, size[2] / 2)
    stone.data.materials.append(finish)
    for face in stone.data.polygons:
        face.use_smooth = True
    return stone


def _check_stones(stones: list[bpy.types.Object], size: list[float], bowl_edge: float, towel: list[float]) -> None:
    """Measure both meshes against the listed size, the towel below them and the bowl beside them."""
    bpy.context.view_layer.update()
    for stone in stones:
        points = [stone.matrix_world @ v.co for v in stone.data.vertices]
        spans = [max(p[a] for p in points) - min(p[a] for p in points) for a in range(3)]
        if any(not isclose(a, b, abs_tol=0.01) for a, b in zip(spans, size, strict=True)):
            raise ValueError(f"{stone.name} must match the listed size")
        if not isclose(min(p.z for p in points), 0, abs_tol=0.01):
            raise ValueError(f"{stone.name} must rest on the towel")
        if min(abs(p.x) for p in points) < bowl_edge + 1 or max(abs(p.x) for p in points) > towel[0] / 2 - 1:
            raise ValueError(f"{stone.name} must lie on the towel clear of the bowl")


def assemble() -> None:
    """Set up the bowl and two stones, then check the space for a fair dip."""
    d = dimensions()
    radius, height, wall, depth = d["bowl_width"] / 2, d["bowl_height"], d["wall"], d["water_depth"]
    size = d["stone"]
    room = (depth - size[2]) / 2
    if size[0] < 5:
        raise ValueError("Both stones must be too large for a child's mouth")
    if room < 2.5:
        raise ValueError("A stone held halfway down needs 2.5 cm of water above and below it")
    if d["bowl_width"] < size[0] + 10:
        raise ValueError("The bowl needs room for a stone and a hand")
    volume = 4 / 3 * pi * size[0] * size[1] * size[2] / 8
    rise = 2 * volume / (pi * radius**2)
    if height - depth - rise < 2:
        raise ValueError("The water must stay 2 cm under the rim with both stones in it")

    kitchen_table(76, 46, material("Pale cotton mat", (0.80, 0.86, 0.88), (18, 18, 8), 0.004))
    # The table mat has its top at zero, so the towel and everything on it sit on a lowered group.
    towel = material("Yellow cotton towel", (0.93, 0.66, 0.24), (14, 14, 8), 0.02)
    box("Towel", (0, 0, 0.3), (d["towel"][0], d["towel"][1], 0.6), towel, 0.25)
    clear = material("Clear plastic bowl", (0.96, 0.98, 1), (10, 10, 10), 0, 0.1)
    clear_wall(clear)
    outside = [(radius - 1.2, 0), (radius + wall, 1.2), (radius + wall, height - 0.3), (radius + 2 * wall, height)]
    inside = [(radius, height), (radius, 1.4), (radius - 1.3, wall)]
    bowl = _revolve("Clear plastic bowl", outside + inside, clear)
    water = material("Water", (0.36, 0.72, 0.93), (10, 10, 10), 0, 0.06)
    # Partly opaque water keeps its level visible in front of the yellow towel.
    shader = water.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Transmission Weight"].default_value = 0.5
    shader.inputs["IOR"].default_value = 1.33
    gap = 0.01
    fill = _revolve(
        "Water",
        [(radius - 1.3 - gap, wall + gap), (radius - gap, 1.4 + gap), (radius - gap, wall + depth)],
        water,
    )
    surface = max(v.co.z for v in fill.data.vertices)
    if not isclose(surface - wall, depth, abs_tol=0.001):
        raise ValueError("The water must reach the listed depth above the bowl floor")
    pumice = material("Pale pumice stone", (0.68, 0.64, 0.56), (9, 9, 9), 0.02, 0.92)
    pebble = material("Grey river pebble", (0.23, 0.29, 0.33), (1.2, 2.4, 3), 0.003, 0.42)
    stones = [
        _stone("Pumice", -d["stone_x"], size, pumice, 230),
        _stone("Pebble", d["stone_x"], size, pebble, 0),
    ]
    _check_stones(stones, size, radius + 2 * wall, d["towel"])
    for obj in (bowl, fill, *stones):
        obj.location.z += 0.6
    print(
        f"Stones {size[0]:g} × {size[1]:g} × {size[2]:g} cm, {room:g} cm of water above and below, "
        f"two stones raise the water by at most {10 * rise:.0f} mm"
    )
