"""Model the paired wet-patch samples and the fanning card on a tabletop.

Purpose: Compare the two test stations visually and check the fabric, plate and fan positions.
Scope: Read centimetres from out/geometry.json. The two dark patches are illustrative placements on cotton.
    Their sizes give the illustrator a visual example. Drying time and patch width require a physical trial.
Usage: Run make model drying-wind or make render drying-wind from the repository root.
Outputs: Add glazed saucers, cotton samples, stylised wet patches and the fanning card to the shared studio.
    Print the separation, fanning distance and geometric size of each sample.
Failure: Raise ValueError if the samples overlap, the cloth leaves its saucer or a patch spills outside its cloth.
Used by: tools/studio.py during model preparation and publication.
"""

from math import cos, isclose, pi, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _bounds(obj):
    """Measure the three world-space extents of the object's mesh."""
    bpy.context.view_layer.update()
    corners = [obj.matrix_world @ Vector(vertex) for vertex in obj.bound_box]
    return tuple((min(axis), max(axis)) for axis in zip(*corners))


def _saucer(x, radius, height, glaze):
    """Revolve a section with a flat seat for the cloth and an upturned rim."""
    profile = [
        (0.01, 0),
        (0.64, 0),
        (0.76, 0.20),
        (0.96, 0.76),
        (1, 0.94),
        (0.99, 1),
        (0.96, 1),
        (0.88, 0.67),
        (0.73, 0.36),
        (0.01, 0.36),
    ]
    steps = 96
    vertices = [
        (x + cos(i * 2 * pi / steps) * radius * r, sin(i * 2 * pi / steps) * radius * r, z * height)
        for r, z in profile
        for i in range(steps)
    ]
    faces = [
        (j * steps + i, j * steps + (i + 1) % steps, (j + 1) * steps + (i + 1) % steps, (j + 1) * steps + i)
        for j in range(len(profile) - 1)
        for i in range(steps)
    ]
    faces.extend([tuple(reversed(range(steps))), tuple(range((len(profile) - 1) * steps, len(profile) * steps))])
    mesh = bpy.data.meshes.new("Turned ceramic saucer")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    dish = bpy.data.objects.new("Glazed saucer", mesh)
    bpy.context.collection.objects.link(dish)
    dish.data.materials.append(glaze)
    for face in mesh.polygons[:-2]:
        face.use_smooth = True
    return dish


def _wet_patch(x, z, radius, wet):
    """Lay an irregular shaded patch just above the cotton surface."""
    vertices = [(x, 0, z)]
    for i in range(64):
        angle = 2 * pi * i / 64
        edge = radius * (1 + 0.075 * cos(5 * angle) + 0.053 * sin(7 * angle))
        vertices.append((x + edge * cos(angle), 0.85 * edge * sin(angle), z))
    faces = [(0, i, 1 + i % 64) for i in range(1, 65)]
    mesh = bpy.data.meshes.new("Darkened cotton")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    patch = bpy.data.objects.new("Illustrative wet patch", mesh)
    bpy.context.collection.objects.link(patch)
    patch.data.materials.append(wet)
    return patch


def assemble() -> None:
    """Place matching samples at equal heights and fan outward on the left."""
    d = dimensions()
    glaze = material("Sage ceramic glaze", (0.105, 0.44, 0.43), (11, 11, 11), 0.02, 0.3)
    cotton = material("Light woven cotton", (0.79, 0.70, 0.49), (82, 72, 7), 0.045)
    wet = material("Darkened wet cotton", (0.29, 0.26, 0.14), (86, 74, 9), 0.036)
    height, width, thickness = d["saucer_height"], d["cloth_width"], d["cloth_thickness"]
    centres = []
    floor = height * 0.36
    for side, radius in zip((-1, 1), d["patch_radii"], strict=True):
        x = side * d["separation"] / 2
        dish = _saucer(x, d["saucer_radius"], height, glaze)
        cloth = box("Cotton square", (x, 0, floor + thickness / 2), (width, width, thickness), cotton, 0.045)
        patch = _wet_patch(x, floor + thickness + 0.008, radius, wet)
        dish_limits, cloth_limits, patch_limits = map(_bounds, (dish, cloth, patch))
        centre = sum(dish_limits[0]) / 2
        centres.append(centre)
        if not (
            isclose(centre, sum(cloth_limits[0]) / 2, abs_tol=1e-5)
            and isclose(cloth_limits[2][0], floor, abs_tol=1e-5)
            and all(isclose(hi - lo, width, abs_tol=1e-5) for lo, hi in cloth_limits[:2])
            and width / 2 * 2**0.5 < d["saucer_radius"] * 0.73
            and all(c0 < p0 < p1 < c1 for (c0, c1), (p0, p1) in zip(cloth_limits[:2], patch_limits[:2], strict=True))
            and patch_limits[2][0] > cloth_limits[2][1]
        ):
            raise ValueError("Centre the cotton on the flat saucer seat and keep the patch inside it")
        print(
            f"Sample seated: {width:g} x {width:g} cm; illustrative patch span {patch_limits[0][1] - patch_limits[0][0]:.2f} cm"
        )
    speed_card = material("Dusty blue fanning card", (0.082, 0.25, 0.43), (22, 22, 22), 0.021)
    size = d["fan_width"]
    fan_x = centres[0] + d["fan_distance"]
    fan = box(
        "Card held to fan away from control saucer", (fan_x, 0, size / 2 + 0.75), (0.15, size, size), speed_card, 0.04
    )
    fan_x = sum(_bounds(fan)[0]) / 2
    if not (
        isclose(centres[1] - centres[0], d["separation"], abs_tol=1e-5)
        and isclose(fan_x - centres[0], d["fan_distance"], abs_tol=1e-5)
        and centres[0] < fan_x < centres[1]
    ):
        raise ValueError("Place the fan between the dishes so it can move air away from the control")
    print(
        f"Test station: saucer centres {centres[1] - centres[0]:g} cm apart, fan {fan_x - centres[0]:g} cm from the left cloth"
    )
    table = material("Light grey tabletop", (0.63, 0.67, 0.72), (8, 8, 8), 0.02)
    box("Table", (0, 0, -0.5), (103, 85, 1), table, 0.3)
    light((-20, -17, 36), (0, 0, 0), 12000, 25)
    light((25, 13, 30), (0, 0, 0), 6200, 29)
