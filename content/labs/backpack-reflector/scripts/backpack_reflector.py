"""Check a reflector mounted on a rucksack and the three torch positions around it.

Purpose: Give the illustration and trial distances one dimensioned geometric reference.
Scope: Read centimetres from out/geometry.json. The three torch lenses follow an arc centred on one patch and point toward it. The model describes placement and direction. It does not simulate retroreflection or predict visible brightness.
Usage: Run make model backpack-reflector or make render backpack-reflector from the project root.
Outputs: Link the rucksack, retroreflective patch, torch trial meshes and tabletop into the scene. The opening camera shows the rucksack so that the patch is recognisable.
Failure: Reject incomplete patch support or an inaccurate torch offset, range or aim before saving.
Used by: The shared Blender studio and the rucksack reflector PDF openings.
"""

from math import degrees, isclose, pi, sqrt

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def assemble() -> None:
    """Place the patch on the bag and check every torch lens at the chosen eye-height range."""
    d = dimensions()
    width, depth, height = d["bag_width"], d["bag_depth"], d["bag_height"]
    canvas = material("Blue canvas", (0.025, 0.14, 0.27), (10, 10, 11), 0.022)
    front = material("Blue canvas front pocket", (0.035, 0.25, 0.37), (10, 10, 11), 0.016)
    binding = material("Terracotta zipper and webbing", (0.57, 0.15, 0.065), (7, 7, 9), 0.025)
    silver = material("Silver retroreflective fabric", (0.81, 0.87, 0.92), (13, 13, 13), 0.016, 0.44)
    box("Canvas bag shell", (0, 0, height / 2), (width, depth, height), canvas, 4.8)
    pocket = box("Front pocket", (0, -depth / 2, 12.5), (width - 4, 4, 22), front, 2)
    box("Pocket zipper", (0, -depth / 2 - 2, 10), (width - 9, 0.38, 0.65), binding, 0.14)
    box("Zipper tab", (6, -depth / 2 - 2.45, 9), (0.65, 0.6, 2.2), binding, 0.16)
    for strap_x in (-8, 8):
        box("Shoulder strap", (strap_x, depth / 2, height / 2), (4.1, 3.2, height - 4), binding, 1.1)
    bpy.ops.mesh.primitive_torus_add(
        location=(0, 1.4, height - 0.35), rotation=(pi / 2, 0, 0), major_radius=3, minor_radius=0.48
    )
    handle = bpy.context.object
    handle.name = "Top grab handle"
    handle.scale.x = 1.55
    handle.data.materials.append(binding)
    for face in handle.data.polygons:
        face.use_smooth = True

    thickness = d["patch_thickness"]
    pocket_face = pocket.location.y - pocket.dimensions.y / 2
    patch = box(
        "Reflector patch",
        (0, pocket_face - thickness / 2, d["patch_center"]),
        (d["patch_width"], thickness, d["patch_height"]),
        silver,
        0.04,
    )
    if not isclose(patch.location.y + patch.dimensions.y / 2, pocket_face, abs_tol=0.00001):
        raise ValueError("Reflector must sit flush against the pocket")
    if patch.dimensions.x + 4 >= pocket.dimensions.x or patch.location.z + patch.dimensions.z / 2 >= 21.5:
        raise ValueError("Reflector must fit within the flat front of the pocket")
    target = patch.location - Vector((0, thickness / 2, 0))
    distance = d["range"]
    view_ray = Vector((0, -distance, 0))
    torch_shell = material("Torch casing", (0.06, 0.08, 0.12), (15, 15, 15), 0.009, 0.32)
    for offset in d["offsets"]:
        # Equalise torch-to-patch distance at all offsets, even as the torch moves closer in depth.
        lens = target + Vector((offset, -sqrt(distance**2 - offset**2), 0))
        aim = (target - lens).normalized()
        length = d["torch_length"]
        body_center = lens - aim * length / 2
        bpy.ops.mesh.primitive_cylinder_add(radius=d["torch_radius"], depth=length, location=body_center)
        torch = bpy.context.object
        torch.name = f"Torch position {offset:g} cm sideways"
        torch.rotation_euler = aim.to_track_quat("Z", "Y").to_euler()
        torch.data.materials.append(torch_shell)
        bpy.context.view_layer.update()
        actual_lens = torch.matrix_world @ Vector((0, 0, max(v.co.z for v in torch.data.vertices)))
        direction = torch.matrix_world.to_quaternion() @ Vector((0, 0, 1))
        hit = actual_lens + direction * distance
        if (hit - target).length > 0.0001 or not isclose(actual_lens.x - target.x, offset, abs_tol=0.0001):
            raise ValueError(f"Torch {offset:g} cm off-centre misses its range or aim")
        torch.hide_render = True
        torch.hide_set(True)
        angle = degrees((actual_lens - target).angle(view_ray))
        print(f"Torch {offset:g} cm sideways, {distance:g} cm from patch, {angle:.2f}° from view")

    backdrop = material("Pale natural desk", (0.55, 0.61, 0.61), (9, 6, 12), 0.015)
    box("Desk", (0, 0, -1), (200, 180, 2), backdrop, 0)
    for position, power, size in [((-37, -34, 56), 24000, 25), ((29, 10, 48), 11000, 27)]:
        light(position, (0, 0, 17), power, size)
