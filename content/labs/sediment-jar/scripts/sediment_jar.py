"""Build the closed sediment jar and measure the space above its contents.

Purpose: Check that the selected jar fits a full water dose and both measures of
    sediment with room left to shake, including the extra-soil challenge.
Scope: Read centimetres and millilitres from the isolated studio geometry. An ideal
    cylindrical jar and fitted cap give approximate household dimensions. The
    illustrated sediment layers are a static possible view and use no simulation.
Usage: Run make model sediment-jar or make render sediment-jar at the repository root.
Outputs: Add the closed plastic jar and its contents, then print measured capacity and headroom.
Failure: Raise ValueError if the cap cannot seat or either dose lacks shaking space.
Used by: tools/studio.py for fit verification and the illustrated lab opening.
"""

from math import cos, isclose, pi, sin, tau

import bpy
from studio import box, dimensions, light, material


def _turned_part(name, profile, polymer, *, solid_base):
    """Turn a jar wall with a solid base or a closed ring section."""
    count = 96
    vertices = [(r * cos(tau * i / count), r * sin(tau * i / count), z) for r, z in profile for i in range(count)]
    faces = []
    limit = len(vertices)
    if solid_base:
        limit -= count
        faces = [tuple(reversed(range(count))), tuple(range(limit, len(vertices)))]
    for start in range(0, limit, count):
        for i in range(count):
            a, b = start + i, start + (i + 1) % count
            faces.append((a, b, (b + count) % len(vertices), (a + count) % len(vertices)))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    body = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(body)
    body.data.materials.append(polymer)
    for face in mesh.polygons:
        face.use_smooth = abs(face.normal.z) < 0.2
    return body


def _cylinder(name, radius, bottom, top, finish):
    """Build a centred layer or cap with world-scale dimensions."""
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=96, radius=radius, depth=top - bottom, location=(0, 0, (bottom + top) / 2)
    )
    part = bpy.context.object
    part.name = name
    part.data.materials.append(finish)
    for face in part.data.polygons:
        face.use_smooth = abs(face.normal.z) < 0.2
    return part


def _fit(d, jar, lid, skirt, layers):
    """Measure jar capacity and verify real contact between meshes."""
    jar_vertices = list(jar.data.vertices)
    floor = jar_vertices[-1].co.z
    rim = max(v.co.z for v in jar_vertices)
    outer = jar_vertices[0].co.x
    inner = max(v.co.x for v in jar_vertices if isclose(v.co.z, floor, abs_tol=0.00001))
    lid_points = [lid.matrix_world @ v.co for v in lid.data.vertices]
    lid_low = min(p.z for p in lid_points)
    lid_radius = max(p.x for p in lid_points)
    if not (isclose(lid_low, rim, abs_tol=0.00001) and lid_radius > outer > inner):
        raise ValueError("The lid disc must seat on the full jar rim")
    skirt_points = [v.co for v in skirt.data.vertices]
    skirt_inner = min((p.x**2 + p.y**2) ** 0.5 for p in skirt_points)
    if (
        not min(p.z for p in skirt_points) < rim < max(p.z for p in skirt_points)
        or not outer < skirt_inner < lid_radius
    ):
        raise ValueError("The skirt must fit around the neck and overlap the lid")
    area = pi * inner**2
    capacity = area * (rim - floor)
    previous = floor
    for part in layers:
        points = [part.matrix_world @ v.co for v in part.data.vertices]
        low, high = min(p.z for p in points), max(p.z for p in points)
        if not (isclose(low, previous, abs_tol=0.00001) and high > low and max(p.x for p in points) < inner):
            raise ValueError("Each layer must meet the layer below and fit inside the jar")
        previous = high
    total = sum(d[key] for key in ("sand_ml", "soil_ml", "water_ml"))
    if not isclose(previous - floor, total / area, abs_tol=0.00001):
        raise ValueError("The drawn fill height must reflect the dose")
    for volume in (total, total + d["soil_ml"]):
        headroom = capacity - volume
        if headroom < 0.2 * capacity:
            raise ValueError("Leave at least one-fifth of the jar empty for shaking")
        print(f"Jar: {capacity:.1f} ml; dose ≤ {volume:g} ml; headroom ≥ {headroom:.1f} ml ({headroom / area:.2f} cm)")


def assemble() -> None:
    """Stage the sealed clear jar against a pale surface so its layers show."""
    d = dimensions()
    r, wall, h = d["inner_radius"], d["wall"], d["inner_height"]
    rim = h + wall
    outside = r + wall
    clear = material("Clear rigid plastic", (0.97, 0.98, 0.99), (6, 6, 6), 0.0003, 0.08)
    shader = clear.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Transmission Weight"].default_value = 1
    shader.inputs["IOR"].default_value = 1.47
    jar = _turned_part("Clear jar", [(outside, 0), (outside, rim), (r, rim), (r, wall)], clear, solid_base=True)

    teal = material("Turquoise lid", (0.028, 0.32, 0.36), (9, 9, 9), 0.005, 0.24)
    lid_radius = outside + d["lid_wall"]
    lid = _cylinder("Screw lid top", lid_radius, rim, rim + d["lid_height"] * 0.58, teal)
    # The exposed cap skirt overlaps the outside wall above the cloudy water.
    skirt = _turned_part(
        "Screw lid skirt",
        [
            (lid_radius, rim - d["lid_height"] * 0.42),
            (lid_radius, rim + d["lid_height"] * 0.42),
            (outside + 0.02, rim + d["lid_height"] * 0.42),
            (outside + 0.02, rim - d["lid_height"] * 0.42),
        ],
        teal,
        solid_base=False,
    )
    for i in range(48):
        angle = tau * i / 48
        pos = (lid_radius * cos(angle), lid_radius * sin(angle), rim + 0.04)
        grip = box("Lid grip", pos, (0.07, 0.11, 0.55), teal, 0.035)
        grip.rotation_euler.z = angle

    pale = material("Pale sand grains", (0.72, 0.48, 0.24), (35, 35, 35), 0.028, 0.87)
    brown = material("Fine sediment", (0.36, 0.16, 0.075), (23, 23, 20), 0.021, 0.81)
    water = material("Lightly cloudy water", (0.78, 0.66, 0.49), (2, 2, 2), 0, 0.08)
    shader = water.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Transmission Weight"].default_value = 0.76
    shader.inputs["IOR"].default_value = 1.33
    area = pi * r**2
    bottom = wall
    layers = []
    for key, name, finish in (("sand_ml", "Sand", pale), ("soil_ml", "Fine soil", brown), ("water_ml", "Water", water)):
        top = bottom + d[key] / area
        layers.append(_cylinder(name, r - 0.005, bottom, top, finish))
        bottom = top
    _fit(d, jar, lid, skirt, layers)

    table = material("Pale cool tabletop", (0.63, 0.75, 0.79), (2, 14, 14), 0.005, 0.56)
    box("Table", (0, 0, -1), (100, 100, 2), table, 0.15)
    light((-8, -16, 21), (0, 0, 3.5), 6200, 14)
    light((10, 7, 16), (0, 0, 4), 4500, 12)
