"""Show three different batches of kitchen seeds just as they are placed on water.

Purpose: Model comparable test vessels and distinct seed shapes during initial placement.
Scope: Illustrate matching clear plastic bowls with equal water depth and five seeds of each
    kind. Seed positions represent the starting pose only. No float or germination prediction is made.
Usage: Run make model floating-seeds or make render floating-seeds from the project root.
Outputs: Add the bowl, water and seed meshes to the shared studio. Report all three water
    levels, headroom and the minimum seed-to-wall distance for each group.
Failure: Raise ValueError when water depths, bowl spacing or seed placement violate the setup.
Used by: tools/studio.py prepares the preview and lab opening in Blender.
"""

from itertools import combinations
from math import cos, hypot, isclose, sin, tau

import bpy
from studio import box, dimensions, light, material


def _bowl(x, radius, height, wall, finish):
    """Build concentric rings from the outside wall to the inside floor."""
    n = 72
    profile = [(radius + wall, 0), (radius + wall, height), (radius, height), (radius, wall)]
    vertices = [(x + r * cos(tau * i / n), r * sin(tau * i / n), z) for r, z in profile for i in range(n)]
    faces = [tuple(reversed(range(n))), tuple(range(3 * n, 4 * n))]
    for start in range(0, 3 * n, n):
        for i in range(n):
            a, b = start + i, start + (i + 1) % n
            faces.append((a, b, b + n, a + n))
    mesh = bpy.data.meshes.new("Bowl profile")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = abs(face.normal.z) < 0.01
    bowl = bpy.data.objects.new("Clear bowl", mesh)
    bpy.context.collection.objects.link(bowl)
    return bowl


def _seed(kind, index, location, size, finish):
    """Scale a seed mesh and taper pumpkin seeds towards one end."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=20, location=location)
    seed = bpy.context.object
    seed.name = f"{kind} {index + 1}"
    for vertex in seed.data.vertices:
        vx, vy, vz = vertex.co
        narrow = 1 - 0.34 * vx if kind == "pumpkin" else 1
        vertex.co = (vx * size[0] / 2, vy * size[1] * narrow / 2, vz * size[2] / 2)
    seed.rotation_euler.z = (index * 0.64 - 0.35) % tau
    seed.data.materials.append(finish)
    for face in seed.data.polygons:
        face.use_smooth = True
    return seed


def assemble() -> None:
    """Place equal batches on matching water levels and check the visible clearances."""
    d = dimensions()
    radius, height, wall = d["inner_radius"], d["height"], d["wall"]
    depth, spacing = d["water_depth"], d["spacing"]
    if spacing <= 2 * (radius + wall) or not 0 < depth < height - wall:
        raise ValueError("Bowls must be separate, with headroom above the water")
    table = material("Blue tabletop", (0.15, 0.31, 0.47), (3, 10, 4), 0.014)
    clear = material("Clear reusable plastic", (0.96, 0.98, 1), (10, 10, 10), 0, 0.10)
    water = material("Water", (0.83, 0.97, 1), (10, 10, 10), 0, 0.07)
    for finish, index in ((clear, 1.46), (water, 1.33)):
        shader = finish.node_tree.nodes.get("Principled BSDF")
        shader.inputs["Transmission Weight"].default_value = 1
        shader.inputs["IOR"].default_value = index
    box("Table", (0, 0, -0.506), (72, 72, 1), table, 0)
    colors = [(0.80, 0.66, 0.37), (0.50, 0.21, 0.07), (0.37, 0.48, 0.115)]
    offsets = [(-1.84, 0.77), (1.85, 0.81), (0, 0.70), (-0.95, -0.96), (0.95, -0.96)]
    level = wall + depth
    for i, ((kind, size), color) in enumerate(zip(d["seeds"].items(), colors, strict=True)):
        x = (i - 1) * spacing
        bowl = _bowl(x, radius, height, wall, clear)
        # Separate the refracting meshes at the wall and floor to prevent dark artifacts.
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=72, radius=radius - 0.02, depth=depth - 0.008, location=(x, 0, wall + (depth + 0.008) / 2)
        )
        fill = bpy.context.object
        fill.name = "Water"
        fill.data.materials.append(water)
        finish = material(kind, color, (15, 15, 15), 0.015, 0.6)
        seeds = [
            _seed(kind, index, (x + ox, oy, level + size[2] / 2 - 0.025), size, finish)
            for index, (ox, oy) in enumerate(offsets)
        ]
        bpy.context.view_layer.update()
        fill_points = [fill.matrix_world @ v.co for v in fill.data.vertices]
        surface = max(p.z for p in fill_points)
        floor = min(v.co.z for v in bowl.data.vertices if hypot(v.co.x - x, v.co.y) < radius + 0.001)
        rim = max(v.co.z for v in bowl.data.vertices)
        points = [[seed.matrix_world @ v.co for v in seed.data.vertices] for seed in seeds]
        clearance = radius - max(hypot(p.x - x, p.y) for group in points for p in group)
        if not isclose(surface - floor, depth, abs_tol=0.001):
            raise ValueError("Water must sit on the bowl floor at the same depth")
        if not all(min(p.z for p in group) < surface < max(p.z for p in group) < rim for group in points):
            raise ValueError(f"{kind} samples must start at the water surface below the rim")
        if clearance <= 0 or any((a.location - b.location).length <= size[0] for a, b in combinations(seeds, 2)):
            raise ValueError(f"{kind} samples must clear the wall and each other")
        print(
            f"{kind}: {len(seeds)} seeds, depth {surface - floor:.2f} cm, headroom {rim - surface:.2f} cm, wall clearance {clearance:.2f} cm"
        )
    light((-16, -12, 24), (0, 0, 1), 4300, 13)
    light((10, 16, 22), (0, 0, 0), 3500, 12)
