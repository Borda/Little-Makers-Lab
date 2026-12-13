"""Open a model garden pea pod to show the short stalk from each pea to its wall.

Purpose: Give the lab opening a legible view of both halves of a pod with the peas still attached.
Scope: Illustrate one example pod opened out on a wooden board. Pod shape, seed count and
    stalk lengths describe the example scene in centimetres. Real garden pea pods may look different.
Usage: Run make model pea-pod or make render pea-pod from the project root.
Outputs: Add shell surfaces, pea meshes, connecting stalks, a board and lighting. Report the seed
    row, edge clearance and length of the visible connections from the model.
Failure: Raise ValueError if the opened halves collide, peas extend past the shell, or an attachment misses the pod or seed.
Used by: tools/studio.py prepares the baked lab view and preview in Blender.
"""

from math import pi, sin

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from studio import box, dimensions, light, material


def _shell_point(x, side, centre, d):
    """Locate a point from seam to seam in an open pod half."""
    t = x / d["pod_length"] + 0.5
    taper = max(0.01, sin(pi * t)) ** 0.56
    midline = centre + 0.22 * sin(pi * t) - 0.14 * t
    scallop = 1 + 0.035 * sin(13 * pi * t)
    y = midline + side * d["half_width"] * taper * scallop
    z = d["wall"] + d["cup_depth"] * (1 - taper + taper * side**2)
    return Vector((x, y, z))


def _open_half(centre, d, inside, outside):
    """Form a gently curved shell with a textured inner cup and a thin green wall."""
    samples, cross = 81, 19
    vertices = [
        _shell_point(d["pod_length"] * (i / (samples - 1) - 0.5), 2 * j / (cross - 1) - 1, centre, d)
        for i in range(samples)
        for j in range(cross)
    ]
    faces = [(k - cross - 1, k - 1, k, k - cross) for k in range(cross + 1, len(vertices)) if k % cross]
    mesh = bpy.data.meshes.new("Pod lining")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(inside)
    mesh.materials.append(outside)
    for face in mesh.polygons:
        face.use_smooth = True
    shell = bpy.data.objects.new("Open pod half", mesh)
    bpy.context.collection.objects.link(shell)
    wall = shell.modifiers.new("Pod wall", "SOLIDIFY")
    wall.thickness = d["wall"]
    wall.material_offset = 1
    wall.material_offset_rim = 1
    return shell


def assemble() -> None:
    """Open the two halves on a board and check each seed-to-wall attachment."""
    d = dimensions()
    length, radius, spacing = d["pod_length"], d["pea_radius"], d["half_spacing"]
    board_width, board_depth, board_thickness = d["board"]
    if not length < board_width or spacing + 2.2 * d["half_width"] >= board_depth:
        raise ValueError("Both pod halves must fit on the board")
    inside = material("Velvety pod lining", (0.50, 0.72, 0.25), (11, 11, 11), 0.021, 0.6)
    outside = material("Pod skin", (0.075, 0.29, 0.052), (7, 9, 3), 0.019, 0.35)
    seed_mat = material("Green peas", (0.24, 0.52, 0.026), (14, 14, 14), 0.012, 0.44)
    stalk_mat = material("Pale seed stalk", (0.74, 0.77, 0.34), (11, 11, 11), 0.006)
    board_mat = material("Beech board", (0.51, 0.30, 0.155), (0.2, 14, 10), 0.026)
    table_mat = material("Rose laminate", (0.57, 0.235, 0.19), (9, 9, 9), 0.008)
    box("Board", (0, 0, -board_thickness / 2), tuple(d["board"]), board_mat, 0.10)
    box("Table", (0, 0, -0.5 - board_thickness), (70, 70, 1), table_mat, 0)
    centre_y = -spacing / 2
    populated = _open_half(centre_y, d, inside, outside)
    empty = _open_half(spacing / 2, d, inside, outside)
    separation = min(v.co.y for v in empty.data.vertices) - max(v.co.y for v in populated.data.vertices)
    if separation <= 0:
        raise ValueError("Open pod halves overlap")
    lining = BVHTree.FromPolygons(
        [v.co for v in populated.data.vertices], [p.vertices[:] for p in populated.data.polygons]
    )
    previous = None
    stalk_lengths = []
    margins = []
    for index, x in enumerate(d["pea_centres"], 1):
        centre = _shell_point(x, 0, centre_y, d)
        # Keep each pea seated in the cup and clear of the seam in the top view.
        centre.z += radius
        bpy.ops.mesh.primitive_uv_sphere_add(radius=radius, segments=32, ring_count=20, location=centre)
        pea = bpy.context.object
        pea.name = f"Pea {index}"
        pea.data.materials.append(seed_mat)
        for face in pea.data.polygons:
            face.use_smooth = True
        bpy.context.view_layer.update()
        points = [pea.matrix_world @ vertex.co for vertex in pea.data.vertices]
        margin = min(
            min(point.y - _shell_point(point.x, -1, centre_y, d).y, _shell_point(point.x, 1, centre_y, d).y - point.y)
            for point in points
        )
        if margin <= 0 or (previous is not None and (centre - previous).length <= 2 * radius):
            raise ValueError("Peas must fit inside the pod outline without touching")
        previous = centre
        margins.append(margin)

        wall_point = _shell_point(x, 0.97, centre_y, d)
        _, _, _, wall_error = lining.find_nearest(wall_point)
        axis = wall_point - centre
        inner_end = centre + axis.normalized() * (radius - 0.035)
        visible = axis.length - radius
        if wall_error > 0.007 or visible < 0.07:
            raise ValueError("Each seed stalk must reach the lining and remain visible beyond its pea")
        stalk_axis = wall_point - inner_end
        bpy.ops.mesh.primitive_cone_add(
            vertices=24, radius1=0.052, radius2=0.078, depth=stalk_axis.length, location=(wall_point + inner_end) / 2
        )
        stalk = bpy.context.object
        stalk.name = f"Seed stalk {index}"
        stalk.rotation_euler = stalk_axis.to_track_quat("Z", "Y").to_euler()
        stalk.data.materials.append(stalk_mat)
        stalk_lengths.append(visible)
    print(
        f"Open pod {length:g} cm; shell gap {separation:.2f} cm; "
        f"{len(stalk_lengths)} peas; minimum seed margin {min(margins):.2f} cm; "
        f"visible stalks {min(stalk_lengths):.2f}–{max(stalk_lengths):.2f} cm"
    )
    light((-5, -5, 16), (0, 0, 0.5), 1700, 10)
    light((7, 8, 12), (0, 0, 0.5), 1200, 8)
