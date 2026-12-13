"""Show the paper character and its plain reference ball at the same release height.

Purpose: Check the release positions and the fit of four equal threads beneath a square paper napkin.
Scope: Dimensions in centimetres come from out/geometry.json. The two bare balls stay in place as the
    canopy is fitted. The curved sheet illustrates an open shape, without simulating inflation or timing a fall.
Usage: Run make model toy-parachute or make render toy-parachute from the project root.
Outputs: Add the character, reference ball, canopy, threads, backdrop and lighting to the studio scene.
Failure: Raise ValueError before export on inconsistent lengths, misplaced attachments or unequal starting levels.
Used by: The shared Blender studio for the toy parachute card and its preview.
"""

from itertools import pairwise
from math import cos, isclose, sin, sqrt
from random import Random

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _check(label, measured, expected):
    """Allow for Blender's single-precision coordinates in centimetres."""
    if not isclose(measured, expected, abs_tol=0.0001):
        raise ValueError(f"{label}: measured {measured:g} cm, expected {expected:g} cm")


def _paper_pair(d, x):
    """Crumple the two sheets and measure both before fitting the canopy."""
    paper = material("Warm paper", (1, 0.79, 0.44), (8, 8, 8), 0.032)
    ink = material("Felt pen", (0.008, 0.027, 0.055), (7, 7, 7), 0.003)
    radius = d["ball_diameter"] / 2
    rng = Random(21)
    tops = []
    for name, centre in (("Pilot", x), ("Reference", x + d["ball_spacing"])):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=28, ring_count=18, radius=radius, location=(centre, 0, radius))
        ball = bpy.context.object
        ball.name = name
        ball.data.materials.append(paper)
        # Keep the poles and the drawing surface intact while wrinkling the sides.
        for vertex in ball.data.vertices:
            if abs(vertex.co.z) < 0.97 * radius and vertex.co.y > -0.75 * radius:
                vertex.co *= rng.uniform(0.88, 1)
        bpy.context.view_layer.update()
        points = [ball.matrix_world @ vertex.co for vertex in ball.data.vertices]
        tops.append(max(points, key=lambda p: p.z))
        _check("Release level", min(p.z for p in points), 0)
        _check("Paper ball height", tops[-1].z, d["ball_diameter"])
    _check("Spacing", (tops[1] - tops[0]).length, d["ball_spacing"])

    # Small ink marks follow the curvature of the paper face.
    for a, b, size in [(-0.29, 0.18, 0.103), (0.29, 0.18, 0.103)] + [
        (i / 35, (i / 35) ** 2 * 1.65 - 0.34, 0.048) for i in range(-12, 13)
    ]:
        point = Vector((a, -sqrt(1 - a * a - b * b), b)) * radius
        bpy.ops.mesh.primitive_uv_sphere_add(radius=size * radius, location=point + Vector((x, 0, radius)))
        bpy.context.object.data.materials.append(ink)
    return tops[0], tops[1]


def _canopy(d, crown, reference, tape):
    """Drape each edge in equal chords and check the four finished edge lengths."""
    count = 24
    side = d["napkin_side"]
    radius = side / (2 * count * sin(0.65 / count))
    arc = [(radius * sin(i * 1.3 / count), radius * (cos(i * 1.3 / count) - cos(0.65))) for i in range(-12, 13)]
    span = d["thread_length"] - 2 * d["taped_end"]
    if span <= sqrt(2) * arc[-1][0]:
        raise ValueError("The threads must reach below the open corners")
    rise = sqrt(span**2 - 2 * arc[-1][0] ** 2)
    vertices = [crown + Vector((u, v, rise + h + k)) for v, k in arc for u, h in arc]
    width = count + 1
    mesh = bpy.data.meshes.new("Napkin")
    faces = []
    for row in range(count):
        for col in range(count):
            i = row * width + col
            faces.append((i, i + 1, i + 1 + width, i + width))
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    canopy = bpy.data.objects.new("Open napkin", mesh)
    bpy.context.collection.objects.link(canopy)
    mesh.materials.append(material("Coral tissue", (0.94, 0.085, 0.034), (14, 14, 14), 0.04))
    mesh.materials.append(tape)
    for face in mesh.polygons:
        row, col = divmod(face.index, count)
        if min(row, count - 1 - row) < 2 and min(col, count - 1 - col) < 2:
            face.material_index = 1
        face.use_smooth = True

    points = [vertex.co for vertex in mesh.vertices]
    for edge in (points[:width], points[-width:], points[::width], points[count::width]):
        _check("Napkin edge", sum((a - b).length for a, b in pairwise(edge)), side)
    clearance = reference.x - d["ball_diameter"] / 2 - max(p.x for p in points)
    if clearance <= 0:
        raise ValueError("The reference ball must clear the canopy")
    print(f"Two bare balls level. Four {side:g} cm edges, {clearance:.2f} cm clear of the reference.")
    return [points[i] for i in (0, count, -width, -1)]


def assemble() -> None:
    """Fit the four suspension lines to the same character used in the bare trial."""
    d = dimensions()
    crown, reference = _paper_pair(d, -8)
    tape = material("Yellow tape", (1, 0.68, 0.012), (4, 4, 4), 0.006)
    corners = _canopy(d, crown, reference, tape)
    box("Crown tape", crown, (2.1, 1.2, 0.12), tape, 0.05)
    thread = material("Navy cotton", (0.01, 0.024, 0.064), (9, 9, 9), 0.008)
    for corner in corners:
        line = corner - crown
        bpy.ops.mesh.primitive_cylinder_add(radius=0.073, depth=line.length, location=(corner + crown) / 2)
        cord = bpy.context.object
        cord.name = "Suspension thread"
        cord.rotation_euler = line.to_track_quat("Z", "Y").to_euler()
        cord.data.materials.append(thread)
        bpy.context.view_layer.update()
        caps = [cord.matrix_world @ face.center for face in cord.data.polygons if len(face.vertices) > 4]
        low, high = sorted(caps, key=lambda p: p.z)
        _check("Crown contact", (low - crown).length, 0)
        _check("Corner contact", (high - corner).length, 0)
        _check("Cut length", (high - low).length + 2 * d["taped_end"], d["thread_length"])
    print(f"Four threads attached. Free length {line.length:.2f} cm, corners {line.z:.2f} cm above the crown.")
    sky = material("Sky blue", (0.22, 0.56, 0.81), (4, 4, 4), 0.007)
    box("Backdrop", (0, 25, 0), (170, 1, 150), sky, 0)
    light((-20, -35, 44), crown, 31000, 25)
    light((22, -9, 23), crown, 11500, 18)
