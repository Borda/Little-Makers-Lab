"""Build the box, bent guide and lift gate for the cord experiment.

Purpose: Check the tube and cord diameters, bend fit, length allowance and three lifting positions.
Scope: Use nominal dimensions in centimetres and an inextensible taut cord. The bend is smooth
    and the gate has a fixed tape-hinge axis. Friction, cord stretch and hinge stiffness are unmeasured.
Usage: Run make model corner-cable from the repository root.
Outputs: Add the box and gate with a visibly routed cord to the Blender opening scene and print
    the fitted geometry and three idealised tip heights.
Failure: Raise ValueError if the tube crosses the box or a specified pull exceeds the free travel.
Used by: tools/studio.py during model checks and illustrated lab builds.
"""

from itertools import pairwise
from math import cos, dist, pi, sin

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
    obj = bpy.data.objects.new("Orange cord", curve)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(finish)


def assemble() -> None:
    """Solve for the gate positions and render the greatest of the three pulls."""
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

    # Compare distances to the gate tie point along the same single hinge swing.
    angles: list[float] = []
    options = [i * pi / 720 for i in range(241)]
    distances = [dist(route[-1], (hinge_x + lever * cos(a), hinge_z + lever * sin(a))) for a in options]
    for pull in d["pulls"]:
        target = slack_free - pull
        angle, distance = min(zip(options, distances), key=lambda option: abs(option[1] - target))
        if abs(distance - target) > 0.025 or not 0 < angle < pi / 3:
            raise ValueError("The pull should lift the gate within the checked swing")
        angles.append(angle)
        print(f"Pull {pull:g} cm: gate tip {hinge_z + gate_length * sin(angle):.2f} cm above the table")

    kraft = material("Box card", (0.50, 0.29, 0.13), (18, 22, 23), 0.008)
    red = material("Gate red", (0.76, 0.16, 0.09), (22, 23, 24), 0.005)
    straw = material("Straw blue", (0.09, 0.37, 0.53), (12, 12, 12), 0.003)
    orange = material("Cord orange", (0.86, 0.42, 0.07), (28, 29, 20), 0.005)
    tape = material("Tape", (0.88, 0.75, 0.54), (12, 19, 13), 0.004)
    ground = material("Sea green table", (0.44, 0.58, 0.52), (11, 12, 13), 0.008)
    box("Box", (0, 0, (height - 0.16) / 2), (length, width, height - 0.16), kraft, 0.12)
    box("Box lid", (0, 0, height - 0.08), (length, width + 0.05, 0.16), kraft, 0.04)
    box("Box seam", (0, -0.02, height + 0.005), (length - 0.1, 0.025, 0.012), tape, 0)
    box("Top tape", (-2.2, 0, height + outer + 0.16), (0.9, 1.55, 0.28), tape, 0.09)
    box("Side tape", (length / 2 + 0.43, 0, 6.7), (0.89, 1.55, 0.75), tape, 0.08)
    box("Hinge tape tail", (hinge_x - 0.3, 0, 0.02), (0.65, 2.2, 0.04), tape, 0.015)
    tube(route, inner, outer, straw)

    angle = angles[-1]
    gate = box(
        "Lifted gate",
        (hinge_x + gate_length * cos(angle) / 2, 0, hinge_z + gate_length * sin(angle) / 2),
        d["gate"],
        red,
        0.04,
    )
    gate.rotation_euler.y = -angle
    tie = (hinge_x + lever * cos(angle), hinge_z + lever * sin(angle) + gate_depth / 2)
    cord_length_free = d["cord_length"] - routing - dist(route[-1], tie)
    tail = (inlet[0] - cord_length_free, inlet[1])
    cord([tail, *route, tie], cord_radius, orange)
    box("Table", (0, 0, -0.5), (95, 95, 1), ground, 0)
    light((-7, -15, 23), (0, 0, 3), 5500, 13)
    light((14, 11, 21), (0, 0, 3), 4300, 14)
    print(
        f"Cord clearance {(inner - cord_radius):.2f} cm radially, guide path {routing:.2f} cm, cord {d['cord_length']:g} cm"
    )
