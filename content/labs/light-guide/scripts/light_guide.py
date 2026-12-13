"""Stage edge illumination of a clear ruler with a paper hood and a removable blocker.

Purpose: Check how the torch aperture, ruler, supports and opaque card meet before illustrating the three trials.
Scope: Read centimetres from the staged lab geometry and assemble the same ruler and torch for each condition.
    The rendered exit has a softly lit finish as an illustration of what the child can look for.
Usage: Run make model light-guide or make render light-guide from the repository root.
Outputs: Populate the shared Blender scene with the ruler on rests, flashlight, paper hood and hidden blocker.
Failure: Raise ValueError before saving if a support misses the ruler, the lens is misaligned, or the blocker misses the entry.
Used by: Standalone lab, chapter and book builds through the shared studio.
"""

from math import hypot, isclose, pi

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _bounds(obj):
    """Measure an object's world-space bounds after assembly."""
    bpy.context.view_layer.update()
    corners = [obj.matrix_world @ Vector(vertex) for vertex in obj.bound_box]
    return [(min(axis), max(axis)) for axis in zip(*corners, strict=True)]


def _ruler(d):
    """Make a clear marked ruler and highlight its far edge for the illustration."""
    base = d["rest_height"]
    length, width, thickness = d["ruler_length"], d["ruler_width"], d["ruler_thickness"]
    acrylic = material("Clear pale blue acrylic", (0.50, 0.86, 0.91), (18, 19, 20), 0.001, 0.17)
    surface = acrylic.node_tree.nodes["Principled BSDF"]
    surface.inputs["Transmission Weight"].default_value = 0.86
    surface.inputs["IOR"].default_value = 1.49
    ruler = box("Clear ruler", (0, 0, base + thickness / 2), (length, width, thickness), acrylic, 0.025)
    exit_face = material("Soft highlight at exit", (0.46, 0.88, 0.96), (12, 12, 12), 0.001, 0.36)
    exit_surface = exit_face.node_tree.nodes["Principled BSDF"]
    exit_surface.inputs["Emission Color"].default_value = (0.60, 0.87, 0.90, 1)
    exit_surface.inputs["Emission Strength"].default_value = 0.75
    ruler.data.materials.append(exit_face)
    for face in ruler.data.polygons:
        if face.normal.x > 0.99:
            face.material_index = 1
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
    """Model the lamp lying on the table with its switch outside the cover."""
    radius = d["torch_radius"]
    length = d["torch_length"]
    navy = material("Teal rubber grip", (0.029, 0.33, 0.35), (9, 15, 19), 0.014)
    lens = material("Frosted lens", (0.68, 0.79, 0.81), (21, 21, 23), 0.002, 0.27)
    for name, depth, end, size, finish in (
        ("Torch grip", length - 0.14, front - 0.14, radius, navy),
        ("Torch lens", 0.14, front, radius, lens),
    ):
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=64,
            radius=size,
            depth=depth,
            location=(end - depth / 2, 0, radius),
            rotation=(0, pi / 2, 0),
        )
        part = bpy.context.object
        part.name = name
        part.data.materials.append(finish)
        for polygon in part.data.polygons:
            polygon.use_smooth = len(polygon.vertices) == 4
    box("Torch switch", (front - 5, 0, 2 * radius), (0.95, 0.62, 0.26), lens, 0.10)
    return part


def _cover(d, entrance, finish):
    """Set folded paper over the joint and verify clearance for the blocker."""
    length, width, height = d["hood_length"], d["hood_width"], d["hood_height"]
    thickness = d["hood_thickness"]
    box("Paper shade roof", (entrance, 0, height), (length, width + thickness, thickness), finish, 0)
    for side in (-1, 1):
        box("Paper shade side", (entrance, side * width / 2, height / 2), (length, thickness, height), finish, 0)
    thickness = d["blocker_thickness"]
    blocker = box(
        "Opaque input blocker",
        (entrance - d["entry_gap"] / 2, 0, d["blocker_height"] / 2),
        (thickness, d["blocker_width"], d["blocker_height"]),
        finish,
        0,
    )
    return blocker


def assemble() -> None:
    """Check aperture alignment, rest contact and blocked-entry clearance."""
    d = dimensions()
    ruler = _ruler(d)
    run, across, height = _bounds(ruler)
    entrance, exit_edge = run
    torch = _torch(d, entrance - d["entry_gap"])
    lens_x, _, lens_z = _bounds(torch)
    opening = entrance - lens_x[1]
    center = sum(lens_z) / 2
    corner = max(hypot(y, z - center) for y in across for z in height)
    if not isclose(opening, d["entry_gap"], abs_tol=1e-5) or corner >= d["torch_radius"]:
        raise ValueError("The short edge must sit just inside the torch aperture")
    kraft = material("Reused cardboard", (0.56, 0.32, 0.14), (11, 12, 34), 0.012)
    for x in d["rests_at"]:
        support = box(
            "Cardboard rest",
            (x, 0, d["rest_height"] / 2),
            (d["rest_length"], d["rest_width"], d["rest_height"]),
            kraft,
            0.03,
        )
        support_x, support_y, support_z = _bounds(support)
        if not (
            entrance < support_x[0] < support_x[1] < exit_edge
            and support_y[0] < across[0] < across[1] < support_y[1]
            and isclose(support_z[1], height[0], abs_tol=1e-5)
        ):
            raise ValueError("A rest must meet the ruler and reach across its full width")
    ink = material("Charcoal paper", (0.025, 0.032, 0.038), (18, 20, 23), 0.006)
    blocker = _cover(d, entrance, ink)
    blocked_x, blocked_y, blocked_z = _bounds(blocker)
    if not (
        lens_x[1] < blocked_x[0] < blocked_x[1] < entrance
        and blocked_y[1] > d["torch_radius"]
        and blocked_z[1] > lens_z[1]
        and d["blocker_width"] < d["hood_width"] - d["hood_thickness"]
        and d["blocker_height"] < d["hood_height"] - d["hood_thickness"] / 2
    ):
        raise ValueError("The blocker must cover the aperture and fit beneath the paper")
    blocker.hide_set(True)
    blocker.hide_render = True
    print(
        f"Ruler {exit_edge - entrance:g} cm; aligned on {height[0]:g} cm rests; "
        f"{opening:g} cm lens gap fits {d['blocker_thickness']:g} cm card."
    )
    table = material("Muted stone-blue tabletop", (0.105, 0.26, 0.35), (8, 9, 8), 0.011)
    box("Table", (0, 0, -1), (100, 100, 2), table, 0.08)
    light((-8, -8, 18), (0, 0, 1), 2550, 13)
    light((10, 4, 15), (0, 0, 1), 1450, 14)
