"""Build the box, bent guide and lift gate for the cord experiment.

Purpose: Check the tube and cord diameters, bend fit, length allowance, lid scale and three lifting positions.
Scope: Use nominal dimensions in centimetres and an inextensible taut cord. The bend is smooth
    and the gate has a fixed tape-hinge axis. Friction, cord stretch and hinge stiffness are unmeasured.
Usage: Run make model corner-cable from the repository root.
Outputs: Add the box, the lowered gate and the routed cord to the Blender opening scene and print
    the fitted geometry and the idealised tip heights. The gate stays down so the picture keeps the result open.
Failure: Raise ValueError if the tube crosses the box, the scale leaves the lid or a pull exceeds the free travel.
Used by: tools/studio.py during model checks and illustrated lab builds.
"""

from itertools import pairwise
from math import atan2, cos, dist, hypot, pi, sin

import bpy
from studio import box, dimensions, light, material


def tube(points: list[tuple[float, float]], inner: float, outer: float, finish: bpy.types.Material) -> None:
    """Sweep a hollow bore through the bend in the X-Z plane."""
    sides = 16
    vertices: list[tuple[float, float, float]] = []
    for i, (x, z) in enumerate(points):
        left = points[max(0, i - 1)]
        right = points[min(len(points) - 1, i + 1)]
        length = dist(left, right)
        nx, nz = -(right[1] - left[1]) / length, (right[0] - left[0]) / length
        for radius in (outer, inner):
            for side in range(sides):
                angle = side * 2 * pi / sides
                vertices.append((x + nx * radius * cos(angle), radius * sin(angle), z + nz * radius * cos(angle)))

    faces: list[tuple[int, int, int, int]] = []
    for i in range(len(points)):
        ring = i * 2 * sides
        for side in range(sides):
            following = (side + 1) % sides
            if i < len(points) - 1:
                for wall in (ring, ring + sides):
                    faces.append((wall + side, wall + following, wall + following + 2 * sides, wall + side + 2 * sides))
            if i in (0, len(points) - 1):
                faces.append((ring + side, ring + sides + side, ring + sides + following, ring + following))
    mesh = bpy.data.meshes.new("Open straw")
    mesh.from_pydata(vertices, [], faces)
    obj = bpy.data.objects.new("Bendy straw", mesh)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(finish)


def cord(points: list[tuple[float, float]], radius: float, finish: bpy.types.Material) -> None:
    """Follow the tube centreline and join the raised cardboard end."""
    curve = bpy.data.curves.new("Guide cord", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    spline = curve.splines.new("POLY")
    spline.points.add(len(points) - 1)
    for point, (x, z) in zip(spline.points, points):
        point.co = (x, 0, z, 1)
    obj = bpy.data.objects.new("Guide cord", curve)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(finish)


def swing(outlet: tuple[float, float], hinge: tuple[float, float], lever: float, pull: float) -> float:
    """Return the angle of a gate whose tie point has come closer to the outlet by the length of the pull."""
    options = [i * pi / 1440 for i in range(481)]
    distances = [dist(outlet, (hinge[0] + lever * cos(a), hinge[1] + lever * sin(a))) for a in options]
    angle, distance = min(zip(options, distances), key=lambda option: abs(option[1] - distances[0] + pull))
    if abs(distances[0] - pull - distance) > 0.025 or not 0 < angle < pi / 3:
        raise ValueError("The pull should lift the gate within the checked swing")
    return angle


def assemble() -> None:
    """Solve for the gate positions and show the start of the test."""
    d = dimensions()
    length, width, height = d["box"]
    gate_length, _, gate_depth = d["gate"]
    outer, inner = d["straw_outer_diameter"] / 2, d["straw_inner_diameter"] / 2
    radius = d["bend_radius"]
    exit_x, exit_z = length / 2 + d["side_offset"], d["exit_height"]
    straight_x = exit_x - radius
    top_z = height + outer + 0.03
    bend_z = top_z - radius
    inlet = (d["straw_inlet_x"], top_z)
    route = (
        [inlet]
        + [(straight_x + radius * sin(i * pi / 48), bend_z + radius * cos(i * pi / 48)) for i in range(25)]
        + [(exit_x, exit_z)]
    )
    cord_radius = d["cord_diameter"] / 2
    hinge_x, hinge_z = length / 2, gate_depth / 2
    lever = gate_length - 0.35
    slack_free = dist(route[-1], (hinge_x + lever, hinge_z))
    routing = sum(dist(a, b) for a, b in pairwise(route))
    if (
        cord_radius >= inner
        or exit_x - outer <= length / 2
        or not 0 < exit_z < bend_z < top_z
        or min(dist((x, z), (min(x, length / 2), min(z, height))) for x, z in route) <= outer
        or routing + slack_free + 3 >= d["cord_length"]
    ):
        raise ValueError("Check guide clearance, cord allowance and the open path around the box edge")

    if inlet[0] - max(d["pulls"]) <= -length / 2:
        raise ValueError("The scale should fit on the lid in front of the straw")

    hinge = (hinge_x, hinge_z)
    for pull in d["pulls"]:
        tip = hinge_z + gate_length * sin(swing(route[-1], hinge, lever, pull))
        print(f"Pull {pull:g} cm: gate tip {tip:.2f} cm above the table")
    near = hinge_z + gate_length * sin(swing(route[-1], hinge, d["near_tie"], 2))
    print(f"Tied {d['near_tie']:g} cm from the hinge, pull 2 cm: gate tip {near:.2f} cm above the table")

    kraft = material("Box card", (0.50, 0.29, 0.13), (18, 22, 23), 0.008)
    white = material("Gate card", (0.93, 0.92, 0.88), (18, 19, 20), 0.004)
    red = material("Red stripe", (0.76, 0.16, 0.09), (22, 23, 24), 0.005)
    straw = material("Straw blue", (0.36, 0.66, 0.86), (12, 12, 12), 0.003)
    red_cord = material("Red cord", (0.62, 0.09, 0.05), (28, 29, 20), 0.005)
    tape = material("Tape", (0.88, 0.75, 0.54), (12, 19, 13), 0.004)
    flag = material("Flag tape", (0.98, 0.72, 0.18), (28, 29, 20), 0.004)
    graphite = material("Pencil marks", (0.08, 0.09, 0.11), (18, 19, 20), 0.002)
    ground = material("Sea green table", (0.44, 0.58, 0.52), (11, 12, 13), 0.008)
    box("Box", (0, 0, (height - 0.16) / 2), (length, width, height - 0.16), kraft, 0.12)
    box("Box lid", (0, 0, height - 0.08), (length, width + 0.05, 0.16), kraft, 0.04)
    box("Box seam", (0, -0.02, height + 0.005), (length - 0.1, 0.025, 0.012), tape, 0)
    box("Top tape", (-2.2, 0, height + outer + 0.16), (0.9, 1.55, 0.28), tape, 0.09)
    face, wall = exit_x + outer + 0.03, length / 2 + 0.03
    box("Side tape", (face, 0, 7), (0.04, 0.72, 1.1), tape, 0.01)
    for side in (-1, 1):
        run, spread = wall - face, 0.9
        strip = box(
            f"Side tape wing {side}",
            ((face + wall) / 2, side * (0.35 + spread / 2), 7),
            (0.04, hypot(run, spread), 1.1),
            tape,
            0.01,
        )
        strip.rotation_euler.z = -side * atan2(run, spread)
        box(f"Side tape end {side}", (wall, side * 1.6, 7), (0.04, 0.75, 1.1), tape, 0.01)
    for x in (-5.2, 5.3):
        box(f"Foot tape on the wall {x}", (x, -width / 2 - 0.02, 0.7), (2.6, 0.04, 1.4), tape, 0.01)
        box(f"Foot tape on the table {x}", (x, -width / 2 - 0.75, 0.02), (2.6, 1.5, 0.04), tape, 0.01)
    box("Hinge tape on the wall", (hinge_x + 0.02, 0, 0.55), (0.04, 2.6, 1.1), tape, 0.01)
    box("Hinge tape on the gate", (hinge_x + 0.55, 0, gate_depth + 0.02), (1.1, 2.6, 0.04), tape, 0.01)
    tube(route, inner, outer, straw)

    gate_width = d["gate"][1]
    box("Lowered gate", (hinge_x + gate_length / 2, 0, hinge_z), d["gate"], white, 0.02)
    for stripe in range(4):
        x = hinge_x + 1.6 + stripe * 1.7
        box(f"Stripe {stripe + 1}", (x, 0, gate_depth + 0.006), (0.85, gate_width, 0.012), red, 0)
    box("Cord tape", (hinge_x + lever, 0, gate_depth + 0.12), (0.7, 1.6, 0.2), tape, 0.06)
    for mark in d["pulls"]:
        box(f"Pencil mark {mark:g}", (inlet[0] - mark, 0, height + 0.006), (0.07, 2.4, 0.012), graphite, 0)
    box("Flag", (inlet[0] - 0.36, 0, top_z + 0.5), (0.7, 0.05, 1.2), flag, 0.01)
    tie = (hinge_x + lever, gate_depth + 0.1)
    spare = d["cord_length"] - routing - slack_free
    edge = -length / 2 - 0.2
    drop = spare - (inlet[0] - edge)
    hanging = [(edge - 0.25 * sin(i * pi / 12), top_z - 0.25 + 0.25 * cos(i * pi / 12)) for i in range(7)]
    tail = [(edge - 0.25, top_z - drop), *reversed(hanging)]
    cord([*tail, *route, tie], cord_radius, red_cord)
    box("Table", (0, 0, -0.5), (95, 95, 1), ground, 0)
    light((-7, -15, 23), (0, 0, 3), 5500, 13)
    light((14, 11, 21), (0, 0, 3), 4300, 14)
    print(
        f"Cord clearance {(inner - cord_radius):.2f} cm radially, guide path {routing:.2f} cm, cord {d['cord_length']:g} cm"
    )
