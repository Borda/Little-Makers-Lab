"""Assemble a cardboard tipper with a rear tape hinge and flat cargo.

Purpose: Check the hinge position, clearance of the tray and an unobstructed path for the eraser.
Scope: Read centimetres from out/geometry.json and tip the same tray at four angles. The paper hinge is
    idealized as a line and no contact force or slip angle is predicted.
Usage: Run make model tipping-truck or make lab tipping-truck from the repository root.
Outputs: Add the chassis, hinged tray, eraser and upright ruler to the Blender opening scene. Report the
    front-edge height at each modeled angle and the width available to the load at the open rear.
Failure: Raise ValueError when the tray intersects the chassis, the load cannot pass or the ruler is too short.
Used by: tools/studio.py during local geometry checks and illustrated opening builds.
"""

from math import isclose, pi, radians, sin

import bpy
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material


def assemble() -> None:
    """Rotate the whole tray about its rear bottom edge and measure its front height."""
    d = dimensions()
    base_length, base_width, deck = d["base"]
    length, width, side_height = d["tray"]
    gauge = d["card"]
    load_length, load_width, load_height = d["load"]
    cab_length, cab_width, cab_height = d["cab"]
    wheel_radius = d["wheel_diameter"] / 2
    ruler_height = 16
    rear = -base_length / 2
    nose = base_length / 2
    cab_back = nose - cab_length
    hinge = Vector((rear, 0, deck))
    blue = material("Blue recycled box", (0.063, 0.36, 0.54), (18, 18, 18), 0.004)
    board = material("Kraft tray", (0.77, 0.49, 0.21), (19, 19, 19), 0.006)
    rubber = material("Pink eraser", (0.89, 0.19, 0.27), (12, 12, 12), 0.005)
    tape = material("Yellow paper tape", (0.95, 0.66, 0.07), (9, 9, 9), 0.002)
    ink = material("Charcoal wheel marks", (0.04, 0.042, 0.055), (14, 14, 14), 0.002)
    cream = material("Pale ruler", (0.91, 0.85, 0.68), (12, 12, 12), 0.003)
    window = material("Light blue marker ink", (0.34, 0.66, 0.75), (14, 14, 14), 0.002)
    box("Box chassis", (0, 0, deck / 2), d["base"], blue, 0.12)
    box("Small carton cab", (nose - cab_length / 2, 0, deck + cab_height / 2), d["cab"], blue, 0.09)
    box("Windshield mark", (nose + 0.012, 0, deck + 1.8), (0.025, 5.5, 1.25), window, 0)
    for side in (-1, 1):
        y = side * (base_width + gauge) / 2
        for x in (rear + 3.2, nose - 3.2):
            bpy.ops.mesh.primitive_cylinder_add(
                radius=wheel_radius, depth=gauge, location=(x, y, deck / 2), rotation=(pi / 2, 0, 0)
            )
            bpy.context.object.name = "Glued cardboard wheel"
            bpy.context.object.data.materials.append(ink)
            bpy.ops.mesh.primitive_cylinder_add(
                radius=0.62, depth=0.028, location=(x, y + side * gauge / 2, deck / 2), rotation=(pi / 2, 0, 0)
            )
            bpy.context.object.data.materials.append(cream)
        box(
            "Side window mark",
            (nose - cab_length / 2, side * (cab_width / 2 + 0.012), deck + 1.8),
            (2.5, 0.025, 1.25),
            window,
            0,
        )

    centre = rear + length / 2
    bottom = box("Tray floor", (centre, 0, deck + gauge / 2), (length, width, gauge), board, 0)
    sides = [
        box(
            "Tray side",
            (centre, side * (width - gauge) / 2, deck + side_height / 2),
            (length, gauge, side_height),
            board,
            0,
        )
        for side in (-1, 1)
    ]
    front = box(
        "Tray front",
        (rear + length - gauge / 2, 0, deck + side_height / 2),
        (gauge, width - 2 * gauge, side_height),
        board,
        0,
    )
    eraser = box("Eraser cargo", (rear + d["marker"], 0, deck + gauge + load_height / 2), d["load"], rubber, 0.08)
    box("Fixed side of tape", (rear - 0.014, 0, deck - 0.45), (0.026, width - gauge, 0.9), tape, 0)
    tape_top = box("Tray side of tape", (rear + 0.45, 0, deck + gauge + 0.013), (0.9, width - gauge, 0.026), tape, 0)
    bpy.context.view_layer.update()

    # The rear opening uses the inner side-wall spacing with no tail wall in the sliding path.
    opening = (sides[1].location.y - sides[0].location.y) - gauge
    if (
        width > base_width
        or load_width >= opening
        or not load_length / 2 < d["marker"] < length - load_length / 2 - gauge
    ):
        raise ValueError("Leave enough room for the eraser at the start and between the side walls")
    print(f"Open rear: {opening:.2f} cm clear for a {load_width:g} cm load")
    if cab_width > base_width or 2 * wheel_radius > deck:
        raise ValueError("Keep the cab within the chassis width and the wheels above the table")
    print(f"Wheel bottoms sit {deck / 2 - wheel_radius:.2f} cm above the table")
    parts = (bottom, *sides, front, eraser, tape_top)
    horizontal = [part.matrix_world.copy() for part in parts]
    for angle in d["angles"]:
        rotation = Matrix.Translation(hinge) @ Matrix.Rotation(-radians(angle), 4, "Y") @ Matrix.Translation(-hinge)
        for part, position in zip(parts, horizontal, strict=True):
            part.matrix_world = rotation @ position
        bpy.context.view_layer.update()
        vertices = [bottom.matrix_world @ vertex.co for vertex in bottom.data.vertices if vertex.co.z < 0]
        height = max(vertex.z for vertex in vertices)
        tray_vertices = [
            part.matrix_world @ vertex.co for part in (bottom, *sides, front) for vertex in part.data.vertices
        ]
        cab_gap = cab_back - max(vertex.x for vertex in tray_vertices)
        if (
            not isclose(min(vertex.z for vertex in vertices), deck, abs_tol=0.0001)
            or not isclose(height, deck + length * sin(radians(angle)), abs_tol=0.0001)
            or height > ruler_height
            or cab_gap <= 0
        ):
            raise ValueError("The tray must clear the cab, pivot at the seam and stay within the ruler")
        print(f"At {angle} degrees the front edge is {height:.2f} cm high and the cab gap is {cab_gap:.2f} cm")

    # Leave the rendered tray at the last measured angle with the ruler alongside its front.
    eraser.location -= rotation.to_3x3() @ Vector((d["marker"] - 3.2, 0, 0))
    ruler_x = max(vertex.x for vertex in vertices) + 0.3
    ruler_y = width / 2 + 0.6
    box("Upright ruler", (ruler_x, ruler_y, ruler_height / 2), (1.7, 0.24, ruler_height), cream, 0.07)
    for mark in range(1, ruler_height):
        tick = 0.95 if mark % 5 == 0 else 0.6
        box("Ruler tick", (ruler_x - (1.7 - tick) / 2, ruler_y - 0.122, mark), (tick, 0.005, 0.036), ink, 0)
    floor = material("Pale cool desk", (0.42, 0.56, 0.61), (13, 13, 13), 0.009)
    box("Table", (0, 0, -0.5), (110, 110, 1), floor, 0)
    light((-25, -21, 33), (0, 0, 4), 6600, 18)
    light((17, 15, 22), (0, 0, 5), 4000, 18)
