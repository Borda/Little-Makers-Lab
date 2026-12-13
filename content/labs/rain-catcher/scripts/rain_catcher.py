"""Model the three rain-catching bowls on their shared tray.

Purpose: Check the inlet widths and show the finished setup before simulated rain reaches it.
Scope: Blender assembles hollow plastic bowls with solid walls and flat bases on a measured tray. Each opening
    is read directly from the mouth ring of the corresponding mesh. The scene uses centimetres throughout.
Usage: Run make model rain-catcher or make render rain-catcher from the repository root.
Outputs: Populate the shared studio with three bowls, their tray, a worktop and studio lighting.
Failure: Invalid dimensions, overlapping bowls and unsupported bases stop model generation.
Used by: The local studio workflow for the rain-catcher lab's illustrated opening.
"""

from itertools import pairwise
from math import cos, isclose, pi, sin

import bpy
from garden import picnic_table
from studio import box, dimensions, material


def _bowl(x: float, diameter: float, height: float, wall: float, finish: bpy.types.Material) -> bpy.types.Object:
    """Revolve a bowl profile including the rounded lip and solid base."""
    rim = diameter / 2
    heel = 0.75 * rim
    profile = [
        (0, 0),
        (heel, 0),
        (heel + wall, wall),
        (rim + wall, height - 2 * wall),
        (rim + wall, height - wall / 2),
        (rim + wall / 2, height),
        (rim, height),
        (rim - wall / 3, height - wall),
        (heel - wall, wall),
        (0, wall),
    ]
    n = 64
    points = [(r * cos(2 * pi * j / n), r * sin(2 * pi * j / n), z) for r, z in profile for j in range(n)]
    faces = [
        (k + j, k + (j + 1) % n, k + (j + 1) % n + n, k + j + n) for k in range(0, len(points) - n, n) for j in range(n)
    ]
    mesh = bpy.data.meshes.new("Bowl profile")
    mesh.from_pydata(points, [], faces)
    mesh.update()
    bowl = bpy.data.objects.new(f"Bowl · {diameter:g} cm inlet", mesh)
    bpy.context.collection.objects.link(bowl)
    bowl.location.x = x
    bowl.data.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = True

    # Read the positions of opposite points on the inner mouth rim.
    ring = mesh.vertices[6 * n : 7 * n]
    measured = max(v.co.x for v in ring) - min(v.co.x for v in ring)
    base = min(v.co.z for v in mesh.vertices)
    if not isclose(measured, diameter, abs_tol=0.00001) or not isclose(base, 0, abs_tol=0.00001):
        raise ValueError(f"Bowl mouth or base mismatch at diameter {diameter:g} cm")
    return bowl


def assemble() -> None:
    """Check aperture widths, all rotated placements and tray support."""
    d = dimensions()
    wall, height = d["wall"], d["height"]
    diameters = d["openings"]
    if diameters != sorted(set(diameters)) or not 0 < 2 * wall < min(height, min(diameters)):
        raise ValueError("Provide three different, positive bowl openings and sensible wall thickness")
    # Wider bowls need space in every position when the children rotate them.
    required_gap = (sum(diameters[-2:]) / 2) + 2 * wall
    if any(b - a <= required_gap for a, b in pairwise(d["centres"])):
        raise ValueError("The tray cannot hold the two widest bowls next to each other")
    outer_radius = max(diameters) / 2 + wall
    x_max = max(map(abs, d["centres"]))
    if min(d["tray_width"] / 2 - x_max, d["tray_depth"] / 2) <= outer_radius:
        raise ValueError("The widest bowl must fit in every tray position")

    colours = [(0.92, 0.28, 0.13), (0.03, 0.52, 0.48), (0.12, 0.34, 0.69)]
    for x, diameter, colour in zip(d["centres"], diameters, colours):
        finish = material(f"Moulded plastic {diameter}", colour, (5, 5, 5), 0.003, 0.37)
        _bowl(x, diameter, height, wall, finish)

    finish = material("Pale plastic", (0.73, 0.78, 0.83), (8, 8, 8), 0.004)
    width, depth = d["tray_width"], d["tray_depth"]
    box("Tray", (0, 0, -0.3), (width + 1, depth + 1, 0.6), finish, 0.24)
    for side in (-1, 1):
        box("Tray rim", (side * width / 2, 0, 0.20), (0.5, depth + 0.5, 0.6), finish, 0.18)
        box("Tray rim", (0, side * depth / 2, 0.20), (width + 0.5, 0.5, 0.6), finish, 0.18)
    picnic_table(-0.6, 15)
    print(f"Inlets {diameters} cm, shared rim height {height:g} cm, every rotated placement fits")
