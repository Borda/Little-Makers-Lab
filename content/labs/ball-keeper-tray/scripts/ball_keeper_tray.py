"""Model the lined tray with the drawn home and the ball at its start.

Purpose: Check that the ball starts well away from the home and that a chance stop on the home stays unlikely.
Scope: Blender assembles a rimmed tray on a carpet, a cloth lining, a paper circle with two crayon rings and a ball
    resting at a narrow rim. The scene uses centimetres throughout.
Usage: Run make model ball-keeper-tray or make render ball-keeper-tray from the repository root.
Outputs: Populate the shared studio with the tray, its contents, a carpet and a wooden floor.
Failure: A home that is too large or too close, a rim too low for the ball or a loose contact stops the model.
Used by: The local studio workflow for the ball-keeper-tray lab's illustrated opening.
"""

from math import cos, pi, sin, sqrt

import bpy
from playroom import floorboards
from studio import box, dimensions, material


def _disc(name: str, radius: float, thickness: float, base: float, finish: bpy.types.Material) -> None:
    """Lay a flat round sheet with its underside at the given height."""
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=128, radius=radius, depth=thickness, location=(0, 0, base + thickness / 2)
    )
    bpy.context.object.name = name
    bpy.context.object.data.materials.append(finish)


def _ball(x: float, radius: float, base: float) -> bpy.types.Object:
    """Rest a felt ball with its curved white seam on the lining."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=48, radius=radius, location=(x, 0, base + radius))
    ball = bpy.context.object
    ball.name = "Tennis ball"
    ball.data.materials.append(material("Yellow felt", (0.68, 0.78, 0.06), (14, 14, 14), 0.012))
    bpy.ops.object.shade_smooth()
    # This closed curve stays on a sphere: a^2 + b^2 + 2ab cos(4t) + 4ab sin^2(2t) = (a + b)^2.
    a, b = 0.75 * radius, 0.25 * radius
    curve = bpy.data.curves.new("Seam", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = 0.1
    line = curve.splines.new("POLY")
    count = 240
    line.points.add(count - 1)
    for index, point in enumerate(line.points):
        t = 2 * pi * index / count
        point.co = (a * cos(t) + b * cos(3 * t), a * sin(t) - b * sin(3 * t), 2 * sqrt(a * b) * sin(2 * t), 1)
    line.use_cyclic_u = True
    seam = bpy.data.objects.new("Ball seam", curve)
    bpy.context.collection.objects.link(seam)
    seam.location = ball.location
    seam.rotation_euler = (0.9, 0.35, 0.5)
    curve.materials.append(material("White rubber", (0.92, 0.92, 0.88), (6, 6, 6), 0.002))
    return ball


def assemble() -> None:
    """Check the start, the size of the home and every contact, then build the scene."""
    d = dimensions()
    length, width, rim, wall = d["tray_length"], d["tray_width"], d["rim_height"], d["wall"]
    radius, home = d["ball_diameter"] / 2, d["home_diameter"] / 2
    start = -(length / 2 - radius - 0.1)
    if abs(start) - home < 1.5 * home:
        raise ValueError("The ball must start at least one and a half home radii outside the home")
    if width / 2 - radius - home < radius:
        raise ValueError("The ball needs room to pass beside the home")
    # The point where the ball touches the floor can reach only this part of the tray.
    chance = pi * home**2 / ((length - 2 * radius) * (width - 2 * radius))
    if chance > 0.2:
        raise ValueError(f"The home fills {chance:.0%} of the reachable floor, so luck would decide")
    if rim - d["cloth"] < 0.75 * radius:
        raise ValueError("The rim is too low to stop the ball")
    if d["carpet_depth"] < width + 30 or d["carpet_length"] < length + 40:
        raise ValueError("The carpet must reach beyond the tray on every side")
    if max(d["ring_radii"]) + 0.3 > home:
        raise ValueError("The drawn home must stay on the paper")

    floorboards(-1.4)
    box(
        "Carpet",
        (0, 0, -1.0),
        (d["carpet_length"], d["carpet_depth"], 0.8),
        material("Apricot fabric", (0.86, 0.5, 0.32), (5, 5, 5), 0.03),
        0.3,
    )
    plastic = material("Teal plastic", (0.03, 0.42, 0.38), (6, 6, 6), 0.003)
    box("Tray floor", (0, 0, -0.3), (length + 2 * wall, width + 2 * wall, 0.6), plastic, 0.25)
    for side in (-1, 1):
        across = (wall, width + 2 * wall, rim + 0.3)
        along = (length + 2 * wall, wall, rim + 0.3)
        box("Tray end", (side * (length + wall) / 2, 0, (rim - 0.3) / 2), across, plastic, 0.2)
        box("Tray side", (0, side * (width + wall) / 2, (rim - 0.3) / 2), along, plastic, 0.2)
    cloth = d["cloth"]
    lining = material("Pale blue cotton cloth", (0.55, 0.72, 0.86), (9, 9, 9), 0.01)
    box("Lining", (0, 0, cloth / 2), (length - 0.1, width - 0.1, cloth), lining, 0.05)
    stripe = material("Blue woven stripe cloth", (0.2, 0.4, 0.68), (9, 9, 9), 0.01)
    for x in (-11.2, -10, 10, 11.2):
        box("Lining stripe", (x, 0, cloth), (0.35, width - 0.3, 0.02), stripe, 0)
    _disc("Paper home", home, d["paper"], cloth + 0.01, material("White paper", (0.93, 0.93, 0.9), (4, 4, 4), 0.002))
    crayon = material("Orange crayon", (0.82, 0.2, 0.03), (12, 12, 12), 0.004)
    for ring in d["ring_radii"]:
        bpy.ops.mesh.primitive_torus_add(
            major_radius=ring, minor_radius=0.22, major_segments=128, location=(0, 0, cloth + 0.01 + d["paper"])
        )
        bpy.context.object.name = "Crayon ring"
        bpy.context.object.scale.z = 0.08
        bpy.context.object.data.materials.append(crayon)
    ball = _ball(start, radius, cloth)
    if abs(ball.location.z - radius - cloth) > 1e-6:
        raise ValueError("The ball must rest on the lining")
    print(f"Start {abs(start):.1f} cm from the middle, home radius {home:g} cm, chance share {chance:.0%}")
