"""Build the inclined sock model for the oesophagus card.

Purpose: Show a bulge in a length of fabric, with a constriction behind it and room for the ball ahead.
Scope: Read the model dimensions in centimetres from the lab geometry input. The three poses are illustrative
    fits for the no-squeeze, one-squeeze and three-squeeze trials. The meshes represent static shapes and omit
    friction, elasticity, grip and biological tissue mechanics.
Usage: Run make model food-pipe or make lab food-pipe from the repository root.
Outputs: Save the representative sock and ball in the shared Blender scene for rendering.
Failure: Raise an error when the assembled geometry disagrees with the dimensions or the ball intersects the sock.
Used by: The local Blender preparation and opening-illustration workflow for this lab.
"""

from math import asin, cos, isclose, pi, sin, sqrt

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from studio import box, dimensions, light, material


def _sock(d, centre, pinch, fabric):
    """Shape the inner mesh of the sock around the ball and give the cloth thickness."""
    length, radius = d["length"], d["diameter"] / 2
    sides = 48
    stations = 140
    vertices = []
    for i in range(stations + 1):
        x = i * length / stations
        toe = sqrt(1 - min(0.999, (max(0, x - length + 2.8) / 2.8) ** 2))
        cuff = max(0, 1 - x / 4)
        width = 3.5 + 0.18 * cuff
        height = 0.73 + 2.47 * cuff
        if pinch is not None:
            squeeze = max(0, 1 - abs(x - pinch) / 1.4)
            width -= 2.05 * squeeze
            height -= 0.30 * squeeze
        ball_profile = sqrt(max(0, (radius + 0.08) ** 2 - (x - centre) ** 2))
        width = max(width * toe, ball_profile)
        height = max(height * toe, ball_profile)
        for j in range(sides):
            angle = 2 * pi * j / sides
            vertices.append((x, width * cos(angle), height * sin(angle)))
    faces = []
    for i in range(stations):
        for j in range(sides):
            current, following = i * sides + j, i * sides + (j + 1) % sides
            faces.append((current, following, following + sides, current + sides))
    faces.append(tuple(range(stations * sides, (stations + 1) * sides)))
    mesh = bpy.data.meshes.new("Sock knit")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    sock = bpy.data.objects.new("Stretchy sock", mesh)
    bpy.context.collection.objects.link(sock)
    for yarn in fabric:
        mesh.materials.append(yarn)
    for face in mesh.polygons:
        face.use_smooth = len(face.vertices) == 4
        x, _, z = face.center
        if x < 2.6 or x > length - 3.3 or (length - 12 < x < length - 8 and z < -0.15):
            face.material_index = 1
        elif 3 < x < 3.7 or 4.2 < x < 4.8:
            face.material_index = 2
    layer = sock.modifiers.new("Knit thickness", "SOLIDIFY")
    layer.thickness = d["fabric_thickness"]
    layer.offset = 1
    return sock


def _check_fit(d, sock, ball, centre, pinch, axis):
    """Measure the shell, sleeve opening, ball and pinch in the assembled pose."""
    vertices = [vertex.co for vertex in sock.data.vertices]
    first = sock.matrix_world @ Vector((min(v.x for v in vertices), 0, 0))
    last = sock.matrix_world @ Vector((max(v.x for v in vertices), 0, 0))
    if not isclose((last - first).length, d["length"], abs_tol=0.001) or not isclose(
        last.z - first.z, d["rise"], abs_tol=0.001
    ):
        raise ValueError("Sock length or rise disagrees with the activity setup")
    cuff_height = 2 * max(v.z for v in vertices if v.x == 0)
    if cuff_height < d["diameter"] or not isclose(ball.dimensions.x, d["diameter"], abs_tol=0.001):
        raise ValueError("The ball must match its specified diameter and fit through the cuff")
    if not isclose((ball.location - first).dot(axis), centre, abs_tol=0.001):
        raise ValueError("Ball centre disagrees with the illustrated pose")
    wall = BVHTree.FromPolygons(vertices, [tuple(face.vertices) for face in sock.data.polygons])
    _, _, _, distance = wall.find_nearest(Vector((centre, 0, 0)))
    clearance = distance - d["diameter"] / 2
    if not 0.04 < clearance < 0.15:
        raise ValueError(f"Incorrect minimum clearance between sock and ball: {clearance:.3f} cm")
    detail = "open behind ball"
    if pinch is not None:
        gap = 2 * max(v.z for v in vertices if isclose(v.x, pinch, abs_tol=0.001))
        if not 0 < gap < d["diameter"]:
            raise ValueError("Squeezed cloth must constrict behind the ball")
        if pinch >= centre - d["diameter"] / 2:
            raise ValueError("Squeeze intersects the ball")
        detail = f"{gap:.2f} cm gap at squeeze"
    print(
        f"Centre {centre:g} cm: rise {last.z - first.z:.1f} cm, opening {cuff_height:.1f} cm, "
        f"{clearance:.2f} cm clearance, {detail}"
    )


def assemble() -> None:
    """Check all three poses and keep the representative middle configuration."""
    d = dimensions()
    length, radius = d["length"], d["diameter"] / 2
    start, middle, high = d["centres"]
    if not radius < start < middle < high < length - radius:
        raise ValueError("The three ball centres must advance inside the sock")
    slope = asin(d["rise"] / length)
    axis = Vector((cos(slope), 0, sin(slope)))
    origin = Vector((-length * axis.x / 2, 0, d["cuff_height"]))
    fabric = [
        material("Turquoise cotton", (0.023, 0.37, 0.35), (24, 11, 25), 0.04, 0.86),
        material("Dark teal ribbing", (0.015, 0.15, 0.14), (26, 13, 26), 0.036, 0.88),
        material("Ivory stripes", (0.83, 0.87, 0.71), (26, 11, 25), 0.036, 0.87),
    ]
    bpy.ops.mesh.primitive_uv_sphere_add(radius=radius, segments=48, ring_count=32)
    ball = bpy.context.object
    ball.name = "Soft foam ball inside sock"
    ball.data.materials.append(material("Orange foam", (0.95, 0.31, 0.05), (32, 32, 32), 0.03))
    for face in ball.data.polygons:
        face.use_smooth = True

    for centre, pinch in ((start, None), (high, high - radius - 1), (middle, middle - radius - 1)):
        sock = _sock(d, centre, pinch, fabric)
        sock.location = origin
        sock.rotation_euler.y = -slope
        ball.location = origin + axis * centre
        bpy.context.view_layer.update()
        _check_fit(d, sock, ball, centre, pinch, axis)
        if centre != middle:
            bpy.data.objects.remove(sock, do_unlink=True)

    table = material("Warm grey tabletop", (0.69, 0.59, 0.43), (9, 9, 11), 0.004, 0.92)
    box("Tabletop", (0, 0, -2.0), (180, 160, 2), table, 0.18)
    target = Vector((0, 0, 10.5))
    light((-30, -15, 38), target, 19500, 25)
    light((25, 16, 49), target, 14000, 28)
