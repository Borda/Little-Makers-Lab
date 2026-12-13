"""Arrange cabbage indicator cups above their corresponding test strips.

Purpose: Show the three liquid tests and their paper counterparts at a consistent tabletop scale.
Scope: Make matching open cups and place an illustrative colour in each. The 20 ml combined volume, 15 ml of
    extract and 5 ml of sample, sets the fill depth. The shades are examples for the opening illustration.
Usage: Run make model cabbage-indicator or make render cabbage-indicator from the project root.
Outputs: Add the cups, paper and stained regions to the shared studio and report clearances and dose volume.
Failure: Raise ValueError if the cups overlap, a fill exceeds its cup or a stain extends past its strip.
Used by: tools/studio.py for the local model and illustrated covers.
"""

from math import cos, isclose, pi, sin, tau

import bpy
from playroom import kitchen_table
from studio import box, dimensions, light, material


def _cup(x, radius, wall, height, base, plastic):
    """Build the vessel from concentric rings, with a solid base and a clear mouth."""
    count = 96
    rings = [(radius + wall, 0), (radius + wall, height), (radius, height), (radius, base)]
    vertices = [(r * cos(tau * i / count), r * sin(tau * i / count), z) for r, z in rings for i in range(count)]
    faces = [tuple(reversed(range(count))), tuple(range(3 * count, 4 * count))]
    for start in range(0, 3 * count, count):
        for i in range(count):
            a, b = start + i, start + (i + 1) % count
            faces.append((a, b, b + count, a + count))
    mesh = bpy.data.meshes.new("Open cup shell")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(plastic)
    cup = bpy.data.objects.new("Clear cup", mesh)
    cup.location.x = x
    bpy.context.collection.objects.link(cup)
    for face in mesh.polygons:
        face.use_smooth = abs(face.normal.z) < 0.01
    return cup


def assemble() -> None:
    """Set each stained strip beside its measured liquid sample."""
    d = dimensions()
    radius, height, base, wall = (d[key] for key in ("cup_radius", "cup_height", "cup_base", "cup_wall"))
    depth = d["dose_ml"] / (pi * radius**2)
    width, length, paper_depth = d["paper"]
    strip_y = -radius - wall - length / 2 - 0.35
    plastic = material("Clear plastic", (0.92, 0.97, 0.99), (1, 1, 1), 0, 0.10)
    shader = plastic.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Transmission Weight"].default_value = 1
    shader.inputs["IOR"].default_value = 1.47
    paper = material("Cabbage tinted paper", (0.52, 0.34, 0.61), (17, 17, 17), 0.017)
    shades = (("Water", (0.23, 0.07, 0.37)), ("Lemon", (0.65, 0.045, 0.17)), ("Baking soda", (0.051, 0.28, 0.50)))
    for index, (name, shade) in enumerate(shades):
        x = (index - 1) * d["spacing"]
        cup = _cup(x, radius, wall, height, base, plastic)
        solution = material(name, shade, (1, 1, 1), 0, 0.19)
        solution.node_tree.nodes.get("Principled BSDF").inputs["Transmission Weight"].default_value = 0.18
        bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=radius, depth=depth, location=(x, 0, base + depth / 2))
        fill = bpy.context.object
        fill.name = name + " test"
        fill.data.materials.append(solution)
        for face in fill.data.polygons:
            face.use_smooth = abs(face.normal.z) < 0.01

        strip = box("Filter strip", (x, strip_y, paper_depth / 2), (width, length, paper_depth), paper, 0.012)
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=48, radius=d["spot_radius"], depth=0.004, location=(x, strip_y, paper_depth + 0.002)
        )
        spot = bpy.context.object
        spot.name = name + " paper test"
        spot.data.materials.append(material(name + " stain", shade, (21, 21, 21), 0.005))
        bpy.context.view_layer.update()

        actual_volume = pi * (fill.dimensions.x / 2) ** 2 * fill.dimensions.z
        headroom = cup.dimensions.z - base - fill.dimensions.z
        if headroom <= 0 or cup.dimensions.x >= d["spacing"] or fill.dimensions.x > 2 * radius + 1e-5:
            raise ValueError(f"{name} sample does not fit its cup")
        if not isclose(actual_volume, d["dose_ml"], abs_tol=0.001):
            raise ValueError(f"{name} sample measures {actual_volume:.3f} ml")
        if spot.dimensions.x >= min(strip.dimensions.x, strip.dimensions.y):
            raise ValueError(f"{name} stain exceeds the filter strip")
        if abs(strip.location.y) <= (strip.dimensions.y + cup.dimensions.y) / 2:
            raise ValueError(f"{name} filter strip touches its cup")
        print(f"{name}: {actual_volume:.2f} ml at {fill.dimensions.z:.2f} cm, {headroom:.2f} cm to rim")

    table = material("Pale maple", (0.75, 0.58, 0.40), (0.4, 9, 8), 0.009)
    kitchen_table(20, 18, table)
    light((-8, -8, 15), (0, 0, 1), 2200, 10)
    light((10, 7, 13), (0, 0, 1), 1600, 9)
