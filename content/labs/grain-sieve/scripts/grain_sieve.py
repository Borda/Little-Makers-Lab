"""Build the two sieves and show the unsorted mixture beside two empty bowls.

Purpose: Let the illustrator show the difference in mesh aperture and show the mixture before sorting.
Scope: Dimensions are centimetres and refer to example grains and wire spacing. Aperture checks use axis-aligned
    bounding sizes as a conservative pass criterion and the smallest diameter as a conservative retention criterion.
Usage: Run make model grain-sieve or make render grain-sieve from the repository root.
Outputs: Add two wire screens, three bowls, one with the mixed pieces, and a tray to the lit Blender scene.
Failure: Raise an error if the built wire spacing or sample geometry does not match the illustrated separation.
Used by: Standalone grain-size sieve model and opening illustration generation.
"""

from itertools import combinations, pairwise
from math import cos, hypot, isclose, pi, sin, sqrt
from random import Random

import bpy
from studio import box, dimensions, light, material


def _ring(name, center, radius, thickness, finish):
    """Build a rolled circular rim around a screen or sample bowl."""
    bpy.ops.mesh.primitive_torus_add(location=center, major_radius=radius, minor_radius=thickness)
    ring = bpy.context.object
    ring.name = name
    ring.data.materials.append(finish)
    for face in ring.data.polygons:
        face.use_smooth = True


def _screen(screen, steel, handle_mat):
    """Build the orthogonal wires and measure true open spacing between neighbors."""
    x, y = screen["center"]
    radius, opening, wire = screen["radius"], screen["opening"], screen["wire"]
    pitch = opening + wire
    count = int((radius - wire / 2) / pitch)
    edges = []
    for index in range(-count, count + 1):
        offset = index * pitch
        chord = 2 * sqrt(radius**2 - offset**2)
        horizontal = box("Mesh wire", (x, y + offset, 0.36), (chord, wire, wire), steel, wire / 3)
        box("Cross wire", (x + offset, y, 0.36 + wire), (wire, chord, wire), steel, wire / 3)
        edges.append(
            (horizontal.location.y - horizontal.dimensions.y / 2, horizontal.location.y + horizontal.dimensions.y / 2)
        )
    if not edges[1:] or any(not isclose(b[0] - a[1], opening, abs_tol=0.00001) for a, b in pairwise(edges)):
        raise ValueError(f"Wire apertures must measure {opening:g} cm")
    _ring("Screen frame", (x, y, 0.40), radius, 0.29, steel)
    box("Handle", (x, y + radius + 1.25, 0.39), (1.3, 3.0, 0.37), handle_mat, 0.17)
    print(f"Built wire spacing: {opening:g} cm across {len(edges) - 1} open gaps")


def _mixture(samples, center, grains, bowl_radius):
    """Scatter every piece of the mixture in one bowl without overlaps, larger pieces first."""
    x, y = center
    inner = bowl_radius - 0.33
    sizes = [sample["sizes"] for sample in samples for _ in range(sample["count"])]
    points = []
    # The fixed seeds give the same mixture in every build.
    for seed in range(3000):
        rng = Random(seed)
        points = []
        for length, _, _ in sizes:
            for _ in range(200):
                reach, turn = (inner - length / 2) * sqrt(rng.random()), rng.uniform(0, 2 * pi)
                dx, dy = reach * cos(turn), reach * sin(turn)
                if all(hypot(dx - u, dy - v) > (length + other) / 2 for u, v, other, _ in points):
                    points.append((dx, dy, length, rng.uniform(0, pi)))
                    break
            else:
                break
        if len(points) == len(sizes):
            break
    if len(points) != len(sizes):
        raise ValueError("The mixture does not fit in one layer of its bowl")
    finishes = [grain for sample, grain in zip(samples, grains, strict=True) for _ in range(sample["count"])]
    for (dx, dy, _, turn), (length, across, height), finish in zip(points, sizes, finishes, strict=True):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, location=(x + dx, y + dy, 0.32 + height / 2))
        particle = bpy.context.object
        particle.name = "Mixture piece"
        particle.scale = (length / 2, across / 2, height / 2)
        particle.rotation_euler.z = turn
        particle.data.materials.append(finish)
        for face in particle.data.polygons:
            face.use_smooth = True
    print(f"Mixture: {len(points)} pieces in one layer without overlaps")


def assemble() -> None:
    """Check the wire gaps, sample groups and their support on the receiving tray."""
    d = dimensions()
    tray_width, tray_depth = d["tray"]
    inner_width, inner_depth = tray_width / 2 - 0.3, tray_depth / 2 - 0.3
    supports = [(*screen["center"], screen["radius"] + 0.29) for screen in d["screens"]]
    supports += [(*center, d["bowl_radius"] + 0.33) for center in d["bowls"]]
    if any(abs(x) + rim >= inner_width or abs(y) + rim >= inner_depth for x, y, rim in supports):
        raise ValueError("A screen or bowl crosses the inside edge of the tray")
    clearance = min(hypot(x - u, y - v) - rim - other for (x, y, rim), (u, v, other) in combinations(supports, 2))
    if clearance <= 0:
        raise ValueError("Screen frames and bowl lips must not overlap")
    for screen in d["screens"]:
        if screen["center"][1] + screen["radius"] + 1.25 + 1.5 >= inner_depth:
            raise ValueError("The screen handle touches the tray wall")
    print(f"Clearance between screen frames and bowls is at least {clearance:.2f} cm")
    frame = material("Brushed aluminium", (0.48, 0.54, 0.56), (19, 1, 15), 0.01, 0.34)
    handle = material("Deep teal handles", (0.027, 0.26, 0.25), (11, 11, 11), 0.01)
    ceramic = material("Oat glazed ceramic", (0.84, 0.71, 0.51), (16, 16, 16), 0.008)
    blue_ceramic = material("Slate glazed ceramic", (0.09, 0.19, 0.27), (16, 16, 16), 0.008)
    board = material("Dark teal tray", (0.028, 0.19, 0.22), (7, 7, 7), 0.009)
    box("Tray", (0, 0, 0.09), (tray_width, tray_depth, 0.18), board, 0.08)
    for side in (-1, 1):
        box("Tray side", (side * (tray_width - 0.3) / 2, 0, 0.48), (0.3, tray_depth, 0.78), board, 0.12)
        box("Tray end", (0, side * (tray_depth - 0.3) / 2, 0.48), (tray_width - 0.6, 0.3, 0.78), board, 0.12)
    for screen in d["screens"]:
        _screen(screen, frame, handle)
    gaps = [screen["opening"] for screen in d["screens"]]
    colors = [(0.35, 0.39, 0.42), (0.46, 0.12, 0.075), (0.93, 0.91, 0.72)]
    radius = d["bowl_radius"]
    for center, bowl_finish in zip(d["bowls"], (ceramic, ceramic, blue_ceramic), strict=True):
        bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=radius, depth=0.14, location=(*center, 0.25))
        bpy.context.object.data.materials.append(bowl_finish)
        _ring("Receiving bowl lip", (*center, 0.59), radius, 0.33, bowl_finish)
    for index, sample in enumerate(d["samples"]):
        smallest, middle, _ = sorted(sample["sizes"])
        if index < len(gaps) and smallest <= gaps[index]:
            raise ValueError(f"{sample['kind']} should stay above its screen")
        if index and middle >= gaps[index - 1]:
            raise ValueError(f"{sample['kind']} should fit through the preceding screen")
        print(f"{sample['count']} model {sample['kind']} pieces: cross-section {smallest:.2f} × {middle:.2f} cm")
    grains = [
        material(sample["kind"], color, (9, 9, 9), 0.025) for sample, color in zip(d["samples"], colors, strict=True)
    ]
    _mixture(d["samples"], d["bowls"][-1], grains, radius)
    bench = material("Pale blue bench", (0.42, 0.59, 0.62), (15, 15, 15), 0.013)
    box("Bench", (0, 0, -0.5), (140, 130, 1), bench, 0.09)
    light((-20, -8, 40), (0, 0, 0), 14500, 25)
    light((17, 15, 29), (0, 0, 0), 6600, 24)
