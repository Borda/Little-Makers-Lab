"""Check a reflector on a rucksack, the paper beside it and three hand-held torch places.

Purpose: Give the illustrations and trial distances one dimensioned geometric reference.
Scope: Read centimetres from out/geometry.json. The bag leans on a chair. A seated child holds the torch at the cheek, at the shoulder and at arm's length. The model describes placement and direction. It does not simulate retroreflection or predict visible brightness.
Usage: Run make model backpack-reflector or make render backpack-reflector from the project root.
Outputs: Link the chair, rucksack, retroreflective patch, taped paper, hidden torches and floor into the scene.
Failure: Reject a patch or paper that overlaps or leaves the pocket, a bag off its chair or a torch place that changes the distance too much before saving.
Used by: The shared Blender studio and the rucksack reflector PDF openings.
"""

from math import degrees, isclose, pi

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _chair(d: dict, back: float) -> None:
    """Stand a wooden chair under the bag with its back touching the shoulder straps."""
    wood = material("Beech wood", (0.6, 0.36, 0.17), (3, 3, 26), 0.02)
    width, depth, seat = d["chair_width"], d["chair_depth"], d["seat_height"]
    middle = back + 3 - depth / 2
    box("Chair seat", (0, middle, -2), (width, depth, 4), wood, 1)
    for side in (-1, 1):
        x = side * (width / 2 - 2.5)
        box("Chair front leg", (x, middle - depth / 2 + 3, -seat / 2 - 2), (4, 4, seat - 4), wood, 0.5)
        box(
            "Chair rear post",
            (x, back + 1.5, (d["back_height"] - seat) / 2),
            (4, 3, seat + d["back_height"]),
            wood,
            0.5,
        )
    for height in (12, 24, 36):
        box("Chair back rail", (0, back + 1.5, height), (width - 6, 2.2, 6), wood, 0.6)
    if d["bag_width"] > width - 6 or d["bag_depth"] + 5 > depth:
        raise ValueError("The bag must stand on the seat and lean on the chair back")


def _torches(d: dict, target: Vector) -> None:
    """Aim a hidden torch from each hand place and report its distance and angle seen from the patch."""
    shell = material("Torch casing", (0.06, 0.08, 0.12), (15, 15, 15), 0.009, 0.32)
    eye = Vector((target.x, target.y - d["range"], d["eye_height"] - d["seat_height"]))
    for place, (side, down) in d["torch_places"].items():
        lens = eye + Vector((side, 0, -down))
        path = lens - target
        bpy.ops.mesh.primitive_cylinder_add(radius=1.4, depth=10, location=lens + path.normalized() * 5)
        torch = bpy.context.object
        torch.name = f"Torch at the {place}"
        torch.rotation_euler = path.to_track_quat("Z", "Y").to_euler()
        torch.data.materials.append(shell)
        torch.hide_render = True
        torch.hide_set(True)
        change = path.length / (eye - target).length - 1
        if abs(change) > 0.05:
            raise ValueError(f"Torch at the {place} changes its distance by more than a twentieth")
        angle = degrees(path.angle(eye - target))
        print(f"Torch at the {place}, {path.length:.1f} cm from patch, {angle:.1f}° from the line of sight")


def assemble() -> None:
    """Stand the bag on the chair, fix the patch and the paper and check every torch place."""
    d = dimensions()
    width, depth, height = d["bag_width"], d["bag_depth"], d["bag_height"]
    canvas = material("Blue canvas", (0.025, 0.14, 0.27), (10, 10, 11), 0.022)
    front = material("Blue canvas front pocket", (0.035, 0.25, 0.37), (10, 10, 11), 0.016)
    binding = material("Terracotta zipper and webbing", (0.57, 0.15, 0.065), (7, 7, 9), 0.025)
    silver = material("Silver retroreflective fabric", (0.36, 0.42, 0.48), (13, 13, 13), 0.016, 0.38)
    box("Canvas bag shell", (0, 0, height / 2), (width, depth, height), canvas, 4.8)
    pocket = box("Front pocket", (0, -depth / 2, 12.5), (width - 4, 4, 22), front, 2)
    box("Pocket zipper", (0, -depth / 2 - 2, 8), (width - 9, 0.38, 0.65), binding, 0.14)
    box("Zipper tab", (6, -depth / 2 - 2.45, 7), (0.65, 0.6, 2.2), binding, 0.16)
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
        (d["patch_x"], pocket_face - thickness / 2, d["patch_center"]),
        (d["patch_width"], thickness, d["patch_height"]),
        silver,
        0.04,
    )
    if not isclose(patch.location.y + patch.dimensions.y / 2, pocket_face, abs_tol=0.00001):
        raise ValueError("Reflector must sit flush against the pocket")
    side, paper_x, middle = d["paper_side"], d["paper_x"], d["patch_center"]
    white = material("White paper", (0.94, 0.93, 0.88), (24, 24, 24), 0.004)
    tape = material("Yellow paper tape", (0.92, 0.62, 0.09), (19, 19, 19), 0.01)
    box("Paper square", (paper_x, pocket_face - 0.03, middle), (side, 0.06, side), white, 0)
    for edge in (-1, 1):
        box("Tape strip", (paper_x, pocket_face - 0.09, middle + edge * side / 2), (5, 0.06, 1.8), tape, 0)
    gap = (paper_x - side / 2) - (d["patch_x"] + d["patch_width"] / 2)
    reach = max(paper_x + side / 2, d["patch_width"] / 2 - d["patch_x"])
    if gap < 1 or reach > pocket.dimensions.x / 2 - 1 or middle + side / 2 > 21.5:
        raise ValueError("Reflector and paper must lie side by side on the flat front of the pocket")
    print(f"Paper {side:g} cm, {gap:.1f} cm beside the {d['patch_width']:g} × {d['patch_height']:g} cm patch")
    print(f"Patch {d['seat_height'] + middle:g} cm above the floor, eyes {d['eye_height']:g} cm")
    _torches(d, patch.location - Vector((0, thickness / 2, 0)))
    _chair(d, depth / 2 + 1.6)

    ground = material("Pale floor", (0.55, 0.61, 0.61), (9, 6, 12), 0.015)
    box("Floor", (0, 0, -d["seat_height"] - 1), (420, 380, 2), ground, 0)
    for position, power, size in [((-70, -90, 95), 90000, 45), ((70, -30, 80), 40000, 50)]:
        light(position, (0, 0, 12), power, size)
