"""Stage the single-light trial for two overlapping torch spots.

Purpose: Check the nominal torch positions and the space on the wall for the three trials of additive mixing.
Scope: Read centimetres from the staged lab geometry and build both torches, their separate lens films, rests, and a
    white screen. Spot radii describe intended aiming and are independent of the output of a particular household torch.
Usage: Run make model mixing-lights or make render mixing-lights from the repository root.
Outputs: Populate the shared Blender scene with the apparatus and a soft red spot representing one light on.
Failure: Raise ValueError before saving if a torch, rest, filter, or spot is out of position.
Used by: Standalone, chapter and book builds through the shared studio.
"""

from math import atan, isclose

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


def _torch(d, side, colour, body_finish, rest_finish):
    """Keep the film flush to the torch and rest it level above the tabletop."""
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
    # Film bends over the rim at the taped end, making each colour visible from above.
    _cylinder("Folded film rim", lens - axis * (3 * lens_depth), axis, radius + 0.018, 6 * lens_depth, film)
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
    wall_finish = material("Matte white wall", (0.82, 0.82, 0.79), (17, 18, 19), 0.001)
    wall = box(
        "White wall",
        (0, d["screen_thickness"] / 2, d["screen_height"] / 2),
        (d["screen_width"], d["screen_thickness"], d["screen_height"]),
        wall_finish,
        0,
    )
    body = material("Sepia torch rubber", (0.19, 0.12, 0.11), (12, 16, 20), 0.013)
    cloth = material("Deep teal folded cloth", (0.024, 0.27, 0.25), (16, 16, 18), 0.015)
    red, green = (0.92, 0.06, 0.035), (0.08, 0.68, 0.16)
    origin, first = _torch(d, -1, red, body, cloth)
    _, second = _torch(d, 1, green, body, cloth)
    wall_x, wall_y, wall_z = _bounds(wall)
    radius = d["spot_radius"]
    if not (
        0 < second.x - first.x < 2 * radius
        and wall_x[0] < first.x - radius < second.x + radius < wall_x[1]
        and wall_z[0] < first.z - radius < first.z + radius < wall_z[1]
        and isclose(first.y, wall_y[0], abs_tol=1e-5)
        and isclose(second.y, wall_y[0], abs_tol=1e-5)
    ):
        raise ValueError("Both spots must fit the screen and overlap partly")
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
    table = material("Blue-grey tabletop", (0.13, 0.23, 0.31), (11, 10, 12), 0.010)
    box("Table", (0, 0, -1), (102, 102, 2), table, 0.12)
    light((-8, -8, 24), (0, -10, 0), 1450, 18)
    light((10, -33, 18), (0, -8, 1), 670, 17)
