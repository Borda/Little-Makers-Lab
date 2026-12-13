"""Arrange two Chinese cabbage leaves in matching cups for the dye comparison.

Purpose: Give the publication a dimensional view of the pale leaves with their cut ends dipping into water.
Scope: Read fixed dimensions in centimetres through the shared studio. The model shows fresh foliage, cup walls,
    two water levels and one possible pattern of dye above the right cup. Vessel surfaces are simplified cylinders.
Usage: Run make model cabbage-veins or make lab cabbage-veins from the repository root.
Outputs: Add the cups, leaves, stylised veins and tray to the local Blender scene and log the checked dimensions.
Failure: Raise ValueError if either leaf emerges from its water, hits a cup wall or overlaps the neighbouring leaf.
Used by: The model check, chapter preview and illustrated standalone page via the shared Blender studio.
"""

from math import cos, isclose, pi, sin

import bpy
from studio import box, dimensions, light, material


def _mesh(name, points, faces, surface):
    """Add a smooth mesh in studio coordinates."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.update()
    mesh.materials.append(surface)
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    for face in mesh.polygons:
        face.use_smooth = True
    return obj


def _cup(cx, width, height, wall, surface, bottom=0):
    """Make a reusable open cup with a solid base and thin wall."""
    section = [(width * 0.9, bottom), (width, height)]
    if wall:
        section.extend([(width - wall, height), (width * 0.9 - wall, wall)])
    n = 64
    points = [
        (cx + radius * cos(a * 2 * pi / n), radius * sin(a * 2 * pi / n), z) for radius, z in section for a in range(n)
    ]
    faces = [
        (row * n + i, row * n + (i + 1) % n, (row + 1) * n + (i + 1) % n, (row + 1) * n + i)
        for row in range(len(section) - 1)
        for i in range(n)
    ]
    faces.extend((tuple(reversed(range(n))), tuple(range((len(section) - 1) * n, len(section) * n))))
    return _mesh("Transparent cup", points, faces, surface)


def _line(name, points, radius, surface):
    """Lay a smooth rib on the front of the ruffled blade."""
    data = bpy.data.curves.new(name, "CURVE")
    data.dimensions = "3D"
    data.bevel_depth = radius
    data.bevel_resolution = 3
    spline = data.splines.new("POLY")
    spline.points.add(len(points) - 1)
    for point, position in zip(spline.points, points):
        point.co = (*position, 1)
    obj = bpy.data.objects.new(name, data)
    bpy.context.collection.objects.link(obj)
    data.materials.append(surface)


def _leaf(cx, d, green, pale, ink):
    """Create a broad wrinkled blade with a pale rachis and branching ribs."""
    stations = 48
    columns = 16

    def point(t, u):
        """Map blade fraction and signed offset to its ruffled surface."""
        broad = sin(pi * t**1.5) ** 0.74
        half = 0.53 * (1 - t) + broad * (d["leaf_width"] / 2 - 0.23)
        x = cx + u * half * (1 + 0.06 * sin(36 * t + u) * abs(u)) + 0.65 * sin(pi * t) * t
        y = 0.38 + 1.65 * t**2 - 0.42 * u**2 + 0.14 * sin(68 * t + 5.7 * u) * u**2 * broad
        return x, y, d["leaf_base"] + t * d["leaf_length"]

    vertices = [point(i / stations, j * 2 / columns - 1) for i in range(stations + 1) for j in range(columns + 1)]
    faces = [
        (a, a + 1, a + columns + 2, a + columns + 1)
        for row in range(stations)
        for col in range(columns)
        for a in [row * (columns + 1) + col]
    ]
    blade = _mesh("Wavy cabbage blade", vertices, faces, green)
    solid = blade.modifiers.new("Leaf thickness", "SOLIDIFY")
    solid.thickness = 0.048

    def front(t, u):
        """Follow the leaf contours slightly above the visible face."""
        x, y, z = point(t, u)
        return x, y - 0.074, z

    _line("Ivory midrib", [front(i / 48, 0) for i in range(46)], 0.13, pale)
    if ink:
        _line("Example of blue in xylem", [front(i / 48, 0.048) for i in range(29)], 0.075, ink)
    for start in (0.27, 0.37, 0.47, 0.57, 0.67, 0.77):
        for side in (-1, 1):
            rib = [front(start + (i / 12) ** 1.35 * 0.14, side * i * 0.073) for i in range(13)]
            _line("Branch vein", rib, 0.043, ink if ink and start <= 0.47 else pale)
    return blade


def assemble() -> None:
    """Check that both leaves sit in matching water levels and show the trial side by side."""
    d = dimensions()
    cup_r, cup_h, wall = d["cup_radius"], d["cup_height"], d["wall"]
    fill = d["water_height"]
    clear = material("Clear cups", (0.85, 0.93, 1), (6, 6, 6), 0, 0.17)
    surface = clear.node_tree.nodes.get("Principled BSDF")
    surface.inputs["Transmission Weight"].default_value = 1
    surface.inputs["IOR"].default_value = 1.43
    # Blend in clear sightlines so the water level stays legible through two cup walls.
    nodes = clear.node_tree.nodes
    links = clear.node_tree.links
    transparent = nodes.new("ShaderNodeBsdfTransparent")
    mix = nodes.new("ShaderNodeMixShader")
    mix.inputs[0].default_value = 0.7
    links.new(surface.outputs[0], mix.inputs[1])
    links.new(transparent.outputs[0], mix.inputs[2])
    links.new(mix.outputs[0], nodes.get("Material Output").inputs["Surface"])
    clear_water = material("Plain water", (0.72, 0.92, 0.98), (1, 1, 1), 0, 0.12)
    clear_water.node_tree.nodes.get("Principled BSDF").inputs["Transmission Weight"].default_value = 0.83
    dye = material("Blue food dye", (0.008, 0.14, 0.68), (1, 1, 1), 0, 0.17)
    green = material("Rippling pale cabbage leaf", (0.49, 0.67, 0.19), (9, 4, 8), 0.026, 0.48)
    rib = material("Ivory vein", (0.88, 0.91, 0.56), (3, 3, 3), 0.008)
    ink = material("Blue in veins", (0.005, 0.24, 0.69), (3, 3, 3), 0.008)
    leaves = []
    for side in (-1, 1):
        cx = side * d["spacing"] / 2
        _cup(cx, cup_r, cup_h, wall, clear)
        water_radius = cup_r * (0.9 + 0.1 * (fill / cup_h)) - wall - 0.04
        _cup(cx, water_radius, fill, 0, dye if side > 0 else clear_water, bottom=wall + 0.03)
        leaves.append(_leaf(cx, d, green, rib, ink if side > 0 else None))
        points = [v.co for v in leaves[-1].data.vertices]
        base = min(v.z for v in points)
        if not isclose(max(v.z for v in points) - base, d["leaf_length"], abs_tol=0.00001):
            raise ValueError("Leaf does not match illustrative length")
        if not wall < base < fill < cup_h:
            raise ValueError("The cut edge must dip below the water")
        for p in points:
            distance = ((p.x - cx) ** 2 + p.y**2) ** 0.5
            inner = cup_r * (0.9 + 0.1 * p.z / cup_h) - wall
            if (p.z <= cup_h and distance + 0.06 >= inner) or (p.z <= fill and distance >= water_radius):
                raise ValueError(
                    f"Leaf at {p.z:.2f} cm and radius {distance:.2f} cm crosses a cup wall or misses the water"
                )
    gap = min(v.co.x for v in leaves[1].data.vertices) - max(v.co.x for v in leaves[0].data.vertices)
    if gap <= 0 or d["spacing"] <= 2 * cup_r:
        raise ValueError("Keep both leaves and cups separate")
    print(
        f"Two {d['leaf_length']:g} cm leaves, {fill:g} cm water levels, {fill - d['leaf_base']:g} cm immersion and {gap:.2f} cm blade gap."
    )

    tray = material("Cream tray", (0.78, 0.67, 0.51), (10, 10, 10), 0.009)
    table = material("Slate blue table", (0.095, 0.19, 0.29), (5, 5, 5), 0.013)
    box("Spill tray", (0, 0, -0.19), (22, 10, 0.38), tray, 0.17)
    box("Table", (0, 0, -0.9), (300, 300, 1), table, 0)
    light((-12, -9, 21), (0, 0, 6), 4100, 16)
    light((10, 6, 15), (0, 0, 7), 1850, 13)
