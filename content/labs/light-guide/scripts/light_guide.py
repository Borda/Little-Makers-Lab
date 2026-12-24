"""Stage edge illumination of a clear ruler threaded through a card wall.

Purpose: Check how the torch aperture, ruler, wall window, folded rests and blocker meet before illustrating the trials.
Scope: Read centimetres from the staged lab geometry and assemble the same ruler and torch for each condition.
    The torch is off and nothing glows, so the opening picture does not give the result away.
Usage: Run make model light-guide or make render light-guide from the repository root.
Outputs: Populate the shared Blender scene with the ruler on rests, wall, taped torch and the blocker lying ready.
Failure: Raise ValueError before saving if a support misses the ruler, the window is too tight, the lens is misaligned,
    or the blocker misses the gap.
Used by: Standalone lab, chapter and book builds through the shared studio.
"""

from math import cos, hypot, isclose, pi, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _bounds(obj):
    """Measure an object's world-space bounds after assembly."""
    bpy.context.view_layer.update()
    corners = [obj.matrix_world @ Vector(vertex) for vertex in obj.bound_box]
    return [(min(axis), max(axis)) for axis in zip(*corners, strict=True)]


def _sheet(name, points, faces, thickness, finish):
    """Turn flat faces into a thin sheet."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(finish)
    solid = obj.modifiers.new("Thickness", "SOLIDIFY")
    solid.thickness = thickness
    solid.offset = 0
    return obj


def _ruler(d):
    """Make a clear marked ruler."""
    base = d["rest_height"]
    length, width, thickness = d["ruler_length"], d["ruler_width"], d["ruler_thickness"]
    acrylic = material("Clear pale blue acrylic", (0.50, 0.86, 0.91), (18, 19, 20), 0.001, 0.17)
    surface = acrylic.node_tree.nodes["Principled BSDF"]
    surface.inputs["Transmission Weight"].default_value = 0.86
    surface.inputs["IOR"].default_value = 1.49
    ruler = box("Clear ruler", (0, 0, base + thickness / 2), (length, width, thickness), acrylic, 0.025)
    ink = material("Ruler marks", (0.018, 0.054, 0.09), (15, 15, 22), 0.001)
    for index in range(1, int(length)):
        tick = 0.8 if index % 5 == 0 else 0.45
        box(
            "Centimetre mark",
            (index - length / 2, -width / 2 + 0.10 + tick / 2, base + thickness + 0.005),
            (0.055, tick, 0.01),
            ink,
            0.002,
        )
    return ruler


def _torch(d, front):
    """Lay the torch on the table with its switch on top."""
    radius, grip, length = d["torch_radius"], d["torch_grip_radius"], d["torch_length"]
    yellow = material("Yellow plastic grip", (0.90, 0.50, 0.06), (9, 15, 19), 0.004)
    teal = material("Teal plastic head", (0.05, 0.42, 0.38), (9, 15, 19), 0.004)
    lens = material("Frosted plastic lens", (0.80, 0.86, 0.87), (21, 21, 23), 0.002, 0.27)
    for name, start, end, size, finish in (
        ("Torch grip", front - length, front - 2.6, grip, yellow),
        ("Torch head", front - 2.6, front - 0.14, radius, teal),
        ("Torch lens", front - 0.14, front, radius, lens),
    ):
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=96,
            radius=size,
            depth=end - start,
            location=((start + end) / 2, 0, radius),
            rotation=(0, pi / 2, 0),
        )
        part = bpy.context.object
        part.name = name
        part.data.materials.append(finish)
        for polygon in part.data.polygons:
            polygon.use_smooth = len(polygon.vertices) == 4
    red = material("Red plastic switch", (0.72, 0.06, 0.04), (9, 15, 19), 0.002)
    box("Torch switch", (front - 7, 0, radius + grip), (1.2, 0.6, 0.26), red, 0.10)
    return part


def _tape(d, x):
    """Hold the grip down with one strip that runs over it onto the table."""
    reach, middle = d["torch_grip_radius"] + 0.02, d["torch_radius"]
    # The strip leaves the grip along a tangent and meets the table on both sides.
    arc = [(reach * cos(pi * k / 24), middle + reach * sin(pi * k / 24)) for k in range(-2, 27)]
    path = [(3.4, 0.02), (2.1, 0.02), *arc, (-2.1, 0.02), (-3.4, 0.02)]
    points = [(x + side * 0.75, y, z) for y, z in path for side in (-1, 1)]
    faces = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(path) - 1)]
    _sheet("Tape strip", points, faces, 0.015, material("Yellow tape", (0.93, 0.68, 0.08), (9, 9, 9), 0.001))


def _wall(d, card):
    """Cut the window for the ruler out of an upright card."""
    half, slot = d["wall_width"] / 2, d["window_width"] / 2
    low, high = d["window_bottom"], d["window_bottom"] + d["window_height"]
    across, up = (-half, -slot, slot, half), (0, low, high, d["wall_height"])
    points = [(d["wall_at"], y, z) for z in up for y in across]
    faces = [
        (4 * row + col, 4 * row + col + 1, 4 * row + col + 5, 4 * row + col + 4)
        for row in range(3)
        for col in range(3)
        if (row, col) != (1, 1)
    ]
    _sheet("Card wall with window", points, faces, d["card_thickness"], card)
    return (-slot, slot), (low, high)


def _rest(d, x, card):
    """Fold both ends of a small card down into legs."""
    length, width, height, thin = d["rest_length"], d["rest_width"], d["rest_height"], d["card_thickness"]
    for side in (-1, 1):
        box("Rest leg", (x + side * (length - thin) / 2, 0, height / 2), (thin, width, height), card, 0)
    return box("Rest top", (x, 0, height - thin / 2), (length, width, thin), card, 0)


def assemble() -> None:
    """Check aperture alignment, window clearance, rest contact and blocked-entry clearance."""
    d = dimensions()
    ruler = _ruler(d)
    run, across, height = _bounds(ruler)
    entrance, exit_edge = run
    torch = _torch(d, entrance - d["entry_gap"])
    _tape(d, entrance - 5)
    lens_x, _, lens_z = _bounds(torch)
    opening = entrance - lens_x[1]
    center = sum(lens_z) / 2
    corner = max(hypot(y, z - center) for y in across for z in height)
    if not isclose(opening, d["entry_gap"], abs_tol=1e-5) or corner >= d["torch_radius"]:
        raise ValueError("The short edge must sit just inside the torch aperture")
    card = material("Thin cereal-box cardboard", (0.62, 0.40, 0.20), (11, 12, 34), 0.004)
    window_y, window_z = _wall(d, card)
    if not (
        window_y[0] < across[0] < across[1] < window_y[1]
        and window_z[0] <= height[0] + 1e-5
        and height[1] < window_z[1]
    ):
        raise ValueError("The ruler must pass through the window")
    for x in d["rests_at"]:
        support_x, support_y, support_z = _bounds(_rest(d, x, card))
        if not (
            d["wall_at"] < support_x[0] < support_x[1] < exit_edge
            and support_y[0] < across[0] < across[1] < support_y[1]
            and isclose(support_z[1], height[0], abs_tol=1e-5)
        ):
            raise ValueError("A rest must meet the ruler behind the wall and reach across its full width")
    thin, wide, tall = d["card_thickness"], d["blocker_width"], d["blocker_height"]
    dark = material("Blocker cardboard", (0.36, 0.20, 0.09), (11, 12, 34), 0.004)
    blocker = box("Blocker in the gap", (entrance - opening / 2, 0, tall / 2), (thin, wide, tall), dark, 0)
    blocked_x, blocked_y, blocked_z = _bounds(blocker)
    if not (
        lens_x[1] < blocked_x[0] < blocked_x[1] < entrance
        and blocked_y[1] > d["torch_radius"]
        and blocked_z[1] > lens_z[1]
    ):
        raise ValueError("The blocker must fit the gap and cover the lens")
    blocker.hide_set(True)
    blocker.hide_render = True
    box("Blocker lying ready", (2.5, -5, thin / 2), (tall, wide, thin), dark, 0)
    print(
        f"Ruler {exit_edge - entrance:g} cm on {height[0]:g} cm rests; {d['wall_at'] - entrance:g} cm before the wall; "
        f"window clears it by {window_z[1] - height[1]:.1f} cm above and {window_y[1] - across[1]:.1f} cm at each side; "
        f"{opening:.1f} cm lens gap fits {thin:g} cm card."
    )
    table = material("Pale blue tabletop", (0.42, 0.58, 0.64), (8, 9, 8), 0.004)
    box("Table", (0, 0, -1), (100, 100, 2), table, 0.08)
    light((-8, -8, 18), (0, 0, 1), 2550, 13)
    light((10, 4, 15), (0, 0, 1), 1450, 14)
