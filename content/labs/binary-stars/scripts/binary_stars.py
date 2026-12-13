"""Build the clay binary-star model and check the three balance positions.

Purpose: Model the straw, clay balls and supporting fingertip for the opening illustration.
Scope: Use centimetres from dimensions.yaml. Equal-density, equal-size portions are represented by uniform spheres.
Usage: Run make model binary-stars from the repository root to verify fit.
Outputs: Save a Blender scene showing the middle trial and report the two centre-to-pivot distances for each mass pair.
Failure: Raise if the ball centres no longer fit the straw, if the arms do not balance, or if contact misses the model.
Used by: The binary-stars lab and the shared graphics workflow.
"""

from math import isclose, pi

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _ellipsoid(name: str, center: tuple, radii: tuple, finish: bpy.types.Material) -> bpy.types.Object:
    """Place a smooth clay or skin shape with the given axes."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, radius=1, location=center)
    shape = bpy.context.object
    shape.name = name
    shape.scale = radii
    shape.data.materials.append(finish)
    for face in shape.data.polygons:
        face.use_smooth = True
    return shape


def assemble() -> None:
    """Place the two star centres on the straw ends and measure the balanced assembly."""
    d = dimensions()
    length, tube_radius = d["straw_length"], d["straw_radius"]
    one = d["unit_radius"]
    elevation = d["model_height"]
    straw_mass = d["straw_mass_ratio"]
    clay = material("Terracotta clay", (0.66, 0.20, 0.10), (6, 6, 6), 0.022)
    paper = material("Cream paper straw", (0.85, 0.79, 0.63), (14, 14, 14), 0.009)
    table = material("Blue grey table", (0.13, 0.27, 0.32), (9, 9, 9), 0.015)
    skin = material("Hand", (0.63, 0.36, 0.23), (20, 20, 20), 0.012)
    nail = material("Nail", (0.71, 0.43, 0.33), (20, 20, 20), 0.006)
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
        right = _ellipsoid("Right clay star", (ends[1], 0, elevation), (one,) * 3, clay)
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
        if count == 2:
            display_pivot = pivot
        else:
            bpy.data.objects.remove(left, do_unlink=True)
            bpy.data.objects.remove(right, do_unlink=True)

    # A bent index finger supports the straw from below while the palm stays near the paper.
    contact = elevation - tube_radius
    finger = _ellipsoid("Index fingertip", (display_pivot, 0, contact - 0.80), (0.75, 0.84, 0.80), skin)
    _ellipsoid("Fingernail", (display_pivot, -0.78, contact - 0.39), (0.53, 0.075, 0.32), nail)
    phalanx = _ellipsoid("Index finger", (display_pivot, -1.02, 6.46), (0.69, 0.71, 2.3), skin)
    phalanx.rotation_euler.x = -0.41
    palm = _ellipsoid("Fist", (display_pivot + 0.32, -2.72, 4.57), (2.26, 1.65, 1.58), skin)
    palm.rotation_euler.z = 0.24
    _ellipsoid("Wrist", (display_pivot + 1.4, -4.17, 4.02), (2.0, 2.0, 1.2), skin)
    _ellipsoid("Thumb", (display_pivot - 1.11, -1.76, 5.13), (0.71, 1.16, 0.75), skin)
    box("Balance mark", (display_pivot, 0, elevation + tube_radius), (0.10, 0.21, 0.008), line, 0)
    bpy.context.view_layer.update()
    if not isclose(finger.location.z + finger.dimensions.z / 2, underside, abs_tol=1e-4):
        raise ValueError("Finger must contact the underside at the balance point")
    box("Work paper", (0, -0.4, 0.02), (24, 16, 0.035), paper, 0)
    _ellipsoid("Spare clay ball", (4, 4, one + 0.035), (one,) * 3, clay)
    light((-12, -14, 23), (0, 0, 3), 5700, 18)
    light((10, 12, 14), (0, 0, 3), 2500, 14)
