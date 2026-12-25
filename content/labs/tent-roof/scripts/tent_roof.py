"""Check how four tabletop posts can support a cloth roof with one adjustable corner.

Purpose: Model the contact positions and one possible cloth shape at each corner height.
Scope: Dimensions are in centimetres. The opening shows a lightweight ball in the centre of
    the middle setting. The cloth surface illustrates how the same dip can acquire a downhill
    route after a corner drops. The slots, holders, wrapped paper balls and drawn lines follow the
    building steps. The cloth shape is a prescribed paraboloid rather than calculated from fabric tension.
Usage: Run make model tent-roof or make render tent-roof from the repository root.
Outputs: Create the assembled roof and report the attachment lengths and model clearance for each setting.
Failure: Raise ValueError when the panels cannot reach the corners, a slot meets its holder, or the fabric or ball
    fouls the base or a post.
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


def _slotted_tube(centre, height, radius, wall, slots, width, finish):
    """Build an open tube with slots cut down from the rim.

    Each slot has a direction and a depth.
    """
    half = width / 2 / radius
    edges = {2 * pi * step / 72 for step in range(72)}
    for angle, _ in slots:
        near = {edge for edge in edges if abs((edge - angle + pi) % (2 * pi) - pi) <= half}
        edges = (edges - near) | {(angle - half) % (2 * pi), (angle + half) % (2 * pi)}
    angles = sorted(edges)
    levels = sorted({0, height, *(height - depth for _, depth in slots)})
    n = len(angles)
    vertices = [(centre.x + radius * cos(a), centre.y + radius * sin(a), z) for z in levels for a in angles]
    faces = []
    for i, angle in enumerate(angles):
        following = angles[(i + 1) % n] + (2 * pi if i == n - 1 else 0)
        middle = (angle + following) / 2
        floor = min(
            (height - depth for slot, depth in slots if abs((middle - slot + pi) % (2 * pi) - pi) < half),
            default=height,
        )
        for row, z in enumerate(levels[:-1]):
            if z < floor:
                j = (i + 1) % n
                faces.append((row * n + i, row * n + j, (row + 1) * n + j, (row + 1) * n + i))
    post = _mesh("Cardboard post", vertices, faces, finish)
    shell = post.modifiers.new("Tube wall", "SOLIDIFY")
    shell.thickness = wall
    shell.offset = -1
    return post


def _holder(centre, inward, d, card, tape):
    """Stand the folded strip inside the foot of a tube, with its tabs on the line to the middle."""
    middle = d["holder_length"] - 2 * d["holder_tab"]
    corner = sqrt(middle**2 + d["holder_width"] ** 2) / 2
    if not 0 < d["post_radius"] - d["post_wall"] - corner < 0.15:
        raise ValueError("The holder needs to fill the inside of the tube and still slide in")
    along = Vector((cos(inward), sin(inward), 0))
    flat = box("Holder floor", (centre.x, centre.y, 0.03), (middle, d["holder_width"], 0.05), card, 0.005)
    flat.rotation_euler.z = inward
    strip = box("Holder tape", (centre.x, centre.y, 0.07), (1.5, 3.4, 0.03), tape, 0.005)
    strip.rotation_euler.z = inward
    for sign in (-1, 1):
        place = Vector((centre.x, centre.y, d["holder_tab"] / 2)) + along * sign * (middle / 2 - 0.03)
        tab = box("Holder tab", tuple(place), (0.05, d["holder_width"], d["holder_tab"]), card, 0.005)
        tab.rotation_euler.z = inward


def _check_slots(d: dict) -> None:
    """Check that every slot stays above the holder and that the slots leave firm card between them."""
    deepest = d["slot_depth"] + max(d["corner_drops"])
    if d["post_height"] - deepest <= d["holder_tab"]:
        raise ValueError("The deepest slot must end above the holder")
    gap = 2 * pi * d["post_radius"] / d["slots_on_adjustable_tube"] - d["slot_width"]
    if gap < 3 or not d["slot_width"] < d["paper_ball"] < d["post_radius"]:
        raise ValueError("The paper ball must stay inside the tube and the card between the slots must stay firm")
    if d["base_size"] / 2 < d["span"] / 2 + d["post_radius"] * (1 + 1 / sqrt(2)):
        raise ValueError("Every tube must stand whole on the base")
    heights = [d["post_height"] - d["slot_depth"] - drop for drop in d["corner_drops"]]
    print(f"Slots verified: corner heights {heights} cm, {gap:.1f} cm of card between slots.")


def assemble() -> None:
    """Check all settings and build the middle corner position with the ball at the start."""
    d = dimensions()
    height, radius, wall = d["post_height"], d["post_radius"], d["post_wall"]
    span, fabric, depth = d["span"], d["fabric"], d["hollow_depth"]
    ball_radius = d["ball_diameter"] / 2
    if not 0 < wall < radius or not 0 < ball_radius < span / 4:
        raise ValueError("Keep the balls and tubes clear of the test position")
    _check_slots(d)
    top = height - d["slot_depth"]
    tip = d["fold_tip"]
    between_folds = fabric * sqrt(2) - 2 * tip
    if not tip >= pi * d["paper_ball"] / 2 + 1:
        raise ValueError("Leave a tip that wraps the paper ball")

    # The longest line between attachments is the diagonal to the adjustable corner.
    # Measure the actual model surface on that line, allowing for the tube walls at its ends.
    resolution = 28
    drops = d["corner_drops"]
    for drop in drops:
        route = [
            Vector(_surface_point(i / resolution, 1 - i / resolution, span, top, drop, depth))
            for i in range(resolution + 1)
        ]
        diagonal = sum((b - a).length for a, b in pairwise(route)) + 2 * wall
        stretch = diagonal / between_folds - 1
        if not -0.03 < stretch < 0.05 or not 0 <= drop < top - 1:
            raise ValueError("Cloth between the bands must reach each mark with little slack or stretch")
        lowest = min(route, key=lambda point: point.z)
        print(
            f"Corner drop {drop:g} cm: fabric diagonal {diagonal:.2f} cm, height at adjustable post {top - drop:.2f} cm."
        )
        print(f"  Stretch between bands {stretch:+.1%}, lowest point {lowest.xy.length:.1f} cm from the dot.")

    cloth = material("Turquoise cotton knit", (0.035, 0.47, 0.51), (52, 52, 12), 0.029, 0.88)
    kraft = material("Reclaimed cardboard tubes", (0.59, 0.34, 0.18), (12, 12, 18), 0.014)
    tape = material("Cream masking tape", (0.85, 0.68, 0.35), (22, 22, 22), 0.004)
    foam = material("Coral foam ball", (0.86, 0.19, 0.11), (28, 28, 28), 0.027, 0.82)
    white = material("Thin card", (0.86, 0.66, 0.42), (12, 12, 18), 0.006)
    rubber = material("Red elastic", (0.48, 0.018, 0.01), (20, 20, 21), 0.01)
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
        inward = atan2(-outward.y, -outward.x) % (2 * pi)
        adjustable = (u, v) == (1, 0)
        slots = [(inward, height - contact.z)]
        if adjustable:
            turn = 2 * pi / d["slots_on_adjustable_tube"]
            slots += [
                ((inward + sign * turn) % (2 * pi), d["slot_depth"] + other)
                for sign, other in ((-1, drops[0]), (1, drops[2]))
            ]
        _slotted_tube(centre, height, radius, wall, slots, d["slot_width"], kraft)
        if not isclose((centre - contact.xy).length, radius, abs_tol=0.00001):
            raise ValueError("The cloth corner must meet the side of its tube")
        _holder(centre, inward, d, white, tape)
        # The band holds the cloth round the paper ball just inside the wall.
        ball_size = d["paper_ball"] / 2
        inside = contact.xy + (wall + 0.35 + ball_size) * outward
        bpy.ops.mesh.primitive_uv_sphere_add(radius=ball_size, location=(*inside, contact.z + 0.2))
        bpy.context.object.name = "Cloth round a paper ball"
        bpy.context.object.data.materials.append(cloth)
        tilt = (0, pi / 2, atan2(outward.y, outward.x))
        neck = contact.xy + 0.1 * outward
        bpy.ops.mesh.primitive_cylinder_add(radius=0.2, depth=1.1, location=(*neck, contact.z + 0.2), rotation=tilt)
        bpy.context.object.name = "Gathered cloth"
        bpy.context.object.data.materials.append(cloth)
        band = contact.xy + (wall + 0.2) * outward
        bpy.ops.mesh.primitive_torus_add(
            major_radius=0.24, minor_radius=0.07, location=(*band, contact.z + 0.2), rotation=tilt
        )
        bpy.context.object.name = "Rubber band"
        bpy.context.object.data.materials.append(rubber)

    centre_z = _surface_point(0.5, 0.5, span, top, drop, depth)[2]
    bpy.ops.mesh.primitive_uv_sphere_add(radius=ball_radius, location=(0, 0, centre_z + ball_radius))
    ball = bpy.context.object
    ball.name = "Foam ball at release point"
    ball.data.materials.append(foam)
    for face in ball.data.polygons:
        face.use_smooth = True
    if not isclose(ball.location.z - ball.dimensions.z / 2, centre_z, abs_tol=0.00001):
        raise ValueError("The ball must touch the cloth at the release point")
    # Four lines from edge to edge cross at the corners of the square.
    board = material("Corrugated board", (0.55, 0.32, 0.16), (12, 18, 19), 0.03)
    size, thick, half = d["base_size"], d["base_thickness"], span / 2
    box("Cardboard base", (0, 0, -thick / 2), (size, size, thick), board, 0.05)
    for place in (-half, half):
        box("Drawn line", (place, 0, 0.01), (0.12, size, 0.02), ink, 0)
        box("Drawn line", (0, place, 0.01), (size, 0.12, 0.02), ink, 0)
    surface = material("Pale clay worktable", (0.63, 0.45, 0.35), (8, 8, 8), 0.006)
    box("Worktable", (0, 0, -thick - 0.5), (145, 130, 1), surface, 0)
    light((-19, -20, 33), (0, 0, 5), 7500, 22)
    light((17, 10, 25), (0, 0, 5), 5200, 20)
