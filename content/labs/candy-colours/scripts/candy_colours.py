"""Set out a ring of sugar-coated sweets in shallow water.

Purpose: Give the illustrator a measured view of the starting arrangement on a white saucer.
Scope: Read centimetres from out/geometry.json and model the same six positions for all three colour orders.
    The water surface marks the fill level. Clear water shows the moment before any colour spreads.
Usage: Run make model candy-colours or make render candy-colours from the repository root.
Outputs: Add the saucer, water, sweets, table and lights to the studio and print the measured fit.
Failure: Raise ValueError if the sweets overlap, miss the bottom, sit at the wrong spacing or are filled
    to the wrong depth. The studio then stops before exporting the scene.
Used by: tools/studio.py for the standalone geometry check and the two opening views.
"""

from math import cos, isclose, sin, tau

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _saucer(d):
    """Turn a white saucer with a flat well, a rounded lip and a blue stripe."""
    r, outer, base, top = d["well_radius"], d["rim_radius"], d["base"], d["rim_height"]
    profile = [
        (r, 0),
        (outer - 0.08, top - 0.18),
        (outer, top - 0.1),
        (outer - 0.04, top),
        (outer - 0.18, top),
        (outer - 0.28, top - 0.025),
        (r + 0.1, top - 0.32),
        (r, top - 0.44),
        (r, base),
    ]
    n = 120
    vertices = [(x * cos(tau * i / n), x * sin(tau * i / n), z) for x, z in profile for i in range(n)]
    faces = [tuple(reversed(range(n)))]
    for start in range(0, len(vertices) - n, n):
        for i in range(n):
            a, b = start + i, start + (i + 1) % n
            faces.append((a, b, b + n, a + n))
    faces.append(tuple(range(len(vertices) - n, len(vertices))))
    mesh = bpy.data.meshes.new("Saucer")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(material("Porcelain", (0.97, 0.97, 0.94), (5, 5, 5), 0.002, 0.2))
    mesh.materials.append(material("Cobalt glaze", (0.013, 0.12, 0.41), (4, 4, 4), 0.002, 0.19))
    for face in mesh.polygons:
        face.use_smooth = len(face.vertices) == 4 and abs(face.normal.z) < 0.99
        if 3 * n < face.index <= 4 * n:
            face.material_index = 1
    plate = bpy.data.objects.new("White plate", mesh)
    bpy.context.collection.objects.link(plate)
    return plate


def _measure(d, plate, water, sweets):
    """Check all six finished meshes against the floor, waterline and neighbours."""
    floor = plate.data.polygons[-1]
    radius = plate.data.vertices[floor.vertices[0]].co.xy.length
    level = water.location.z + water.dimensions.z / 2
    if not floor.center.z < level < plate.dimensions.z:
        raise ValueError("Keep the water inside the saucer")

    def check(measured, expected):
        """Allow for Blender's single-precision coordinates."""
        if not isclose(measured, expected, abs_tol=0.00001):
            raise ValueError(f"Measured {measured} cm, expected {expected} cm")

    check(water.dimensions.x, 2 * radius)
    check(level - water.dimensions.z, floor.center.z)
    for i, sweet in enumerate(sweets):
        points = [sweet.matrix_world @ vertex.co for vertex in sweet.data.vertices]
        bottom = min(point.z for point in points)
        top = max(point.z for point in points)
        check(bottom, floor.center.z)
        check(level - bottom, d["water_depth"])
        if level >= top:
            raise ValueError("Keep the tops of the sweets above the water")
        check(top - bottom, d["sweet_height"])
        if max(point.xy.length for point in points) >= radius:
            raise ValueError("Sweet extends beyond the flat base")
        span = (sweet.location - sweets[i - 3].location).length
        pitch = (sweet.location - sweets[i - 1].location).length
        check(span, d["ring_diameter"])
        check(pitch, span / 2)
        gap = pitch - sweet.dimensions.x
        if gap <= 0:
            raise ValueError("Leave a gap between each pair")
    print(f"Six positions: span {span:g} cm, pitch {pitch:g} cm, clear gap {gap:g} cm, depth {level - bottom:g} cm")


def assemble() -> None:
    """Check the shared positions once and display the alternating ring C."""
    d = dimensions()
    plate = _saucer(d)
    clear = material("Water", (0.82, 0.95, 1), (1, 1, 1), 0, 0.04)
    shader = clear.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Transmission Weight"].default_value = 1
    shader.inputs["IOR"].default_value = 1.33
    depth = d["water_depth"]
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=120, radius=d["well_radius"], depth=depth, location=(0, 0, d["base"] + depth / 2)
    )
    water = bpy.context.object
    water.name = "Water"
    water.data.materials.append(clear)
    # Water casts no shadow, so light still reaches the white plate and the sweets below it.
    water.visible_shadow = False
    red = material("Cherry", (0.62, 0.004, 0.022), (15, 15, 15), 0.005, 0.24)
    yellow = material("Lemon", (1, 0.76, 0.02), (15, 15, 15), 0.005, 0.24)
    sweets = []
    radius = d["ring_diameter"] / 2
    for i in range(6):
        angle = tau * i / 6
        centre = (-radius * cos(angle), radius * sin(angle), d["base"] + d["sweet_height"] / 2)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=0.5, location=centre)
        sweet = bpy.context.object
        sweet.name = "Sweet"
        sweet.scale = (d["sweet_diameter"], d["sweet_diameter"], d["sweet_height"])
        for face in sweet.data.polygons:
            face.use_smooth = True
        sweet.data.materials.append(red if i % 2 == 0 else yellow)
        sweets.append(sweet)
    bpy.context.view_layer.update()
    _measure(d, plate, water, sweets)
    table = material("Teal tabletop", (0.02, 0.24, 0.27), (0.45, 9, 3), 0.016)
    box("Table", (0, 0, -1), (80, 80, 2), table, 0)
    light((-12, -6, 18), Vector((0, 0, 0)), 3800, 9)
    light((10, 7, 12), Vector((0, 0, 0)), 1700, 7)
