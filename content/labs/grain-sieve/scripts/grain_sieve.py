"""Build the two sieves and show three size fractions in separate bowls.

Purpose: Let the illustrator show the difference in mesh aperture and connect the two sieves with three sample bowls.
Scope: Dimensions are centimetres and refer to example grains and wire spacing. Aperture checks use axis-aligned
    bounding sizes as a conservative pass criterion and the smallest diameter as a conservative retention criterion.
Usage: Run make model grain-sieve or make render grain-sieve from the repository root.
Outputs: Add two wire screens, three bowls of model grains and a tray to the lit Blender scene.
Failure: Raise an error if the built wire spacing or sample geometry does not match the illustrated separation.
Used by: Standalone grain-size sieve model and opening illustration generation.
"""

from itertools import combinations, pairwise
from math import hypot, isclose, sqrt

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


def _sample(sample, center, grain, bowl_radius):
    """Arrange the recorded number of grains without overlaps inside its bowl."""
    x, y = center
    cloud = [(-1.07, -0.75), (1.01, -0.79), (0, 0.9), (-1.9, 0.7), (1.9, 0.68), (0.02, -2.18)]
    if not 0 < sample["count"] <= len(cloud):
        raise ValueError(f"{sample['kind']} count does not fit the illustrated sample bowl")
    length, across, height = sample["sizes"]
    scale = {"pebble": 1.0, "bean": 0.72, "rice": 0.43}[sample["kind"]]
    diameter = []
    points = []
    for index, (dx, dy) in enumerate(cloud[: sample["count"]]):
        dx, dy = dx * scale, dy * scale
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, location=(x + dx, y + dy, 0.32 + height / 2))
        particle = bpy.context.object
        particle.name = sample["kind"].capitalize()
        particle.scale = (length / 2, across / 2, height / 2)
        particle.data.materials.append(grain)
        for face in particle.data.polygons:
            face.use_smooth = True
        bpy.context.view_layer.update()
        diameter = sorted(particle.dimensions)
        # Compare ellipse support in the line between the two centers.
        for other_x, other_y in points:
            distance = hypot(dx - other_x, dy - other_y)
            projected = hypot((dx - other_x) * length, (dy - other_y) * across) / distance
            if projected > distance:
                raise ValueError(f"{particle.name} {index + 1} overlaps a neighboring grain")
        if hypot(dx, dy) + length / 2 >= bowl_radius:
            raise ValueError(f"{particle.name} crosses the inner bowl wall")
        points.append((dx, dy))
    return diameter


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
    for index, (sample, center, color) in enumerate(zip(d["samples"], d["bowls"], colors, strict=True)):
        radius = d["bowl_radius"]
        bowl_finish = blue_ceramic if sample["kind"] == "rice" else ceramic
        bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=radius, depth=0.14, location=(*center, 0.25))
        bpy.context.object.data.materials.append(bowl_finish)
        _ring("Receiving bowl lip", (*center, 0.59), radius, 0.33, bowl_finish)
        grain = material(sample["kind"], color, (9, 9, 9), 0.025)
        smallest, middle, _ = _sample(sample, center, grain, radius)
        if index < len(gaps) and smallest <= gaps[index]:
            raise ValueError(f"{sample['kind']} should stay above its screen")
        if index and middle >= gaps[index - 1]:
            raise ValueError(f"{sample['kind']} should fit through the preceding screen")
        print(f"{sample['count']} model {sample['kind']} pieces: cross-section {smallest:.2f} × {middle:.2f} cm")
    bench = material("Pale blue bench", (0.42, 0.59, 0.62), (15, 15, 15), 0.013)
    box("Bench", (0, 0, -0.5), (140, 130, 1), bench, 0.09)
    light((-20, -8, 40), (0, 0, 0), 14500, 25)
    light((17, 15, 29), (0, 0, 0), 6600, 24)
