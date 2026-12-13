"""Build two bowl stations for comparing soaked and dry pine cones.

Purpose: Give the card and the chapter opening a model of the same experiment at observation time.
Scope: Read centimetres from the shared studio and show two cones with the same core and scale layout.
    The wet and dry poses illustrate different scale angles. No hydration or closing time is simulated.
Usage: Run make model damp-pinecone or make lab damp-pinecone from the repository root.
Outputs: Populate the Blender scene with two checked cones, their bowls, the lifted saucer and a contrasting surface.
Failure: Raise an error before publishing the scene when the cones or saucer cannot fit inside a bowl.
Used by: The local Blender render and any chapter composition that includes this lab.
"""

from math import cos, isclose, pi, sin, sqrt
from random import Random

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _mesh(name, vertices, faces, surface):
    """Add a lab part to the scene and return it for fit checks."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    mesh.materials.append(surface)
    for face in mesh.polygons:
        face.use_smooth = len(face.vertices) == 4
    return obj


def _dish(name, x, y, profile, surface):
    """Revolve a signed radial cross-section with a continuous floor and rim."""
    sides = 72
    vertices = [
        (x + radius * cos(a * 2 * pi / sides), y + radius * sin(a * 2 * pi / sides), height)
        for radius, height in profile
        for a in range(sides)
    ]
    faces = [tuple(reversed(range(sides)))]
    for level in range(len(profile) - 1):
        for a in range(sides):
            k = level * sides + a
            next_k = level * sides + (a + 1) % sides
            faces.append((k, next_k, next_k + sides, k + sides))
    first = (len(profile) - 1) * sides
    faces.append(tuple(range(first, first + sides)))
    return _mesh(name, vertices, faces, surface)


def _scale(radial, along, length, width, tilt):
    """Shape a woody scale with a thin base, bowed sides and a blunt raised tip."""
    tangent = Vector((0, -radial.z, radial.y))
    axis = Vector((1, 0, 0))
    direction = axis * cos(tilt) + radial * sin(tilt)
    normal = radial * cos(tilt) - axis * sin(tilt)
    stations = [(0.00, 0.30), (0.25, 0.53), (0.58, 0.94), (0.83, 1), (1, 0.58)]
    columns = (-1, -0.5, 0, 0.5, 1)
    vertices = []
    for side in (-1, 1):
        for t, w in stations:
            for a in columns:
                curve = 0.15 * sin(pi * t) + (1 - a * a) * (0.05 + 0.13 * t)
                tip = length * t - 0.14 * t * t * abs(a)
                vertices.append(along + direction * tip + tangent * (a * w * width) + normal * (curve + side * 0.043))
    stride = len(columns)
    layer = stride * len(stations)
    faces = []
    for index in range(layer - stride):
        if index % stride != stride - 1:
            face = (index, index + stride, index + stride + 1, index + 1)
            faces.append(face[::-1])
            faces.append(tuple(layer + v for v in face))
    rim = [0, 1, 2, 3, 4, 9, 14, 19, 24, 23, 22, 21, 20, 15, 10, 5]
    faces.extend((a, b, b + layer, a + layer) for a, b in zip(rim, rim[1:] + rim[:1]))
    return vertices, faces


def _cone(x, submerged, d, bark, colours):
    """Assemble two matching spiral patterns and measure their actual mesh envelopes."""
    length, radius, rows = d["cone_length"], d["core_radius"], d["scale_rows"]
    station = Vector((x - length / 2, 0, 0))
    bpy.ops.mesh.primitive_cone_add(
        vertices=48,
        radius1=radius,
        radius2=0.11,
        depth=length,
        location=(x, 0, 0),
        rotation=(0, pi / 2, 0),
    )
    core = bpy.context.object
    core.name = "Wet cone core" if submerged else "Dry cone core"
    core.data.materials.append(bark)
    parts = [core]
    bpy.context.view_layer.update()
    to_core = core.matrix_world.inverted()
    rng = Random(82)
    for row in range(rows):
        for index in range(5):
            angle = 2 * pi * (index / 5 + row * 0.106) + rng.uniform(-0.1, 0.1)
            a = (row + index / 5) / rows
            radial = Vector((0, cos(angle), sin(angle)))
            core_r = radius + (0.11 - radius) * a
            start = station + Vector((length * a, 0, 0)) + radial * (0.48 * core_r)
            size = max(0.30, sin(pi * (a + 0.12) / 1.15))
            scale_length = 1.77 * size * rng.uniform(0.88, 1.08)
            tilt = (0.40 if submerged else 1.06) + rng.uniform(-0.12, 0.12)
            vertices, faces = _scale(radial, start, scale_length, 0.48 * size, tilt)
            # The centre of the base must penetrate the physical core even for the short tip scales.
            found, nearest, normal, _ = core.closest_point_on_mesh(to_core @ start)
            if not found or (to_core @ start - nearest).dot(normal) > 0.00001:
                raise ValueError(f"Scale at row {row + 1} is detached from the core")
            parts.append(_mesh("Woody scale", vertices, faces, rng.choice(colours)))

    points = [obj.matrix_world @ vertex.co for obj in parts for vertex in obj.data.vertices]
    low = min(p.z for p in points)
    high = max(p.z for p in points)
    for part in parts:
        part.location.z += d["floor"] - low
    reach = max(sqrt((p.x - x) ** 2 + p.y**2) for p in points)
    return reach, high - low


def assemble() -> None:
    """Check dry, wet and holding positions before saving the observation scene."""
    d = dimensions()
    r, h, floor, wall = (d[key] for key in ("bowl_radius", "bowl_height", "floor", "wall"))
    x = d["spacing"] / 2
    saucer_radius, saucer_height = d["saucer_radius"], d["saucer_height"]
    water_level = d["water_level"]
    bowl = material("Soft turquoise plastic", (0.105, 0.49, 0.50), (25, 25, 25), 0.001, 0.42)
    ceramic = material("Warm glazed saucer", (0.91, 0.84, 0.68), (15, 15, 15), 0.002, 0.31)
    bark = material("Dark cone core", (0.13, 0.058, 0.023), (16, 29, 29), 0.023)
    dry = (
        material("Dry sienna scale", (0.29, 0.118, 0.042), (8, 24, 28), 0.032),
        material("Dry amber scale", (0.42, 0.198, 0.078), (8, 24, 28), 0.032),
        material("Dry tan scale", (0.38, 0.16, 0.049), (8, 24, 28), 0.032),
    )
    wet = (
        material("Wet russet scale", (0.19, 0.071, 0.024), (8, 24, 28), 0.027, 0.48),
        material("Wet bronze scale", (0.29, 0.119, 0.041), (8, 24, 28), 0.027, 0.48),
        material("Wet warm scale", (0.22, 0.084, 0.029), (8, 24, 28), 0.027, 0.48),
    )
    profile = [
        (0.01, 0),
        (r - 1.30, 0),
        (r - 1.15, 0.08),
        (r - 0.93, floor),
        (r - 0.10, h - 0.13),
        (r, h - 0.07),
        (r, h),
        (r - wall, h),
        (r - wall - 0.08, h - 0.10),
        (r - wall - 0.96, floor + 0.11),
        (r - wall - 1.14, floor),
        (0.01, floor),
    ]
    inner_floor = min(radius for radius, z in profile[8:-1] if isclose(z, floor))
    wet_fit = _cone(-x, True, d, bark, wet)
    dry_fit = _cone(x, False, d, bark, dry)
    if max(wet_fit[0], dry_fit[0], saucer_radius) >= inner_floor:
        raise ValueError("A cone or the saucer is wider than the floor of the bowl")
    if not floor + max(wet_fit[1], dry_fit[1]) < water_level < h:
        raise ValueError("The waterline cannot cover either starting cone with headroom below the rim")
    if floor + dry_fit[1] + saucer_height >= h or d["spacing"] <= 2 * r:
        raise ValueError("The saucer has no room above a floating cone or the bowls touch")

    for label, place in (("Wet", -x), ("Dry", x)):
        _dish(f"{label} bowl", place, 0, profile, bowl)
    _dish(
        "Saucer lifted for observation",
        0,
        7.1,
        [
            (0.01, 0),
            (saucer_radius - 0.49, 0),
            (saucer_radius - 0.16, 0.34),
            (saucer_radius, saucer_height),
            (saucer_radius - 0.14, saucer_height),
            (saucer_radius - 0.45, 0.40),
            (saucer_radius - 0.73, 0.18),
            (0.01, 0.18),
        ],
        ceramic,
    )
    water = material("Water beads", (0.38, 0.64, 0.67), (9, 9, 9), 0, 0.16)
    shader = water.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Transmission Weight"].default_value = 0.72
    for px, py, size in [(-2.95, -2.0, 0.25), (-1.9, -2.4, 0.16), (-0.8, -2.7, 0.27), (1.7, -2.35, 0.32)]:
        bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=8, radius=size, location=(px - x, py, floor))
        bead = bpy.context.object
        bead.name = "Water bead"
        bead.scale.z = 0.37
        bead.data.materials.append(water)
        for face in bead.data.polygons:
            face.use_smooth = True

    table = material("Light clay tabletop", (0.62, 0.69, 0.74), (13, 13, 13), 0.008, 0.81)
    box("Table", (0, 0, -1), (150, 100, 2), table, 0.12)
    light((-20, -14, 27), (0, 0, 0), 8500, 19)
    light((17, 7, 26), (0, 0, 0), 4800, 23)
    print(
        f"Bowl fit verified: dry reaches {dry_fit[0]:.2f} cm and is {dry_fit[1]:.2f} cm tall, "
        f"wet reaches {wet_fit[0]:.2f} cm and is {wet_fit[1]:.2f} cm tall. "
        f"Bowl floor radius {inner_floor:.2f} cm, saucer radius {saucer_radius:.2f} cm; "
        f"waterline {water_level:.2f} cm, rim {h:.2f} cm."
    )
