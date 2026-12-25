"""Build the box, bent guide and lift gate for the cord experiment.

Purpose: Check the tube and cord diameters, bend fit, length allowance, lid scale, the room of the gate on its
    stand and three lifting positions.
Scope: Use nominal dimensions in centimetres and an inextensible taut cord. The bend is smooth
    and the gate turns on a fixed split pin in a folded card stand. Friction, cord stretch and the play of the pin
    are unmeasured.
Usage: Run make model corner-cable from the repository root.
Outputs: Add the box, the lowered gate and the routed cord to the Blender opening scene and print
    the fitted geometry and the idealised tip heights. The gate stays down so the picture keeps the result open.
Failure: Raise ValueError if the tube crosses the box, the scale leaves the lid, a pull exceeds the free travel,
    the cord touches the stand or the short end of the gate meets the table or the wall.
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


def plate(name: str, outline: list[tuple[float, float]], y: float, depth: float, finish: bpy.types.Material) -> None:
    """Cut one upright card part from its outline in the X-Z plane."""
    n = len(outline)
    vertices = [(x, y + side * depth / 2, z) for side in (-1, 1) for x, z in outline]
    faces = [tuple(range(n)), tuple(reversed(range(n, 2 * n)))]
    faces += [(i, i + n, (i + 1) % n + n, (i + 1) % n) for i in range(n)]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    mesh.materials.append(finish)


def turned(points: list[tuple[float, float]], pin: tuple[float, float], angle: float) -> list[tuple[float, float]]:
    """Turn points of the gate round the pin."""
    return [(pin[0] + x * cos(angle) - z * sin(angle), pin[1] + x * sin(angle) + z * cos(angle)) for x, z in points]


def gate_outline(d: dict) -> list[tuple[float, float]]:
    """Return the corners of the gate from its pin.

    The lower corner behind the pin is cut off.
    """
    arm, tail, high = d["gate_arm"], d["gate_tail"], d["gate_height"]
    low = -d["pin_height"]
    cut = d["tail_cut"]
    return [(cut - tail, low), (arm, low), (arm, low + high), (-tail, low + high), (-tail, low + cut)]


def check_lift(d: dict, outlet: tuple[float, float], pin: tuple[float, float], wall: float) -> None:
    """Lift the gate for every trial and check its short end and the cord beside the stand."""
    outline = gate_outline(d)
    trials = [(pull, d["cord_hole"]) for pull in (0, *d["pulls"])] + [(2, d["near_hole"])]
    for pull, lever in trials:
        angle = swing(outlet, pin, lever, pull) if pull else 0
        corners = turned(outline, pin, angle)
        tie = turned([(lever, 0)], pin, angle)[0]
        corner = (wall + d["stand_leg"], d["stand_height"])
        along = (corner[0] - outlet[0]) / (tie[0] - outlet[0])
        over = outlet[1] + along * (tie[1] - outlet[1]) - corner[1] if 0 < along < 1 else 9
        floor, side = min(z for _, z in corners), min(x for x, _ in corners) - wall
        if floor < -1e-6 or side < 0.15 or over < 0.3:
            raise ValueError(f"Too little room: table {floor:.2f}, wall {side:.2f}, stand {over:.2f} cm")
        print(
            f"Cord {lever:g} cm from the pin, pull {pull:g} cm: lower corner of the tip {corners[1][1]:.2f} cm up, "
            f"short end {side:.2f} cm from the wall, cord {over:.2f} cm above the stand"
        )


def show_gate(d: dict, pin: tuple[float, float], wall: float) -> None:
    """Fold the stand, tape it to the box and pin the lowered gate in front of it."""
    white = material("Gate card", (0.93, 0.92, 0.88), (18, 19, 20), 0.004)
    red = material("Red stripe", (0.76, 0.16, 0.09), (22, 23, 24), 0.005)
    grey = material("Grey stand card", (0.40, 0.52, 0.62), (18, 19, 20), 0.004)
    tape = material("Tape", (0.88, 0.75, 0.54), (12, 19, 13), 0.004)
    brass = material("Brass split pin", (0.85, 0.60, 0.18), (12, 12, 12), 0.002)
    leg, high, card = d["stand_leg"], d["stand_height"], d["card"]
    box("Stand leg", (wall + leg / 2, 0, high / 2), (leg, 2 * card, high), grey, 0)
    for side in (-1, 1):
        box("Stand flange", (wall + card / 2, side * leg / 2, high / 2), (card, leg, high), grey, 0)
        box("Stand tape", (wall + card + 0.02, side * leg, high / 2), (0.04, 1.5, high - 0.4), tape, 0.01)
    y = -d["gate_layers"] * card / 2 - card - 0.05
    thick = d["gate_layers"] * card
    plate("Lowered gate", turned(gate_outline(d), pin, 0), y, thick, white)
    low, top = -d["pin_height"], d["gate_height"] - d["pin_height"]
    for i in range(4):
        x = 0.9 + 1.8 * i
        stripe = [(x, low), (x + 0.9, low), (x + 0.9, top), (x, top)]
        plate("Stripe", turned(stripe, pin, 0), y - thick / 2 - 0.01, 0.02, red)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.42, location=(pin[0], y - thick / 2, pin[1]), scale=(1, 0.35, 1))
    bpy.context.object.name = "Split pin"
    bpy.context.object.data.materials.append(brass)
    string = material("Red cord", (0.62, 0.09, 0.05), (28, 29, 20), 0.005)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.27, location=(pin[0] + d["cord_hole"], y - thick / 2 - 0.12, pin[1]))
    bpy.context.object.name = "Knot"
    bpy.context.object.data.materials.append(string)


def assemble() -> None:
    """Solve for the gate positions and show the start of the test."""
    d = dimensions()
    length, width, height = d["box"]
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
    pin = (length / 2 + d["pin_out"], d["pin_height"])
    slack_free = dist(route[-1], (pin[0] + d["cord_hole"], pin[1]))
    routing = sum(dist(a, b) for a, b in pairwise(route))
    if (
        cord_radius >= inner
        or exit_x - outer <= length / 2
        or not 0 < exit_z < bend_z < top_z
        or min(dist((x, z), (min(x, length / 2), min(z, height))) for x, z in route) <= outer
        or routing + slack_free + d["knot"] + 4 >= d["cord_length"]
    ):
        raise ValueError("Check guide clearance, cord allowance and the open path around the box edge")

    if inlet[0] - max(d["pulls"]) <= -length / 2:
        raise ValueError("The scale should fit on the lid in front of the straw")

    check_lift(d, route[-1], pin, length / 2)

    kraft = material("Box card", (0.50, 0.29, 0.13), (18, 22, 23), 0.008)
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
    tube(route, inner, outer, straw)

    show_gate(d, pin, length / 2)
    for mark in d["pulls"]:
        box(f"Pencil mark {mark:g}", (inlet[0] - mark, 0, height + 0.006), (0.07, 2.4, 0.012), graphite, 0)
    box("Flag", (inlet[0] - 0.36, 0, top_z + 0.5), (0.7, 0.05, 1.2), flag, 0.01)
    tie = (pin[0] + d["cord_hole"], pin[1])
    spare = d["cord_length"] - routing - slack_free - d["knot"]
    edge = -length / 2 - 0.2
    drop = spare - (inlet[0] - edge)
    hanging = [(edge - 0.25 * sin(i * pi / 12), top_z - 0.25 + 0.25 * cos(i * pi / 12)) for i in range(7)]
    tail = [(edge - 0.25, top_z - drop), *reversed(hanging)]
    cord([*tail, *route, tie], cord_radius, red_cord)
    box("Table", (0, 0, -0.5), (95, 95, 1), ground, 0)
    light((-7, -15, 23), (0, 0, 3), 5500, 13)
    light((14, 11, 21), (0, 0, 3), 4300, 14)
    print(
        f"Cord clearance {(inner - cord_radius):.2f} cm radially, guide path {routing:.2f} cm, cord {d['cord_length']:g} cm, {spare:.2f} cm in front of the straw"
    )
