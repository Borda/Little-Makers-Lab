"""Pose two rubbing hands and check that their palms meet through a short stroke.

Purpose: Illustrate the facing palm surfaces that a child rubs together, with
    sleeves providing orientation at the wrist and space around the loose fingers.
Scope: Make a static, simplified anatomy model in centimetres. The motion check
    uses three illustrative displacements and evaluates only the palm contact.
Usage: Run make model friction-heat or make render friction-heat from the repository root.
Outputs: Add joined hand meshes, their cuffs and the contrasting studio surface.
Failure: Raise an error before publishing if the opposed palm surfaces miss the shared contact plane.
Used by: Standalone builds and cover renders through the shared Blender studio.
"""

from math import isclose, pi

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _oval(name, center, radii, finish):
    """Provide one smooth skin or nail volume in the local hand coordinates."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=20, location=center)
    piece = bpy.context.object
    piece.name = name
    piece.scale = radii
    piece.data.materials.append(finish)
    for face in piece.data.polygons:
        face.use_smooth = True
    return piece


def _hand(palm_size, skin):
    """Join the rounded palm, wrist, thumb and four relaxed fingers into one mesh."""
    palm = box("Upper hand", (0, 0, 0), tuple(palm_size), skin, 0.88)
    bpy.context.view_layer.objects.active = palm
    bpy.ops.object.modifier_apply(modifier=palm.modifiers[0].name)
    thumb = _oval("Thumb", (1.7, -3.48, 0.11), (2.9, 0.97, 0.95), skin)
    thumb.rotation_euler.z = -0.47
    parts = [palm, thumb, _oval("Wrist", (-4.2, 0, 0.06), (3.4, 2.55, 1.15), skin)]
    for name, center, radii in (
        ("Index finger", (5.7, -2.40, 0.24), (3.65, 0.90, 0.81)),
        ("Middle finger", (6.2, -0.58, 0.22), (4.28, 0.91, 0.83)),
        ("Ring finger", (5.8, 1.19, 0.20), (3.92, 0.88, 0.80)),
        ("Little finger", (4.9, 2.78, 0.15), (3.0, 0.74, 0.72)),
    ):
        parts.append(_oval(name, center, radii, skin))

    # Voxel union keeps rounded joints and a single printable silhouette.
    bpy.ops.object.select_all(action="DESELECT")
    for part in parts:
        part.select_set(True)
    bpy.context.view_layer.objects.active = palm
    bpy.ops.object.join()
    remesh = palm.modifiers.new("Continuous hand", "REMESH")
    remesh.mode = "VOXEL"
    remesh.voxel_size = 0.07
    remesh.use_smooth_shade = True
    bpy.ops.object.modifier_apply(modifier=remesh.name)

    # Curve the back of the hand and narrow the wrist while keeping the contact side flat.
    half_length, half_width, half_thickness = (size / 2 for size in palm_size)
    for vertex in palm.data.vertices:
        x, y, z = vertex.co
        if z > 0:
            along = max(0, 1 - (x / half_length) ** 2)
            across = max(0, 1 - (y / half_width) ** 2)
            vertex.co.z += 0.42 * along * across * min(1, z / half_thickness)
        wrist_taper = min(1, max(0, (-x - 2) / half_length))
        vertex.co.y *= 1 - 0.16 * wrist_taper
    return palm


def _contact(obj, x, height, direction):
    """Measure the first mesh surface reached from the space between the palms."""
    inverse = obj.matrix_world.inverted()
    start = inverse @ Vector((x, 0, height - 0.6 * direction))
    ray = inverse.to_3x3() @ Vector((0, 0, direction))
    found, point, _, _ = obj.ray_cast(start, ray)
    if not found:
        raise ValueError(f"{obj.name} misses the contact line at {x} cm")
    return (obj.matrix_world @ point).z


def assemble() -> None:
    """Check stationary and shifted poses, then leave the hands aligned."""
    d = dimensions()
    height = d["contact_height"]
    half_thickness = d["palm_size"][2] / 2
    offsets = d["stroke_offsets"]
    if not offsets[0] < offsets[1] == 0 < offsets[2]:
        raise ValueError("Check both ends of a stroke and the neutral position")
    skin = material("Warm brown skin", (0.50, 0.24, 0.13), (11, 11, 11), 0.014, 0.48)
    knit = material("Ink-blue cotton", (0.03, 0.16, 0.27), (32, 9, 13), 0.035)
    nails = material("Translucent warm nails", (0.58, 0.32, 0.23), (20, 20, 20), 0.008, 0.43)
    desk = material("Muted sea-green tabletop", (0.19, 0.38, 0.39), (10, 10, 10), 0.018)

    upper = _hand(d["palm_size"], skin)
    lower = upper.copy()
    lower.name = "Lower hand"
    lower.scale = (-1, -1, -1)
    bpy.context.collection.objects.link(lower)

    for offset in (offsets[0], offsets[2], offsets[1]):
        upper.location = (offset / 2, 0, height + half_thickness)
        lower.location = (-offset / 2, 0, height - half_thickness)
        bpy.context.view_layer.update()
        for x in (-1.2, 0, 1.2):
            top = _contact(upper, x, height, 1)
            bottom = _contact(lower, x, height, -1)
            if not all(isclose(z, height, abs_tol=0.07) for z in (top, bottom)):
                raise ValueError(f"Palms miss the common contact plane at offset {offset:g} cm")
        print(f"Stroke offset {offset:g} cm: both palms meet at {height:g} cm above the table")

    for hand, side in ((upper, 1), (lower, -1)):
        z = hand.location.z
        # Run the sleeves out of the picture so the hands read as a living pose.
        bpy.ops.mesh.primitive_cone_add(
            vertices=64,
            radius1=3.0,
            radius2=2.3,
            depth=25.2,
            location=(-side * 20.8, 0, z),
            rotation=(0, side * pi / 2, 0),
        )
        sleeve = bpy.context.object
        sleeve.name = "Knit sleeve continuing beyond frame"
        sleeve.scale.x = 0.68
        sleeve.data.materials.append(knit)
        for face in sleeve.data.polygons:
            face.use_smooth = len(face.vertices) == 4
        box("Cotton cuff", (-side * 7.0, 0, z), (2.85, 5.4, 2.7), knit, 0.7)
        for x, y, tip in ((8.45, -2.40, 0.73), (9.50, -0.58, 0.68), (8.80, 1.19, 0.68), (7.02, 2.78, 0.66)):
            _oval("Fingernail", (side * x, side * y, z + side * tip), (0.62, 0.44, 0.07), nails)

    box("Table", (0, 0, -0.6), (160, 140, 1.2), desk, 0.1)
    target = Vector((0, 0, 8))
    light((-30, -15, 38), target, 15500, 25)
    light((26, 13, 30), target, 11200, 24)
