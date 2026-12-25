"""Build a shoebox carousel from two reels joined by a flat elastic band.

Purpose: Give the lab a dimensioned view of the grooves, band and stationary axles.
Scope: Read centimetres from the prepared lab geometry. Model the band as a static
    loop with two tangent runs and two arcs on the reel waists. Place a folded
    cardstock dancer on each upper flange.
Usage: Run make model reel-drive from the root, or build the lab by name to render it.
Outputs: Populate the shared Blender scene with the closed shoebox, reel parts, band,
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


def _plate(name, center, size, holes, finish):
    """Cut the two round axle holes through a flat wall of the box."""
    plate = box(name, center, size, finish, 0)
    for x in holes:
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=64, radius=dimensions()["box_hole_diameter"] / 2, depth=1, location=(x, 0, center[2])
        )
        cutter = bpy.context.object
        bpy.context.view_layer.objects.active = plate
        cut = plate.modifiers.new("Axle hole", "BOOLEAN")
        cut.operation, cut.solver, cut.object = "DIFFERENCE", "EXACT", cutter
        bpy.ops.object.modifier_apply(modifier=cut.name)
        bpy.data.objects.remove(cutter)
    return plate


def _shoebox(d, centres, lid_finish, body_finish):
    """Close a hollow box and return the floor and the lid that both hold the axles."""
    width, depth, height = d["shoebox"]
    wall, skirt = d["box_wall"], d["lid_height"]
    inset = wall + d["lid_gap"]
    body_width, body_depth, body_height = width - 2 * inset, depth - 2 * inset, height - wall
    floor = _plate("Box floor", (0, 0, wall / 2), (body_width, body_depth, wall), centres, body_finish)
    lid = _plate("Box lid", (0, 0, height - wall / 2), (width, depth, wall), centres, lid_finish)
    sides = (
        ("Box side", body_width, body_depth, wall, body_height, body_finish),
        ("Lid side", width, depth, height - skirt, height - wall, lid_finish),
    )
    for name, across, along, low, high, finish in sides:
        level, tall = (low + high) / 2, high - low
        for sign in (-1, 1):
            box(name, (0, sign * (along - wall) / 2, level), (across, wall, tall), finish, 0.02)
            box(name, (sign * (across - wall) / 2, 0, level), (wall, along, tall), finish, 0.02)
    return floor, lid


def _check_bearings(d, axle, floor, lid):
    """Confirm that one straight axle passes two separate holes and stands on the table."""
    x = axle.location.x
    pin = _vertices(axle)
    pin_radius = max(dist((p.x, p.y), (x, 0)) for p in pin)
    levels = []
    for plate in (floor, lid):
        points = _vertices(plate)
        bore = min(dist((p.x, p.y), (x, 0)) for p in points)
        if not isclose(bore, pin_radius, abs_tol=0.001):
            raise ValueError(f"{plate.name} does not hold the axle")
        levels.append((min(p.z for p in points), max(p.z for p in points)))
    if not isclose(min(p.z for p in pin), 0, abs_tol=0.00001) or not isclose(levels[0][0], 0, abs_tol=0.00001):
        raise ValueError("The axle or the box floor misses the table")
    span = (levels[1][0] + levels[1][1] - levels[0][0] - levels[0][1]) / 2
    pull = d["cardboard_thickness"] * 2 + d["waist_height"] / 2
    print(f"Axle held at two points: {span:.2f} cm apart, band pulls {pull:.2f} cm above the lid")


def _check_fit(d, floor, lid, reels, band):
    """Measure support contact, coaxial bores and the belt's running surface."""
    bpy.context.view_layer.update()
    base = max(p.z for p in _vertices(lid))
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
        _check_bearings(d, axle, floor, lid)
        if not isclose(pin_top - pin_bottom, d["shoebox"][2] + d["axle_above"], abs_tol=0.00001):
            raise ValueError("The axle length does not follow the height of the box")
        if pin_top <= max(p.z for p in _vertices(upper)):
            raise ValueError("The axle fails to support the full reel")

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
    rims = [w / 2 + d["flange_margin"] for w in d["waist_diameters"]]
    edge = min(
        d["shoebox"][0] / 2 - max(abs(x) for pair in flange_extents for x in pair), d["shoebox"][1] / 2 - max(rims)
    )
    if edge <= 0:
        raise ValueError("A reel overhangs the lid")
    if rim_gap <= 0 or not length > 2 * d["band_flat_length"]:
        raise ValueError("The flanges touch or the band would hang loose")
    print(
        f"Drive fit verified: {rim_gap:.2f} cm flange gap, {length:.2f} cm fitted band length, {edge:.2f} cm to the lid edge"
    )


def assemble() -> None:
    """Seat two reel grooves at the same level and mount the dancers on top."""
    d = dimensions()
    lid_finish = material("Dusty blue cardboard", (0.055, 0.29, 0.42), (7, 7, 8), 0.004)
    body_finish = material("Cream cardboard", (0.80, 0.66, 0.45), (7, 7, 8), 0.004)
    rim_finish = material("Warm recycled cardboard", (0.67, 0.38, 0.17), (9, 9, 10), 0.015)
    core_finish = material("Exposed kraft fibres", (0.4, 0.23, 0.11), (20, 20, 7), 0.018)
    pin_finish = material("Birch skewer", (0.71, 0.50, 0.29), (18, 18, 0.8), 0.006)
    rubber = material("Terracotta elastic", (0.68, 0.085, 0.035), (9, 9, 12), 0.004)
    marker = material("Black marker", (0.018, 0.024, 0.031), (8, 8, 8), 0.001)
    base = d["shoebox"][2]
    t = d["cardboard_thickness"]
    bore = d["bore_diameter"] / 2
    centres = (-d["centres"] / 2, d["centres"] / 2)
    floor, lid = _shoebox(d, centres, lid_finish, body_finish)
    waists = [diameter / 2 for diameter in d["waist_diameters"]]
    waist_base = base + 2 * t
    flange_base = waist_base + d["waist_height"]
    axle_length = base + d["axle_above"]
    reels = []
    for x, radius in zip(centres, waists):
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=64, radius=d["axle_diameter"] / 2, depth=axle_length, location=(x, 0, axle_length / 2)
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
    _check_fit(d, floor, lid, reels, band)
    tape = material("Yellow tape", (0.88, 0.62, 0.05), (6, 6, 6), 0.002)
    for sign in (-1, 1):
        # The strip bridges the lid edge and lies against the lid skirt on each short side.
        box("Lid tape", (sign * (d["shoebox"][0] / 2 + 0.01), 0, base - d["lid_height"]), (0.02, 1.9, 2.4), tape, 0)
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
    box("Rounded desk top", (0, 13, -0.55), (90, 50, 1.1), table, 0.20)
    target = Vector((0, 0, base))
    light((-15, -14, 24), target, 3900, 14)
    light((12, 14, 20), target, 1900, 16)
