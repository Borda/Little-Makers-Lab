"""Build the playground wall and measure the stations on the paved surface.

Purpose: Give the card an editable view of the wall and the three marks used in the test.
Scope: Read centimetres from the isolated lab workspace. Measure the marked distance from the exposed wall face,
    verify that the wall and marks meet the ground and check the optional position at 30 m.
Usage: Run make model wall-echo or make lab wall-echo from the repository root.
Outputs: Populate the shared Blender scene with the wall, standing marks and paved area.
Failure: Invalid dimensions and misplaced meshes stop the build before publication.
Used by: The local model and print opening for Playground echo. The setup shows geometry for the proposed field
    test. Audibility and the suitability of the site depend on the real experiment.
"""

from itertools import pairwise
from math import isclose

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _bounds(obj):
    """Measure finished mesh bounds in world coordinates after modifiers."""
    mesh = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    corners = [mesh.matrix_world @ Vector(vertex) for vertex in mesh.bound_box]
    return [(min(axis), max(axis)) for axis in zip(*corners, strict=True)]


def _check(label, measured, expected):
    """Require the planned distance within Blender's centimetre rounding."""
    if not isclose(measured, expected, abs_tol=0.005):
        raise ValueError(f"{label}: measured {measured:g} cm, expected {expected:g} cm")


def assemble() -> None:
    """Place the wall and collinear marks, keeping the optional mark out of the picture."""
    d = dimensions()
    wall_depth, wall_width, wall_height = d["wall_depth"], d["wall_width"], d["wall_height"]
    start, end = d["ground_start"], d["ground_end"]
    asphalt = material("Slate pavement", (0.12, 0.16, 0.21), (0.8, 0.8, 0.8), 0.14)
    chalk = material("Yellow chalk", (1.0, 0.79, 0.20), (2, 2, 2), 0.01)
    mortar = material("Mortar", (0.37, 0.29, 0.25), (0.3, 0.3, 0.3), 0.22)
    bricks = [
        material(f"Terracotta {i}", color, (0.16, 0.16, 0.3), 0.4)
        for i, color in enumerate(((0.49, 0.22, 0.12), (0.39, 0.16, 0.10), (0.58, 0.28, 0.16)))
    ]
    ground = box("Paved area", ((start + end) / 2, 0, -6), (end - start, d["ground_width"], 12), asphalt, 2)
    box(
        "Mortar backing",
        (-(wall_depth + 2) / 2, 0, wall_height / 2),
        (wall_depth - 2, wall_width, wall_height),
        mortar,
        0,
    )
    # Broad masonry courses keep the large wall legible in the small opening illustration.
    faces = []
    course_height, unit_width = wall_height / 10, wall_width / 8
    for course in range(10):
        joints = [-wall_width / 2]
        joints.extend(-wall_width / 2 + unit_width * (i + 0.5 * (course % 2)) for i in range(1, 8))
        joints.append(wall_width / 2)
        for i, (left, right) in enumerate(pairwise(joints)):
            faces.append(
                box(
                    "Brick",
                    (-wall_depth / 2, (left + right) / 2, (course + 0.5) * course_height),
                    (wall_depth, right - left - 3.5, course_height - 3 if course else course_height),
                    bricks[(i * 2 + course) % len(bricks)],
                    1,
                )
            )

    brick_bounds = [_bounds(brick) for brick in faces]
    exposed = max(bounds[0][1] for bounds in brick_bounds)
    ground_x, ground_y, ground_z = _bounds(ground)
    _check("Wall face", exposed, 0)
    _check("Wall base contact", min(bounds[2][0] for bounds in brick_bounds), ground_z[1])
    if not (ground_x[0] < -wall_depth and wall_width / 2 < ground_y[1]):
        raise ValueError("The paving must support the whole wall")

    near, middle, far = d["stations"]
    if not 0 < near < middle < d["challenge"] < far:
        raise ValueError("Station distances must be ordered away from the wall")
    for distance in (*d["stations"], d["challenge"]):
        depth, width, height = d["mark_depth"], d["mark_width"], d["mark_height"]
        marker = box("Chalk line", (distance, 0, height / 2), (depth, width, height), chalk, 0)
        x, y, z = _bounds(marker)
        travelled = sum(x) / 2 - exposed
        _check("Standing distance", travelled, distance)
        _check("Position on centre line", sum(y) / 2, 0)
        _check("Chalk contact with pavement", z[0], ground_z[1])
        if not (ground_x[0] <= x[0] < x[1] <= ground_x[1] and ground_y[0] <= y[0] <= y[1] <= ground_y[1]):
            raise ValueError(f"The mark at {distance:g} cm must fit on the pavement")
        print(f"Wall echo fit: {travelled:g} cm from wall face, {2 * travelled:g} cm there and back")
        if distance == d["challenge"]:
            bpy.data.objects.remove(marker, do_unlink=True)

    lawn = material("Muted green surround", (0.20, 0.29, 0.22), (0.12, 0.12, 0.2), 0.6)
    box("Surround", (2080, 0, -28), (18000, 18000, 32), lawn, 1)
    target = (2040, 0, 0)
    light((-1500, -2400, 3600), target, 180_000_000, 3200)
    light((4400, 2700, 2000), target, 64_000_000, 2100)
    # The shared framing preserves this camera. Its default 10 m range would hide the playground.
    bpy.ops.object.camera_add()
    camera = bpy.context.object
    camera.data.clip_end = 12_000
    bpy.context.scene.camera = camera
