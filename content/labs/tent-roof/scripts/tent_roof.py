"""Check how four tabletop posts can support a cloth roof with one adjustable corner.

Purpose: Model the contact positions and one possible cloth shape at each corner height.
Scope: Dimensions are in centimetres. The opening shows a lightweight ball in the centre of
    the middle setting. The cloth surface illustrates how the same dip can acquire a downhill
    route after a corner drops. The folded tips, tapes and paper follow the building steps. The
    cloth shape is a prescribed paraboloid rather than calculated from fabric tension.
Usage: Run make model tent-roof or make render tent-roof from the repository root.
Outputs: Create the assembled roof and report the attachment lengths and model clearance for each setting.
Failure: Raise ValueError when the panels cannot reach the corners or the fabric or ball fouls the table or a post.
Used by: The shared Blender studio for this lab's preview and illustrated opening.
"""

from itertools import pairwise
from math import atan2, cos, isclose, pi, sin, sqrt

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _surface_point(u, v, span, top, drop, depth):
    """Describe a square fabric panel with one lowered corner at the near right."""
    return (
        (u - 0.5) * span,
        (v - 0.5) * span,
        top - drop * u * (1 - v) - depth * (1 - ((2 * u - 1) ** 2 + (2 * v - 1) ** 2) / 2),
    )


def _mesh(name, vertices, faces, finish):
    """Build a cloth panel or an open cardboard tube with smooth shaded faces."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = True
    return obj


def _wrap(name, centre, inward, lift, outline, finish):
    """Lay a strip or a folded tip on the tube wall.

    Each outline row gives a height and its half angle.
    """
    steps = 12
    points = [
        (
            centre.x + lift * cos(inward + half * (2 * i / steps - 1)),
            centre.y + lift * sin(inward + half * (2 * i / steps - 1)),
            z,
        )
        for z, half in outline
        for i in range(steps + 1)
    ]
    n = steps + 1
    faces = [
        (row * n + i, row * n + i + 1, (row + 1) * n + i + 1, (row + 1) * n + i)
        for row in range(len(outline) - 1)
        for i in range(steps)
    ]
    shell = _mesh(name, points, faces, finish).modifiers.new("Sheet thickness", "SOLIDIFY")
    shell.thickness = 0.04


def assemble() -> None:
    """Check all settings and build the middle corner position with the ball at the start."""
    d = dimensions()
    height, radius, wall = d["post_height"], d["post_radius"], d["post_wall"]
    span, fabric, depth = d["span"], d["fabric"], d["hollow_depth"]
    ball_radius = d["ball_diameter"] / 2
    if not 0 < wall < radius or not 0 < ball_radius < span / 4:
        raise ValueError("Keep the balls and tubes clear of the test position")
    top = height - 0.12
    tip = d["fold_tip"]
    between_folds = fabric * sqrt(2) - 2 * tip
    if not 2 <= tip < height - max(d["corner_drops"]):
        raise ValueError("Leave a folded tip to tape below the lowest mark")

    # The longest line between attachments is the diagonal to the adjustable corner.
    # Measure the actual model surface on that line, allowing space at its ends for tape.
    resolution = 28
    drops = d["corner_drops"]
    for drop in drops:
        route = [
            Vector(_surface_point(i / resolution, 1 - i / resolution, span, top, drop, depth))
            for i in range(resolution + 1)
        ]
        diagonal = sum((b - a).length for a, b in pairwise(route))
        stretch = diagonal / between_folds - 1
        if not -0.03 < stretch < 0.05 or not 0 <= drop < top - 1:
            raise ValueError("Cloth between the folds must reach each mark with little slack or stretch")
        lowest = min(route, key=lambda point: point.z)
        print(
            f"Corner drop {drop:g} cm: fabric diagonal {diagonal:.2f} cm, height at adjustable post {top - drop:.2f} cm."
        )
        print(f"  Stretch between folds {stretch:+.1%}, lowest point {lowest.xy.length:.1f} cm from the dot.")

    cloth = material("Turquoise cotton knit", (0.035, 0.47, 0.51), (52, 52, 12), 0.029, 0.88)
    kraft = material("Reclaimed cardboard tubes", (0.59, 0.34, 0.18), (12, 12, 18), 0.014)
    tape = material("Cream masking tape", (0.85, 0.68, 0.35), (22, 22, 22), 0.004)
    foam = material("Coral foam ball", (0.86, 0.19, 0.11), (28, 28, 28), 0.027, 0.82)
    ink = material("Pencil stripes", (0.17, 0.10, 0.06), (17, 17, 17), 0.004)
    drop = drops[1]
    vertices = [
        _surface_point(i / resolution, j / resolution, span, top, drop, depth)
        for j in range(resolution + 1)
        for i in range(resolution + 1)
    ]
    n = resolution + 1
    faces = [
        (j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i)
        for j in range(resolution)
        for i in range(resolution)
    ]
    if min(z for _, _, z in vertices) <= 1:
        raise ValueError("The roof needs clear space beneath it")
    panel = _mesh("Cotton roof", vertices, faces, cloth)
    fabric_thickness = panel.modifiers.new("Knit thickness", "SOLIDIFY")
    fabric_thickness.thickness = 0.055

    for u, v in ((0, 0), (1, 0), (1, 1), (0, 1)):
        contact = Vector(_surface_point(u, v, span, top, drop, depth))
        outward = contact.xy.normalized()
        centre = contact.xy + radius * outward
        angles = [2 * pi * step / 64 for step in range(64)]
        tube_verts = [(centre.x + radius * cos(a), centre.y + radius * sin(a), z) for z in (0, height) for a in angles]
        tube_faces = [(i, (i + 1) % 64, (i + 1) % 64 + 64, i + 64) for i in range(64)]
        post = _mesh("Cardboard post", tube_verts, tube_faces, kraft)
        shell = post.modifiers.new("Tube wall", "SOLIDIFY")
        shell.thickness = wall
        shell.offset = -1
        if not isclose((centre - contact.xy).length, radius, abs_tol=0.00001):
            raise ValueError("The cloth corner must meet the side of its tube")
        inward = atan2(-outward.y, -outward.x)
        rows = [(contact.z - tip * i / 8, (tip - tip * i / 8) / radius + 0.01) for i in range(9)]
        _wrap("Folded cloth tip", centre, inward, radius + 0.05, rows, cloth)
        _wrap(
            "Roof corner tape",
            centre,
            inward,
            radius + 0.12,
            [(contact.z - 0.35, 1.36), (contact.z - 1.75, 1.36)],
            tape,
        )
        for sign in (-1, 1):
            tangent = Vector((-outward.y, outward.x)) * sign
            foot = centre + tangent * (radius + 0.85)
            strip = box("Base tape on table", (*foot, 0.06), (1.7, 1.5, 0.05), tape, 0.02)
            strip.rotation_euler.z = atan2(tangent.y, tangent.x)
            _wrap(
                "Base tape on tube",
                centre,
                atan2(tangent.y, tangent.x),
                radius + 0.05,
                [(0.05, 0.37), (1.6, 0.37)],
                tape,
            )
        if (u, v) == (1, 0):
            for mark in drops[1:]:
                stripe = box(
                    "Adjustment mark",
                    (*tuple(centre - (radius + 0.015) * outward), top - mark),
                    (1.02, 0.05, 0.11),
                    ink,
                    0.025,
                )
                stripe.rotation_euler.z = pi / 4

    centre_z = _surface_point(0.5, 0.5, span, top, drop, depth)[2]
    bpy.ops.mesh.primitive_uv_sphere_add(radius=ball_radius, location=(0, 0, centre_z + ball_radius))
    ball = bpy.context.object
    ball.name = "Foam ball at release point"
    ball.data.materials.append(foam)
    for face in ball.data.polygons:
        face.use_smooth = True
    if not isclose(ball.location.z - ball.dimensions.z / 2, centre_z, abs_tol=0.00001):
        raise ValueError("The ball must touch the cloth at the release point")
    # The left near post stands at the paper corner. The drawn lines cross at the lowered post.
    paper = material("White paper sheet", (0.93, 0.93, 0.90), (10, 10, 10), 0.003)
    half = span / 2
    box("Paper with the square", (21 / 2 - half, half - 29.7 / 2, 0.015), (21, 29.7, 0.03), paper, 0)
    box("Drawn line", (half, half - 29.7 / 2, 0.035), (0.12, 29.7, 0.02), ink, 0)
    box("Drawn line", (21 / 2 - half, -half, 0.035), (21, 0.12, 0.02), ink, 0)
    surface = material("Pale clay worktable", (0.63, 0.45, 0.35), (8, 8, 8), 0.006)
    box("Worktable", (0, 0, -0.5), (145, 130, 1), surface, 0)
    light((-19, -20, 33), (0, 0, 5), 7500, 22)
    light((17, 10, 25), (0, 0, 5), 5200, 20)
