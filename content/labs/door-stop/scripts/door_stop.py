"""Build the cereal-box house and measure how stop position changes the opening of its door.

Purpose: Give the lab author an assembled reference for the stop, the folded hinge and the passage.
Scope: Read centimetres from the shared model workflow. Verify first contact and the passage beside
    the post, the uncut wall right of the doorway, at each stop mark using the finished parts in the
    tabletop coordinate system.
Usage: Run make model door-stop or make render door-stop from the repository root.
Outputs: Save a shared Blender scene with the middle stop, the house, its door, the window and the robot.
Failure: Raise an error if the cube crosses the door, falls short of it or misses the leaf's height,
    if the door does not match its doorway, or if the robot cannot stand inside the house.
Used by: The geometry stamp and the illustrated opening for the doorstop card. The scene uses a rigid
    vertical hinge axis to show the setup and check its shape.
"""

from math import atan2, cos, hypot, isclose, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material

# Straight-cut robot outline in centimetres, the same as on the template.
ROBOT = ((0, 0.8, 3.2, 1.6), (0, 2.625, 5, 2.05), (0, 4.8, 3, 2.4), (0, 6.3, 0.6, 0.6))


def _vertices(part):
    """Measure finished mesh corners in world coordinates."""
    part = part.evaluated_get(bpy.context.evaluated_depsgraph_get())
    return [part.matrix_world @ vertex.co for vertex in part.data.vertices]


def _check_fit(leaf, stop, post, angle, mark):
    """Check that the leading face meets the cube at its first corner, then measure the passage."""
    tolerance = 0.0001
    direction = Vector((cos(angle), sin(angle), 0))
    normal = Vector((direction.y, -direction.x, 0))
    leaf_points, stop_points = _vertices(leaf), _vertices(stop)
    front = max(point.dot(normal) for point in leaf_points)
    nearest = min(stop_points, key=lambda point: point.dot(normal))
    contact_radius = nearest.dot(direction)
    if not isclose(nearest.dot(normal), front, abs_tol=tolerance) or not (
        0 < contact_radius < max(point.dot(direction) for point in leaf_points)
    ):
        raise ValueError(f"Door misses first stop corner at mark {mark:g} cm")
    if min(point.z for point in stop_points) >= max(point.z for point in leaf_points) or max(
        point.z for point in stop_points
    ) <= min(point.z for point in leaf_points):
        raise ValueError("Door and stop must overlap vertically")
    tip = max(leaf_points, key=lambda point: point.dot(direction) + point.dot(normal))
    corner = min(_vertices(post), key=lambda point: point.x + point.y)
    passage = hypot(tip.x - corner.x, tip.y - corner.y)
    print(f"Door fit verified: mark {mark:g} cm, contact at {contact_radius:.2f} cm, passage {passage:.2f} cm")
    return passage


def _robot(center: tuple, angle: float, paper, badge, ink) -> None:
    """Stand the flat robot across the passage with its printed side towards the viewer."""
    across, out = Vector((cos(angle), sin(angle), 0)), Vector((sin(angle), -cos(angle), 0))
    parts: list[tuple] = [("Robot card", x, z, w, h, 0.05, paper, 0) for x, z, w, h in ROBOT]
    parts += [("Robot badge", 0, 2.4, 2.1, 1.3, 0.01, badge, 0.04), ("Robot mouth", 0, 4.3, 0.9, 0.09, 0.01, ink, 0.04)]
    parts += [("Robot eye", x, 5.2, 0.5, 0.5, 0.01, ink, 0.04) for x in (-0.7, 0.7)]
    for name, x, z, wide, tall, thick, finish, lift in parts:
        place = Vector(center) + across * x + out * lift
        part = box(name, (0, 0, 0), (wide, thick, tall), finish, 0)
        part.location = (place.x, place.y, z)
        part.rotation_euler.z = angle


def _house(d: dict, card, paper, ink):
    """Stand the box on its open end with the L-shaped cut in the front, and return the post."""
    width, depth, height = d["house_size"]
    wall, door, top = d["leaf_thickness"], d["leaf_width"], d["leaf_height"]
    left = -d["hinge_inset"]
    right = left + width
    if right - door < 2 or not top < height:
        raise ValueError("The box is too small for the door and its post")
    if d["figure_height"] >= top or d["figure_width"] >= min(door, depth):
        raise ValueError("The robot must fit through the doorway and inside the house")
    front = wall / 2
    box("House front left of the door", (left / 2, front, top / 2), (-left, wall, top), card, 0)
    post = box("House post right of the door", ((door + right) / 2, front, top / 2), (right - door, wall, top), card, 0)
    centre = (left + right) / 2
    box("House front above the door", (centre, front, (top + height) / 2), (width, wall, height - top), card, 0)
    for x in (left + wall / 2, right - wall / 2):
        box("House side", (x, depth / 2, height / 2), (wall, depth, height), card, 0)
    box("House back", ((left + right) / 2, depth - wall / 2, height / 2), (width, wall, height), card, 0)
    box("House top", ((left + right) / 2, depth / 2, height - wall / 2), (width, depth, wall), card, 0)

    size, middle = d["window_size"], door / 2
    base = top + 3
    box("Paper window", (middle, -0.01, base + size / 2), (size, 0.02, size), paper, 0)
    for place, bar in (
        ((middle, base + size / 2), (size, 0.12)),
        ((middle, base + size / 2), (0.12, size)),
        ((middle, base + 0.06), (size, 0.12)),
        ((middle, base + size - 0.06), (size, 0.12)),
        ((middle - size / 2 + 0.06, base + size / 2), (0.12, size)),
        ((middle + size / 2 - 0.06, base + size / 2), (0.12, size)),
    ):
        box("Pencil window bar", (place[0], -0.025, place[1]), (bar[0], 0.01, bar[1]), ink, 0)
    return post


def _floor(d: dict, paper, tape, blue_ink, ink, dot) -> None:
    """Lay the printed floor with the closed-door line and the three stop fields."""
    floor_x, floor_y = d["floor_size"]
    left, top = d["floor_corner"]
    deep, offset, cube = d["floor_thickness"], d["offset"], d["stop_size"]
    # The child sits on the opening side, so distances towards the child run along negative y.
    box("Printed floor", (left + floor_x / 2, top - floor_y / 2, -deep / 2), (floor_x, floor_y, deep), paper, 0)
    for x in (left + 0.3, left + floor_x - 0.3):
        box("Corner tape", (x, top - floor_y + 0.3, 0.01), (1.8, 1.1, 0.02), tape, 0)
    for step in range(12):
        box("Closed door line", (step + 0.4, 0, 0.004), (0.6, 0.05, 0.008), ink, 0)
    box("Cross axis at hinge", (0, -offset / 2, 0.004), (0.05, offset, 0.008), ink, 0)
    box("Stop track", (6.3, -offset, 0.004), (12.6, 0.05, 0.008), ink, 0)
    for mark in d["marks"]:
        box("Stop dot", (mark, -offset, 0.006), (0.35, 0.35, 0.012), dot, 0)
        for x in (mark - cube, mark):
            box("Stop outline", (x, -offset - cube / 2, 0.004), (0.05, cube, 0.008), blue_ink, 0)
        box("Stop outline", (mark - cube / 2, -offset - cube, 0.004), (cube, 0.05, 0.008), blue_ink, 0)


def _trials(d: dict, post, card, blue) -> list:
    """Open the door to the cube at each mark, measure the passage and keep the middle pose."""
    length, height, thickness = d["leaf_width"], d["leaf_height"], d["leaf_thickness"]
    offset, cube = d["offset"], d["stop_size"]
    if not isclose(min(point.x for point in _vertices(post)), length, abs_tol=0.0001):
        raise ValueError("The door must match the doorway that it is cut from")
    passages = []
    for mark in d["marks"]:
        angle = -atan2(offset, mark)
        leaf = box("Card door", (0, 0, 0), (length, thickness, height), card, 0)
        leaf.location = (
            length / 2 * cos(angle) - thickness / 2 * sin(angle),
            length / 2 * sin(angle) + thickness / 2 * cos(angle),
            height / 2 + 0.02,
        )
        leaf.rotation_euler.z = angle
        stop = box("Stop cube", (mark - cube / 2, -offset - cube / 2, cube / 2), (cube, cube, cube), blue, 0)
        bpy.context.view_layer.update()
        passages.append(_check_fit(leaf, stop, post, angle, mark))
        if mark != d["marks"][1]:
            bpy.data.objects.remove(leaf, do_unlink=True)
            bpy.data.objects.remove(stop, do_unlink=True)
    return passages


def assemble() -> None:
    """Place the printed floor, the house, three measured stop positions and the robot."""
    d = dimensions()
    card = material("Brown card", (0.62, 0.36, 0.17), (17, 17, 26), 0.015)
    tape = material("Mustard tape", (0.86, 0.56, 0.05), (6, 8, 8), 0.007)
    blue = material("Blue painted wood", (0.035, 0.30, 0.65), (3, 15, 15), 0.008)
    red = material("Red ink", (0.72, 0.09, 0.05), (15, 15, 15), 0.004)
    paper = material("White paper", (0.86, 0.86, 0.84), (15, 15, 15), 0.004)
    robot = material("Pale blue paper", (0.35, 0.62, 0.78), (15, 15, 15), 0.004)
    ink = material("Graphite guide marks", (0.095, 0.11, 0.12), (10, 10, 10), 0.004)
    table = material("Slate table", (0.20, 0.33, 0.42), (10, 10, 10), 0.01)

    box("Table", (0, 0, -1 - d["floor_thickness"]), (160, 140, 2), table, 0.2)
    _floor(d, paper, tape, blue, ink, red)
    post = _house(d, card, paper, ink)
    right, depth = d["house_size"][0] - d["hinge_inset"], d["house_size"][1]
    for x, side in ((-d["hinge_inset"], -1), (right, 1)):
        box("Tape on house side", (x + side * 0.015, depth / 2, 0.75), (0.03, 2.4, 1.5), tape, 0)
        box("Tape on floor", (x + side * 0.75, depth / 2, 0.015), (1.5, 2.4, 0.03), tape, 0)
    passages = _trials(d, post, card, blue)
    if not passages[0] > passages[1] > d["figure_width"] > passages[2]:
        raise ValueError("The robot must fit through the first two passages and not the third")
    _robot((17.4, -3.6, 0), atan2(5.37, 1.27), robot, tape, ink)
    light((-20, -14, 31), (5, -4, 0), 14500, 25)
    light((17, -16, 29), (5, -4, 0), 6400, 21)
