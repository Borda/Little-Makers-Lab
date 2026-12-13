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


def _figure(x, width, height, depth, colour):
    """Stand a flat fir-tree figure on a small wooden base."""
    profile = [
        (-0.15, 0.1),
        (-0.5, 0.1),
        (-0.29, 0.45),
        (-0.39, 0.45),
        (0, 1),
        (0.39, 0.45),
        (0.29, 0.45),
        (0.5, 0.1),
        (0.15, 0.1),
        (0.15, 0),
        (-0.15, 0),
    ]
    vertices = [(side * depth / 2, y * width, z * height) for side in (-1, 1) for y, z in profile]
    n = len(profile)
    edges = [(i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)]
    mesh = bpy.data.meshes.new("Fir silhouette")
    mesh.from_pydata(vertices, [], [tuple(reversed(range(n))), tuple(range(n, 2 * n)), *edges])
    mesh.update()
    shape = bpy.data.objects.new("Standing figure", mesh)
    bpy.context.collection.objects.link(shape)
    shape.location.x = x
    shape.data.materials.append(colour)
    return shape


def assemble() -> None:
    """Check all three projections and light the middle setup."""
    d = dimensions()
    distance, width, height = d["screen_distance"], d["screen_width"], d["screen_height"]
    trials, lens_height = d["trial_distances"], d["lens_height"]
    paper = material("Bright paper", (0.87, 0.88, 0.84), (18, 18, 18), 0.009)
    wall = material("Muted blue wall", (0.19, 0.35, 0.47), (25, 25, 10), 0.012)
    green = material("Painted wood", (0.08, 0.49, 0.27), (18, 7, 3), 0.021)
    wood = material("Beech foot", (0.76, 0.46, 0.18), (6, 14, 2), 0.021)
    teal = material("Blue torch", (0.021, 0.25, 0.43), (16, 16, 16), 0.015, 0.38)
    rubber = material("Torch grip", (0.033, 0.052, 0.07), (38, 38, 38), 0.027)
    gold = material("Gold switch", (0.98, 0.59, 0.12), (15, 15, 15), 0.013)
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
    bpy.ops.mesh.primitive_cylinder_add(
        radius=1.72, depth=0.1, location=(-distance - 0.05, 0, lens_height), rotation=(0, pi / 2, 0)
    )
    lens = bpy.context.object
    lens.name = "Front of lens"
    lens.data.materials.append(paper)
    toy = _figure(trials[1] - distance, d["figure_width"], d["figure_height"], d["figure_depth"], green)
    foot = box("Foot", (toy.location.x, 0, 0.21), (2.6, 2.3, 0.42), wood, 0.13)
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
        projected_width = max(abs(y * span / x) for x, y, _ in points) * 2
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
