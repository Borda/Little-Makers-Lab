"""Assemble a cardboard tipper with a rear tape hinge and flat cargo.

Purpose: Check the hinge position, clearance of the tray, the reach of the gauge and a free path for the loads.
Scope: Read centimetres from out/geometry.json and tip the same tray at four angles. The paper hinge is
    idealized as a line and no contact force or slip angle is predicted.
Usage: Run make model tipping-truck or make lab tipping-truck from the repository root.
Outputs: Add the chassis, hinged tray with the eraser on its start line, spare coin and height gauge to the
    Blender opening scene. Report the front-edge height at each modeled angle and the width at the open rear.
Failure: Raise ValueError when the tray intersects the chassis, the load cannot pass or the gauge is too short.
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
    line = d["start_line"]
    gauge_width, gauge_height = d["gauge"]
    coin_width, coin_thickness = d["coin"]
    rear = -base_length / 2
    nose = base_length / 2
    cab_back = nose - cab_length
    hinge = Vector((rear, 0, deck))
    blue = material("Blue recycled box", (0.063, 0.36, 0.54), (18, 18, 18), 0.004)
    board = material("Kraft tray", (0.77, 0.49, 0.21), (19, 19, 19), 0.006)
    rubber = material("Pink eraser", (0.89, 0.19, 0.27), (12, 12, 12), 0.005)
    tape = material("Yellow paper tape", (0.95, 0.66, 0.07), (9, 9, 9), 0.002)
    ink = material("Charcoal wheel marks", (0.04, 0.042, 0.055), (14, 14, 14), 0.002)
    cream = material("White card", (0.88, 0.88, 0.84), (12, 12, 12), 0.003)
    teal = material("Teal folded card", (0.13, 0.52, 0.42), (16, 16, 16), 0.003)
    purple = material("Purple marker ink", (0.18, 0.08, 0.42), (14, 14, 14), 0.002)
    gold = material("Gold coin metal", (0.83, 0.52, 0.09), (12, 12, 12), 0.002)
    box("Box chassis", (0, 0, deck / 2), d["base"], blue, 0.12)
    box("Small carton cab", (nose - cab_length / 2, 0, deck + cab_height / 2), d["cab"], teal, 0.05)
    box("Windshield mark", (nose + 0.012, 0, deck + 3.0), (0.025, 5.2, 1.8), cream, 0)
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
            (nose - cab_length / 2, side * (cab_width / 2 + 0.012), deck + 3.0),
            (2.6, 0.025, 1.6),
            cream,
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
    eraser = box(
        "Eraser cargo", (rear + line + load_length / 2, 0, deck + gauge + load_height / 2), d["load"], rubber, 0.08
    )
    box("Fixed side of tape", (rear - 0.014, 0, deck - 0.45), (0.026, width - gauge, 0.9), tape, 0)
    mark = box("Start line", (rear + line, 0, deck + gauge + 0.005), (0.15, width - 3 * gauge, 0.01), purple, 0)
    tape_top = box("Tray side of tape", (rear + 0.45, 0, deck + gauge + 0.013), (0.9, width - gauge, 0.026), tape, 0)
    bpy.context.view_layer.update()

    # The rear opening uses the inner side-wall spacing with no tail wall in the sliding path.
    opening = (sides[1].location.y - sides[0].location.y) - gauge
    if (
        width > base_width
        or load_width >= opening
        or not 0 < line < length - load_length - gauge
        or coin_width >= opening
    ):
        raise ValueError("Leave enough room for each load at the start line and between the side walls")
    print(f"Open rear: {opening:.2f} cm clear for a {load_width:g} cm load")
    if cab_width > base_width or 2 * wheel_radius > deck:
        raise ValueError("Keep the cab within the chassis width and the wheels above the table")
    print(f"Wheel bottoms sit {deck / 2 - wheel_radius:.2f} cm above the table")
    parts = (bottom, *sides, front, eraser, mark, tape_top)
    horizontal = [part.matrix_world.copy() for part in parts]
    # Finish with the low opening angle, where the load still waits on its line.
    for angle in (*d["angles"], d["opening_angle"]):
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
            or height > gauge_height
            or cab_gap <= 0
        ):
            raise ValueError("The tray must clear the cab, pivot at the seam and stay within the gauge")
        print(f"At {angle} degrees the front edge is {height:.2f} cm high and the cab gap is {cab_gap:.2f} cm")

    # Lay the gauge and a coin in front of the lorry, ready for the first trial.
    gauge_y = -base_width / 2 - 4
    box("Height gauge", (0, gauge_y, gauge / 2), (gauge_height, gauge_width, gauge), cream, 0.02)
    for step in range(1, gauge_height):
        tick = 0.7 if step % 2 == 0 else 0.5
        box(
            "Gauge tick",
            (step - gauge_height / 2, gauge_y - (gauge_width - tick) / 2, gauge + 0.003),
            (0.06, tick, 0.006),
            ink,
            0,
        )
    bpy.ops.mesh.primitive_cylinder_add(
        radius=coin_width / 2, depth=coin_thickness, location=(11.5, gauge_y, coin_thickness / 2), vertices=96
    )
    bpy.context.object.name = "Spare coin"
    bpy.context.object.data.materials.append(gold)
    floor = material("Pale cool desk", (0.42, 0.56, 0.61), (13, 13, 13), 0.009)
    box("Table", (0, 0, -0.5), (110, 110, 1), floor, 0)
    light((-25, -21, 33), (0, 0, 4), 6600, 18)
    light((17, 15, 22), (0, 0, 5), 4000, 18)
