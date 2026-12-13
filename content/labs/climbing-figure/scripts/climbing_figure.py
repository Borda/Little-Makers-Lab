"""Build the hanging card figure and check two slanting cord guides.

Purpose: Check the guides against the back of the cutout and fit two separately anchored cords.
Scope: Dimensions are nominal centimetres. The opening scene shows the static assembly from
    the back, where the 4 cm straws and their mirrored slants remain visible.
Usage: Run make model climbing-figure from the repository root.
Outputs: Add the card, straws, threaded cords and pencil to Blender and report clearances and angles.
Failure: Raise ValueError if the guides overhang or touch, a cord cannot fit, or there is too little free length.
Used by: tools/studio.py for standalone geometry checks and illustrated lab builds.
"""

from itertools import pairwise
from math import cos, radians, sin, tau

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def figure(width: float, height: float, depth: float, elevation: float, finish: bpy.types.Material) -> None:
    """Extrude a single recognisable cutout with a wide back for the two guides."""
    outline = [
        (-0.15, 0.50),
        (0.15, 0.50),
        (0.25, 0.42),
        (0.24, 0.28),
        (0.14, 0.21),
        (0.40, 0.20),
        (0.50, 0.12),
        (0.50, 0.02),
        (0.42, -0.06),
        (0.425, -0.06),
        (0.415, -0.28),
        (0.38, -0.42),
        (0.32, -0.50),
        (0.16, -0.50),
        (0.04, -0.29),
        (-0.05, -0.29),
        (-0.17, -0.50),
        (-0.34, -0.50),
        (-0.39, -0.42),
        (-0.415, -0.27),
        (-0.425, -0.08),
        (-0.43, -0.08),
        (-0.50, 0.02),
        (-0.48, 0.14),
        (-0.40, 0.20),
        (-0.14, 0.21),
        (-0.24, 0.28),
        (-0.25, 0.42),
    ]
    n = len(outline)
    vertices = [(width * x, y, elevation + height * z) for y in (-depth / 2, depth / 2) for x, z in outline]
    sides = [(i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)]
    mesh = bpy.data.meshes.new("Card silhouette")
    mesh.from_pydata(vertices, [], [tuple(reversed(range(n))), tuple(range(n, 2 * n)), *sides])
    obj = bpy.data.objects.new("Card figure", mesh)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(finish)


def straw(tip: Vector, foot: Vector, inner: float, outer: float, finish: bpy.types.Material) -> None:
    """Create the open round guide along its tilted axis."""
    sides = 24
    u = Vector((0, 1, 0))
    v = (tip - foot).normalized().cross(u)
    rings = [(tip, outer), (foot, outer), (foot, inner), (tip, inner)]
    vertices = [
        tuple(origin + radius * (cos(tau * i / sides) * u + sin(tau * i / sides) * v))
        for origin, radius in rings
        for i in range(sides)
    ]
    faces = [
        (r * sides + i, r * sides + (i + 1) % sides, ((r + 1) % 4) * sides + (i + 1) % sides, ((r + 1) % 4) * sides + i)
        for r in range(4)
        for i in range(sides)
    ]
    mesh = bpy.data.meshes.new("Open drinking straw")
    mesh.from_pydata(vertices, [], faces)
    obj = bpy.data.objects.new("Open drinking straw", mesh)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(finish)


def cord(path: list[Vector], radius: float, finish: bpy.types.Material) -> None:
    """Join the fixed top, both bore openings and the loose tail."""
    curve = bpy.data.curves.new("Cotton cord", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    spline = curve.splines.new("POLY")
    spline.points.add(len(path) - 1)
    for vertex, point in zip(spline.points, path):
        vertex.co = (*point, 1)
    obj = bpy.data.objects.new("Cotton cord", curve)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(finish)


def assemble() -> None:
    """Set the mirrored tubes and route separate cords through both bores."""
    d = dimensions()
    width, height, thickness = d["figure"]
    elevation = d["figure_centre_height"]
    inner, outer = d["straw_inner_diameter"] / 2, d["straw_outer_diameter"] / 2
    radius = d["cord_diameter"] / 2
    half = d["straw_length"] / 2
    angle = radians(d["straw_angle"])
    spread = d["straw_spacing"] / 2
    h = d["support_height"]
    pencil_length, pencil_width = d["pencil"]
    y = -thickness / 2 - outer
    body = material("Baked orange painted card", (0.68, 0.23, 0.075), (22, 23, 24), 0.008)
    blue = material("Blue straw", (0.08, 0.47, 0.58), (9, 10, 11), 0.003)
    yarn = material("Indigo cotton", (0.006, 0.011, 0.034), (30, 30, 27), 0.004)
    paper = material("Warm paper tape", (0.90, 0.76, 0.48), (22, 22, 22), 0.003)
    pencil = material("Beech pencil", (0.68, 0.31, 0.066), (17, 15, 15), 0.006)
    stage = material("Cool studio surface", (0.74, 0.84, 0.82), (13, 14, 15), 0.005)

    # The upper ends sit close together and the outer feet stay within the wide shoulder profile.
    top_x, foot_x = spread - half * sin(angle), spread + half * sin(angle)
    tip_z, foot_z = elevation + 0.4 + half * cos(angle), elevation + 0.4 - half * cos(angle)
    if 2 * top_x <= 2 * outer or foot_x + outer >= 0.42 * width or radius >= inner or h <= elevation + height / 2:
        raise ValueError("Check guide separation, pencil height and cord fit")
    figure(width, height, thickness, elevation, body)
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=6, radius=pencil_width / 2, depth=pencil_length, location=(0, y, h), rotation=(0, radians(90), 0)
    )
    bpy.context.object.name = "Wooden pencil"
    bpy.context.object.data.materials.append(pencil)
    cord_path_length = 0.0
    for side in (-1, 1):
        tip, foot = Vector((side * top_x, y, tip_z)), Vector((side * foot_x, y, foot_z))
        anchor = Vector((side * d["anchor_spacing"] / 2, y - pencil_width / 2, h))
        table = Vector((side * 10, y, radius))
        path = [anchor, tip, foot, table]
        cord_path_length = sum((b - a).length for a, b in pairwise(path))
        tail = d["cord_length"] - cord_path_length
        if tail <= 2 or abs(anchor.x) >= pencil_length / 2:
            raise ValueError("Two secure pencil knots and enough lower tail are required")
        path.append(table + Vector((side * tail, 0, 0)))
        straw(tip, foot, inner, outer, blue)
        cord(path, radius, yarn)
        band = box(
            "Tape across straw", (side * spread, y - outer + 0.01, elevation + 0.4), (1.7, 0.05, 0.7), paper, 0.014
        )
        band.rotation_euler.y = -side * angle
        bpy.ops.mesh.primitive_torus_add(
            major_radius=pencil_width / 2, minor_radius=radius, location=(anchor.x, y, h), rotation=(0, radians(90), 0)
        )
        bpy.context.object.name = "Cord knot at pencil"
        bpy.context.object.data.materials.append(yarn)

    print(f"Straws {(tip - foot).length:.2f} cm at {d['straw_angle']:g}°; openings {2 * top_x:.2f} cm apart at top")
    print(
        f"Cord clearance {(inner - radius):.3f} cm radially, free tail {d['cord_length'] - cord_path_length:.2f} cm per cord"
    )
    box("Table", (0, 0, -0.5), (95, 95, 1), stage, 0)
    box("Backdrop", (0, 9.5, 28), (95, 1, 58), stage, 0)
    light((-13, -27, 38), (0, 0, 15), 6700, 18)
    light((17, -9, 26), (0, 0, 15), 5300, 12)
