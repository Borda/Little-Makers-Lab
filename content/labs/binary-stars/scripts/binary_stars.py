"""Build the clay binary-star model and check the three balance positions.

Purpose: Model the straw, clay balls and supporting fingertip for the opening illustration.
Scope: Use centimetres from dimensions.yaml. Equal-density, equal-size portions are represented by uniform spheres.
Usage: Run make model binary-stars from the repository root to verify fit.
Outputs: Save a Blender scene showing the first, equal pair with the two spare balls and report the two centre-to-pivot distances for each mass pair.
Failure: Raise if the ball centres no longer fit the straw, if the arms do not balance, or if contact misses the model.
Used by: The binary-stars lab and the shared graphics workflow.
"""

from math import isclose, pi

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _ellipsoid(name: str, center: tuple, radii: tuple, finish: bpy.types.Material) -> bpy.types.Object:
    """Place a smooth clay shape with the given axes."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, radius=1, location=center)
    shape = bpy.context.object
    shape.name = name
    shape.scale = radii
    shape.data.materials.append(finish)
    for face in shape.data.polygons:
        face.use_smooth = True
    return shape


def _limb(start: tuple, end: tuple, thick: float, thin: float) -> list[bpy.types.Object]:
    """Lay a chain of overlapping balls from start to end, one stretch of a finger or an arm."""
    first, last = Vector(start), Vector(end)
    count = max(2, int((last - first).length / (min(thick, thin) * 0.25)))
    balls = []
    for i in range(count + 1):
        share = i / count
        radius = thick + (thin - thick) * share
        bpy.ops.mesh.primitive_uv_sphere_add(
            segments=24, ring_count=16, radius=radius, location=first.lerp(last, share)
        )
        balls.append(bpy.context.object)
    return balls


def _pointing_hand(x: float, height: float, finish: bpy.types.Material) -> bpy.types.Object:
    """Join finger, fist, thumb and forearm into one skin and rest its fingertip against the given height."""
    parts = _limb((x, -0.55, 4.6), (x, -0.25, 6.6), 0.78, 0.7) + _limb((x, -0.25, 6.6), (x, 0, 8.1), 0.7, 0.6)
    for offset, tall in ((1.35, 4.5), (2.6, 4.3), (3.7, 4.0)):
        parts += _limb((x + offset, -0.4, tall), (x + offset, -2.0, tall - 0.1), 0.74, 0.68)
        parts += _limb((x + offset, -2.0, tall - 0.1), (x + offset - 0.1, -1.9, tall - 1.4), 0.68, 0.6)
    parts += _limb((x + 0.1, -0.6, 4.2), (x + 0.9, -1.0, 2.2), 1.0, 1.2)
    parts += _limb((x + 3.2, -0.6, 3.6), (x + 2.2, -1.0, 2.2), 1.0, 1.2)
    parts += _limb((x + 1.5, -0.7, 3.9), (x + 1.6, -1.1, 2.3), 1.1, 1.3)
    parts += _limb((x - 0.1, -1.4, 2.5), (x - 0.1, -2.4, 3.5), 0.85, 0.7)
    parts += _limb((x - 0.1, -2.4, 3.5), (x + 1.5, -3.0, 3.8), 0.7, 0.58)
    parts += _limb((x + 1.6, -1.2, 2.2), (x + 2.0, -4.5, 1.75), 1.5, 1.45)
    parts += _limb((x + 2.0, -4.5, 1.75), (x + 4.0, -17, 2.2), 1.45, 2.1)
    bpy.ops.object.select_all(action="DESELECT")
    for part in parts:
        part.select_set(True)
    hand = parts[0]
    bpy.context.view_layer.objects.active = hand
    bpy.ops.object.join()
    hand.name = "Pointing hand"
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    skin = hand.modifiers.new("One skin", "REMESH")
    skin.mode, skin.voxel_size = "VOXEL", 0.08
    soft = hand.modifiers.new("Soft creases", "SMOOTH")
    soft.factor, soft.iterations = 0.5, 6
    for name in (skin.name, soft.name):
        bpy.ops.object.modifier_apply(modifier=name)
    hand.data.materials.clear()
    hand.data.materials.append(finish)
    for face in hand.data.polygons:
        face.use_smooth = True
    hand.location.z = height - max(vertex.co.z for vertex in hand.data.vertices)
    return hand


def assemble() -> None:
    """Place the two star centres on the straw ends and measure the balanced assembly."""
    d = dimensions()
    length, tube_radius = d["straw_length"], d["straw_radius"]
    one = d["unit_radius"]
    elevation = d["model_height"]
    straw_mass = d["straw_mass_ratio"]
    clay = material("Red clay", (0.62, 0.12, 0.07), (6, 6, 6), 0.022)
    pale_clay = material("Yellow clay", (0.90, 0.56, 0.06), (6, 6, 6), 0.022)
    paper = material("Cream paper straw", (0.85, 0.79, 0.63), (14, 14, 14), 0.009)
    table = material("Blue grey table", (0.34, 0.48, 0.53), (9, 9, 9), 0.015)
    skin = material("Hand", (0.63, 0.36, 0.23), (20, 20, 20), 0.012)
    line = material("Pencil mark", (0.15, 0.13, 0.12), (20, 20, 20), 0.004)
    box("Table", (0, 0, -0.5), (105, 100, 1), table, 0.1)
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=tube_radius, depth=length, location=(0, 0, elevation))
    straw = bpy.context.object
    straw.name = "Paper straw"
    straw.rotation_euler.y = pi / 2
    straw.data.materials.append(paper)
    bpy.context.view_layer.update()
    corners = [straw.matrix_world @ Vector(vertex) for vertex in straw.bound_box]
    ends = [min(v.x for v in corners), max(v.x for v in corners)]
    underside = min(v.z for v in corners)

    for count in d["left_portions"]:
        left_r = one * count ** (1 / 3)
        left = _ellipsoid("Left clay star", (ends[0], 0, elevation), (left_r,) * 3, clay)
        right = _ellipsoid("Right clay star", (ends[1], 0, elevation), (one,) * 3, pale_clay)
        # Each straw end is embedded to its ball centre. Its own mass acts at its midpoint.
        pivot = (left.location.x * count + right.location.x) / (count + 1 + straw_mass)
        left_arm, right_arm = pivot - left.location.x, right.location.x - pivot
        moment = -left_arm * count + right_arm - pivot * straw_mass
        if not isclose(right_arm + left_arm, length, abs_tol=0.0001) or not isclose(moment, 0, abs_tol=0.0001):
            raise ValueError("The checked stars do not balance at their expected points")
        if not (tube_radius < one <= left_r < left_arm and one < right_arm):
            raise ValueError("The straw ends and fingertip require clearance from the opposite clay star")
        print(
            f"{count}:1 portions: measured centre spacing {length:g} cm; arm lengths {left_arm:.2f} and {right_arm:.2f} cm"
        )
        if count == 1:
            display_pivot = pivot
        else:
            bpy.data.objects.remove(left, do_unlink=True)
            bpy.data.objects.remove(right, do_unlink=True)

    # The upright index finger supports the straw from below and the forearm lies along the table.
    hand = _pointing_hand(display_pivot, underside, skin)
    box("Balance mark", (display_pivot, 0, elevation + tube_radius), (0.12, 0.3, 0.012), line, 0)
    bpy.context.view_layer.update()
    top = max((hand.matrix_world @ vertex.co).z for vertex in hand.data.vertices)
    if not isclose(top, underside, abs_tol=1e-4):
        raise ValueError("Finger must contact the underside at the balance point")
    for x, y in ((5.2, 3.4), (8.0, 2.2)):
        _ellipsoid("Spare clay ball", (x, y, one), (one,) * 3, clay)
    light((-12, -14, 23), (0, 0, 3), 5700, 18)
    light((10, 12, 14), (0, 0, 3), 2500, 14)
