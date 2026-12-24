"""Build the fixed-torch shadow comparison and check paper clearance.

Purpose: Model how an opaque figure's position changes the width of its projected outline.
Scope: Read centimetres from out/geometry.json and model the figure, its foot, an A4 sheet and the fixed torch.
    The ray check treats the torch as a point source and clips below the tabletop. A real LED and lens need a
    physical trial to establish sharpness and whether children can trace the outlines.
Usage: Run make model growing-shadow or make render growing-shadow at the repository root.
Outputs: Add the table scene and report outline widths and screen margins for three figure distances.
Failure: Raise ValueError if the figure intersects the torch or screen, or the outline exceeds the usable paper.
Used by: tools/studio.py in an isolated copy of this lab.
"""

from math import isclose, pi, radians

import bpy
from studio import box, dimensions, light, material


def _outline(width, height):
    """Return the smoothed outline of a flat bear, centred on y with its feet at z = 0."""
    half = [
        (0, 0),
        (0.36, 0),
        (0.40, 0.05),
        (0.33, 0.14),
        (0.32, 0.30),
        (0.46, 0.26),
        (0.52, 0.33),
        (0.48, 0.42),
        (0.34, 0.51),
        (0.24, 0.55),
        (0.35, 0.60),
        (0.39, 0.70),
        (0.33, 0.80),
        (0.44, 0.82),
        (0.45, 0.94),
        (0.34, 1.01),
        (0.21, 0.94),
        (0, 0.97),
    ]
    points = half + [(-y, z) for y, z in reversed(half[1:-1])]
    for _ in range(2):  # Cut each corner twice for an outline a child can trace.
        pairs = list(zip(points, points[1:] + points[:1], strict=True))
        points = [
            tuple(p + (q - p) * share for p, q in zip(one, two, strict=True))
            for one, two in pairs
            for share in (0.25, 0.75)
        ]
    low, high = min(z for _, z in points), max(z for _, z in points)
    side = max(y for y, _ in points)
    return [(y / side * width / 2, (z - low) / (high - low) * height) for y, z in points]


def _figure(x, width, height, depth, colour):
    """Stand a flat wooden bear on a small base."""
    profile = _outline(width, height)
    vertices = [(side * depth / 2, y, z) for side in (-1, 1) for y, z in profile]
    n = len(profile)
    edges = [(i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)]
    mesh = bpy.data.meshes.new("Bear silhouette")
    mesh.from_pydata(vertices, [], [tuple(reversed(range(n))), tuple(range(n, 2 * n)), *edges])
    mesh.update()
    shape = bpy.data.objects.new("Standing figure", mesh)
    bpy.context.collection.objects.link(shape)
    shape.location.x = x
    shape.data.materials.append(colour)
    return shape


def assemble() -> None:
    """Check all three projections and light the first setup."""
    d = dimensions()
    distance, width, height = d["screen_distance"], d["screen_width"], d["screen_height"]
    trials, lens_height = d["trial_distances"], d["lens_height"]
    paper = material("Bright paper", (0.87, 0.88, 0.84), (18, 18, 18), 0.009)
    wall = material("Muted blue wall", (0.19, 0.35, 0.47), (25, 25, 10), 0.012)
    bear = material("Painted wood", (0.72, 0.27, 0.10), (18, 7, 3), 0.021)
    wood = material("Beech foot", (0.76, 0.46, 0.18), (6, 14, 2), 0.021)
    teal = material("Teal torch", (0.03, 0.36, 0.34), (16, 16, 16), 0.015, 0.38)
    rubber = material("Torch grip", (0.033, 0.052, 0.07), (38, 38, 38), 0.027)
    gold = material("Paper tape", (0.98, 0.59, 0.12), (15, 15, 15), 0.013)
    box("Wall", (0.3, 0, 39), (0.6, 320, 78), wall, 0)
    screen = box("A4 paper", (-0.045, 0, height / 2), (0.09, width, height), paper, 0)
    for y in (-width / 2 + 1.2, width / 2 - 1.2):
        box("Tape", (-0.1, y, height), (0.035, 1.6, 4), gold, 0.012)
    table = material("Table surface", (0.09, 0.21, 0.29), (5, 12, 4), 0.015)
    box("Table", (-75, 0, -0.8), (150, 320, 1.6), table, 0)
    length = d["torch_length"]
    box("Torch body", (-distance - length / 2, 0, lens_height), (length, 4.2, 4.8), teal, 0.85)
    for offset in (3.4, 4.2, 5, 5.8, 6.6, 7.4):
        box("Grip band", (-distance - offset, 0, lens_height), (0.35, 4.22, 4.76), rubber, 0.17)
    box("Switch", (-distance - 2, 0, lens_height + 2.42), (1.3, 0.95, 0.26), gold, 0.12)
    # One strip crosses the torch and sticks to the table on both sides, so the torch cannot roll.
    box("Strip over the torch", (-distance - 9.2, 0, lens_height + 2.43), (1.8, 3.4, 0.05), gold, 0.02)
    for side in (-1, 1):
        bend = box("Strip bend", (-distance - 9.2, side * 1.91, lens_height + 2.21), (1.8, 0.95, 0.05), gold, 0.02)
        bend.rotation_euler.x = -side * pi / 4
        box("Strip side", (-distance - 9.2, side * 2.2, lens_height - 0.2), (1.8, 0.06, 4.2), gold, 0.02)
        box("Strip end", (-distance - 9.2, side * 3.6, 0.03), (1.8, 2.9, 0.05), gold, 0.02)
    for trial in trials:
        box("Mark", (trial - distance, 0, 0.03), (1.5, 6, 0.05), gold, 0.02)
    bpy.ops.mesh.primitive_cylinder_add(
        radius=1.72, depth=0.1, location=(-distance - 0.05, 0, lens_height), rotation=(0, pi / 2, 0)
    )
    lens = bpy.context.object
    lens.name = "Front of lens"
    lens.data.materials.append(paper)
    toy = _figure(trials[0] - distance, d["figure_width"], d["figure_height"], d["figure_depth"], bear)
    foot = box("Foot", (toy.location.x, 0, 0.26), (2.6, 4.6, 0.42), wood, 0.13)
    bpy.context.view_layer.update()
    screen_x = min((screen.matrix_world @ v.co).x for v in screen.data.vertices)
    lens_x = max((lens.matrix_world @ v.co).x for v in lens.data.vertices)
    span = screen_x - lens_x
    if not isclose(span, distance, abs_tol=0.1):
        raise ValueError("The fixed lens and paper must be 60 cm apart")
    if min((foot.matrix_world @ v.co).z for v in foot.data.vertices) < -0.001:
        raise ValueError("The foot must stand on the tabletop")
    # Use the same mesh at each distance and project from the fixed front of the lens.
    for trial in trials:
        points = [(trial + v.co.x, v.co.y, v.co.z) for v in toy.data.vertices]
        if min(x for x, _, _ in points) <= 0 or max(x for x, _, _ in points) >= span:
            raise ValueError("The figure must clear the torch and paper")
        x, half, z = max(points, key=lambda point: abs(point[1]) / point[0])
        projected_width = abs(half) * span / x * 2
        if lens_height + (z - lens_height) * span / x < 0:
            raise ValueError("The widest part of the shadow falls below the paper")
        upper = max(lens_height + (z - lens_height) * span / x for x, _, z in points)
        if projected_width >= screen.dimensions.y or upper >= screen.dimensions.z:
            raise ValueError("A projected outline does not fit on the paper")
        print(f"{trial} cm from lens: width {projected_width:.2f} cm, top {upper:.2f} cm above table")
    bpy.ops.object.light_add(type="SPOT", location=(-distance + 0.03, 0, lens_height), rotation=(0, -pi / 2, 0))
    lamp = bpy.context.object
    lamp.data.energy = 235000
    lamp.data.shadow_soft_size = 0.13
    lamp.data.spot_size = radians(39)
    lamp.data.spot_blend = 0.75
    light((-30, -35, 40), (-23, 0, 6), 3200, 34)
    light((-14, 18, 32), (-23, 0, 5), 1700, 21)
