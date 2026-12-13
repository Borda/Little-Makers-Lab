"""Assemble the paper rotor and check the gap at the pencil eraser.

Purpose: Model the four curved blades and confirm that the rotor has room to turn on its shaft.
Scope: Work in centimetres. The curved blade surfaces approximate uncreased paper bent into
    the hub. The rear surface stays in front of the eraser at every rotation angle.
Usage: Run make model paper-pinwheel or make render paper-pinwheel from the project root.
Outputs: Log the diagonal cut length, axial clearance, embedded pin length and three puff angles.
    Leave the pencil upright and one blade marked in the shared Blender studio.
Failure: Raise an error if the sheet cuts meet, the rotor rubs or the point can emerge from the eraser.
Used by: The shared studio for the pinwheel opening picture and chapter preview.
"""

from math import cos, dist, isclose, pi, radians, sin, sqrt

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _blade(name, turn, half, stop, depth, height, finish, thickness):
    """Sweep the inner and outer edges of one panel into the folded tip at the hub."""
    vertices = []
    faces = []
    samples = 24
    # The straight end spans the cut. The curved end returns to the centre without a crease.
    for index in range(samples + 1):
        t = index / samples
        first = Vector((-stop, 0, stop)).lerp(Vector((0, -0.025, 0)), t)
        outer = Vector((-half, 0, half)).lerp(Vector((0, -0.025, 0)), t)
        outer.x += half * 0.94 * sin(t * pi)
        outer.z += half * 0.62 * sin(t * pi)
        outer.y -= depth * sin(t * pi)
        first.y -= depth * 0.29 * sin(t * pi)
        for x, y, z in (first, outer):
            vertices.append((x * cos(turn) - z * sin(turn), y, height + x * sin(turn) + z * cos(turn)))
        if index:
            j = 2 * index
            faces.append((j - 2, j - 1, j + 1, j))
    # Weld the pair of endpoints to eliminate the zero-length edge at the folded corner.
    last = faces[-1]
    faces[-1] = (last[0], last[1], last[2] - 1)
    vertices.pop()
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    blade = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(blade)
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = True
    solidify = blade.modifiers.new("Paper", "SOLIDIFY")
    solidify.thickness = thickness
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
    gold = material("Saffron paper", (0.95, 0.44, 0.025), (15, 15, 15), 0.009)
    violet = material("Plum paper", (0.30, 0.07, 0.47), (15, 15, 15), 0.009)
    pencil = material("Petrol lacquer", (0.009, 0.16, 0.18), (6, 6, 3), 0.01)
    pink = material("Pink rubber", (0.75, 0.20, 0.18), (12, 12, 12), 0.015)
    metal = material("Matte aluminium", (0.58, 0.60, 0.65), (13, 13, 2), 0.01, 0.36)
    point = material("Pin steel", (0.19, 0.21, 0.25), (16, 16, 9), 0.005, 0.28)
    blades = [_blade("Paper blade", radians(90 * i), half, stop, depth, height, gold, thickness) for i in range(4)]
    box("Paper hub", (0, 0, height), (stop * 2, thickness, stop * 2), gold, 0.002)
    centre_y = d["axle_gap"] + d["eraser_radius"]
    eraser = box("Pencil eraser", (0, centre_y, height), (0.82, 2 * d["eraser_radius"], d["eraser_height"]), pink, 0.14)
    body_bottom = 0.5
    rim = height - d["eraser_height"] / 2
    box("Ferrule", (0, centre_y, rim - 0.32), (0.82, 0.82, 0.68), metal, 0.10)
    box("Pencil", (0, centre_y, (rim + body_bottom - 0.65) / 2), (0.74, 0.74, rim - body_bottom - 0.65), pencil, 0.09)
    span_start = -0.025 - thickness
    span_end = d["axle_gap"] + d["tip_embed"]
    axle = _pin_part(
        "Covered drawing-pin shaft", (0, (span_start + span_end) / 2, height), 0.047, span_end - span_start, point
    )
    _pin_part("Drawing-pin head", (0, span_start - 0.10, height), 0.44, 0.20, violet)

    # A dot along the first curved panel marks every completed turn in the observation.
    blade = blades[0]
    a, b = [v.co for v in blade.data.vertices[24:26]]
    mark = a.lerp(b, 0.65)
    mark.y -= 0.02
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=8, radius=0.25, location=mark)
    dot = bpy.context.object
    dot.name = "Turn-count mark"
    dot.scale.y = 0.06
    dot.data.materials.append(violet)

    back = max(v.co.y for obj in blades for v in obj.data.vertices)
    front = eraser.location.y - eraser.dimensions.y / 2
    gap = front - back - thickness
    covered = axle.location.y + (span_end - span_start) / 2 - front
    cut = dist(blade.data.vertices[0].co, blade.data.vertices[1].co)
    if gap <= 0 or not 0 < covered < eraser.dimensions.y or not isclose(cut, (half - stop) * sqrt(2), abs_tol=0.00001):
        raise ValueError("Check the measured blade clearance, cut length and pin coverage.")
    hub = (0, 0, height)
    radius = d["puff_distance"]
    for angle in d["angles"]:
        source = (radius * sin(radians(angle)), -radius * cos(radians(angle)), height)
        if not isclose(dist(source, hub), radius):
            raise ValueError("Use the same hub distance from each direction.")
    print(f"Four cuts {cut:.2f} cm; axial clearance {gap:.2f} cm; embedded shaft {covered:.2f} cm")
    print(f"Puff angles {d['angles']} degrees at {radius:g} cm from the hub")

    table = material("Pale blue worktop", (0.53, 0.69, 0.78), (4, 4, 6), 0.008)
    box("Background table", (0, 0, -1), (125, 150, 2), table, 0.18)
    light((-20, -32, 47), (0, 0, height), 12500, 25)
    light((17, 16, 34), (0, 0, height), 9000, 19)
