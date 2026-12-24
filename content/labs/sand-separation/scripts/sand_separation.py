"""Line a funnel with a filter over an empty cup and set out three samples and a drying plate.

Purpose: Model the setup before the first pour, so the opening keeps the result for the child to find.
Scope: Build three marked sample cups, a receiving cup with a household funnel and filter, and a plate behind its
    lettered paper strip. A 35 ml envelope covers each 30 ml water dose with added solids.
Usage: Run make model sand-separation or make render sand-separation from the project root.
Outputs: Add the parts to the shared studio and report volume and clearances at the funnel, cups and paper.
Failure: Raise ValueError if the funnel misses the rim, the liner crosses its wall, the spout sits in the fill or parts overlap.
Used by: tools/studio.py for standalone geometry checks and illustrated opening views.
"""

from itertools import combinations
from math import atan2, cos, hypot, isclose, pi, sin, sqrt, tau
from random import Random

import bmesh
import bpy
from liquids import clear_wall, liquid
from mathutils import Matrix
from studio import box, dimensions, light, material


def _turn(name, place, profile, finish, *, tube=False):
    """Turn a radial profile into a shell with an open bore or two flat end caps."""
    sides = 96
    x, y = place
    angles = [tau * index / sides for index in range(sides)]
    points = [(x + r * cos(angle), y + r * sin(angle), z) for r, z in profile for angle in angles]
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


def _grains(name, specs, finish):
    """Build the loose sand as one mesh without changing its scale."""
    mesh = bpy.data.meshes.new(name)
    grains = bmesh.new()
    for x, y, z, size in specs:
        bmesh.ops.create_icosphere(grains, subdivisions=1, radius=size / 2, matrix=Matrix.Translation((x, y, z)))
    grains.to_mesh(mesh)
    grains.free()
    mesh.materials.append(finish)
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    return obj


def _letter(body, size, finish):
    """Return one flat written letter as a mesh object centred on its own origin."""
    curve = bpy.data.curves.new(f"Letter {body}", "FONT")
    curve.body, curve.size, curve.align_x, curve.align_y = body, size, "CENTER", "CENTER"
    curve.offset, curve.resolution_u = 0.035, 6
    source = bpy.data.objects.new(curve.name, curve)
    bpy.context.collection.objects.link(source)
    bpy.context.view_layer.update()
    mesh = bpy.data.meshes.new_from_object(source.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    bpy.data.objects.remove(source)
    mesh.materials.clear()
    mesh.materials.append(finish)
    obj = bpy.data.objects.new(f"Written {body}", mesh)
    bpy.context.collection.objects.link(obj)
    return obj


def _mark_cup(body, place, radius, height, finish):
    """Wrap a letter round the front of a cup."""
    mark = _letter(body, 2.6, finish)
    for vertex in mark.data.vertices:
        angle = vertex.co.x / radius - pi / 2
        vertex.co = (place[0] + radius * cos(angle), place[1] + radius * sin(angle), height + vertex.co.y)


def _cup(name, place, d, finish):
    """Stand one straight clear cup on the table."""
    bore, height, base = d["cup_radius"], d["cup_height"], d["cup_base"]
    rim = bore + d["cup_wall"]
    return _turn(name, place, [(rim, 0), (rim, height), (bore, height), (bore, base)], finish)


def _samples(places, d, plastic, waters, sand, ink):
    """Fill the three marked cups with their doses.

    Dissolved salt cannot be seen.
    """
    bore, base = d["cup_radius"] - 0.01, d["cup_base"]
    top = base + d["sample_ml"] / (pi * bore**2)
    cups = []
    for body, place, water in zip("ABC", places, waters, strict=True):
        cups.append(_cup(f"Sample cup {body}", place, d, plastic))
        _turn(f"Sample water {body}", place, [(bore, base), (bore, top)], water)
        _mark_cup(body, place, d["cup_radius"] + d["cup_wall"] + 0.01, 4.6, ink)
    rng, specs = Random(82), []
    for _ in range(2600):
        spread, angle = 3.28 * sqrt(rng.random()), tau * rng.random()
        size = rng.uniform(0.09, 0.19)
        specs.append(
            (
                places[2][0] + spread * cos(angle),
                places[2][1] + spread * sin(angle),
                base + size / 2 + 0.2 * rng.random(),
                size,
            )
        )
    _grains("Sand in the last sample", specs, sand)
    return cups


def _filter_station(place, d, plastic, plastic_funnel, paper):
    """Seat the funnel in the empty cup, line it and measure every fit."""
    cup_r, cup_h = d["cup_radius"], d["cup_height"]
    mouth_r, throat_r, wall = d["funnel_radius"], d["funnel_throat"], d["funnel_wall"]
    slope = (mouth_r - throat_r) / d["funnel_height"]
    throat = cup_h - (cup_r - throat_r) / slope
    mouth, tip = throat + d["funnel_height"], throat - d["funnel_stem"]
    cup = _cup("Receiving cup", place, d, plastic)
    funnel = _turn(
        "Funnel",
        place,
        [
            (throat_r, tip),
            (throat_r, throat),
            (cup_r, cup_h),
            (mouth_r, mouth),
            (mouth_r - wall, mouth),
            (throat_r - wall, throat),
            (throat_r - wall, tip),
        ],
        plastic_funnel,
        tube=True,
    )
    gap, sheet = d["paper_clearance"], d["paper_wall"]
    low, high = throat + 0.3, mouth + d["paper_above_rim"]
    inside = [throat_r + (z - throat) * slope - wall - gap for z in (low, high)]
    liner = _turn(
        "Coffee filter",
        place,
        [(inside[0], low), (inside[1], high), (inside[1] - sheet, high), (inside[0] - sheet, low + 0.03)],
        paper,
    )
    # Soft pleats lean inwards, so the paper never crosses the plastic wall.
    for vertex in liner.data.vertices:
        x, y = vertex.co.x - place[0], vertex.co.y - place[1]
        lift = max(0.0, (vertex.co.z - low) / (high - low))
        pull = 1 - lift * (0.035 + 0.035 * cos(14 * atan2(y, x)))
        vertex.co.x, vertex.co.y = place[0] + x * pull, place[1] + y * pull
    for face in liner.data.polygons:
        face.use_smooth = False
    bpy.context.view_layer.update()
    fill = d["cup_base"] + d["filtrate_envelope_ml"] / (pi * cup_r**2)
    clearance = min(vertex.co.z for vertex in funnel.data.vertices) - fill
    seat = max(
        hypot(vertex.co.x - place[0], vertex.co.y - place[1])
        for vertex in funnel.data.vertices
        if abs(vertex.co.z - cup.dimensions.z) < 0.00001
    )
    liner_gap = min(
        throat_r + (vertex.co.z - throat) * slope - wall - hypot(vertex.co.x - place[0], vertex.co.y - place[1])
        for vertex in liner.data.vertices
    )
    if clearance <= 0 or not isclose(seat, cup_r, abs_tol=0.00001) or liner_gap <= 0:
        raise ValueError(f"Funnel fit: outlet gap {clearance:.3f}, seat radius {seat:.3f}, liner gap {liner_gap:.3f}")
    if d["sample_ml"] >= d["filtrate_envelope_ml"]:
        raise ValueError("The receiving cup must allow for the sample and its solids")
    print(f"{d['sample_ml']} ml water per sample, {d['filtrate_envelope_ml']} ml envelope reaches {fill:.2f} cm")
    print(f"Funnel seat radius {seat:.2f} cm, outlet clearance {clearance:.2f} cm, liner gap {liner_gap:.3f} cm")
    return cup, funnel


def assemble() -> None:
    """Set out the samples, the lined funnel and the clean plate before the first pour."""
    d = dimensions()
    plastic = material("Clear plastic cup", (0.95, 0.99, 1), (1, 1, 1), 0, 0.11)
    clear_wall(plastic)
    water = material("Clear water", (0.45, 0.76, 0.90), (1, 1, 1), 0, 0.12)
    liquid(water, (0.30, 0.66, 0.88), transmission=0.82)
    # A paler tint keeps the colour of the sand below it.
    pale = material("Clear water over sand", (0.8, 0.92, 0.97), (1, 1, 1), 0, 0.12)
    liquid(pale, (0.86, 0.95, 0.98), transmission=0.95)
    green = material("Green plastic funnel", (0.063, 0.44, 0.29), (3, 3, 3), 0.004, 0.25)
    paper = material("Coffee filter paper", (0.80, 0.56, 0.32), (13, 13, 13), 0.013)
    sheet = material("White paper strip", (0.93, 0.93, 0.90), (13, 13, 13), 0.004)
    sand = material("Play sand", (0.62, 0.33, 0.10), (28, 28, 27), 0.026)
    ceramic = material("Dark teal ceramic plate", (0.027, 0.089, 0.11), (4, 4, 4), 0.005, 0.29)
    ink = material("Black marker ink", (0.01, 0.02, 0.03), (4, 4, 4), 0, 0.5)

    places = [(-21.2, 1.6), (-13.4, 1.6), (-5.6, 1.6)]
    cups = _samples(places, d, plastic, (water, water, pale), sand, ink)
    station = (4.4, 1.2)
    receiver, funnel = _filter_station(station, d, plastic, green, paper)
    _mark_cup("A", station, d["cup_radius"] + d["cup_wall"] + 0.01, 2.6, ink)

    plate_x, plate_y, plate_r = 18.8, 3.2, d["plate_radius"]
    plate = _turn(
        "Drying plate",
        (plate_x, plate_y),
        [(plate_r - 2.2, 0), (plate_r, 1.0), (plate_r, 1.15), (plate_r - 0.35, 1.12), (plate_r - 2.0, 0.3)],
        ceramic,
    )
    strip_y = plate_y - plate_r - 2.4
    box("Lettered strip", (plate_x, strip_y, 0.02), (16, 4, 0.04), sheet, 0)
    for offset, body in zip((-4.2, 0, 4.2), "ABC", strict=True):
        _letter(body, 2.7, ink).location = (plate_x + offset, strip_y, 0.05)

    bpy.context.view_layer.update()
    round_parts = [(cup, (cup.dimensions.x) / 2) for cup in cups]
    round_parts += [(funnel, funnel.dimensions.x / 2), (plate, plate.dimensions.x / 2)]
    centres = [*places, station, (plate_x, plate_y)]
    for (a, (one, r1)), (b, (two, r2)) in combinations(enumerate(round_parts), 2):
        if hypot(centres[a][0] - centres[b][0], centres[a][1] - centres[b][1]) <= r1 + r2:
            raise ValueError(f"{one.name} overlaps {two.name}")
    if receiver.dimensions.z != cups[0].dimensions.z:
        raise ValueError("All six cups must match")

    counter = material("Oak worktop", (0.52, 0.36, 0.21), (3, 3, 3), 0.016, 0.71)
    box("Table", (0, 0, -0.5), (230, 230, 1), counter, 0)
    light((-10, -20, 30), (0, 0, 2), 7600, 20)
    light((18, 12, 26), (0, 0, 2), 5200, 16)
