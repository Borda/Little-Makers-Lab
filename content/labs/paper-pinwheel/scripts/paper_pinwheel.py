"""Assemble the paper rotor and check the gap at the pencil eraser.

Purpose: Roll the four paper quarters into blades and confirm that the rotor has room to turn on its pin.
Scope: Work in centimetres. Each blade is a flat quarter of the sheet rolled about its own cut edge, so the
    lengths on the paper stay true. The rear surface stays in front of the eraser at every rotation angle.
Usage: Run make model paper-pinwheel or make render paper-pinwheel from the project root.
Outputs: Log the diagonal cut length, roll width, axial clearance, embedded pin length and three puff angles.
    Leave the pencil upright and one blade marked in the shared Blender studio.
Failure: Raise an error if the sheet cuts meet, the rotor rubs or the point can emerge from the eraser.
Used by: The shared studio for the pinwheel opening picture and chapter preview.
"""

from itertools import pairwise
from math import cos, dist, isclose, pi, radians, sin, sqrt

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _roll(length, depth, samples=48):
    """Return points across a strip that leaves the hub, rolls forward and returns to the hub.

    The search widens the roll until its outline is as long as the flat strip.
    """
    # The roll lies flat under the tape, keeps its lower layer near the pencil and peaks after the turn.
    peak = (7 / 12) ** 7 * (5 / 12) ** 5

    def outline(width):
        ts = [i / 480 for i in range(481)]
        return [(width * sin(pi * t) ** 2, depth * t**7 * (1 - t) ** 5 / peak) for t in ts]

    def measure(points):
        return sum(dist(a, b) for a, b in pairwise(points))

    low, high = 0.5, length
    for _ in range(50):
        middle = (low + high) / 2
        low, high = (middle, high) if measure(outline(middle)) < length else (low, middle)
    points = outline(low)
    # Space the samples evenly along the paper so the width of the blade shrinks evenly too.
    result, run, target = [points[0]], 0, 1
    for a, b in pairwise(points):
        run += dist(a, b)
        if target < samples and run >= length * target / samples:
            result.append(b)
            target += 1
    return [*result, points[-1]]


def _blade(name, turn, reach, depth, height, finishes, thickness):
    """Roll one quarter of the sheet about its cut edge until the marked tip lies on the hub."""
    edge, side = Vector((-1, 0, 1)).normalized(), Vector((1, 0, 1)).normalized()
    strip = _roll(reach, depth)
    count = len(strip) - 1
    vertices = []
    for index, (across, forward) in enumerate(strip):
        along = reach * (1 - index / count)
        for share in (0, 0.25, 0.5, 0.75, 1):
            point = edge * (along * share) + side * across
            x, y, z = point.x, -forward, point.z
            vertices.append((x * cos(turn) - z * sin(turn), y, height + x * sin(turn) + z * cos(turn)))
    faces = [
        (5 * i + j, 5 * i + j + 1, 5 * i + j + 6, 5 * i + j + 5)
        for i in range(count)
        for j in range(4)
        if i < count - 1
    ]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    blade = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(blade)
    for finish in finishes:
        mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = True
    solidify = blade.modifiers.new("Paper", "SOLIDIFY")
    solidify.thickness = thickness
    solidify.offset = 0
    solidify.material_offset = 1
    return blade


def _pin_part(name, centre, radius, length, finish):
    """Add a round part of the drawing pin along the horizontal rotor axis."""
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=48, radius=radius, depth=length, location=centre, rotation=(radians(90), 0, 0)
    )
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(finish)
    return obj


def assemble() -> None:
    """Check all four blades, the shielded point and the equal-distance puff directions."""
    d = dimensions()
    half = d["sheet"] / 2
    stop = d["stop_from_centre"] / sqrt(2)
    height, depth, thickness = d["axle_height"], d["blade_depth"], d["paper_thickness"]
    if not 0 < stop < half:
        raise ValueError("The four diagonal cuts must stop before reaching the centre.")
    white = material("White paper", (0.86, 0.86, 0.83), (15, 15, 15), 0.009)
    green = material("Green paper", (0.05, 0.42, 0.17), (15, 15, 15), 0.009)
    tape = material("Yellow paper tape", (0.92, 0.52, 0.08), (15, 15, 15), 0.006)
    violet = material("Violet plastic", (0.30, 0.07, 0.47), (15, 15, 15), 0.002)
    pencil = material("Blue lacquer", (0.05, 0.27, 0.62), (6, 6, 3), 0.01)
    pink = material("Pink rubber", (0.75, 0.20, 0.18), (12, 12, 12), 0.015)
    metal = material("Matte aluminium", (0.58, 0.60, 0.65), (13, 13, 2), 0.01, 0.36)
    point = material("Pin steel", (0.19, 0.21, 0.25), (16, 16, 9), 0.005, 0.28)
    reach = half * sqrt(2)
    blades = [_blade("Paper blade", radians(90 * i), reach, depth, height, (green, white), thickness) for i in range(4)]
    box("Paper hub", (0, 0, height), (stop * 2, thickness, stop * 2), white, 0.002)
    for i in range(4):
        strip = box("Tape", (0, -0.05 - 0.012 * i, height), (1.5, 0.01, 0.9), tape, 0.002)
        strip.rotation_euler.y = radians(45 + 90 * i)
    centre_y = d["axle_gap"] + d["eraser_radius"]
    eraser = box("Pencil eraser", (0, centre_y, height), (0.82, 2 * d["eraser_radius"], d["eraser_height"]), pink, 0.14)
    body_bottom = 0.5
    rim = height - d["eraser_height"] / 2
    box("Ferrule", (0, centre_y, rim - 0.32), (0.82, 0.82, 0.68), metal, 0.10)
    box("Pencil", (0, centre_y, (rim + body_bottom - 0.65) / 2), (0.74, 0.74, rim - body_bottom - 0.65), pencil, 0.09)
    span_start = -0.11 - thickness
    span_end = d["axle_gap"] + d["tip_embed"]
    axle = _pin_part(
        "Covered drawing-pin shaft", (0, (span_start + span_end) / 2, height), 0.047, span_end - span_start, point
    )
    _pin_part("Drawing-pin head", (0, span_start - 0.10, height), 0.44, 0.20, violet)

    # A dot on one free tip marks the turning in the observation.
    rows = blades[0].data.vertices
    row = 5 * 9
    a, b, c = rows[row + 3].co, rows[row + 5 + 3].co, rows[row + 2].co
    outward = (b - a).cross(c - a).normalized()
    outward = outward if outward.y < 0 else -outward
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=12, radius=0.6, location=a + outward * 0.02)
    dot = bpy.context.object
    dot.name = "Turn mark"
    dot.scale.z = 0.04
    dot.rotation_euler = outward.to_track_quat("Z", "Y").to_euler()
    dot.data.materials.append(violet)

    back = max(v.co.y for obj in blades for v in obj.data.vertices)
    front = eraser.location.y - eraser.dimensions.y / 2
    gap = front - back - thickness / 2
    covered = axle.location.y + (span_end - span_start) / 2 - front
    cut = dist(rows[0].co, rows[4].co) - d["stop_from_centre"]
    width = max(across for across, _ in _roll(reach, depth))
    if gap <= 0 or not 0 < covered < eraser.dimensions.y or not isclose(cut, (half - stop) * sqrt(2), abs_tol=0.00001):
        raise ValueError("Check the measured blade clearance, cut length and pin coverage.")
    hub = (0, 0, height)
    radius = d["puff_distance"]
    for angle in d["angles"]:
        source = (radius * sin(radians(angle)), -radius * cos(radians(angle)), height)
        if not isclose(dist(source, hub), radius):
            raise ValueError("Use the same hub distance from each direction.")
    print(
        f"Four cuts {cut:.2f} cm; roll width {width:.2f} cm; axial clearance {gap:.2f} cm; embedded shaft {covered:.2f} cm"
    )
    print(f"Puff angles {d['angles']} degrees at {radius:g} cm from the hub")

    table = material("Pale blue worktop", (0.53, 0.69, 0.78), (4, 4, 6), 0.008)
    box("Background table", (0, 0, -1), (125, 150, 2), table, 0.18)
    wall = material("Pale blue wall", (0.62, 0.78, 0.88), (4, 4, 6), 0.004)
    box("Background wall", (0, 45, 40), (260, 2, 110), wall, 0.18)
    light((-20, -40, 47), (0, 0, height), 21000, 25)
    light((17, 16, 34), (0, 0, height), 9000, 19)
