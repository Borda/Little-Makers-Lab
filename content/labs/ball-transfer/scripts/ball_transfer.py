"""Build the rolling-ball collision station for the opening illustration.

Purpose: Show a taped book ramp and two lined-up soft balls at their starting positions.
Scope: Make a static setup in centimetres from dimensions.yaml. Check the nearby contact
    pose separately, then return the movable ball to the top of the ramp for the render.
Usage: Run make model ball-transfer or make render ball-transfer from the repository root.
Outputs: Add the ramp, book, floor, contact marks and two balls to the shared studio scene.
Failure: Stop Blender if the ramp misses the floor, the balls cannot meet or the floor blocks their contact.
Used by: Standalone and publication builds through the local Blender studio.
"""

from math import asin, cos, isclose, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def assemble() -> None:
    """Check the ramp endpoints and align both balls at first contact."""
    spec = dimensions()
    length, width, height = spec["ramp_length"], spec["ramp_width"], spec["book_height"]
    radius, target_gap = spec["ball_diameter"] / 2, spec["target_from_ramp"]
    slope = asin(height / length)
    run = length * cos(slope)
    normal = Vector((sin(slope), 0, cos(slope)))
    thickness = 0.18
    wood = material("Birch floor", (0.53, 0.37, 0.22), (0.25, 16, 16), 0.016)
    board = material("Golden card", (0.69, 0.44, 0.15), (3, 4, 3), 0.022)
    teal = material("Turquoise book", (0.038, 0.27, 0.30), (8, 8, 8), 0.022)
    ivory = material("Book pages and floor marks", (0.86, 0.79, 0.61), (4, 4, 28), 0.008)
    colors = (
        material("Tangerine foam", (0.9, 0.23, 0.045), (9, 9, 9), 0.02),
        material("Azure foam", (0.038, 0.36, 0.73), (9, 9, 9), 0.02),
    )

    floor = box("Floor", (0, 0, -0.5), (180, 110, 1), wood, 0)
    box("Book pages", (-run - 8, 0, height / 2), (16, 15, height - 0.4), ivory, 0.12)
    for z in (0.1, height - 0.1):
        box("Book cover", (-run - 8, 0, z), (16, 16, 0.2), teal, 0.07)
    ramp = box(
        "Cardboard ramp",
        Vector((-run / 2, 0, height / 2)) - normal * thickness / 2,
        (length, width, thickness),
        board,
        0,
    )
    ramp.rotation_euler.y = slope
    for x, z in ((-run, height), (0, 0)):
        tab = box("Ramp tape", (x, 0, z + 0.05), (2, width / 2, 0.03), ivory, 0)
        tab.rotation_euler.y = slope / 2

    balls = []
    for name, color in zip(("Ball A", "Ball B"), colors, strict=True):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, radius=radius)
        ball = bpy.context.object
        ball.name = name
        ball.data.materials.append(color)
        for face in ball.data.polygons:
            face.use_smooth = True
        balls.append(ball)

    # Align the ball centres in the same lane when their round surfaces first touch.
    for ball, x in zip(balls, (target_gap - 2 * radius, target_gap), strict=True):
        ball.location = (x, 0, radius)
        box("Contact reference", (x, -width / 2, 0.025), (0.23, 2.8, 0.05), ivory, 0)

    bpy.context.view_layer.update()
    top_face = [ramp.matrix_world @ vertex.co for vertex in ramp.data.vertices if vertex.co.z > 0]
    floor_z = max((floor.matrix_world @ vertex.co).z for vertex in floor.data.vertices)
    bottoms = [min((ball.matrix_world @ vertex.co).z for vertex in ball.data.vertices) for ball in balls]
    separation = (balls[0].location - balls[1].location).length
    if not (
        isclose(min(p.z for p in top_face), floor_z, abs_tol=0.001)
        and isclose(max(p.z for p in top_face), height, abs_tol=0.001)
        and isclose(separation, 2 * radius, abs_tol=0.001)
        and all(isclose(z, floor_z, abs_tol=0.001) for z in bottoms)
        and target_gap - 3 * radius > 0
    ):
        raise ValueError("The ramp and both balls must meet at floor level")
    print(
        f"Ramp rise {height:g} cm; ball centre separation {separation:g} cm at contact; target {target_gap:g} cm ahead"
    )

    # The first render shows A ready to roll. Its lowest point normal to the ramp meets the top face.
    balls[0].location = Vector((-run + 3 * cos(slope), 0, height - 3 * sin(slope))) + radius * normal
    light((-34, -36, 59), (-7, 0, 4), 39000, 33)
    light((42, 12, 38), (0, 0, 3), 24500, 31)
