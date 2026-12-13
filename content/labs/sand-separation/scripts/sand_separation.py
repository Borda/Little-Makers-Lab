"""Fit a paper-lined funnel over a cup and show the deposits on a plate.

Purpose: Model the setup for retaining sand and collecting water from each of three samples.
Scope: Build a shared receiving cup, household funnel and filter at tabletop scale. A 35 ml capacity
    envelope covers each 30 ml water dose with added solids. The grain meshes depict visible residues.
Usage: Run make model sand-separation or make render sand-separation from the project root.
Outputs: Add the parts to the shared studio and report volume and clearances at the funnel, cup and paper.
Failure: Raise ValueError if the funnel misses the rim, the liner or grains cross a wall, or the spout sits in the fill.
Used by: tools/studio.py for standalone geometry checks and illustrated opening views.
"""

from math import cos, hypot, isclose, pi, sin, sqrt, tau
from random import Random

import bmesh
import bpy
from mathutils import Matrix
from studio import box, dimensions, light, material


def _turn(name, x, profile, finish, *, tube=False):
    """Turn a radial profile into a shell with an open bore or two flat end caps."""
    sides = 96
    angles = [tau * index / sides for index in range(sides)]
    points = [(x + r * cos(angle), r * sin(angle), z) for r, z in profile for angle in angles]
    faces = []
    for ring in range(len(profile) if tube else len(profile) - 1):
        a, b = ring * sides, ((ring + 1) % len(profile)) * sides
        for index in range(sides):
            next_index = (index + 1) % sides
            faces.append((a + index, a + next_index, b + next_index, b + index))
    if not tube:
        faces.extend([tuple(reversed(range(sides))), tuple(range(len(points) - sides, len(points)))])
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = abs(face.normal.z) < 0.96
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    return obj


def _grains(name, specs, finish, *, crystals=False):
    """Build the visible deposits as one mesh without changing their scale."""
    mesh = bpy.data.meshes.new(name)
    grains = bmesh.new()
    for x, y, z, size, angle in specs:
        place = Matrix.Translation((x, y, z)) @ Matrix.Rotation(angle, 4, "Z")
        if crystals:
            bmesh.ops.create_cube(grains, size=size, matrix=place)
        else:
            bmesh.ops.create_icosphere(grains, subdivisions=1, radius=size / 2, matrix=place)
    grains.to_mesh(mesh)
    grains.free()
    mesh.materials.append(finish)
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    return obj


def assemble() -> None:
    """Seat the funnel at the cup rim and place the drying plate beside it."""
    d = dimensions()
    cup_r, cup_h, cup_wall, base = (d[key] for key in ("cup_radius", "cup_height", "cup_wall", "cup_base"))
    mouth_r, throat_r, rise, wall, stem = (
        d[key] for key in ("funnel_radius", "funnel_throat", "funnel_height", "funnel_wall", "funnel_stem")
    )
    slope = (mouth_r - throat_r) / rise
    throat = cup_h - (cup_r - throat_r) / slope
    mouth, tip = throat + rise, throat - stem
    inside = lambda z: throat_r + (z - throat) * slope - wall
    x = -5.45
    cup_finish = material("Clear cup", (0.66, 0.84, 0.91), (1, 1, 3), 0, 0.19)
    cup_finish.node_tree.nodes.get("Principled BSDF").inputs["Alpha"].default_value = 0.24
    water = material("Clear filtrate", (0.23, 0.62, 0.79), (1, 1, 1), 0, 0.12)
    water.node_tree.nodes.get("Principled BSDF").inputs["Alpha"].default_value = 0.55
    green = material("Mint funnel", (0.063, 0.44, 0.29), (3, 3, 3), 0.004, 0.25)
    paper = material("Unbleached coffee paper", (0.90, 0.73, 0.51), (13, 13, 13), 0.013)
    sand = material("Damp sand", (0.40, 0.21, 0.074), (28, 28, 27), 0.026)
    salt = material("Salt crystals", (0.94, 0.97, 0.94), (15, 15, 15), 0.012, 0.31)
    ceramic = material("Dark teal ceramic", (0.027, 0.089, 0.11), (4, 4, 4), 0.005, 0.29)
    rim = cup_r + cup_wall
    cup = _turn("Receiving cup", x, [(rim, 0), (rim, cup_h), (cup_r, cup_h), (cup_r, base)], cup_finish)
    funnel = _turn(
        "Funnel",
        x,
        [
            (throat_r, tip),
            (throat_r, throat),
            (cup_r, cup_h),
            (mouth_r, mouth),
            (mouth_r - wall, mouth),
            (throat_r - wall, throat),
            (throat_r - wall, tip),
        ],
        green,
        tube=True,
    )
    low, high = throat + 0.23, mouth - 0.14
    paper_gap, paper_wall = d["paper_clearance"], d["paper_wall"]
    bottom_r, top_r = inside(low) - paper_gap, inside(high) - paper_gap
    liner = _turn(
        "Coffee filter",
        x,
        [(bottom_r, low), (top_r, high), (top_r - paper_wall, high), (bottom_r - paper_wall, low + 0.022)],
        paper,
    )
    fill_z = base + d["filtrate_envelope_ml"] / (pi * cup_r**2)
    liquid = _turn("Maximum filtrate", x, [(cup_r, base), (cup_r, fill_z)], water)

    # A shallow tapered pile sits inside the filter. Grains mark its rough upper surface.
    pile = _turn(
        "Retained sand",
        x,
        [(0.28, throat + 0.28), (1.13, throat + 1.30), (0.64, throat + 1.66), (0.18, throat + 1.80)],
        sand,
    )
    rng = Random(82)
    specs = []
    for _ in range(140):
        radius, angle = 1.08 * sqrt(rng.random()), tau * rng.random()
        z = throat + 1.86 - 0.49 * radius + rng.uniform(-0.02, 0.04)
        specs.append((x + radius * cos(angle), radius * sin(angle), z, rng.uniform(0.055, 0.145), angle))
    particles = _grains("Sand grains", specs, sand)

    plate_x, plate_r = 4.95, d["plate_radius"]
    plate = _turn(
        "Drying plate",
        plate_x,
        [(plate_r - 0.9, 0), (plate_r, 0.36), (plate_r, 0.48), (plate_r - 0.29, 0.47), (plate_r - 0.82, 0.22)],
        ceramic,
    )
    specs = []
    for centre_x, centre_y in ((plate_x, -0.5), (plate_x + 2.0, 0.65)):
        for _ in range(56):
            radius, angle = 0.59 * sqrt(rng.random()), tau * rng.random()
            size = rng.uniform(0.049, 0.088)
            specs.append((centre_x + radius * cos(angle), centre_y + radius * sin(angle), 0.22 + size / 2, size, angle))
    deposits = _grains("Dried salt", specs, salt, crystals=True)

    bpy.context.view_layer.update()
    min_stem = min(vertex.co.z for vertex in funnel.data.vertices)
    actual_fill = max(vertex.co.z for vertex in liquid.data.vertices)
    clearance = min_stem - actual_fill
    overlap = max(
        hypot(vertex.co.x - x, vertex.co.y)
        for vertex in funnel.data.vertices
        if abs(vertex.co.z - cup.dimensions.z) < 0.00001
    )
    liner_gap = min(inside(vertex.co.z) - hypot(vertex.co.x - x, vertex.co.y) for vertex in liner.data.vertices)
    lining = paper_gap + paper_wall
    sand_gap = min(
        inside(vertex.co.z) - lining - hypot(vertex.co.x - x, vertex.co.y)
        for obj in (pile, particles)
        for vertex in obj.data.vertices
    )
    dose = pi * (liquid.dimensions.x / 2) ** 2 * liquid.dimensions.z
    if clearance <= 0 or not isclose(overlap, cup_r, abs_tol=0.00001) or min(liner_gap, sand_gap) <= 0:
        raise ValueError(
            f"Funnel fit: outlet gap {clearance:.3f}, seat radius {overlap:.3f}, liner and sand gaps {liner_gap:.3f}, {sand_gap:.3f}"
        )
    if not isclose(dose, d["filtrate_envelope_ml"], abs_tol=0.001) or d["sample_ml"] >= dose:
        raise ValueError(f"Receiving cup fails to allow for each sample: {dose:.3f} ml")
    if (
        min(v.co.z for v in deposits.data.vertices) < 0.22 - 0.00001
        or max(hypot(v.co.x - plate_x, v.co.y) for v in deposits.data.vertices) >= plate_r - 0.82
    ):
        raise ValueError("The deposits must rest on the flat part of the drying plate")
    if plate_x - x <= (cup.dimensions.x + plate.dimensions.x) / 2:
        raise ValueError("The drying plate overlaps the cup")
    print(f"{d['sample_ml']} ml water per sample; {dose:.2f} ml envelope at {liquid.dimensions.z:.2f} cm depth")
    print(
        f"Funnel seat radius {overlap:.2f} cm, outlet clearance {clearance:.2f} cm, liner gap {liner_gap:.3f} cm, sand gap {sand_gap:.3f} cm"
    )

    wood = material("Light birch", (0.70, 0.51, 0.29), (0.6, 8, 6), 0.013)
    box("Table", (0, 0, -0.5), (230, 230, 1), wood, 0)
    light((-8, -11, 17), (0, 0, 2), 3000, 12)
    light((10, 8, 14), (0, 0, 2), 1800, 11)
