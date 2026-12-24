"""Stand one potted basil plant on a table with a leaf that a child can sniff and rub.

Purpose: Show the untouched plant before the test and check that its lowest leaf is easy to reach.
Scope: Illustrate one kitchen basil plant with four pairs of leaves in centimetres. Real plants are bushier and
    differ in size. The model says nothing about the strength of the scent.
Usage: Run make model scented-leaf-rub or make render scented-leaf-rub from the repository root.
Outputs: Add the pot, soil, stem, leaves, pencil, table and lighting to the shared studio scene.
Failure: Raise ValueError if the tested leaf is too short for two fingertips, stays above the pot, or has no
    room for fingers around it, or if the pencil touches the pot.
Used by: tools/studio.py prepares the lab opening and preview in Blender from this assembly.
"""

from math import cos, pi, radians, sin

import bpy
from geometry import check_length, flat_disc, mesh_extent, mesh_object, smooth_cylinder
from studio import box, dimensions, light, material


def _leaf(place: list, stem: bpy.types.Material, skin: bpy.types.Material) -> bpy.types.Object:
    """Shape one smooth basil blade on its stalk, starting on the stem axis."""
    height, turn, stalk, length = place
    rows, columns = 40, 9
    vertices, faces = [], []
    for row in range(rows + 1):
        t = row / rows
        half = max(0.012, 0.34 * length * sin(pi * t**0.85) ** 0.75)
        rise = 0.35 * stalk + length * (0.16 * sin(pi * t) - 0.12 * t)
        for column in range(columns):
            side = 2 * column / (columns - 1) - 1
            cup = 0.10 * length * side**2 * sin(pi * t)
            vertices.append((stalk + length * t, side * half, rise + cup))
            if row and column:
                k = len(vertices) - 1
                faces.append((k - columns - 1, k - 1, k, k - columns))
    blade = mesh_object("Basil leaf", vertices, faces, skin)
    middle = [vertices[columns * row + columns // 2] for row in range(rows + 1)]
    rib = bpy.data.curves.new("Leaf stalk and midrib", "CURVE")
    rib.dimensions = "3D"
    rib.bevel_depth = 0.09
    line = rib.splines.new("POLY")
    line.points.add(rows + 1)
    for index, (point, spot) in enumerate(zip(line.points, [(0, 0, 0), *middle], strict=True)):
        point.co = (spot[0], spot[1], spot[2] + 0.01, 1)
        point.radius = 1 if index < 2 else 0.5 * (1 - index / (rows + 3))
    rib.materials.append(stem)
    cord = bpy.data.objects.new(rib.name, rib)
    bpy.context.collection.objects.link(cord)
    for face in blade.data.polygons:
        face.use_smooth = True
    for part in (blade, cord):
        part.location.z = height
        part.rotation_euler.z = radians(turn)
    return blade


def _pot(d: dict) -> None:
    """Turn a tapered pot with a rounded rim and fill it with soil."""
    clay = material("Terracotta clay", (0.62, 0.22, 0.10), (5, 5, 5), 0.01)
    soil = material("Potting soil", (0.066, 0.031, 0.015), (4, 4, 4), 0.2)
    radius, height, rim = d["pot_radius"], d["pot_height"], d["rim"]
    profile = [(0, 0), (0.72 * radius, 0), (radius - rim, height - 2), (radius, height - 2), (radius, height)]
    profile += [(radius - rim, height), (radius - rim, d["soil_height"] - 0.5)]
    around = 96
    points = [
        (r * cos(2 * pi * j / around), r * sin(2 * pi * j / around), z) for r, z in profile for j in range(around)
    ]
    faces = [
        (i * around + j, i * around + (j + 1) % around, (i + 1) * around + (j + 1) % around, (i + 1) * around + j)
        for i in range(len(profile) - 1)
        for j in range(around)
    ]
    mesh_object("Pot", points, faces, clay)
    flat_disc("Soil", (0, 0, d["soil_height"] - 0.25), radius - rim, 0.5, soil)


def _pencil(d: dict) -> tuple[float, float]:
    """Lay a sharpened pencil on the table to the right of the pot and return its extent along x."""
    length, radius = d["pencil_length"], 0.38
    paint = material("Yellow lacquer", (0.85, 0.52, 0.05), (9, 9, 9), 0.002)
    wood = material("Cedar wood", (0.78, 0.55, 0.34), (9, 9, 9), 0.004)
    lead = material("Graphite", (0.05, 0.05, 0.055), (9, 9, 9), 0.002)
    left, y = 7.5, -4.0
    ends: list[float] = []
    for name, start, span, wide, narrow, skin in (
        ("Pencil tip", 0, 0.5, 0.03, 0.12, lead),
        ("Pencil point", 0.5, 1.1, 0.12, radius, wood),
        ("Pencil shaft", 1.6, length - 1.6, radius, radius, paint),
    ):
        bpy.ops.mesh.primitive_cone_add(
            vertices=6,
            radius1=wide,
            radius2=narrow,
            depth=span,
            location=(left + start + span / 2, y, radius),
            rotation=(0, pi / 2, 0),
        )
        part = bpy.context.object
        part.name = name
        part.data.materials.append(skin)
        ends += mesh_extent(part, 0)
    return min(ends), max(ends)


def assemble() -> None:
    """Build the plant and check that two fingers and a nose reach the lowest leaf."""
    d = dimensions()
    green = material("Leaf blade", (0.10, 0.36, 0.045), (7, 7, 7), 0.02, 0.45)
    stem = material("Leaf stem", (0.30, 0.52, 0.12), (15, 15, 15), 0.01)
    _pot(d)
    bottom, top = d["soil_height"] - 0.2, d["stem_top"]
    smooth_cylinder("Main stem", (0, 0, (bottom + top) / 2), d["stem_radius"], top - bottom, stem, sides=32)
    blades = [_leaf(place, stem, green) for place in d["leaves"]]
    bpy.context.view_layer.update()

    tested, length = blades[0], d["leaves"][0][3]
    left, right = mesh_extent(tested, 0)
    check_length("Tested leaf", right - left, length)
    if length < 2 * d["fingertip_width"]:
        raise ValueError("The tested leaf must stick out beyond the two fingertips that rub it")
    reach = -d["pot_radius"] - left
    if reach < d["fingertip_width"]:
        raise ValueError("The tested leaf must reach past the rim of the pot")
    low, high = mesh_extent(tested, 2)
    above = min(mesh_extent(leaf, 2)[0] for leaf in blades[2:]) - high
    below = low - d["pot_height"]
    if min(above, below) < d["finger_room"]:
        raise ValueError("Fingers need free room above and below the tested leaf")
    start, end = _pencil(d)
    if start <= d["pot_radius"]:
        raise ValueError("The pencil must lie clear of the pot")

    beech = material("Pale beech table", (0.86, 0.68, 0.46), (0.2, 14, 10), 0.012)
    box("Table", (0, 0, -1), (110, 80, 2), beech, 0.1)
    light((-22, -24, 34), (0, 0, 9), 8200, 18)
    light((24, 10, 26), (0, 0, 9), 3600, 16)
    print(
        f"Tested leaf {right - left:.1f} cm long, {reach:.1f} cm past the rim; free room {above:.1f} cm above and "
        f"{below:.1f} cm below; pencil {end - start:.1f} cm"
    )
