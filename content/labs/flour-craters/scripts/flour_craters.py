"""Build the sand tray and check the three release heights above its surface.

Purpose: Model a single experiment station with the sand tray, rubber ball and ruler.
Scope: Dimensions supplied through the shared studio use centimetres. The rendered surface is a schematic crater.
    It depicts how to approach a measurement and does not compute the outcome of an impact.
Usage: Run make model flour-craters from the repository root to verify fit and save the scene.
Outputs: Populate the Blender studio with the tray and print measurements of its working depth, rim clearance
    and the bottom of the ball at each release position.
Failure: Raise an error before publishing a scene if the tray and ruler cannot accommodate the marked setup.
Used by: The flour-craters card's geometry check and rendered opening.
"""

from math import exp, hypot, isclose

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _bed(width: float, length: float, top: float, radius: float, depth: float, finish: bpy.types.Material) -> None:
    """Shape the illustrative crater and lip with a fitted height field."""
    nx, ny = 121, 81
    vertices = []
    for row in range(ny):
        y = length * (row / (ny - 1) - 0.5)
        for column in range(nx):
            x = width * (column / (nx - 1) - 0.5)
            r = hypot(x, y) / radius
            # The floor rises towards the lip. Beyond it the surface returns to tray level.
            hollow = depth * max(0.0, 1 - r**2) ** 2
            lip = depth * 0.23 * exp(-(((r - 1) / 0.21) ** 2))
            vertices.append((x, y, top - hollow + lip))
    faces = [(i, i + 1, i + nx + 1, i + nx) for i in range(nx * (ny - 1)) if (i + 1) % nx]
    mesh = bpy.data.meshes.new("Illustrative crater")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    bed = bpy.data.objects.new("Sand bed", mesh)
    bpy.context.collection.objects.link(bed)
    bed.data.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = True


def assemble() -> None:
    """Fit the tray, sand and measuring tools and confirm the recorded release points."""
    d = dimensions()
    width, length, inner_height = d["tray"]
    wall, depth = d["tray_wall"], d["sand_depth"]
    radius, pit = d["example_radius"], d["example_depth"]
    sand_level = wall + depth
    grain = (25, 25, 25)
    table = material("Dusty violet tabletop", (0.25, 0.22, 0.32), (9, 9, 9), 0.01)
    plastic = material("Blue plastic", (0.055, 0.34, 0.49), (7, 7, 7), 0.017, 0.38)
    sand = material("Damp play sand", (0.65, 0.43, 0.25), (36, 36, 36), 0.055)
    rubber = material("Terracotta rubber", (0.71, 0.20, 0.083), grain, 0.045)
    wood = material("Beech ruler", (0.77, 0.57, 0.34), (9, 20, 18), 0.008)
    ink = material("Ink", (0.08, 0.075, 0.057), grain, 0.003)
    box("Table", (0, 0, -0.5), (110, 100, 1), table, 0.1)
    floor = box("Tray bottom", (0, 0, wall / 2), (width + 2 * wall, length + 2 * wall, wall), plastic, 0.12)
    z = wall + inner_height / 2
    for side in (-1, 1):
        box("Short wall", (side * (width + wall) / 2, 0, z), (wall, length, inner_height), plastic, 0.12)
        box("Long wall", (0, side * (length + wall) / 2, z), (width + 2 * wall, wall, inner_height), plastic, 0.12)
    if not 0 < pit < depth < inner_height or 2 * radius > min(width, length) / 2:
        raise ValueError("The tray cannot contain the sand bed and example crater")
    _bed(width, length, sand_level, radius, pit, sand)

    ruler_length, ruler_width, ruler_depth = d["ruler"]
    ruler_y = -length / 2 - wall - ruler_width / 2 - 1
    rule = box("Ruler", (0, ruler_y, ruler_depth / 2), tuple(d["ruler"]), wood, 0.09)
    for mark in range(1, int(ruler_length) * 2):
        tick_length = 1.18 if mark % 2 == 0 else 0.62
        x = (mark - ruler_length) / 2
        y = ruler_y - (ruler_width - tick_length) / 2 + 0.14
        box("Ruler graduation", (x, y, ruler_depth + 0.004), (0.027, tick_length, 0.008), ink, 0)

    ball_radius = d["ball_diameter"] / 2
    bpy.ops.mesh.primitive_uv_sphere_add(radius=ball_radius, segments=64, ring_count=32)
    ball = bpy.context.object
    ball.name = "Rubber ball"
    ball.data.materials.append(rubber)
    for face in ball.data.polygons:
        face.use_smooth = True
    for height in d["release_heights"]:
        ball.location = (0, 0, sand_level + height + ball_radius)
        bottom = ball.location.z + min(v.co.z for v in ball.data.vertices)
        separation = bottom - floor.dimensions.z - depth
        if not isclose(separation, height, abs_tol=0.00001) or not 0 < separation <= rule.dimensions.x:
            raise ValueError(f"Ball bottom sets an unusable release height of {separation:g} cm")
        print(f"Release at {separation:.2f} cm above sand, same {ball.dimensions.z:.2f} cm ball")
    x, y = d["ball_after_drop"]
    if hypot(x, y) - ball_radius <= radius or abs(x) + ball_radius >= width / 2 or abs(y) + ball_radius >= length / 2:
        raise ValueError("The parked ball must clear the crater and walls")
    ball.location = (x, y, sand_level + ball_radius)
    strip_length, strip_width = d["paper_strip"]
    if not 2 * radius < strip_length < min(width, length) or strip_width >= radius:
        raise ValueError("The paper strip must span the crater, fit the tray and leave the crater visible")
    print(f"Paper strip {strip_length:g} × {strip_width:g} cm spans the {2 * radius:g} cm example crater")
    print(
        f"Tray {width:g} × {length:g} cm, sand {depth:g} cm ({width * length * depth / 1000:g} L),"
        f" rim {inner_height - depth:g} cm above sand"
    )
    target = Vector((0, -1.7, 2.4))
    light((-20, -23, 24), target, 8600, 25)
    light((25, 14, 26), target, 4000, 25)
