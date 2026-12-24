"""Lay out the tarmac and grass lanes and check that a balance bike fits the stopping test.

Purpose: Check the run-up, the free stop zone, the lane width around the handlebar, the clear margins between
    the two lanes and the reach of the tape measure. Show the bike laid down at the start line on tarmac.
Scope: Work in centimetres. Both lanes are flat and level. The bike is a 12-inch balance bike with solid wheels
    resting on the ground. The view shows the moment before the ride. It does not simulate speed, friction, rolling
    resistance on grass or the rider, so it cannot predict either stopping distance.
Usage: Run make model balance-bike-stop or make render balance-bike-stop from the project root.
Outputs: Print measurements and leave both lanes with the bike on the tarmac lane in the shared Blender studio.
Failure: Reject a run-up too short for the pushes, a stop zone longer than the tape, a narrow lane, overlapping
    margins or wheels that do not touch the ground.
Used by: The studio for the balance bike stopping card and the chapter preview.
"""

from math import cos, pi, sin
from random import Random

import bpy
from geometry import mesh_bounds, mesh_object, smooth_cylinder
from mathutils import Matrix, Vector
from studio import box, dimensions, material


def _close(label, measured, expected, tolerance=0.05):
    """Compare a faceted measurement with the design length."""
    if abs(measured - expected) > tolerance:
        raise ValueError(f"{label}: measured {measured:.3f} cm, expected {expected:g} cm")


def _lanes(d):
    """Return the centre of each lane and check that their clear margins do not overlap."""
    tarmac = 0.0
    grass = d["lane_width"] + 2 * d["side_margin"]
    gap = (grass - d["lane_width"] / 2) - (tarmac + d["lane_width"] / 2)
    if gap < 2 * d["side_margin"]:
        raise ValueError("Keep the side margin clear on both lanes")
    return tarmac, grass


def _ground(d, tarmac, grass):
    """Pave the tarmac lane and its margins and lay mown lawn beyond them."""
    x0 = -d["run_up"] - d["end_margin"]
    x1 = d["stop_zone"] + d["end_margin"]
    edge = tarmac + d["lane_width"] / 2 + d["side_margin"]
    far = grass + d["lane_width"] / 2 + d["side_margin"]
    asphalt = material("Dry tarmac", (0.2, 0.21, 0.22), (2.5, 2.5, 2.5), 0.08, 0.9)
    box("Tarmac", ((x0 + x1) / 2, tarmac, -1), (x1 - x0, 2 * (edge - tarmac), 2), asphalt, 0)
    turf = material("Mown lawn", (0.12, 0.27, 0.04), (0.8, 0.8, 1), 0.4)
    box("Lawn", ((x0 + x1) / 2, (edge + far) / 2, -1), (x1 - x0, far - edge, 2), turf, 0)
    rng = Random(4)
    vertices, faces = [], []
    for _ in range(26000):
        x, y = rng.uniform(x0, x1), rng.uniform(edge, far)
        tilt = rng.uniform(-0.6, 0.6)
        n = len(vertices)
        vertices.extend([(x - 0.25, y, 0), (x + 0.25, y, 0), (x + tilt, y + tilt / 2, rng.uniform(1.2, 3.5))])
        faces.append((n, n + 1, n + 2))
    mesh_object("Grass blades", vertices, faces, material("Grass", (0.2, 0.38, 0.06), (3, 5, 5), 0.006))
    print(f"Site {x1 - x0:g} cm long; tarmac strip {2 * edge:g} cm wide; lawn strip {far - edge:g} cm wide")


def _chalk_lines(d, centre):
    """Draw the start and brake lines across the tarmac lane."""
    chalk = material("Orange chalk", (0.95, 0.5, 0.16), (6, 6, 6), 0.02)
    for x in (-d["run_up"], 0):
        box("Chalk line", (x, centre, 0.05), (d["chalk_width"], d["lane_width"], 0.1), chalk, 0)


def _bottle_gates(d, centre):
    """Stand a bottle at each end of the start and brake lines, because chalk does not show on grass."""
    bottle = material("Clear bottle", (0.7, 0.85, 0.92), (20, 20, 20), 0.002, 0.15)
    label = material("Blue label", (0.07, 0.3, 0.7), (20, 20, 20), 0.002)
    cap = material("Red cap", (0.75, 0.1, 0.06), (20, 20, 20), 0.002)
    half, h, radius = d["lane_width"] / 2 + d["bottle_offset"], d["bottle_height"], d["bottle_radius"]
    for x in (-d["run_up"], 0):
        for side in (-1, 1):
            y = centre + side * half
            smooth_cylinder("Bottle", (x, y, h * 0.4), radius, h * 0.8, bottle, sides=32)
            smooth_cylinder("Bottle label", (x, y, h * 0.42), radius + 0.05, h * 0.3, label, sides=32)
            smooth_cylinder("Bottle neck", (x, y, h * 0.88), 1.3, h * 0.16, bottle, sides=24)
            smooth_cylinder("Cap", (x, y, h - 1), 1.5, 2, cap, sides=24)


def _check_run_up(d):
    """Keep the bike and every push behind the brake line."""
    if d["run_up"] < d["wheelbase"] + d["wheel_diameter"] + d["pushes"] * d["stride"]:
        raise ValueError("The run-up must hold the bike and every push before the brake line")


def _tube(name, points, radius, finish):
    """Bend a round tube through the given points."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 4
    curve.use_fill_caps = True
    path = curve.splines.new("POLY")
    path.points.add(len(points) - 1)
    for point, co in zip(path.points, points, strict=True):
        point.co = (*co, 1)
    curve.materials.append(finish)
    part = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(part)
    return part


def _wheel(name, x, d):
    """Stand one tyre and its plastic disc on the ground with the axle across the lane."""
    r, w = d["wheel_diameter"] / 2, d["tyre_width"]
    rubber = material("Tyre", (0.05, 0.05, 0.055), (8, 8, 8), 0.02, 0.85)
    bpy.ops.mesh.primitive_torus_add(
        major_segments=96, minor_segments=16, major_radius=r - w / 2, minor_radius=w / 2, location=(x, 0, r)
    )
    tyre = bpy.context.object
    tyre.name = name
    tyre.rotation_euler = (pi / 2, 0, 0)
    tyre.data.materials.append(rubber)
    disc = smooth_cylinder(
        "Wheel disc", (x, 0, r), r - w + 0.5, 2.4, material("Grey rim", (0.55, 0.57, 0.6), (9, 9, 9), 0.002), sides=64
    )
    disc.rotation_euler = (pi / 2, 0, 0)
    bpy.context.view_layer.update()
    _close(f"{name} on the ground", mesh_bounds(tyre)[2][0], 0)
    _close(f"{name} diameter", mesh_bounds(tyre)[2][1] - mesh_bounds(tyre)[2][0], d["wheel_diameter"])
    return tyre


def _bike(d, front):
    """Build the balance bike with its front tyre touching the ground at x = front."""
    r, rear = d["wheel_diameter"] / 2, front - d["wheelbase"]
    _wheel("Front tyre", front, d)
    _wheel("Rear tyre", rear, d)
    paint = material("Red frame", (0.75, 0.08, 0.05), (12, 12, 12), 0.002, 0.35)
    tr = d["tube_radius"]
    post = (rear + 15, 0, r + 10)
    head = (front - 9, 0, r + 28)
    for side in (-3, 3):
        _tube("Rear stay", [(rear, side, r), (post[0], side * 0.5, post[2])], tr * 0.7, paint)
        _tube("Fork blade", [(front, side, r), (head[0], side * 0.5, head[2] - 4)], tr * 0.7, paint)
    _tube("Main tube", [post, (head[0], 0, head[2] - 4)], tr, paint)
    _tube("Head tube", [(head[0], 0, head[2] - 6), head], tr * 1.2, paint)
    seat_top = d["seat_height"]
    _tube("Seat post", [post, (post[0] - 2, 0, seat_top - d["seat"][2])], tr * 0.8, paint)
    black = material("Black seat", (0.04, 0.05, 0.07), (10, 10, 10), 0.004, 0.5)
    seat = box("Seat", (post[0] - 2, 0, seat_top - d["seat"][2] / 2), tuple(d["seat"]), black, 1.2)
    bar = d["bar_height"]
    half = d["bar_width"] / 2
    _tube("Stem", [head, (head[0] - 2, 0, bar)], tr, paint)
    _tube("Handlebar", [(head[0] - 2, -half, bar), (head[0] - 2, half, bar)], tr * 0.8, paint)
    for side in (-1, 1):
        _tube("Grip", [(head[0] - 2, side * (half - 9), bar), (head[0] - 2, side * half, bar)], tr * 1.4, black)
    bpy.context.view_layer.update()
    _close("Seat height", mesh_bounds(seat)[2][1], seat_top)
    clearance = (d["lane_width"] - d["bar_width"]) / 2
    if clearance < d["bar_margin"] or bar <= seat_top:
        raise ValueError("Keep the handlebar inside the lane with room each side and above the seat")
    length = d["wheelbase"] + d["wheel_diameter"]
    print(f"Bike {length:g} cm long, seat {seat_top:g} cm, handlebar {d['bar_width']:g} cm wide at {bar:g} cm")
    print(f"Handlebar clears each lane edge by {clearance:g} cm")


def _resting_lean(d):
    """Return the lean that puts both tyres and one handlebar grip on the ground, and the lift it needs."""
    half_tyre = d["tyre_width"] / 2
    low, high = 0.0, pi / 2
    for _ in range(60):
        lean = (low + high) / 2
        tyre = half_tyre * (cos(lean) - 1)
        grip = (d["bar_height"] - d["tube_radius"] * 1.4) * cos(lean) - d["bar_width"] / 2 * sin(lean)
        low, high = (lean, high) if grip > tyre else (low, lean)
    return lean, half_tyre * (1 - cos(lean))


def _lay_down(d, parts):
    """Lay the checked bike on its side, because a balance bike has no stand."""
    lean, lift = _resting_lean(d)
    fallen = Matrix.Translation((0, 0, lift)) @ Matrix.Rotation(-lean, 4, "X")
    for part in parts:
        part.matrix_world = fallen @ part.matrix_world
    bpy.context.view_layer.update()
    reach = d["bar_height"] * sin(lean) + d["bar_width"] / 2 * cos(lean)
    if reach > d["lane_width"] / 2:
        raise ValueError("The resting bike must stay inside its lane")
    print(f"Resting bike leans {lean * 180 / pi:.0f} degrees and reaches {reach:.0f} cm from the lane centre")


def _check_tape(d):
    """Check that the tape reaches along the run-up and the stop zone.

    It is put away before a ride.
    """
    if d["tape_length"] < max(d["run_up"], d["stop_zone"]):
        raise ValueError("The tape must cover the whole run-up and stop zone")


def _sun():
    """Light the lanes with soft afternoon sun and open sky."""
    bpy.ops.object.light_add(type="SUN", location=(-300, -400, 500))
    sun = bpy.context.object
    sun.rotation_euler = (Vector((0, 0, 0)) - sun.location).to_track_quat("-Z", "Y").to_euler()
    sun.data.energy = 3.6
    sun.data.angle = 0.06
    sun.data.color = (1, 0.92, 0.8)


def _far_view():
    """Let the camera see the whole 14 m site, because the default view ends after 10 m."""
    bpy.ops.object.camera_add()
    camera = bpy.context.object
    camera.data.clip_end = 5000
    bpy.context.scene.camera = camera


def assemble() -> None:
    """Check both lanes and the bike, then lay the bike down at the start line on tarmac."""
    d = dimensions()
    tarmac, grass = _lanes(d)
    _ground(d, tarmac, grass)
    _check_run_up(d)
    _check_tape(d)
    _chalk_lines(d, tarmac)
    _bottle_gates(d, grass)
    before = set(bpy.context.scene.objects)
    _bike(d, -d["run_up"])
    _lay_down(d, set(bpy.context.scene.objects) - before)
    _sun()
    _far_view()
    for foot in d["foot_lengths"]:
        print(f"Heel-to-toe step {foot:g} cm: {d['stop_zone'] / foot:.0f} steps cover the stop zone")
    print(
        f"Run-up {d['run_up']:g} cm for {d['pushes']} pushes of {d['stride']:g} cm; free stop zone {d['stop_zone']:g} cm"
    )
