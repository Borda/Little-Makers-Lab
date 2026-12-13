"""Build a tabletop carousel from two reels joined by a flat elastic band.

Purpose: Give the lab a dimensioned view of the grooves, band and stationary axles.
Scope: Read centimetres from the prepared lab geometry. Model the band as a static
    loop with two tangent runs and two arcs on the reel waists. Place a folded
    cardstock dancer on each upper flange.
Usage: Run make model reel-drive from the root, or build the lab by name to render it.
Outputs: Populate the shared Blender scene with the clay mount, reel parts, band,
    dancers and lights. Report measured support and rotation clearances.
Failure: Raise an error on interference, failed contact or a missing radial clearance.
Used by: The studio loader for the reel drive lab and chapter artwork.
"""

from math import acos, cos, dist, isclose, sin, tau

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _mesh(name, stations, z, height, finish):
    """Make a solid loop from paired inner and outer contour stations."""
    vertices = [(x, y, level) for inner, outer in stations for level in (z, z + height) for x, y in (inner, outer)]
    faces = []
    for index in range(len(stations)):
        a = index * 4
        b = ((index + 1) % len(stations)) * 4
        faces.extend(
            [(a, b, b + 1, a + 1), (a + 2, a + 3, b + 3, b + 2), (a, a + 2, b + 2, b), (a + 1, b + 1, b + 3, a + 3)]
        )
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(finish)
    return obj


def _ring(name, x, inner, outer, z, height, finish):
    """Make a perforated cardboard disc around the stationary axle."""
    stations = []
    for index in range(64):
        angle = tau * index / 64
        stations.append(((x + inner * cos(angle), inner * sin(angle)), (x + outer * cos(angle), outer * sin(angle))))
    return _mesh(name, stations, z, height, finish)


def _band(d, centres, waists, z, finish):
    """Join the two contact arcs with straight, uncrossed tangent runs."""
    big, small = waists
    beta = acos((big - small) / d["centres"])
    stations = []
    for x, radius, start, end in zip(centres, waists, (beta, -beta), (tau - beta, beta)):
        for index in range(65):
            angle = start + (end - start) * index / 64
            outer = radius + d["band_thickness"]
            stations.append(
                ((x + radius * cos(angle), radius * sin(angle)), (x + outer * cos(angle), outer * sin(angle)))
            )
    return _mesh("Flat elastic band", stations, z, d["band_width"], finish)


def _vertices(obj):
    """Read the mesh vertices in assembled world coordinates."""
    return [obj.matrix_world @ vertex.co for vertex in obj.data.vertices]


def _ink(name, face, points, finish):
    """Lay a flat coloured shape on the front of a dancer card."""
    x, y, z = face.location
    width, thickness, height = face.dimensions
    plane = y - thickness / 2 - 0.001
    vertices = [(x + u * width, plane, z + v * height) for u, v in points]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], [tuple(range(len(vertices)))])
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(finish)
    return obj


def _dancer(d, index, axle, upper, paper, ink):
    """Fold and tape a card inside the rim and measure its full rotation envelope."""
    width, unfolded, offset = d["dancers"][index]
    foot_length = d["folded_foot"]
    thickness = d["cardstock_thickness"]
    x = axle.location.x
    top = max(p.z for p in _vertices(upper))
    foot = box(
        "Folded cardstock foot",
        (x, offset + foot_length / 2, top + thickness / 2),
        (width, foot_length, thickness),
        paper,
        0,
    )
    height = unfolded - foot_length
    card = box(
        "Standing cardstock",
        (x, offset + thickness / 2, top + thickness + height / 2),
        (width, thickness, height),
        paper,
        0,
    )
    bpy.context.view_layer.update()
    # A full revolution sweeps each corner around the axle. Keep that sweep over
    # the top flange and keep both the foot and the upright clear of the skewer.
    points = _vertices(foot) + _vertices(card)
    radial = [dist((p.x, p.y), (x, 0)) for p in points]
    rim = d["waist_diameters"][index] / 2 + d["flange_margin"]
    pin_gap = min(p.y for p in points) - d["axle_diameter"] / 2
    rim_gap = rim - max(radial)
    if min(pin_gap, rim_gap) <= 0 or not isclose(min(p.z for p in points), top, abs_tol=0.00001):
        raise ValueError("A dancer overhangs its reel, touches the axle or lacks support")
    print(f"Dancer fit verified: {pin_gap:.2f} cm axle gap, {rim_gap:.2f} cm rim gap")

    rabbit = [
        (-0.32, -0.19),
        (-0.36, 0.02),
        (-0.22, 0.15),
        (-0.30, 0.41),
        (-0.16, 0.43),
        (-0.07, 0.19),
        (0.06, 0.19),
        (0.15, 0.43),
        (0.29, 0.41),
        (0.21, 0.15),
        (0.35, 0.02),
        (0.32, -0.19),
        (0.17, -0.32),
        (-0.17, -0.32),
    ]
    fox = [
        (-0.40, 0.37),
        (-0.09, 0.21),
        (0.09, 0.21),
        (0.40, 0.37),
        (0.32, -0.09),
        (0.13, -0.23),
        (0, -0.34),
        (-0.13, -0.23),
        (-0.32, -0.09),
    ]
    _ink("Dancer illustration", card, [rabbit, fox][index], ink[index])
    # Offset the pen details by a hair to put them over the underlying ink.
    for eye in (-0.13, 0.13):
        dot = [(eye + 0.036 * cos(tau * i / 12), 0.012 + 0.034 * sin(tau * i / 12)) for i in range(12)]
        _ink("Marker eye", card, dot, ink[2]).location.y = -0.001
    _ink("Marker nose", card, [(-0.065, -0.11), (0.065, -0.11), (0, -0.19)], ink[2]).location.y = -0.001


def _check_fit(d, clay, reels, band):
    """Measure support contact, coaxial bores and the belt's running surface."""
    bpy.context.view_layer.update()
    base = clay.dimensions.z
    band_vertices = _vertices(band)
    band_bottom = min(p.z for p in band_vertices)
    band_top = max(p.z for p in band_vertices)
    inner_band = band_vertices[::4]
    neutral_band = [(inner + outer) / 2 for inner, outer in zip(inner_band, band_vertices[1::4])]
    length = sum(dist(a, b) for a, b in zip(neutral_band, neutral_band[1:] + neutral_band[:1]))
    flange_extents = []
    for axle, washer, lower, waist, upper in reels:
        x = axle.location.x
        axle_vertices = _vertices(axle)
        pin_radius = max(dist((p.x, p.y), (x, 0)) for p in axle_vertices)
        pin_bottom, pin_top = min(p.z for p in axle_vertices), max(p.z for p in axle_vertices)
        if not isclose(base - pin_bottom, d["axle_embed"], abs_tol=0.00001):
            raise ValueError("Axle embed does not match the clay support")
        if (
            abs(x) + pin_radius >= clay.dimensions.x / 2
            or pin_bottom <= 0
            or pin_top <= max(p.z for p in _vertices(upper))
        ):
            raise ValueError("An axle lies outside the clay or fails to support the full reel")

        contact = base
        for part in (washer, lower, waist, upper):
            points = _vertices(part)
            bore = min(dist((p.x, p.y), (x, 0)) for p in points)
            bottom, top = min(p.z for p in points), max(p.z for p in points)
            if bore - pin_radius <= 0.00001 or not isclose(bottom, contact, abs_tol=0.00001):
                raise ValueError(f"{part.name} pinches the axle or lacks vertical support")
            contact = top

        rim_points = _vertices(upper)
        flange_extents.append((min(p.x for p in rim_points), max(p.x for p in rim_points)))
        waist_points = _vertices(waist)
        waist_radius = max(dist((p.x, p.y), (x, 0)) for p in waist_points)
        seat = min(dist((p.x, p.y), (x, 0)) for p in inner_band)
        side_clearance = min(band_bottom - min(p.z for p in waist_points), max(p.z for p in waist_points) - band_top)
        if not isclose(seat, waist_radius, abs_tol=0.00001) or side_clearance <= 0:
            raise ValueError("The band leaves its waist or rubs a flange")
        print(
            f"Reel fit verified: {2 * waist_radius:.2f} cm waist, {side_clearance:.2f} cm side clearance, {bore - pin_radius:.2f} cm axle clearance"
        )
    rim_gap = flange_extents[1][0] - flange_extents[0][1]
    if rim_gap <= 0 or not length > 2 * d["band_flat_length"]:
        raise ValueError("The flanges touch or the band would hang loose")
    print(
        f"Drive fit verified: {rim_gap:.2f} cm flange gap, {length:.2f} cm fitted band length, {d['axle_embed']:.2f} cm embed"
    )


def assemble() -> None:
    """Seat two reel grooves at the same level and mount the dancers on top."""
    d = dimensions()
    clay_finish = material("Dusty blue modelling clay", (0.055, 0.29, 0.42), (7, 7, 8), 0.006, 0.78)
    rim_finish = material("Warm recycled cardboard", (0.67, 0.38, 0.17), (9, 9, 10), 0.015)
    core_finish = material("Exposed kraft fibres", (0.4, 0.23, 0.11), (20, 20, 7), 0.018)
    pin_finish = material("Birch skewer", (0.71, 0.50, 0.29), (18, 18, 0.8), 0.006)
    rubber = material("Terracotta elastic", (0.68, 0.085, 0.035), (9, 9, 12), 0.004)
    marker = material("Black marker", (0.018, 0.024, 0.031), (8, 8, 8), 0.001)
    width, depth, base = d["clay"]
    clay = box("Clay mount", (0, 0, base / 2), (width, depth, base), clay_finish, 0.44)
    t = d["cardboard_thickness"]
    bore = d["bore_diameter"] / 2
    centres = (-d["centres"] / 2, d["centres"] / 2)
    waists = [diameter / 2 for diameter in d["waist_diameters"]]
    waist_base = base + 2 * t
    flange_base = waist_base + d["waist_height"]
    reels = []
    for x, radius in zip(centres, waists):
        axle_mid = base - d["axle_embed"] + d["axle_length"] / 2
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=64, radius=d["axle_diameter"] / 2, depth=d["axle_length"], location=(x, 0, axle_mid)
        )
        axle = bpy.context.object
        axle.name = "Stationary skewer"
        axle.data.materials.append(pin_finish)
        rim = radius + d["flange_margin"]
        washer = _ring("Cardboard washer", x, bore, d["washer_diameter"] / 2, base, t, core_finish)
        lower = _ring("Lower cheek", x, bore, rim, base + t, t, rim_finish)
        waist = _ring("Waist", x, bore, radius, waist_base, d["waist_height"], core_finish)
        upper = _ring("Upper cheek", x, bore, rim, flange_base, t, rim_finish)
        box("Revolution mark", (x, -rim + 0.27, flange_base + t), (0.15, 0.46, 0.008), marker, 0.004)
        reels.append((axle, washer, lower, waist, upper))
    band = _band(d, centres, waists, waist_base + (d["waist_height"] - d["band_width"]) / 2, rubber)
    _check_fit(d, clay, reels, band)
    paper = [
        material("Mint cardstock", (0.32, 0.65, 0.51), (10, 10, 9), 0.002),
        material("Peach cardstock", (0.90, 0.59, 0.32), (10, 10, 9), 0.002),
    ]
    ink = [
        material("Cream rabbit ink", (0.95, 0.90, 0.72), (8, 8, 8), 0.001),
        material("Ochre fox ink", (0.67, 0.21, 0.07), (8, 8, 8), 0.001),
        marker,
    ]
    for index, (axle, _, _, _, upper) in enumerate(reels):
        _dancer(d, index, axle, upper, paper[index], ink)

    table = material("Pale birch desk", (0.65, 0.49, 0.31), (1.1, 25, 12), 0.009, 0.76)
    box("Rounded desk top", (0, 15, -0.55), (70, 38.8, 1.1), table, 0.20)
    target = Vector((0, 0, 2))
    light((-13, -10, 15), target, 2350, 12)
    light((10, 12, 12), target, 1300, 15)
