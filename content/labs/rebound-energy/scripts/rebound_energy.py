"""Build the ball-drop station and verify its measurement references.

Purpose: Give the energy lab an editable side view of the same taped metre scale
    and ball used for the height comparison.
Scope: Make a static setup in centimetres. The checked positions are the ball
    at floor contact and the two release heights, with its bottom as datum.
Usage: Run make model rebound-energy or make render rebound-energy from the repository root.
Outputs: Add the scale, start and guess strips, floor, wall and resting ball to the shared studio scene.
Failure: A height mismatch or a collision with the scale, a strip or the wall stops model preparation before rendering.
Used by: Standalone and publication builds through the local Blender studio.
"""

from math import isclose

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def assemble() -> None:
    """Check the ball beside the scale at contact and at both release heights."""
    d = dimensions()
    length, width = d["scale_length"], d["scale_width"]
    radius = d["ball_diameter"] / 2
    offset = d["ball_offset"]
    start, challenge = d["release_heights"]
    wall = material("Muted sea-green plaster", (0.10, 0.30, 0.32), (3, 3, 3), 0.04)
    floor = material("Pale maple floor", (0.64, 0.43, 0.25), (0.2, 20, 20), 0.023)
    scale = material("White measuring scale", (0.86, 0.87, 0.84), (5, 5, 5), 0.004)
    ink = material("Scale ink", (0.025, 0.022, 0.017), (5, 5, 5), 0)
    adhesive = material("Yellow masking tape", (0.95, 0.66, 0.05), (8, 8, 8), 0.011)
    rubber = material("Pale blue rubber", (0.55, 0.74, 0.86), (12, 12, 12), 0.025, 0.44)

    box("Wall", (0, 4, 70), (250, 2, 140), wall, 0)
    base = box("Floor", (0, -40, -1), (250, 86, 2), floor, 0)
    measure = box("Metre tape", (0, 2.9, length / 2), (width, 0.2, length), scale, 0)
    for mark in range(length + 1):
        tick_width = width * (0.83 if mark % 10 == 0 else 0.38)
        box(f"Tick {mark} cm", ((width - tick_width) / 2, 2.78, mark), (tick_width, 0.025, 0.13), ink, 0)
    for height in (5, 95):
        box("Wall-safe tape tab", (0, 2.74, height), (width + 4, 0.045, 2), adhesive, 0.02)
    strip_length, strip_height = d["strip"]
    strips = [
        box(
            f"Strip at {height} cm",
            ((width + strip_length) / 2, 2.96, height - strip_height / 2),
            (strip_length, 0.08, strip_height),
            adhesive,
            0.02,
        )
        for height in (start, *d["guess_heights"])
    ]

    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, radius=radius)
    ball = bpy.context.object
    ball.name = "Rubber ball"
    ball.data.materials.append(rubber)
    for face in ball.data.polygons:
        face.use_smooth = True

    # Check the model's actual mesh boundaries in the direction read by the observer.
    floor_top = max((base.matrix_world @ vertex.co).z for vertex in base.data.vertices)
    tape_bottom = min((measure.matrix_world @ vertex.co).z for vertex in measure.data.vertices)
    tape_top = max((measure.matrix_world @ vertex.co).z for vertex in measure.data.vertices)
    tape_right = max((measure.matrix_world @ vertex.co).x for vertex in measure.data.vertices)
    if not isclose(floor_top, tape_bottom, abs_tol=0.001) or not 0 < start < challenge < tape_top:
        raise ValueError("The measuring scale must start at the floor and cover both release heights")
    wall_front = 3
    depth = wall_front - d["wall_gap"] - radius
    strip_front = min((strip.matrix_world @ vertex.co).y for strip in strips for vertex in strip.data.vertices)
    # The ball ends at rest on the floor, because nothing may hang in the air in the opening picture.
    for height in (start, challenge, 0):
        ball.location = (offset, depth, height + radius)
        bpy.context.view_layer.update()
        points = [ball.matrix_world @ vertex.co for vertex in ball.data.vertices]
        bottom = min(point.z for point in points)
        clearance = min(point.x for point in points) - tape_right
        gap = strip_front - max(point.y for point in points)
        if not isclose(bottom - floor_top, height, abs_tol=0.001) or clearance <= 0 or gap <= 0:
            raise ValueError(f"Incorrect ball placement at {height} cm")
        print(
            f"Ball bottom {bottom:g} cm; side clearance {clearance:g} cm, strip clearance {gap:.2f} cm at {height} cm mark"
        )

    target = Vector((0, 0, 50))
    light((-47, -58, 110), target, 90000, 46)
    light((52, -48, 62), target, 52000, 35)
