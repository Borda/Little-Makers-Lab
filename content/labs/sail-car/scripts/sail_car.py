"""Assemble a toy car with one paper sail that turns about its straw mast.

Purpose: Check the mast seat, sail clearance and projected width of three positions on a single chassis.
Scope: Read centimetres from out/geometry.json and model the visible toy, clay, straw and paper. The cardboard
    fan is hand-held at the marked start and is omitted from the close vehicle view.
Usage: Run make model sail-car or make lab sail-car from the repository root.
Outputs: Add the car, its broadside sail and a contrasting floor to the Blender opening scene. Report clearances
    and projected widths for all three variants.
Failure: Raise ValueError when the mast or sail cannot fit at the marked height or rotation.
Used by: tools/studio.py during local geometry checks and illustrated opening builds.
"""

from math import cos, isclose, pi, radians, sin

import bpy
from playroom import floorboards
from studio import box, dimensions, light, material


def assemble() -> None:
    """Check the sail on its vertical axis before parking it broadside."""
    d = dimensions()
    _, body_width, body_height = d["chassis"]
    radius = d["wheel_diameter"] / 2
    hub = d["hub_width"]
    mast_height, mast_radius = d["mast_height"], d["mast_radius"]
    sail_width, gauge, sail_height = d["sail"]
    blue = material("Blue toy shell", (0.035, 0.4, 0.53), (12, 12, 12), 0.003)
    tyre = material("Rubber", (0.035, 0.034, 0.042), (24, 24, 24), 0.008)
    yellow = material("Paper sail", (0.96, 0.56, 0.035), (18, 18, 18), 0.002)
    straw = material("Straw", (0.98, 0.94, 0.77), (12, 12, 12), 0.002)
    clay = material("Clay", (0.79, 0.12, 0.14), (22, 22, 22), 0.008)
    box("Toy frame", (0, 0, radius + body_height / 2), d["chassis"], blue, 0.18)
    cabin_height = 1.8
    cabin = box("Flat cabin roof", (0.8, 0, radius + body_height + cabin_height / 2), (5, 4.5, cabin_height), blue, 0.3)
    for x in (-d["axle_spacing"] / 2, d["axle_spacing"] / 2):
        for side in (-1, 1):
            wheel_y = side * (body_width + hub) / 2
            bpy.ops.mesh.primitive_cylinder_add(
                radius=radius, depth=hub, location=(x, wheel_y, radius), rotation=(pi / 2, 0, 0)
            )
            bpy.context.object.data.materials.append(tyre)
            bpy.ops.mesh.primitive_cylinder_add(
                radius=0.67, depth=0.12, location=(x, wheel_y + side * hub / 2, radius), rotation=(pi / 2, 0, 0)
            )
            bpy.context.object.data.materials.append(straw)

    roof = radius + body_height + cabin_height
    pad = box("Clay seat", (0, 0, roof + 0.35), (2, 2, 0.7), clay, 0.22)
    mast = box(
        "Paper straw", (0, 0, roof + mast_height / 2), (2 * mast_radius, 2 * mast_radius, mast_height), straw, 0.15
    )
    sail = box("Sail", (0, 0, roof + mast_height - sail_height / 2), (gauge, sail_width, sail_height), yellow, 0)
    bpy.context.view_layer.update()
    if pad.dimensions.x + 2 * abs(cabin.location.x) >= cabin.dimensions.x or mast.dimensions.x >= pad.dimensions.x:
        raise ValueError("Seat the mast securely on the flat cabin roof")

    # At every turn, the sail stays on the same mast and clears the clay seat.
    sail.rotation_euler.z = 0
    for angle in d["sail_turns"]:
        turn = radians(angle)
        sail.rotation_euler.z = turn
        sail.location.x = -(mast_radius + gauge / 2) * cos(turn)
        sail.location.y = -(mast_radius + gauge / 2) * sin(turn)
        bpy.context.view_layer.update()
        vertices = [sail.matrix_world @ vertex.co for vertex in sail.data.vertices]
        width = max(v.y for v in vertices) - min(v.y for v in vertices)
        clearance = min(v.z for v in vertices) - (pad.location.z + pad.dimensions.z / 2)
        if clearance <= 0 or not isclose(width, sail_width * cos(turn) + gauge * sin(turn), abs_tol=0.0001):
            raise ValueError("The sail needs to turn without touching the clay")
        print(f"Turn {angle} degrees: frontal width {width:.2f} cm, clearance {clearance:.2f} cm")
    sail.rotation_euler.z = 0
    sail.location.x, sail.location.y = -(mast_radius + gauge / 2), 0

    floorboards()
    light((-20, -23, 35), (0, 0, 3), 6500, 18)
    light((15, 20, 20), (0, 0, 5), 3300, 17)
