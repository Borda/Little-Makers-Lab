"""Stage the single-light trial for two overlapping torch spots.

Purpose: Check the nominal torch positions and the space on the wall for the three trials of additive mixing.
Scope: Read centimetres from the staged lab geometry and build both torches, their separate lens films, rests, and an
    A4 sheet taped to the wall with an aiming dot. Spot radii describe intended aiming and are independent of the output of a particular household torch.
Usage: Run make model mixing-lights or make render mixing-lights from the repository root.
Outputs: Populate the shared Blender scene with the apparatus and a soft red spot representing one light on.
Failure: Raise ValueError before saving if a torch, rest, filter, spot, or aiming dot is out of position.
Used by: Standalone, chapter and book builds through the shared studio.
"""

from math import atan, atan2, isclose, pi

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _cylinder(name, location, direction, radius, length, finish):
    """Align the cylindrical part with the torch axis."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=radius, depth=length, location=location)
    part = bpy.context.object
    part.name = name
    part.rotation_euler = direction.to_track_quat("Z", "Y").to_euler()
    part.data.materials.append(finish)
    for polygon in part.data.polygons:
        polygon.use_smooth = len(polygon.vertices) == 4
    return part


def _bounds(obj):
    """Return world-space extrema from an assembled object."""
    bpy.context.view_layer.update()
    corners = [obj.matrix_world @ Vector(vertex) for vertex in obj.bound_box]
    return [(min(axis), max(axis)) for axis in zip(*corners, strict=True)]


def _torch(d, side, colour, finishes):
    """Keep the film flush to the torch and rest it level above the tabletop."""
    body_finish, head_finish, switch_finish, rest_finish, tape_finish = finishes
    radius, length = d["torch_radius"], d["torch_length"]
    axis_height = radius + d["rest_height"]
    lens = Vector((side * d["torch_spacing"] / 2, -d["distance"], axis_height))
    target = Vector((side * d["spot_spacing"] / 2, 0, axis_height))
    axis = (target - lens).normalized()
    lens_depth = d["lens_depth"]
    body_start = lens - axis * (length / 2 + lens_depth)
    body = _cylinder("Rubber torch housing", body_start, axis, radius, length, body_finish)
    film = material("Coloured lens film", colour, (40, 40, 40), 0.001, 0.26)
    filter_part = _cylinder("Lens film", lens - axis * (lens_depth / 2), axis, radius, lens_depth, film)
    # A 10 cm square folds back 3 cm along a 4 cm lens, and one turn of tape holds its edge.
    fold = (d["film_side"] - 2 * radius) / 2
    _cylinder("Folded film rim", lens - axis * (fold / 2), axis, radius + 0.018, fold, film)
    _cylinder("Tape ring", lens - axis * (fold - 0.3), axis, radius + 0.03, 1.2, tape_finish)
    _cylinder("Dark torch head", lens - axis * (length * 0.28), axis, radius + 0.012, length * 0.46, head_finish)
    # The switch faces the ceiling, where the child can reach it.
    switch = box("White switch", (0, 0, 0), (0.9, 1.8, 0.3), switch_finish, 0.12)
    switch.location = lens - axis * (length * 0.7) + Vector((0, 0, radius))
    switch.rotation_euler = (0, 0, atan2(axis.y, axis.x) - pi / 2)
    centre = body.location
    rest = box("Folded cloth", (centre.x, centre.y, d["rest_height"] / 2), (7, 7, d["rest_height"]), rest_finish, 0.10)
    bottom = _bounds(body)[2][0]
    surface = _bounds(rest)[2][1]
    film_edge = filter_part.location - axis * (lens_depth / 2)
    if not isclose(bottom, surface, abs_tol=1e-5) or (film_edge - (body.location + axis * (length / 2))).length > 1e-5:
        raise ValueError("A torch lifted off its rest or its film failed to meet the housing")
    print(f"Torch lens {abs(lens.y):g} cm from wall; rest top {surface:g} cm; target at x={target.x:g} cm")
    return lens, target


def assemble() -> None:
    """Stage both torch axes and check the two spots fit with a shared region."""
    d = dimensions()
    width, height, sheet = d["screen_width"], d["screen_height"], d["screen_thickness"]
    white = material("White paper", (0.86, 0.86, 0.84), (17, 18, 19), 0.001)
    paper = box("White paper", (0, sheet / 2, height / 2), (width, sheet, height), white, 0)
    wall_finish = material("Painted wall", (0.36, 0.50, 0.58), (17, 18, 19), 0.001)
    box("Painted wall", (0, sheet + 0.5, d["wall_height"] / 2), (d["wall_width"], 1, d["wall_height"]), wall_finish, 0)
    tape = material("Yellow paper tape", (0.92, 0.66, 0.12), (17, 18, 19), 0.001)
    for side in (-1, 1):
        box("Tape", (side * (width / 2 - 2), -0.01, height), (4, 0.02, 1.6), tape, 0)
    body = material("Grey torch housing", (0.34, 0.43, 0.50), (12, 16, 20), 0.004)
    head = material("Dark torch head", (0.05, 0.08, 0.11), (12, 16, 20), 0.004)
    switch = material("White switch", (0.86, 0.86, 0.84), (12, 16, 20), 0.001)
    cloth = material("Blue folded cloth", (0.06, 0.24, 0.50), (16, 16, 18), 0.015)
    finishes = (body, head, switch, cloth, tape)
    red, green = (0.92, 0.06, 0.035), (0.08, 0.68, 0.16)
    origin, first = _torch(d, -1, red, finishes)
    _, second = _torch(d, 1, green, finishes)
    wall_x, wall_y, wall_z = _bounds(paper)
    radius = d["spot_radius"]
    if not (
        0 < second.x - first.x < 2 * radius
        and wall_x[0] < first.x - radius < second.x + radius < wall_x[1]
        and wall_z[0] < first.z - radius < first.z + radius < wall_z[1]
        and isclose(first.y, wall_y[0], abs_tol=1e-5)
        and isclose(second.y, wall_y[0], abs_tol=1e-5)
    ):
        raise ValueError("Both spots must fit the screen and overlap partly")
    # The child aims the edge of each spot at one dot, so the dot must lie inside both.
    dot_z = d["torch_radius"] + d["rest_height"]
    if abs(first.x) + d["dot_radius"] >= radius or second.x + d["dot_radius"] >= radius:
        raise ValueError("The aiming dot must lie inside both spots")
    dot = material("Dark pencil dot", (0.02, 0.03, 0.05), (17, 18, 19), 0.001)
    _cylinder("Aiming dot", Vector((0, -0.01, dot_z)), Vector((0, 1, 0)), d["dot_radius"], 0.02, dot)
    print(f"Nominal spot overlap {2 * radius - (second.x - first.x):g} cm across the centres")
    # Keep one torch off in the opening so the outcome stays open for the child.
    direction = (first - origin).normalized()
    bpy.ops.object.light_add(type="SPOT", location=origin + direction * 0.08)
    lamp = bpy.context.object
    lamp.data.energy = 18000
    lamp.data.color = (1, 0.027, 0.019)
    lamp.data.spot_size = 2 * atan(radius / (first - origin).length)
    lamp.data.spot_blend = 0.58
    lamp.rotation_euler = (first - origin).to_track_quat("-Z", "Y").to_euler()
    table = material("Pale oak tabletop", (0.62, 0.47, 0.31), (11, 10, 12), 0.010)
    box("Table", (0, 0, -1), (102, 102, 2), table, 0.12)
    light((-14, -34, 40), (0, -8, 4), 1500, 16)
    light((16, -40, 24), (0, -8, 2), 500, 17)
