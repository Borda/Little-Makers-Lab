"""Build the three matching cups for the paprika colour test.

Purpose: Check that the same volume fits each setup on a shared white viewing sheet.
Scope: Shape the cup, liquid and illustration of the deposited spice in centimetres
    from dimensions.yaml. The view depicts a possible setup; it does not calculate
    settling rates, optical transmission of the mixtures or pigment concentration.
Usage: Run make model paprika-colour at the repository root, or build the default
    standalone card to render the opening image.
Outputs: Add marked cup meshes, sample columns, the backing sheet and lighting to
    the studio scene. Print the sample volume, depth and clearance to the rim.
Failure: Raise ValueError when cup or sheet geometry cannot hold the specified samples.
Used by: tools/studio.py during model preparation and illustrated builds.
"""

from math import cos, isclose, pi, sin, tau

import bpy
from studio import box, dimensions, light, material


def _vessel(name, x, profile, finish, *, capped=False):
    """Turn a radial profile into a smooth cup shell or a capped liquid column."""
    sides = 128
    angles = [tau * index / sides for index in range(sides)]
    points = [(x + radius * cos(a), radius * sin(a), z) for radius, z in profile for a in angles]
    faces = []
    limit = len(points) - sides if capped else len(points)
    for i in range(limit):
        j = i + 1 if (i + 1) % sides else i + 1 - sides
        faces.append((i, j, (j + sides) % len(points), (i + sides) % len(points)))
    if capped:
        faces.extend([tuple(reversed(range(sides))), tuple(range(len(points) - sides, len(points)))])
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = abs(face.normal.z) < 0.99
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    return mesh.vertices


def assemble() -> None:
    """Place and measure the three cups with equal columns and two spice deposits."""
    d = dimensions()
    r, wall, base, rim = d["cup_inner_radius"], d["cup_wall"], d["cup_base"], d["cup_height"]
    spacing, volume = d["centre_spacing"], d["sample_ml"]
    depth = volume / (pi * r**2)
    outer = r + wall
    if not 0 < wall < r or not 0 < base < base + depth < rim or spacing <= 2 * outer:
        raise ValueError("Keep the equal sample columns under the rims of separate cups")
    if min(d["paper_width"] / 2 - spacing, d["paper_depth"] / 2) <= outer:
        raise ValueError("The white sheet must extend beyond the cups")

    glass = material("Clear reusable cups", (0.97, 0.99, 1), (2, 2, 2), 0, 0.09)
    glass.node_tree.nodes["Principled BSDF"].inputs["Transmission Weight"].default_value = 1
    water = material("Water", (0.91, 0.96, 1), (1, 1, 1), 0, 0.06)
    oil = material("Light cooking oil", (1, 0.82, 0.29), (1, 1, 1), 0, 0.08)
    for finish in (water, oil):
        shader = finish.node_tree.nodes["Principled BSDF"]
        shader.inputs["Transmission Weight"].default_value = 1
        shader.inputs["IOR"].default_value = 1.36
    spice = material("Red paprika grains", (0.55, 0.045, 0.005), (130, 130, 130), 0.008, 0.8)
    paper = material("White paper", (0.88, 0.89, 0.84), (9, 9, 9), 0.001)
    tabletop = material("Slate blue tabletop", (0.055, 0.16, 0.22), (12, 2, 5), 0.005)
    box("White viewing sheet", (0, 0, -0.02), (d["paper_width"], d["paper_depth"], 0.04), paper, 0)
    box("Table", (0, 0, -0.54), (140, 140, 1), tabletop, 0)

    # A thin radial base closes the cup shell without a single degenerate centre vertex.
    core = 0.002
    profile = [(core, 0), (outer, 0), (outer, rim), (r, rim), (r, base), (core, base)]
    for name, x, finish in (("Water", -spacing, water), ("Oil", 0, oil), ("Plain oil", spacing, oil)):
        cup = _vessel(f"{name} cup", x, profile, glass)
        sample = _vessel(f"{name} column", x, [(r, base), (r, base + depth)], finish, capped=True)
        measured_radius = max(v.co.xy.length for v in sample) if x == 0 else max(abs(v.co.x - x) for v in sample)
        actual_depth = max(v.co.z for v in sample) - min(v.co.z for v in sample)
        actual_gap = max(v.co.z for v in cup) - max(v.co.z for v in sample)
        if not isclose(pi * measured_radius**2 * actual_depth, volume, abs_tol=0.0001) or actual_gap <= 0:
            raise ValueError("The sample mesh must hold the specified volume below the cup rim")

        if finish == water or x == 0:
            granule_top = base + 0.11
            _vessel(f"{name} settled grains", x, [(0.8, base), (0.64, granule_top)], spice, capped=True)
    print(
        f"Each sample {volume:g} mL, depth {depth:.2f} cm, headroom {rim - base - depth:.2f} cm, rim gap {spacing - 2 * outer:.2f} cm"
    )
    light((-8, -8, 15), (0, 0, 0), 1800, 8)
    light((4, 9, 10), (0, 0, 0), 1250, 7)
