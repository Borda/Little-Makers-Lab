"""Build the cardboard door and measure how stop position changes the opening.

Purpose: Give the lab author an assembled reference for the stop, hinge and passage.
Scope: Read centimetres from the shared model workflow. Verify first contact and free-edge clearance
    at each stop mark using the finished parts in the tabletop coordinate system.
Usage: Run make model door-stop or make render door-stop from the repository root.
Outputs: Save a shared Blender scene with the middle stop, taped hinge and a toy figure.
Failure: Raise an error if the cube crosses the door, falls short of it or misses the leaf's height.
Used by: The geometry stamp and the illustrated opening for the doorstop card. The scene uses a rigid
    vertical hinge axis to show the setup and check its shape.
"""

from math import atan2, cos, hypot, isclose, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _vertices(part):
    """Measure finished mesh corners in world coordinates."""
    part = part.evaluated_get(bpy.context.evaluated_depsgraph_get())
    return [part.matrix_world @ vertex.co for vertex in part.data.vertices]


def _check_fit(leaf, stop, angle, width, mark, offset):
    """Check that the leading face meets the cube at its first corner."""
    tolerance = 0.0001
    direction = Vector((cos(angle), sin(angle), 0))
    normal = Vector((-direction.y, direction.x, 0))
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
    front_edge = [point for point in leaf_points if isclose(point.dot(normal), front, abs_tol=tolerance)]
    gap = max(point.y for point in front_edge)
    if not isclose(gap, width * offset / hypot(mark, offset), abs_tol=tolerance):
        raise ValueError(f"Door misses the expected gap at mark {mark:g} cm")
    print(f"Door fit verified: mark {mark:g} cm, contact at {contact_radius:.2f} cm, gap {gap:.2f} cm")


def assemble() -> None:
    """Place the floor, three measured stop positions and the door model."""
    d = dimensions()
    length, height, thickness = d["leaf_width"], d["leaf_height"], d["leaf_thickness"]
    offset, cube = d["offset"], d["stop_size"]
    board_length, board_width, board_thickness = d["board_length"], d["board_width"], d["board_thickness"]

    card = material("Terracotta door card", (0.50, 0.15, 0.047), (17, 17, 26), 0.015)
    tape = material("Mustard tape", (0.76, 0.44, 0.06), (6, 8, 8), 0.007)
    book = material("Teal box", (0.025, 0.26, 0.29), (14, 14, 14), 0.02)
    wood = material("Blue painted wood", (0.035, 0.30, 0.65), (3, 15, 15), 0.008)
    floor = material("Ivory board", (0.82, 0.75, 0.62), (15, 15, 15), 0.01)
    pencil = material("Graphite guide marks", (0.095, 0.11, 0.12), (10, 10, 10), 0.004)
    table = material("Slate table", (0.20, 0.33, 0.42), (10, 10, 10), 0.01)
    box("Table", (0, 0, -1 - board_thickness), (160, 140, 2), table, 0.2)
    box(
        "Card floor",
        (board_length / 2 - 7, board_width / 2 - 5, -board_thickness / 2),
        (board_length, board_width, board_thickness),
        floor,
        0.04,
    )
    box("Taped box jamb", (-2.5, 2.1, 3.2), (5, 4.2, 6.4), book, 0.075)
    box("Closed door line", (6, 0, 0.004), (12, 0.045, 0.008), pencil, 0)
    box("Cross axis at hinge", (0, 2, 0.004), (0.045, 4, 0.008), pencil, 0)
    box("Stop track", (6, offset, 0.004), (12, 0.045, 0.008), pencil, 0)
    for mark in d["marks"]:
        box("Stop mark", (mark, offset, 0.004), (0.05, 0.55, 0.008), pencil, 0)
        angle = atan2(offset, mark)
        leaf = box("Card door", (0, 0, 0), (length, thickness, height), card, 0)
        leaf.location = (
            length / 2 * cos(angle) + thickness / 2 * sin(angle),
            length / 2 * sin(angle) - thickness / 2 * cos(angle),
            height / 2 + 0.07,
        )
        leaf.rotation_euler.z = angle
        stop = box("Stop cube", (mark - cube / 2, offset + cube / 2, cube / 2), (cube, cube, cube), wood, 0)
        bpy.context.view_layer.update()
        _check_fit(leaf, stop, angle, length, mark, offset)
        if mark != d["marks"][1]:
            bpy.data.objects.remove(leaf, do_unlink=True)
            bpy.data.objects.remove(stop, do_unlink=True)
        else:
            strip = box("Tape on door", (0.28 * cos(angle), 0.28 * sin(angle), 3.3), (0.56, 0.025, 5.7), tape, 0)
            strip.rotation_euler.z = angle

    box("Tape on box", (-0.25, -0.02, 3.3), (0.50, 0.04, 5.7), tape, 0)
    # A toy-sized stand-in shows the widest part against the measured gap.
    x, y = 15, 2.2
    box("Figure base", (x, y, 0.19), (1.3, d["figure_width"], 0.38), wood, 0.16)
    box("Toy figure", (x, y, 1.6), (0.8, 1.9, 2.5), tape, 0.29)
    box("Toy head", (x, y, 3.35), (1.4, 1.4, 1.4), tape, 0.55)
    light((-20, -14, 31), (5, 4, 0), 14500, 25)
    light((17, 16, 29), (5, 4, 0), 6400, 21)
