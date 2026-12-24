"""Build the cardboard door and measure how stop position changes the opening.

Purpose: Give the lab author an assembled reference for the stop, hinge and passage.
Scope: Read centimetres from the shared model workflow. Verify first contact and the passage beside
    the post at each stop mark using the finished parts in the tabletop coordinate system.
Usage: Run make model door-stop or make render door-stop from the repository root.
Outputs: Save a shared Blender scene with the middle stop, taped hinge, post and robot.
Failure: Raise an error if the cube crosses the door, falls short of it or misses the leaf's height,
    or if the door cannot close beside the post.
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


def _check_fit(leaf, stop, post, angle, width, mark, offset):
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
    if corner.x <= width:
        raise ValueError("The post stands in the way of the closed door")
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


def assemble() -> None:
    """Place the printed floor, three measured stop positions, the door, the post and the robot."""
    d = dimensions()
    length, height, thickness = d["leaf_width"], d["leaf_height"], d["leaf_thickness"]
    offset, cube, edge = d["offset"], d["stop_size"], d["post_edge"]
    floor_x, floor_y = d["floor_size"]
    left, top = d["floor_corner"]
    deep = d["floor_thickness"]
    wide, thick, tall = d["box_size"]

    card = material("Brown card", (0.62, 0.36, 0.17), (17, 17, 26), 0.015)
    tape = material("Mustard tape", (0.86, 0.56, 0.05), (6, 8, 8), 0.007)
    carton = material("Teal card box", (0.03, 0.30, 0.27), (14, 14, 14), 0.02)
    blue = material("Blue painted wood", (0.035, 0.30, 0.65), (3, 15, 15), 0.008)
    red = material("Red painted wood", (0.72, 0.09, 0.05), (3, 15, 15), 0.008)
    paper = material("White paper", (0.86, 0.86, 0.84), (15, 15, 15), 0.004)
    robot = material("Pale blue paper", (0.35, 0.62, 0.78), (15, 15, 15), 0.004)
    ink = material("Graphite guide marks", (0.095, 0.11, 0.12), (10, 10, 10), 0.004)
    table = material("Slate table", (0.20, 0.33, 0.42), (10, 10, 10), 0.01)

    box("Table", (0, 0, -1 - deep), (160, 140, 2), table, 0.2)
    # The child sits on the opening side, so distances towards the child run along negative y.
    box("Printed floor", (left + floor_x / 2, top - floor_y / 2, -deep / 2), (floor_x, floor_y, deep), paper, 0)
    for x in (left + 0.3, left + floor_x - 0.3):
        for y in (top - 0.3, top - floor_y + 0.3):
            box("Corner tape", (x, y, 0.01), (1.8, 1.1, 0.02), tape, 0)
    box("Taped box", (-wide / 2, thick / 2, tall / 2), (wide, thick, tall), carton, 0.05)
    post = box("Red post", (edge + cube / 2, cube / 2, cube / 2), (cube, cube, cube), red, 0)
    for step in range(12):
        box("Closed door line", (step + 0.4, 0, 0.004), (0.6, 0.05, 0.008), ink, 0)
    box("Cross axis at hinge", (0, -offset / 2, 0.004), (0.05, offset, 0.008), ink, 0)
    box("Stop track", (6.3, -offset, 0.004), (12.6, 0.05, 0.008), ink, 0)
    passages = []
    for mark in d["marks"]:
        box("Stop dot", (mark, -offset, 0.006), (0.35, 0.35, 0.012), red, 0)
        for x in (mark - cube, mark):
            box("Stop outline", (x, -offset - cube / 2, 0.004), (0.05, cube, 0.008), ink, 0)
        box("Stop outline", (mark - cube / 2, -offset - cube, 0.004), (cube, 0.05, 0.008), ink, 0)
        angle = -atan2(offset, mark)
        leaf = box("Card door", (0, 0, 0), (length, thickness, height), card, 0)
        leaf.location = (
            length / 2 * cos(angle) - thickness / 2 * sin(angle),
            length / 2 * sin(angle) + thickness / 2 * cos(angle),
            height / 2 + 0.04,
        )
        leaf.rotation_euler.z = angle
        stop = box("Stop cube", (mark - cube / 2, -offset - cube / 2, cube / 2), (cube, cube, cube), blue, 0)
        bpy.context.view_layer.update()
        passages.append(_check_fit(leaf, stop, post, angle, length, mark, offset))
        if mark != d["marks"][1]:
            bpy.data.objects.remove(leaf, do_unlink=True)
            bpy.data.objects.remove(stop, do_unlink=True)
        else:
            strip = box("Tape on door", (0.55 * cos(angle), 0.55 * sin(angle) - 0.02, 3.6), (1.1, 0.03, 5.6), tape, 0)
            strip.rotation_euler.z = angle
    if not passages[0] > passages[1] > d["figure_width"] > passages[2]:
        raise ValueError("The robot must fit through the first two passages and not the third")

    box("Tape on box", (-0.55, -0.015, 3.6), (1.1, 0.03, 5.6), tape, 0)
    _robot((17.6, -2.8, 0), atan2(5.37, 1.47), robot, tape, ink)
    light((-20, -14, 31), (5, -4, 0), 14500, 25)
    light((17, -16, 29), (5, -4, 0), 6400, 21)
