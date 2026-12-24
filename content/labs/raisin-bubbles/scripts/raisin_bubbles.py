"""Set out two clear cups for observing bubbles on wrinkled fruit.

Purpose: Show a matched pair of raisins at the same depth in still and sparkling water.
Scope: Read centimetres from the isolated lab's out/geometry.json. Both cups have open rims
    and a solid floor. The small spheres in the right cup identify sparkling water without
    prescribing where the observer will first see a bubble on the fruit.
Usage: Run make model raisin-bubbles or make render raisin-bubbles at the project root.
Outputs: Add the cups, water, fruit, table and lighting to the studio and print the measured fit.
Failure: Raise ValueError if the cups overlap, a fill misses its target or a raisin does not fit.
Used by: tools/studio.py before saving the model and rendering the two opening views.
"""

from math import cos, hypot, isclose, sin, tau

import bpy
from liquids import clear_wall, liquid
from mathutils import Vector
from playroom import kitchen_table
from studio import dimensions, light, material

INSET = 0.006


def _cup(d, x, plastic, water):
    """Revolve an open cup profile and fit a cylindrical water column inside it."""
    radius, height, base = d["inner_radius"], d["height"], d["base"]
    outer = radius + d["wall"]
    rings = [(outer, 0), (outer, height), (radius, height), (radius, base)]
    n = 96
    vertices = [(r * cos(tau * i / n), r * sin(tau * i / n), z) for r, z in rings for i in range(n)]
    faces = [tuple(reversed(range(n))), tuple(range(3 * n, 4 * n))]
    for start in range(0, 3 * n, n):
        for i in range(n):
            a, b = start + i, start + (i + 1) % n
            faces.append((a, b, b + n, a + n))
    mesh = bpy.data.meshes.new("Open cup")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    cup = bpy.data.objects.new("Cup", mesh)
    bpy.context.collection.objects.link(cup)
    cup.location.x = x
    mesh.materials.append(plastic)
    depth = d["depth"]
    # An imperceptible inset avoids coplanar faces between the water and the wall.
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=n, radius=radius - INSET, depth=depth, location=(x, 0, base + depth / 2)
    )
    fill = bpy.context.object
    fill.name = "Still water" if x < 0 else "Sparkling water"
    fill.data.materials.append(water)
    for obj in (cup, fill):
        for face in obj.data.polygons:
            face.use_smooth = abs(face.normal.z) < 0.01
    return cup, fill


def _raisin(d, x, skin):
    """Make irregular lengthwise creases and seat the lowest point on the inner floor."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=48, radius=1)
    fruit = bpy.context.object
    fruit.name = "Raisin"
    fruit.data.materials.append(skin)
    for vertex in fruit.data.vertices:
        point = vertex.co
        groove = cos(15 * point.y + 3 * sin(4 * point.x)) * cos(10 * point.z - 2 * point.x)
        point *= 1 + 0.11 * groove + 0.05 * sin(14 * point.x + 5 * point.y)
    for face in fruit.data.polygons:
        face.use_smooth = True
    fruit.data.update()
    # Refresh the deformed bounds before scaling. Blender otherwise uses the original sphere.
    bpy.context.view_layer.update()
    fruit.dimensions = (d["raisin_length"], d["raisin_width"], d["raisin_height"])
    bottom = min(v.co.z for v in fruit.data.vertices) * fruit.scale.z
    fruit.location = (x, -d["inner_radius"] / 3, d["base"] - bottom)
    return fruit


def _check_fit(d, cup, fill, fruit):
    """Measure the inner floor, contact and remaining clearances in world space."""
    bpy.context.view_layer.update()
    floor = max(face.center.z for face in cup.data.polygons if face.normal.z > 0.99 and len(face.vertices) > 4)
    top = fill.location.z + fill.dimensions.z / 2
    points = [fruit.matrix_world @ v.co for v in fruit.data.vertices]
    reach = max(hypot(p.x - cup.location.x, p.y - cup.location.y) for p in points)
    headroom = cup.dimensions.z - top
    if headroom <= 0 or cup.dimensions.x >= 2 * abs(cup.location.x):
        raise ValueError("Keep the water below the rim and the cups apart")
    if reach >= d["inner_radius"] or max(p.z for p in points) >= top:
        raise ValueError("The raisin must fit underwater without touching the wall")
    for measured, expected in (
        (fill.location.z - fill.dimensions.z / 2, floor),
        (top - floor, d["depth"]),
        (fill.dimensions.x / 2, d["inner_radius"] - INSET),
        (fill.location.x, cup.location.x),
        (min(p.z for p in points), floor),
        (fruit.dimensions.x, d["raisin_length"]),
        (fruit.dimensions.y, d["raisin_width"]),
        (fruit.dimensions.z, d["raisin_height"]),
    ):
        if not isclose(measured, expected, abs_tol=0.00001):
            raise ValueError(f"{fill.name}: measured {measured} cm, expected {expected} cm")
    print(
        f"{fill.name}: depth {top - floor:g} cm, headroom {headroom:.2f} cm, fruit clearance {d['inner_radius'] - reach:.2f} cm"
    )


def assemble() -> None:
    """Compare equal fills with small free bubbles identifying the sparkling sample."""
    d = dimensions()
    plastic = material("Clear plastic", (0.87, 0.95, 1), (1, 1, 1), 0, 0.09)
    clear_wall(plastic)
    water = material("Water", (0.29, 0.77, 0.94), (1, 1, 1), 0, 0.04)
    liquid(water, tint=(0.72, 0.91, 0.98), ripple=0.01)
    # Blurred refraction through three nested surfaces would hide the creases of the fruit.
    for finish in (plastic, water):
        finish.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.0
    pearl = material("Bubble highlight", (0.65, 0.94, 1), (1, 1, 1), 0, 0.06)
    pearl.node_tree.nodes.get("Principled BSDF").inputs["Metallic"].default_value = 0.75
    skin = material("Wrinkled skin", (0.13, 0.03, 0.035), (6, 12, 12), 0.1, 0.37)
    for x in (-d["spacing"] / 2, d["spacing"] / 2):
        cup, fill = _cup(d, x, plastic, water)
        fruit = _raisin(d, x, skin)
        _check_fit(d, cup, fill, fruit)

    # Keep free bubbles away from the fruit so that the child can predict the first attachment site.
    for i in range(24):
        angle = i * 2.4
        radius = d["inner_radius"] * 0.64
        z = d["base"] + (i + 1) * d["depth"] / 25
        if z < 2 and sin(angle) < 0.6:
            continue  # Seen from the front, a low bubble would seem to sit on the fruit.
        position = (d["spacing"] / 2 + radius * cos(angle), radius * sin(angle), z)
        bpy.ops.mesh.primitive_ico_sphere_add(
            subdivisions=2, radius=d["bubble_radius"] * (0.8 + 0.3 * sin(i)), location=position
        )
        bubble = bpy.context.object
        bubble.name = "Free bubble"
        bubble.data.materials.append(pearl)

    birch = material("Birch", (0.76, 0.48, 0.22), (0.25, 9, 5), 0.009)
    kitchen_table(17, 13, birch)
    for position, power, size in [((-11, 9, 18), 4800, 12), ((12, -14, 14), 2800, 13)]:
        light(position, Vector((0, 0, 2)), power, size)
