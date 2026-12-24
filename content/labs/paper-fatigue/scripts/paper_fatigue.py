"""Build the three paper strips and check their geometry through the fold poses.

Purpose: Give the paper fatigue card an editable view of three representative samples with a flat strip and
    opposing folds visible together.
Scope: Read centimetres from the isolated geometry input. Each strip has a continuous mid-surface and a
    nominal thickness. The static poses illustrate direction and do not estimate the number of folds to a tear.
Usage: Run make model paper-fatigue or make lab paper-fatigue from the repository root.
Outputs: Populate the Blender scene with measured strips, a matte table and shared studio lights.
Failure: Invalid dimensions, a misplaced strip or a failed geometry check prevent publication of the scene.
Used by: The local Blender model and opening render workflow for the paper fatigue lab.
"""

from math import cos, isclose, radians, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _strip(name, y, length, width, thickness, pose, surface):
    """Make a continuous strip with equal halves joined at the centre crease."""
    half_length = length / 2
    angle = radians(pose)
    run = half_length * cos(angle)
    rise = half_length * sin(angle)
    profile = [(-run, rise), (0, 0), (run, rise)]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(
        [(x, y + offset, z) for x, z in profile for offset in (-width / 2, width / 2)],
        [],
        [(0, 2, 3, 1), (2, 4, 5, 3)],
    )
    mesh.update()
    paper = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(paper)
    paper.data.materials.append(surface)
    solidify = paper.modifiers.new("Paper thickness", "SOLIDIFY")
    solidify.thickness = thickness
    solidify.offset = 0
    solidify.use_even_offset = True
    return paper


def _dot(paper, length, thickness, pose, y, ink):
    """Mark the upper face of the left half with a pencil dot that lies on the paper."""
    angle = radians(pose)
    reach, lift = length / 4, thickness / 2 + 0.004
    centre = (-reach * cos(angle) + lift * sin(angle), y, reach * sin(angle) + lift * cos(angle) + paper.location.z)
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.4, depth=0.004, location=centre, rotation=(0, angle, 0))
    dot = bpy.context.object
    dot.name = f"{paper.name} dot"
    dot.data.materials.append(ink)


def _check_fit(paper, length, width, thickness, pose, y, spacing):
    """Verify the two panels, centre of the crease and contact with the table."""
    a, b, crease_a, crease_b, c, e = (vertex.co for vertex in paper.data.vertices)
    for measured, expected in (
        ((a - crease_a).length, length / 2),
        ((c - crease_a).length, length / 2),
        ((a - b).length, width),
        ((crease_a - crease_b).length, width),
        ((c - e).length, width),
        ((crease_a.y + crease_b.y) / 2, y),
        (crease_a.x, 0),
        (a.z, length / 2 * sin(radians(pose))),
        (c.z, a.z),
    ):
        if not isclose(measured, expected, abs_tol=0.00001):
            raise ValueError(f"{paper.name}: strip geometry measured {measured:g} cm, expected {expected:g} cm")
    graph = bpy.context.evaluated_depsgraph_get()
    finished = paper.evaluated_get(graph)
    lower = min(vertex.co.z for vertex in finished.data.vertices)
    paper.location.z = -lower
    bpy.context.view_layer.update()
    mesh_points = [finished.matrix_world @ vertex.co for vertex in finished.data.vertices]
    ys = [point.y for point in mesh_points]
    if min(ys) <= y - spacing / 2 or max(ys) >= y + spacing / 2:
        raise ValueError(f"{paper.name}: sample crosses into another sample's space")
    if len(mesh_points) != 12 or not isclose(min(point.z for point in mesh_points), 0, abs_tol=0.00001):
        raise ValueError(f"{paper.name}: thickened strip must rest on the table")
    # At a free edge opposite shell vertices remain one thickness apart.
    if not isclose((mesh_points[0] - mesh_points[6]).length, thickness, abs_tol=0.00001):
        raise ValueError(f"{paper.name}: shell thickness differs from the sample thickness")
    print(f"{paper.name}: {length:g} × {width:g} cm, {length / 2:g} cm halves, {thickness:g} cm thick, {pose:g}°")


def assemble() -> None:
    """Check all three poses per paper and leave one pose per paper in the scene."""
    d = dimensions()
    length, width, spacing = d["length"], d["width"], d["spacing"]
    flat, up, down = d["poses"]
    if not (0 < width < spacing and length > 0 and flat == 0 < up < 90 and down == -up):
        raise ValueError("Use separated strips with one flat pose and equal opposite folds")
    names = ("Printer paper", "Notebook paper", "Bag paper")
    colours = ((0.95, 0.96, 0.92), (0.42, 0.68, 0.95), (0.69, 0.37, 0.145))
    ink = material("Pencil dot", (0.03, 0.04, 0.06), (22, 22, 22), 0.01, 0.8)
    for index, (name, colour, thickness, display_pose) in enumerate(
        zip(names, colours, d["thicknesses"], (flat, up, down), strict=True)
    ):
        if not 0 < thickness < width:
            raise ValueError(f"{name}: thickness must be positive and smaller than the width")
        surface = material(name, colour, (22, 22, 22), 0.018, 0.83)
        y = (index - 1) * spacing
        for pose in (flat, up, down):
            paper = _strip(name, y, length, width, thickness, pose, surface)
            _check_fit(paper, length, width, thickness, pose, y, spacing)
            if pose != display_pose:
                bpy.data.objects.remove(paper, do_unlink=True)
            else:
                _dot(paper, length, thickness, pose, y, ink)

    tabletop = material("Slate blue table", (0.077, 0.205, 0.258), (10, 10, 10), 0.009, 0.87)
    box("Table", (0, 0, -0.75), (65, 65, 1.5), tabletop, 0.12)
    target = Vector((0, 0, 0))
    light((-12, -9, 21), target, 4650, 12)
    light((10, 9, 17), target, 2400, 13)
