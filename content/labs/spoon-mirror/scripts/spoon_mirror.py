"""Build and turn a single polished spoon to check the reflection setup.

Purpose: Give the illustrator one spoon with consistent hollow and bulging profiles.
Scope: Make a smooth, double-sided bowl and a tapered handle in centimetres. Check the joint and use the centre
    of the reflecting surface as the starting point for the three observation distances. The saved spoon lies
    on a work surface and the scene models no observer or facial reflection.
Usage: Run make model spoon-mirror or make render spoon-mirror from the repository root.
Outputs: Populate the shared Blender scene with the spoon and a matte tabletop.
Failure: Raise ValueError for a disconnected handle, an invalid bowl or mismatched trial distances.
Used by: Standalone, chapter and book builds through the shared studio.
"""

from math import cos, isclose, pi, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _part(name, vertices, faces, finish):
    """Make a smooth metal mesh with the given spoon surface."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    part.data.materials.append(finish)
    for polygon in part.data.polygons:
        polygon.use_smooth = len(polygon.vertices) <= 4
    return part


def _bowl(d, finish):
    """Form the near-parabolic inner surface and thicken it towards the convex side."""
    rings, sectors = 24, 80
    angles = [2 * pi * index / sectors for index in range(sectors)]
    x0 = d["bowl_center"]
    depth = d["bowl_depth"]
    halves = d["bowl_length"] / 2, d["bowl_width"] / 2
    vertices = [(x0, 0, 0)]
    faces = [(0, 1 + index, 1 + (index + 1) % sectors) for index in range(sectors)]
    for ring in range(1, rings + 1):
        radius = ring / rings
        vertices.extend(
            (x0 + halves[0] * radius * cos(a), halves[1] * radius * sin(a), depth * radius**2) for a in angles
        )
        if ring == 1:
            continue
        start = 1 + (ring - 2) * sectors
        for index in range(sectors):
            a = start + index
            b = start + (index + 1) % sectors
            faces.append((a, a + sectors, b + sectors, b))
    spoon = _part("Spoon bowl", vertices, faces, finish)
    thickness = spoon.modifiers.new("Pressed steel", "SOLIDIFY")
    thickness.thickness = d["bowl_thickness"]
    thickness.offset = -1
    return spoon


def _handle(sections, finish):
    """Sweep a chain of elliptical sections from the bowl neck to the grip."""
    sectors = 24
    angles = [2 * pi * index / sectors for index in range(sectors)]
    vertices = [(x, width * cos(a) / 2, z + thick * sin(a) / 2) for x, width, z, thick in sections for a in angles]
    faces = [tuple(reversed(range(sectors))), tuple(range(len(vertices) - sectors, len(vertices)))]
    for row in range(len(sections) - 1):
        for index in range(sectors):
            a = row * sectors + index
            b = row * sectors + (index + 1) % sectors
            faces.append((a, b, b + sectors, a + sectors))
    return _part("Spoon handle", vertices, faces, finish)


def _vertices(obj):
    """Read the finished spoon surface in world space."""
    evaluated = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    return [evaluated.matrix_world @ vertex.co for vertex in evaluated.data.vertices]


def assemble() -> None:
    """Check that the spoon fits together and turns at a fixed eye distance."""
    d = dimensions()
    steel = material("Polished stainless steel", (0.66, 0.71, 0.75), (8, 8, 8), 0.0007, 0.22)
    steel.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value = 0.96
    spoon = _bowl(d, steel)
    handle = _handle(d["handle_sections"], steel)
    x0 = d["bowl_center"]
    near, far = d["near_distance"], d["far_distance"]
    section_x, section_w, section_z, section_t = d["handle_sections"][0]
    depth = d["bowl_depth"]
    half_length = d["bowl_length"] / 2
    half_width = d["bowl_width"] / 2
    # Compare the neck's centre line with the bowl's fitted profile at their overlap.
    q = (section_x - x0) / half_length
    if not (0 < q < 1 and q**2 + (section_w / (2 * half_width)) ** 2 < 1):
        raise ValueError("The handle neck must fit into the spoon bowl")
    joint_z = depth * q**2
    if not section_z - section_t / 2 < joint_z < section_z + section_t / 2:
        raise ValueError("The handle needs to share the height of the spoon neck")
    tested = []
    for side, angle, distance in (("Hollow", 0, far), ("Bulging", pi, far), ("Hollow", 0, near)):
        spoon.rotation_euler.x = handle.rotation_euler.x = angle
        bpy.context.view_layer.update()
        points = _vertices(spoon)
        centre_points = [point.z for point in points if abs(point.x - x0) < 1e-5 and abs(point.y) < 1e-5]
        if len(centre_points) != 2:
            raise ValueError("Both reflecting surfaces need a measured centre")
        centre = max(centre_points)
        rim = max(points, key=lambda p: p.x).z
        valley = rim - centre
        if not (valley * cos(angle) > 0 and 0 < near < far):
            raise ValueError("The flip must exchange the hollow and bulging faces")
        eye = Vector((x0, 0, centre + distance))
        measured = (eye - Vector((x0, 0, centre))).length
        if not isclose(measured, distance, abs_tol=1e-5):
            raise ValueError("The eye position must match the specified trial")
        tested.append(measured)
        print(f"{side}: eye distance {measured:g} cm, centre-to-rim change {valley:.2f} cm")
    if not (isclose(tested[0], tested[1], abs_tol=1e-5) and tested[2] < tested[0]):
        raise ValueError("Match distance when changing sides, then shorten it for one face only")
    points = _vertices(spoon) + _vertices(handle)
    foot = min(point.z for point in points)
    spoon.location.z = handle.location.z = -foot
    print(f"Spoon length {max(p.x for p in points) - min(p.x for p in points):.2f} cm, joined neck")
    desk = material("Brown paper tabletop", (0.36, 0.133, 0.06), (22, 22, 22), 0.011)
    box("Desk", (0, 0, -1), (100, 100, 2), desk, 0.08)
    light((-2, -7, 14), (0, 0, 0), 3000, 12)
    light((-4, 9, 10), (0, 0, 0), 2300, 8)
    light((10, 4, 14), (0, 0, 0), 1300, 7)
