"""Arrange and measure a row of dominoes leading to a free-wheeling toy car.

Purpose: Give the lab a dimensioned opening scene and verify the clearances in its three comparisons.
Scope: Use the centimetre dimensions from the lab's prepared out/geometry.json. Check the upright meshes and
    the idealised path of a tile around its front bottom edge, with the tile centred on its target.
Usage: Run make model domino-chain or make render domino-chain from the repository root.
Outputs: Populate the shared studio scene with the middle setup and print bounds and reach results for all three gaps.
Failure: Raise if a clearance, rolling contact surface, or expected reach relation does not match the model.
Used by: The local Blender model and render workflow in tools/build.py.
"""

from itertools import pairwise
from math import hypot, isclose, pi, sqrt

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _disc(name, center, radius, depth, axis, finish):
    """Make a rounded wheel or inlaid spot in the requested orientation."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=radius, depth=depth, location=center, rotation=axis)
    disc = bpy.context.object
    disc.name = name
    disc.data.materials.append(finish)
    if depth > 0.1:
        bevel = disc.modifiers.new("Rounded shoulders", "BEVEL")
        bevel.width = 0.06
        bevel.segments = 4
        disc.modifiers.new("Weighted normals", "WEIGHTED_NORMAL")
    return disc


def _car(d, rear):
    """Make an unpowered toy with a broad, low rear face and four wheels."""
    paint = material("Coral enamel", (0.72, 0.08, 0.035), (7, 7, 7), 0.005, 0.28)
    glass = material("Tinted windows", (0.022, 0.085, 0.12), (5, 5, 5), 0.003, 0.22)
    rubber = material("Charcoal rubber", (0.032, 0.028, 0.025), (18, 18, 18), 0.012, 0.65)
    metal = material("Brushed aluminium", (0.51, 0.57, 0.59), (8, 8, 20), 0.005, 0.36)
    yellow = material("Marking tape", (1.0, 0.66, 0.025), (14, 14, 14), 0.002)
    length, width = d["car_length"], d["car_width"]
    base, height = d["body_base"], d["body_height"]
    radius, wheel_width = d["wheel_radius"], d["wheel_width"]
    x = rear + length / 2
    body = box("Low rear bumper and car body", (x, 0, base + height / 2), (length, width, height), paint, 0.2)
    box("Window band", (x - 0.4, 0, base + height + 0.39), (3.15, width - 0.48, 0.89), glass, 0.42)
    box("Roof", (x - 0.53, 0, base + height + 0.83), (2.55, width - 0.74, 0.24), paint, 0.12)
    box("Rear trim", (rear + 0.07, 0, base + 0.26), (0.12, width - 0.40, 0.14), metal, 0.05)
    wheels = []
    axle = length * 0.29
    for axle_x in (x - axle, x + axle):
        for side in (-1, 1):
            y = side * width / 2
            wheels.append(_disc("Tyre", (axle_x, y, radius), radius, wheel_width, (pi / 2, 0, 0), rubber))
            _disc("Hub", (axle_x, y + side * wheel_width / 2, radius), radius * 0.56, 0.07, (pi / 2, 0, 0), metal)
    box("Tape beside the rear wheel", (x - axle, -width / 2 - 0.64, 0.008), (0.18, 0.56, 0.016), yellow, 0.002)
    return body, wheels


def _bounds(obj):
    """Return world-space limits from the evaluated mesh and its modifiers."""
    evaluated = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    corners = [evaluated.matrix_world @ Vector(vertex) for vertex in evaluated.bound_box]
    return [(min(axis), max(axis)) for axis in zip(*corners)]


def _check(label, measured, expected):
    """Allow for Blender's single-precision coordinates in centimetres."""
    if not isclose(measured, expected, abs_tol=0.00002):
        raise ValueError(f"{label}: measured {measured:g} cm, expected {expected:g} cm")


def assemble() -> None:
    """Check all three tile spacings and retain the middle scene."""
    d = dimensions()
    height, width, thickness = d["domino_height"], d["domino_width"], d["domino_thickness"]
    near, middle, far = d["gaps"]
    if not 0 < near < middle < height < far or d["count"] < 2:
        raise ValueError("The comparison needs two reachable upright gaps and one larger gap")
    wood = material("Honey maple tiles", (0.80, 0.46, 0.14), (3, 12, 0.9), 0.016, 0.5)
    ink = material("Dark teal spots", (0.025, 0.08, 0.08), (10, 10, 10), 0.002)
    floor = material("Matte slate blue floor", (0.095, 0.19, 0.29), (4, 7, 4), 0.005, 0.84)

    span = d["count"] * thickness + (d["count"] - 1) * middle + d["car_gap"] + d["car_length"]
    end = span / 2 - d["car_length"] - d["car_gap"]
    body, wheels = _car(d, end + d["car_gap"])
    tiles = [
        box(f"Domino {index + 1}", (0, 0, height / 2), (thickness, width, height), wood, 0.085)
        for index in range(d["count"])
    ]
    for wheel in wheels:
        _check("Tyre contact with floor", _bounds(wheel)[2][0], 0)
    rear, _, (bumper_bottom, bumper_top) = _bounds(body)
    # The front-edge pivot puts the top front corner on an arc of radius one tile height.
    # For the far case include the rear top corner, which traces the largest possible arc.
    for gap in (near, far, middle):
        for index, tile in enumerate(tiles):
            tile.location.x = end - thickness / 2 - (len(tiles) - 1 - index) * (gap + thickness)
        bpy.context.view_layer.update()
        bounds = [_bounds(tile) for tile in tiles]
        for (start, stop), (left, right), (foot, crown) in bounds:
            _check("Tile thickness", stop - start, thickness)
            _check("Tile width", right - left, width)
            _check("Tile on floor", foot, 0)
            _check("Tile height", crown - foot, height)
        for previous, following in pairwise(bounds):
            _check("Face-to-face gap", following[0][0] - previous[0][1], gap)
        clearance = rear[0] - bounds[-1][0][1]
        _check("Car clearance", clearance, d["car_gap"])
        if not 0 < clearance < height or not 0 < bumper_bottom < bumper_top < sqrt(height**2 - clearance**2):
            raise ValueError("The final tile must sweep through the low rear bumper")
        reaches = gap < height
        if not reaches and gap <= hypot(height, thickness):
            raise ValueError("The widest gap must exceed the full pivot reach")
        if reaches and sqrt(height**2 - gap**2) <= height / 2:
            raise ValueError("The nearer gaps should allow contact on the upper half of the next tile")
        print(
            f"Domino fit verified: {gap:g} cm gaps, reach {'yes' if reaches else 'no'}, rear clearance {clearance:g} cm"
        )

    # The marks are nearly flush so the nominal upright body defines the space between tiles.
    for tile in tiles:
        x = tile.location.x + thickness / 2
        box("Domino dividing line", (x, 0, height / 2), (0.004, 1.86, 0.044), ink, 0.001)
        for y, z in ((-0.60, 0.78), (0, 1.52), (0.60, 1.9), (-0.55, 3.14), (0.55, 4.12)):
            _disc("Inlaid domino spot", (x, y, z), 0.126, 0.006, (0, pi / 2, 0), ink)
    box("Floor", (0, 0, -0.5), (125, 100, 1), floor, 0.025)
    target = Vector((0, 0, 2.2))
    light((-20, -27, 34), target, 10300, 25)
    light((25, 16, 29), target, 9500, 23)
