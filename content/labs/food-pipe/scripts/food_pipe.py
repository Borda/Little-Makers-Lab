"""Build the sock ramp for the oesophagus card.

Purpose: Show a taut sock that leads from the table up to a stack of books with a ball hidden inside.
Scope: Read the model dimensions in centimetres from the lab geometry input. The poses are illustrative fits for the
    start and for the ball after squeezes. The meshes represent static shapes and omit friction, elasticity and
    biological tissue mechanics.
Usage: Run make model food-pipe or make lab food-pipe from the repository root.
Outputs: Save the start position of the sock, ball, sticker and books in the shared Blender scene for rendering.
Failure: Raise an error when the assembled geometry disagrees with the dimensions, the ball meets the sock, table or
    stack, or two fingers do not fit behind the ball.
Used by: The local Blender preparation and opening-illustration workflow for this lab.
"""

from itertools import pairwise
from math import asin, cos, isclose, pi, sin, sqrt

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from studio import box, dimensions, light, material

HELD = 0.15  # half the inner height of the sock under a book
SIDES = 48
STATIONS = 280
FINGERS = 3.0  # room that two fingers of a child need


def _route(d, s):
    """Give the centre line and its upward normal at a distance from the cuff edge."""
    cuff, top = d["cuff_held"], d["length"] - d["toe_held"]
    slope = asin(d["rise"] / (top - cuff))
    base = HELD + d["fabric_thickness"]
    along = min(max(s, cuff), top) - cuff
    point = Vector((min(s, cuff) + along * cos(slope) + max(0, s - top), 0, base + along * sin(slope)))
    bend = min(max((s - cuff) / 0.8, 0), 1) * min(max((top - s) / 0.8, 0), 1)
    return point, Vector((-sin(slope * bend), 0, cos(slope * bend)))


def _profile(d, s, centre, pinch):
    """Return half the width and half the height of the inner sock."""
    top = d["length"] - d["toe_held"]
    room = min(max(0, s - d["cuff_held"]), max(0, top - s))
    height = min(1.45, HELD + 0.45 * room)
    width = 3.4 - 1.0 * min(1, room / 3)
    if pinch is not None:
        squeeze = max(0, 1 - abs(s - pinch) / 1.4)
        width -= (width - 0.9) * squeeze
        height -= max(0, height - 0.4) * squeeze
    if s > d["length"] - 2.5:
        width *= sqrt(max(0.02, 1 - ((s - d["length"] + 2.5) / 2.5) ** 2))
    ball = sqrt(max(0, (d["diameter"] / 2 + 0.08) ** 2 - (s - centre) ** 2))
    return max(width, ball), max(height, ball)


def _sock(d, centre, pinch, fabric):
    """Shape the inner mesh of the sock along its route and give the cloth thickness."""
    vertices = []
    for i in range(STATIONS + 1):
        s = i * d["length"] / STATIONS
        point, normal = _route(d, s)
        width, height = _profile(d, s, centre, pinch)
        for j in range(SIDES):
            angle = 2 * pi * j / SIDES
            lift = height * sin(angle)
            if 21 < s < 25.5 and lift > 0:
                lift += 0.7 * sin((s - 21) / 4.5 * pi) * sin(angle)
            vertices.append(point + normal * lift + Vector((0, width * cos(angle), 0)))
    faces = []
    for i in range(STATIONS):
        for j in range(SIDES):
            current, following = i * SIDES + j, i * SIDES + (j + 1) % SIDES
            faces.append((current, following, following + SIDES, current + SIDES))
    faces.append(tuple(range(STATIONS * SIDES, (STATIONS + 1) * SIDES)))
    mesh = bpy.data.meshes.new("Sock knit")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    sock = bpy.data.objects.new("Stretchy sock", mesh)
    bpy.context.collection.objects.link(sock)
    for yarn in fabric:
        mesh.materials.append(yarn)
    for index, face in enumerate(mesh.polygons):
        face.use_smooth = len(face.vertices) == 4
        s = (index // SIDES + 0.5) * d["length"] / STATIONS
        upper = index % SIDES < SIDES // 2
        if s < 3.6 or s > d["length"] - 3 or (21 < s < 25.5 and upper):
            face.material_index = 1
        elif 4 < s < 4.7:
            face.material_index = 2
    layer = sock.modifiers.new("Knit thickness", "SOLIDIFY")
    layer.thickness = d["fabric_thickness"]
    layer.offset = 1
    return sock


def _check_fit(d, sock, centre, pinch):
    """Measure the sock, the ball and the room around it in one pose."""
    vertices = [vertex.co for vertex in sock.data.vertices]
    rings = [vertices[i * SIDES : (i + 1) * SIDES] for i in range(STATIONS + 1)]
    middles = [(ring[0] + ring[SIDES // 2]) / 2 for ring in rings]
    length = sum((b - a).length for a, b in pairwise(middles))
    rise = middles[-1].z - middles[0].z
    if not isclose(length, d["length"], abs_tol=0.05) or not isclose(rise, d["rise"], abs_tol=0.001):
        raise ValueError(f"Sock length {length:.2f} cm or rise {rise:.2f} cm disagrees with the setup")
    radius = d["diameter"] / 2
    ball = _route(d, centre)[0]
    wall = BVHTree.FromPolygons(vertices, [tuple(face.vertices) for face in sock.data.polygons])
    clearance = wall.find_nearest(ball)[3] - radius
    if not 0.04 < clearance < 0.15:
        raise ValueError(f"Incorrect clearance between sock and ball: {clearance:.3f} cm")
    table_gap = ball.z - radius - 0.18
    stack_gap = _route(d, d["length"] - d["toe_held"])[0].x - ball.x - radius
    fingers = centre - radius - d["cuff_held"]
    if table_gap < 0 or stack_gap < 0 or fingers < FINGERS:
        raise ValueError("The ball needs room above the table, before the stack and behind it for two fingers")
    detail = "no squeeze"
    if pinch is not None:
        gap = 2 * min(_profile(d, pinch, centre, pinch))
        if not 0 < gap < d["diameter"] or pinch >= centre - radius:
            raise ValueError("The squeeze must narrow the sock behind the ball")
        detail = f"{gap:.2f} cm gap at squeeze"
    print(
        f"Centre {centre:g} cm: sock {length:.2f} cm, rise {rise:.1f} cm, {clearance:.2f} cm around the ball, "
        f"{table_gap:.2f} cm above the table, {stack_gap:.2f} cm to the stack, {fingers:.1f} cm for fingers, {detail}"
    )


def _book(name, corner, size, color, tilt=0.0):
    """Lay a closed book with a coloured cover and visible pages, its spine at the back."""
    x, z = corner
    length, depth, height = size
    cover = material(f"{name} cardboard", color, (9, 9, 9), 0.004, 0.7)
    pages = material("Cream paper", (0.86, 0.82, 0.71), (2, 2, 60), 0.01, 0.9)
    middle = x + length / 2
    parts = [
        box(f"{name} lower cover", (middle, 0, z + 0.12), (length, depth, 0.24), cover, 0.06),
        box(f"{name} upper cover", (middle, 0, z + height - 0.12), (length, depth, 0.24), cover, 0.06),
        box(f"{name} spine", (middle, depth / 2 - 0.12, z + height / 2), (length, 0.24, height), cover, 0.06),
        box(f"{name} pages", (middle, 0, z + height / 2), (length - 0.6, depth - 0.7, height - 0.46), pages, 0.02),
    ]
    for part in parts:
        part.location.z += tilt * length / 2
        part.rotation_euler.y = -tilt


def _pile(d):
    """Stack five books, weigh down the toe and the cuff, and return the middle of the whole scene."""
    red, blue, yellow, green = (0.72, 0.16, 0.07), (0.1, 0.33, 0.62), (0.88, 0.55, 0.07), (0.16, 0.45, 0.22)
    thickness = d["book_thickness"]
    if not isclose(5 * thickness, d["rise"]):
        raise ValueError("Five books must reach the height of the toe")
    edge = _route(d, d["length"] - d["toe_held"])[0].x + 0.3
    for level, color in enumerate((red, blue, yellow, green, red)):
        _book(f"Stack {level + 1}", (edge + 0.4 * (level % 2), level * thickness), (12, 17, thickness), color)
    layer = 2 * (HELD + d["fabric_thickness"])
    _book("Toe weight", (edge, d["rise"] + layer), (12, 17, thickness), blue)
    start = d["cuff_held"] - 0.3 - 11
    _book("Cuff weight", (start, 0.02), (11, 17, thickness), green, layer / 11)
    return (start + edge + 12.4) / 2


def assemble() -> None:
    """Check every pose and keep the start position."""
    d = dimensions()
    fabric = [
        material("Turquoise cotton", (0.023, 0.37, 0.35), (24, 11, 25), 0.04, 0.86),
        material("Dark teal cotton", (0.015, 0.15, 0.14), (26, 13, 26), 0.036, 0.88),
        material("Ivory cotton", (0.83, 0.87, 0.71), (26, 11, 25), 0.036, 0.87),
    ]
    radius = d["diameter"] / 2
    start, *later = d["centres"]
    for centre in later:
        sock = _sock(d, centre, centre - radius - 0.7, fabric)
        _check_fit(d, sock, centre, centre - radius - 0.7)
        bpy.data.objects.remove(sock, do_unlink=True)
    _check_fit(d, _sock(d, start, None, fabric), start, None)

    centre, normal = _route(d, start)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=radius, segments=48, ring_count=32, location=centre)
    ball = bpy.context.object
    ball.name = "Soft foam ball inside sock"
    ball.data.materials.append(material("Orange foam", (0.95, 0.31, 0.05), (32, 32, 32), 0.03))
    yellow = material("Yellow paper", (0.95, 0.62, 0.06), (20, 20, 20), 0.002)
    sticker = box("Start sticker", centre + normal * (radius + 0.22), (1.6, 1.6, 0.08), yellow, 0.02)
    sticker.rotation_euler.y = -asin(-normal.x)

    middle = _pile(d)
    for part in bpy.context.scene.objects:
        if part.type == "MESH":
            part.location.x -= middle
    table = material("Pale oak tabletop", (0.69, 0.59, 0.43), (9, 9, 11), 0.004, 0.92)
    box("Tabletop", (0, 0, -1.0), (180, 160, 2), table, 0.18)
    target = Vector((0, 0, 8.8))
    light((-30, -15, 38), target, 19500, 25)
    light((25, 16, 49), target, 14000, 28)
