"""Assemble the cooking-spoon friction demonstration and check tabletop clearance.

Purpose: Show a taped plastic cooking spoon bridging two equal stacks and a small suspended cup under the handle.
Scope: Dimensions are nominal centimetres. The scene checks support contact and room for one to three wraps
    and a cup held just over the table. The image shows one wrap at rest, with the cup on the table and a loose
    string end, so it does not predict the force needed to hold the cup.
Usage: Run make model spoon-friction or make render spoon-friction from the repository root.
Outputs: Populate the shared Blender scene with the spoon, stack supports, wrapped cord and cup.
Failure: Insufficient handle clearance or any invalid geometry stops generation before saving.
Used by: The publication builder when creating or refreshing the standalone lab artwork.
"""

from itertools import pairwise
from math import atan2, cos, isclose, pi, sin

import bmesh
import bpy
from studio import box, dimensions, light, material


def _bowl(x, axis, depth, width, finish):
    """Shape the oval spoon bowl from nested rounded cross-sections."""
    step = 64
    rings = [
        (0.01, -0.63),
        (0.50, -0.47),
        (0.84, -0.24),
        (1, 0.12),
        (0.96, 0.22),
        (0.78, 0.03),
        (0.46, -0.17),
        (0.01, -0.26),
    ]
    vertices = [
        (
            x + fraction * depth / 2 * cos(2 * pi * i / step),
            fraction * width / 2 * sin(2 * pi * i / step),
            axis + height,
        )
        for fraction, height in rings
        for i in range(step)
    ]
    faces = [
        (j * step + i, j * step + (i + 1) % step, (j + 1) * step + (i + 1) % step, (j + 1) * step + i)
        for j in range(len(rings) - 1)
        for i in range(step)
    ]
    faces.append(tuple(reversed(range(step))))
    faces.append(tuple(range((len(rings) - 1) * step, len(rings) * step)))
    mesh = bpy.data.meshes.new("Cooking spoon bowl")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    obj = bpy.data.objects.new("Cooking spoon bowl", mesh)
    bpy.context.collection.objects.link(obj)
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = True
    return obj


def _cord(name, points, radius, finish):
    """Sweep a round cotton cross-section along a supplied path."""
    path = bpy.data.curves.new(name, "CURVE")
    path.dimensions = "3D"
    path.bevel_depth = radius
    path.bevel_resolution = 4
    cord = path.splines.new("POLY")
    cord.points.add(len(points) - 1)
    for point, position in zip(cord.points, points):
        point.co = (*position, 1)
    obj = bpy.data.objects.new(name, path)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(finish)


def assemble() -> None:
    """Check spoon contact, compare rope wrap clearances and place the hanging cup."""
    d = dimensions()
    gap, width, book_height = d["gap"], d["book_width"], d["book_height"]
    stack = book_height * d["book_count"]
    plastic = material("Purple plastic spoon", (0.36, 0.2, 0.68), (9, 9, 9), 0.004)
    cloth = material("Teal library book linen", (0.035, 0.27, 0.35), (17, 17, 17), 0.019)
    paper = material("Cream pages", (0.93, 0.87, 0.75), (0.1, 0.1, 23), 0.026)
    band = material("Golden masking tape", (0.99, 0.59, 0.026), (8, 8, 8), 0.009)
    cotton = material("Red cotton string", (0.71, 0.03, 0.025), (22, 22, 22), 0.007)
    cup_paper = material("Pale green paper cup", (0.55, 0.82, 0.63), (20, 20, 20), 0.008)
    sock_fabric = material("Lilac sock", (0.32, 0.12, 0.60), (21, 21, 21), 0.021)

    for direction in (-1, 1):
        centre = direction * (gap + width) / 2
        for i in range(d["book_count"]):
            z = i * book_height
            for cover_z in (z + 0.12, z + book_height - 0.12):
                box("Hardback cover", (centre, 0, cover_z), (width, d["book_depth"], 0.24), cloth, 0.06)
            box(
                "Page block",
                (centre, -0.12, z + book_height / 2),
                (width - 0.45, d["book_depth"] - 0.45, book_height - 0.48),
                paper,
                0.04,
            )
            box(
                "Cloth spine",
                (centre, d["book_depth"] / 2 - 0.12, z + book_height / 2),
                (width, 0.24, book_height),
                cloth,
                0.06,
            )

    radius, thread = d["handle_radius"], d["string_radius"]
    axis = stack + radius
    left, right = d["handle_start"], d["bowl_center"] - d["bowl_length"] / 3
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=64, radius=radius, depth=right - left, location=((left + right) / 2, 0, axis), rotation=(0, pi / 2, 0)
    )
    handle = bpy.context.object
    handle.name = "Round spoon handle"
    handle.data.materials.append(plastic)
    bevel = handle.modifiers.new("Rounded tip", "BEVEL")
    bevel.width = 0.14
    bevel.segments = 4
    for face in handle.data.polygons:
        face.use_smooth = True
    bowl = _bowl(d["bowl_center"], axis, d["bowl_length"], d["bowl_width"], plastic)
    # Both pieces of tape bridge the spoon and touch the upper book covers.
    for x, half_width, height in ((-10.9, radius, axis + radius), (11.7, 2.35, axis + 0.22)):
        strip = [
            (x, -half_width - 1.6, stack + 0.0225),
            (x, -half_width, height + 0.06),
            (x, half_width, height + 0.06),
            (x, half_width + 1.6, stack + 0.0225),
        ]
        for a, b in pairwise(strip):
            dy, dz = b[1] - a[1], b[2] - a[2]
            tape = box(
                "Spoon hold-down tape",
                (x, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2),
                (1.3, (dy**2 + dz**2) ** 0.5, 0.045),
                band,
                0.01,
            )
            tape.rotation_euler.x = atan2(dz, dy)

    # The cup rests on the table until the child lifts it by cup_base for a trial.
    base, lift, height = 0, d["cup_base"], d["cup_height"]
    cup_left = -0.1
    cup_front = -(radius + thread)
    top = base + height
    cup_rim = d["cup_radius_top"]
    bpy.ops.mesh.primitive_cone_add(
        vertices=64,
        radius1=d["cup_radius_bottom"],
        radius2=cup_rim,
        depth=height,
        location=(cup_left, cup_front, base + height / 2),
    )
    cup = bpy.context.object
    cup.name = "Hanging paper cup"
    # Remove the top face, then give the remaining paper one thin inward wall.

    mesh = bmesh.new()
    mesh.from_mesh(cup.data)
    bmesh.ops.delete(mesh, geom=[face for face in mesh.faces if face.normal.z > 0.99], context="FACES_ONLY")
    mesh.to_mesh(cup.data)
    mesh.free()
    cup.data.materials.append(cup_paper)
    wall = cup.modifiers.new("Paper wall", "SOLIDIFY")
    wall.thickness = 0.045
    for face in cup.data.polygons:
        face.use_smooth = True

    bpy.ops.mesh.primitive_uv_sphere_add(radius=1, location=(cup_left + 0.05, cup_front + 0.1, top - 1.45))
    sock = bpy.context.object
    sock.name = "Rolled sock load"
    sock.scale = (1.95, 1.6, 2.0)
    sock.data.materials.append(sock_fabric)
    reach = top + 2.15
    for sign in (-1, 1):
        # The diagonal arms of the tape handle overlap the rim at the lower end.
        end = cup_left + sign * (cup_rim - 0.02)
        angle = atan2(sign * 2.15, cup_rim)
        strap = box(
            "Tape cup handle",
            ((cup_left + end) / 2, cup_front, top + 1.075),
            ((cup_rim**2 + 2.15**2) ** 0.5, 1.0, 0.06),
            band,
            0.02,
        )
        strap.rotation_euler.y = angle

    pitch = d["wrap_space"]
    if not 2 * thread < pitch:
        raise ValueError("Individual wraps need room side by side")
    for turns in d["wraps"]:
        finish = cup_left + turns * pitch
        if not (-gap / 2 < cup_left - cup_rim < finish + cup_rim < gap / 2 and reach + lift < axis):
            raise ValueError(f"{turns} wraps or cup exceed the free gap")
        print(f"Spoon fit verified: {turns} wraps over {turns * pitch:g} cm; held cup {lift:g} cm above table")

    turns = 1
    winding_radius = radius + thread
    coils = [
        (
            cup_left + pitch * step / 36,
            -winding_radius * cos(step * pi / 18),
            axis + winding_radius * sin(step * pi / 18),
        )
        for step in range(36 * turns + 1)
    ]
    # The loose end leaves the front of the handle upwards, bends over and hangs beside the cup.
    x, y, z = coils[-1]
    ease = [(1 - cos(pi * i / 24), sin(pi * i / 24)) for i in range(1, 25)]
    bend = [(x + 1.6 * out, y - 0.7 * out, z + 1.4 * up) for out, up in ease]
    hang = (x + 3.4, y - 1.6, 1.2)
    if not cup_left + cup_rim + thread < hang[0] < gap / 2 - thread:
        raise ValueError("The loose end must hang between the cup rim and the stack")
    _cord("Cotton wrap", [(cup_left, cup_front, reach), *coils, *bend, hang], thread, cotton)

    # Read the assembled mesh support and load directly after orienting the parts.
    bpy.context.view_layer.update()
    handle_points = [handle.matrix_world @ vertex.co for vertex in handle.data.vertices]
    bowl_points = [bowl.matrix_world @ vertex.co for vertex in bowl.data.vertices]
    cup_points = [cup.matrix_world @ vertex.co for vertex in cup.data.vertices]
    if not (
        min(p.x for p in handle_points) < -gap / 2 < gap / 2 < max(p.x for p in bowl_points)
        and isclose(min(p.z for p in handle_points), stack, abs_tol=0.001)
        and isclose(min(p.z for p in bowl_points), stack, abs_tol=0.001)
        and isclose(min(p.z for p in cup_points), base, abs_tol=0.001)
    ):
        raise ValueError("The spoon must meet both stacks while the cup stands on the table")
    print(f"Spoon support verified: {gap:g} cm gap; {stack:g} cm stack height")
    worktop = material("Soft slate worktop", (0.40, 0.51, 0.59), (6, 6, 6), 0.01)
    box("Table", (0, 0, -1), (160, 140, 2), worktop, 0.15)
    light((-20, -23, 39), (0, 0, 6), 18000, 25)
    light((25, 16, 29), (0, 0, 6), 11000, 25)
