"""Place a dryer, ball and paper angle guide over a tabletop catch box.

Purpose: Check that the ball stays over the box at every guide line and the stand stays clear of the box.
Scope: Dimensions are centimetres. The dryer represents the space occupied by typical hardware.
    The ball is a static release marker. Airflow, steadiness and landing are not simulated.
Usage: Run make model air-stream-ball or make render air-stream-ball from the repository root.
Outputs: Log the three measured angles and release clearances, then leave the vertical setup in Blender.
Failure: Raise if any release point no longer clears the box rim or extends across its top opening.
Used by: The studio for the PDF opening image and lab map preview.
"""

from itertools import pairwise
from math import atan2, cos, degrees, pi, sin

import bpy
from geometry import cardboard_ring, check_length, flat_disc, insulated_lead, mesh_extent, mesh_object
from mathutils import Vector
from studio import box, dimensions, light, material


def soft_shape(name: str, centres: list, finish: bpy.types.Material) -> bpy.types.Object:
    """Join spheres given as (x, y, z, radius) into one smooth body, such as a hand."""
    bpy.ops.object.metaball_add(type="BALL", location=(0, 0, 0))
    obj = bpy.context.object
    obj.name = name
    obj.data.elements.clear()
    obj.data.resolution = obj.data.render_resolution = 0.18
    obj.data.threshold = 0.1
    for x, y, z, radius in centres:
        part = obj.data.elements.new(type="BALL")
        part.co = (x, y, z)
        part.radius = radius * 1.37
    bpy.ops.object.convert(target="MESH")
    obj = bpy.context.object
    obj.data.materials.clear()
    obj.data.materials.append(finish)
    bpy.ops.object.shade_smooth()
    return obj


def strand(points: list, count: int = 12) -> list:
    """Fill the straight runs between (x, y, z, radius) points with closely spaced spheres."""
    out = []
    for a, b in pairwise(points):
        out += [tuple(m + (n - m) * i / count for m, n in zip(a, b)) for i in range(count + 1)]
    return out


def stroke(name: str, start: Vector, end: Vector, width: float, ink: bpy.types.Material) -> bpy.types.Object:
    """Draw one line on the front of the stand between two points given as x, y and z."""
    side = (end - start).cross(Vector((0, 1, 0))).normalized() * width / 2
    return mesh_object(name, [start - side, start + side, end + side, end - side], [(0, 1, 2, 3)], ink)


def assemble() -> None:
    """Check the box and the ball at all three lines before staging the upright position."""
    d = dimensions()
    length, width, height = d["tray"]
    t = d["tray_wall"]
    kraft = material("Catch box", (0.65, 0.39, 0.18), (12, 12, 12), 0.014)
    paper = material("Guide card", (0.89, 0.87, 0.76), (12, 12, 12), 0.01)
    ink = material("Marker lines", (0.03, 0.06, 0.12), (12, 12, 12), 0.003)
    matte = material("Dryer housing", (0.03, 0.32, 0.35), (17, 15, 15), 0.01)
    black = material("Intake and outlet", (0.04, 0.05, 0.05), (7, 7, 7), 0.007)
    ball_finish = material("Orange ball", (0.94, 0.22, 0.02), (9, 9, 9), 0.008)
    gold = material("Tape", (0.98, 0.62, 0.08), (11, 11, 11), 0.004)

    box("Catch box base", (0, 0, t / 2), (length, width, t), kraft, 0.06)
    for side in (-1, 1):
        box("Long rim", (0, side * (width - t) / 2, height / 2), (length, t, height), kraft, 0.06)
        box("Short rim", (side * (length - t) / 2, 0, height / 2), (t, width - 2 * t, height), kraft, 0.06)

    front = d["sheet"][0] - 2 * d["guide_side"]
    left = length / 2 + d["guide_gap"]
    tall = d["sheet"][1]
    face = box("Stand front", (left + front / 2, 2, tall / 2), (front, 0.04, tall), paper, 0.01)
    check_length("Front of the stand", mesh_extent(face, 0)[1] - mesh_extent(face, 0)[0], front)
    lean = 0.95
    for side, edge in ((-1, left), (1, left + front)):
        reach = d["guide_side"]
        foot = Vector((edge + side * reach * cos(lean), 2 + reach * sin(lean), 0.02))
        middle = ((edge + foot.x) / 2, (2 + foot.y) / 2, tall / 2)
        leg = box("Stand side", middle, (reach, 0.04, tall), paper, 0.01)
        leg.rotation_euler.z = side * lean
        box("Foot tape", tuple(foot), (2, 3, 0.035), gold, 0.01)
    start = Vector((left + d["guide_start"], 1.96, 0.1))
    for run in (0, d["guide_run"], d["own_run"]):
        end = start + Vector((run, 0, d["guide_rise"]))
        if end.x >= left + front:
            raise ValueError("Keep every line on the front of the stand")
        stroke("Direction line", start, end, 0.28, ink)
    points = [
        (cos(pi / 2 + i * pi / 5) * r, sin(pi / 2 + i * pi / 5) * r) for i in range(10) for r in [(1.1, 0.5)[i % 2]]
    ]
    top = start + Vector((d["own_run"] + 0.4, -0.01, d["guide_rise"] + 1.4))
    mesh_object("Star", [(top.x + x, top.y, top.z + z) for x, z in points], [tuple(range(10))], gold)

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
    neck = flat_disc("Nozzle sleeve", (0, 0, 0), nozzle + 0.28, 2.6, matte)
    inside = flat_disc("Dark inside", (0, 0, 0), nozzle, 0.05, black)
    opening = cardboard_ring("Open nozzle lip", (0, 0, 0), nozzle + 0.35, 0.35, 0.8, black)
    handle = box("Dryer handle", (0, 0, 0), (10.4, 3.2, 3.6), matte, 1.3)

    for angle in (atan2(d["own_run"], d["guide_rise"]), atan2(d["guide_run"], d["guide_rise"]), 0):
        dx, dz = sin(angle), cos(angle)
        centre_gap = d["release_gap"] + ball_radius
        ball.location = (dx * centre_gap, 0, outlet_height + dz * centre_gap)
        for obj, offset in (
            (barrel, 3.0 + (depth - 3.2) / 2),
            (intake, depth - 0.20),
            (neck, 2.0),
            (inside, 0.65),
            (opening, 0.8),
        ):
            obj.rotation_euler.y = angle
            obj.location = (-dx * offset, 0, outlet_height - dz * offset)
        handle.rotation_euler.y = angle
        handle.location = (-dx * 10.2 - dz * 8.2, 0, outlet_height - dz * 10.2 + dx * 8.2)
        if abs(ball.location.x) + ball_radius >= length / 2 - t or outlet_height - nozzle <= height:
            raise ValueError("Keep the ball over the box and the outlet above the rim")
        check_length("Ball diameter", mesh_extent(ball, 2)[1] - mesh_extent(ball, 2)[0], d["ball_diameter"])
        print(f"Guide {degrees(angle):.2f} degrees: ball surface {centre_gap - ball_radius:g} cm from outlet")

    # The adult stands behind the table. The palm is behind the handle and the fingers curl under it to the front.
    skin = material("Hand skin", (0.80, 0.50, 0.34), (10, 10, 10), 0.004)
    sleeve = material("Blue cloth sleeve", (0.10, 0.17, 0.31), (19, 19, 19), 0.009)
    grip_z = outlet_height - 10.2
    hand = []
    for index, size in enumerate((0.78, 0.86, 0.84, 0.80)):
        x = -6.0 - index * 1.75
        bend = [(x, 2.7 * cos(a), grip_z + 2.75 * sin(a), size) for a in [pi * (0.05 - 0.12 * i) for i in range(9)]]
        hand += strand(bend, 4)
    hand += strand([(-7.0, 3.6, grip_z + 0.6, 1.5), (-10.4, 3.6, grip_z + 0.6, 1.5)], 8)
    hand += strand([(-7.4, 3.9, grip_z + 2.6, 1.6), (-10.4, 3.9, grip_z + 2.6, 1.6)], 8)
    hand += strand(
        [(-7.6, 3.6, grip_z + 3.2, 1.3), (-6.0, 1.6, grip_z + 3.0, 0.95), (-5.0, -0.6, grip_z + 2.7, 0.85)], 8
    )
    hand += strand(
        [(-9.0, 4.0, grip_z + 2.8, 2.0), (-11.0, 6.5, grip_z + 7.0, 2.0), (-13.5, 9.5, grip_z + 12.0, 2.2)], 14
    )
    soft_shape("Hand skin", hand, skin)
    soft_shape("Sleeve", strand([(-13.0, 9.0, grip_z + 11.0, 3.1), (-24.0, 24.0, grip_z + 34.0, 4.2)], 24), sleeve)
    insulated_lead(
        "Dryer cable",
        [(-13.2, 0, grip_z), (-18, 0, 13), (-22.5, -2, 5), (-27, -5, 0.7), (-31, -8, 0.4), (-37, -10, 0.4)],
        black,
    )

    table = material("Table", (0.68, 0.74, 0.79), (5, 5, 5), 0.006)
    box("Dry tabletop", (0, 0, -0.5), (180, 110, 1), table, 0.15)
    light((22, -35, 46), (0, 0, 12), 16500, 25)
    light((-30, 18, 30), (0, 0, 12), 9800, 23)
