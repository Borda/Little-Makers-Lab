"""Place a dryer, ball and paper angle guide over a tabletop catch box.

Purpose: Check that the release point sits over the box and the guide stays clear of the stream.
Scope: Dimensions are centimetres. The dryer represents the space occupied by typical hardware.
    The ball is a static release marker. Airflow, steadiness and landing are not simulated.
Usage: Run make model air-stream-ball or make render air-stream-ball from the repository root.
Outputs: Log the two measured angles and release clearances, then leave the vertical setup in Blender.
Failure: Raise if any release point no longer clears the box rim or extends across its top opening.
Used by: The studio for the PDF opening image and lab map preview.
"""

from math import atan2, cos, degrees, sin

import bpy
from geometry import cardboard_ring, check_length, flat_disc, insulated_lead, mesh_extent, plan_stroke
from studio import box, dimensions, light, material


def assemble() -> None:
    """Check the rim and both release poses before staging the upright position."""
    d = dimensions()
    length, width, height = d["tray"]
    t = d["tray_wall"]
    kraft = material("Catch box", (0.65, 0.39, 0.18), (12, 12, 12), 0.014)
    paper = material("Guide card", (0.89, 0.87, 0.76), (12, 12, 12), 0.01)
    ink = material("Printed lines", (0.10, 0.21, 0.32), (12, 12, 12), 0.003)
    matte = material("Dryer housing", (0.03, 0.32, 0.35), (17, 15, 15), 0.01)
    black = material("Intake and outlet", (0.04, 0.05, 0.05), (7, 7, 7), 0.007)
    ball_finish = material("Orange ball", (0.94, 0.22, 0.02), (9, 9, 9), 0.008)
    gold = material("Tape", (0.98, 0.62, 0.08), (11, 11, 11), 0.004)

    box("Catch box base", (0, 0, t / 2), (length, width, t), kraft, 0.06)
    for side in (-1, 1):
        box("Long rim", (0, side * (width - t) / 2, height / 2), (length, t, height), kraft, 0.06)
        box("Short rim", (side * (length - t) / 2, 0, height / 2), (t, width - 2 * t, height), kraft, 0.06)

    guide_centre = length / 2 + 5.5
    paper_width = 29.7 / 3
    box("Angle guide face", (guide_centre, 2, 10.5), (paper_width, 0.04, 21), paper, 0.01)
    for side in (-1, 1):
        fold = box("Angle guide leg", (guide_centre + side * 6.9, 6.5, 10.5), (paper_width, 0.04, 21), paper, 0.01)
        fold.rotation_euler.z = side * 1.16
        box("Foot tape", (guide_centre + side * 8.8, 11, 0.02), (2, 3, 0.035), gold, 0.01)
    start = (guide_centre - 1.2, 1)
    for run in (0, d["guide_run"]):
        end = (start[0] + run, start[1] + d["guide_rise"])
        line = plan_stroke("Angle reference", start, end, -1.975, ink, 0.12)
        # Reorient the planar profile onto the vertical paper face.
        line.location = (line.location.x, -line.location.z, line.location.y)
        line.rotation_euler = (1.57079632679, -line.rotation_euler.z, 0)

    ball_radius = d["ball_diameter"] / 2
    bpy.ops.mesh.primitive_uv_sphere_add(radius=ball_radius)
    ball = bpy.context.object
    ball.name = "Table tennis ball"
    ball.data.materials.append(ball_finish)
    bpy.ops.object.shade_smooth()
    nozzle = d["nozzle_diameter"] / 2
    depth = d["dryer_length"]
    outlet_height = d["outlet_height"]
    radius = d["dryer_body_diameter"] / 2
    barrel = flat_disc("Dryer barrel", (0, 0, 0), radius, depth - 3.2, matte)
    intake = flat_disc("Intake grille", (0, 0, 0), radius + 0.06, 0.7, black)
    neck = flat_disc("Nozzle sleeve", (0, 0, 0), nozzle + 0.35, 3, matte)
    opening = cardboard_ring("Open nozzle lip", (0, 0, 0), nozzle + 0.35, 0.35, 0.8, black)
    handle = box("Dryer handle", (0, 0, 0), (3.4, 9.5, 3.0), matte, 1.1)

    for angle in (atan2(d["guide_run"], d["guide_rise"]), 0):
        dx, dz = sin(angle), cos(angle)
        centre_gap = d["release_gap"] + ball_radius
        ball.location = (dx * centre_gap, 0, outlet_height + dz * centre_gap)
        for obj, offset in ((barrel, 3.0 + (depth - 3.2) / 2), (intake, depth - 0.20), (neck, 1.7), (opening, 0.8)):
            obj.rotation_euler.y = angle
            obj.location = (-dx * offset, 0, outlet_height - dz * offset)
        handle.rotation_euler.y = angle
        handle.location = (-dx * 10, -6.3, outlet_height - dz * 10)
        if abs(ball.location.x) + ball_radius >= length / 2 - t or outlet_height - nozzle <= height:
            raise ValueError("Keep the ball over the box and the outlet above the rim")
        check_length("Ball diameter", mesh_extent(ball, 2)[1] - mesh_extent(ball, 2)[0], d["ball_diameter"])
        print(f"Guide {degrees(angle):.2f} degrees: ball surface {centre_gap - ball_radius:g} cm from outlet")

    # Stage a hand at the handle; its palm sits below the grip and its
    # fingertips curl up around the sides, leaving both vents in the clear.
    skin = material("Adult hand", (0.50, 0.26, 0.15), (10, 10, 10), 0.008)
    cuff = material("Blue sleeve", (0.10, 0.17, 0.31), (19, 19, 19), 0.009)
    box("Palm", (0, -7.5, 14), (6.6, 6.7, 2.4), skin, 1.15)
    for index in range(4):
        box("Curled finger", (2.1, -5.3 - index * 1.50, 16.3), (2.4, 1.45, 4.5), skin, 0.7)
    box("Thumb", (-2.2, -5.9, 17.2), (2.1, 4.1, 2.4), skin, 1)
    box("Cuff", (0, -13.1, 13.8), (6.9, 5.4, 3.2), cuff, 1.4)
    box("Sleeve", (0, -25.7, 13.6), (7.5, 23, 3.5), cuff, 1.5)
    insulated_lead("Dryer cable", [(0, -11.1, 16), (-5, -14, 14), (-9, -17, 5), (-11, -22, 0.2)], black)

    table = material("Table", (0.68, 0.74, 0.79), (5, 5, 5), 0.006)
    box("Dry tabletop", (0, 0, -0.5), (180, 110, 1), table, 0.15)
    light((22, -35, 46), (0, 0, 12), 16500, 25)
    light((-30, 18, 30), (0, 0, 12), 9800, 23)
