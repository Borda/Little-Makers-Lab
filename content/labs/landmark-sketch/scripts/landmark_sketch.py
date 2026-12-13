"""Sculpt three model peaks and check the geometry of the three landmark viewpoints.

Purpose: Arrange the landforms in the same pattern as the tabletop map and check that their projected order differs.
Scope: Dimensions come from the lab YAML, in centimetres. The top vertices serve as landmarks for checking left
    and right directions. The scene uses modeled clay surfaces. It does not infer a player's recognition accuracy.
Usage: Run make model landmark-sketch at the repository root before making the standalone activity.
Outputs: Populate the Blender scene and report the heights, minimum base clearance and projected top-point order.
Failure: Raise ValueError if the peaks miss the board or the viewpoints lose the intended landmark arrangement.
Used by: The shared workshop studio in tools/studio.py for standalone and publication illustrations.
"""

from itertools import combinations
from math import cos, isclose, pi, sin

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from studio import box, dimensions, light, material


def _mountain(x, y, height, radius, index, finish):
    """Shape each clay peak with two irregular belts and a distinct top vertex."""
    ring = (0.90, 0.99, 0.80, 0.96, 0.89, 0.87, 0.97, 0.79)
    count = len(ring)
    vertices = []
    for layer in (0, 1):
        for corner, fraction in enumerate(ring):
            angle = 2 * pi * corner / count
            scale = radius * fraction * (1 if layer == 0 else 0.53)
            contour = (0.39 + 0.07 * sin(2 * angle + index)) * height * layer
            vertices.append((x + scale * cos(angle), y + scale * sin(angle), 0.20 + contour))
    vertices.append((x, y, 0.20 + height))
    faces = [tuple(reversed(range(count)))]
    for corner in range(count):
        adjacent = (corner + 1) % count
        faces.extend(
            [
                (corner, adjacent, count + adjacent),
                (corner, count + adjacent, count + corner),
                (count + corner, count + adjacent, count * 2),
            ]
        )
    mesh = bpy.data.meshes.new("Irregular clay surface")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    shape = bpy.data.objects.new(f"Clay peak {height:g} cm", mesh)
    bpy.context.collection.objects.link(shape)
    shape.data.materials.append(finish)
    rounding = shape.modifiers.new("Soft clay edges", "BEVEL")
    rounding.width = 0.075
    rounding.segments = 3
    shape.modifiers.new("Balanced normals", "WEIGHTED_NORMAL")
    return shape


def assemble() -> None:
    """Check landform fit and compare the horizontal direction of each peak in three views."""
    d = dimensions()
    half = d["board_side"] / 2
    poses = d["peaks"]
    viewing_height = d["eye_height"]
    viewing_distance = half + d["eye_from_edge"]
    if len(poses) != 3 or viewing_distance <= half or viewing_height <= 0:
        raise ValueError("Provide three peaks and a low viewpoint outside the base")
    board = material("Buff recycled cardboard", (0.60, 0.40, 0.20), (12, 12, 22), 0.027)
    terracotta = material("Terracotta clay", (0.62, 0.27, 0.14), (12, 12, 11), 0.024)
    green = material("Sage clay", (0.19, 0.43, 0.29), (12, 12, 11), 0.024)
    violet = material("Purple clay", (0.31, 0.22, 0.43), (12, 12, 11), 0.024)
    desk = material("Soft slate background", (0.27, 0.43, 0.44), (6, 13, 16), 0.019)
    box("Landscape board", (0, 0, 0.10), (2 * half, 2 * half, 0.20), board, 0.065)
    box("Table", (0, 0, -0.5), (95, 78, 1), desk, 0)

    apexes = []
    surfaces = []
    for index, ((x, y, height, radius), finish) in enumerate(zip(poses, (terracotta, green, violet)), start=1):
        if height <= 0 or radius <= 0 or max(abs(x), abs(y)) + radius >= half:
            raise ValueError("Keep each peak on the board with positive height and radius")
        model = _mountain(x, y, height, radius, index, finish)
        points = [vertex.co for vertex in model.data.vertices]
        surfaces.append(BVHTree.FromPolygons(points, [face.vertices for face in model.data.polygons]))
        base = min(point.z for point in points)
        apex = max(points, key=lambda point: point.z)
        if not isclose(base, 0.20, abs_tol=0.00001) or not isclose(apex.z - base, height, abs_tol=0.00001):
            raise ValueError("The tallest vertex must stand at the intended height above the board")
        apexes.append(apex)
    clearance = min(
        Vector((first[0] - second[0], first[1] - second[1])).length - first[3] - second[3]
        for first, second in combinations(poses, 2)
    )
    if clearance <= 0:
        raise ValueError("Leave a gap between the bases of all the peaks")

    comparisons = []
    tall_peak_blocks_tip = []
    for axis in (Vector((0, -1, 0)), Vector((1, 0, 0)), Vector((0, 1, 0))):
        eye = axis * viewing_distance + Vector((0, 0, viewing_height))
        right = Vector((-axis.y, axis.x, 0))
        horizontal = [((peak - eye).dot(right) / (eye - peak).dot(axis)) for peak in apexes]
        comparisons.append(horizontal)
        to_low_peak = apexes[0] - eye
        hit, _, _, _ = surfaces[2].ray_cast(eye, to_low_peak.normalized(), to_low_peak.length - 0.00001)
        tall_peak_blocks_tip.append(hit is not None)
    front, side, back = comparisons
    if not front[0] < front[1] < front[2] or not back[2] < back[1] < back[0]:
        raise ValueError("The peak order must reverse between the front and back viewpoints")
    if not isclose(side[0], side[2], abs_tol=0.00001) or tall_peak_blocks_tip != [False, True, False]:
        raise ValueError("The tallest hill must obscure the lowest tip from the right only")
    light((-16, -18, 26), (0, 0, 2), 5100, 18)
    light((17, 15, 23), (0, 0, 3), 2500, 15)
    heights = ", ".join(f"{peak[2]:g}" for peak in poses)
    print(
        f"Peak heights {heights} cm; base envelope clearance {clearance:.2f} cm; lowest tip obscured from side 2 only"
    )
