"""Model paper tracks on a four-wheel cardboard tractor.

Purpose: Check the assembled track fit and visible reading zone.
Scope: Model static, ideal belt geometry in centimetres.
Usage: Run make model crawler-tractor.
Outputs: Blender scene and geometric overlap and clearance checks.
Failure: Raise if strips cannot fit, clear the body or keep the test mark on a straight run.
Used by: The crawler tractor model and render workflow.
"""

from math import cos, pi, sin

import bpy
from geometry import cardboard_ring, check_length, flat_disc, mesh_extent, mesh_object, plan_stroke
from mathutils import Vector
from studio import box, dimensions, light, material


def _track(d: dict, y: float, surface: bpy.types.Material) -> bpy.types.Object:
    """Close the paper around two same-sized wheels with straight upper and lower runs."""
    radius, halfbase = d["wheel_radius"], d["wheelbase"] / 2
    width, thickness = d["tape_width"], d["paper_thickness"]
    height = radius + thickness
    vertices = []
    for edge in (-1, 1):
        for layer in (radius, radius + thickness):
            for side in (-1, 1):
                for i in range(33):
                    angle = -pi / 2 + pi * i / 32
                    vertices.append(
                        (
                            side * (halfbase + layer * cos(angle)),
                            y + edge * width / 2,
                            height + side * layer * sin(angle),
                        )
                    )
    faces: list[tuple[int, int, int, int]] = []
    count = 66
    for i in range(count):
        j = (i + 1) % count
        faces.extend(
            (
                (i, j, count + j, count + i),
                (2 * count + i, 3 * count + i, 3 * count + j, 2 * count + j),
                (i, 2 * count + i, 2 * count + j, j),
                (count + i, count + j, 3 * count + j, 3 * count + i),
            )
        )
    return mesh_object("Paper track", vertices, faces, surface)


def assemble() -> None:
    """Build the tractor and check its paper strips against the two wheel pairs."""
    d = dimensions()
    radius, span = d["wheel_radius"], d["wheelbase"]
    path_length = 2 * span + 2 * pi * (radius + d["paper_thickness"] / 2)
    overlap = d["strip_length"] - path_length
    if not (0.5 <= overlap <= 1.5 and 0 < d["tape_width"] < d["wheel_width"]):
        raise ValueError("The paper needs a tape overlap and both edges must fit on the caps")
    body_length, width, body_height = d["chassis"]
    track = d["track"]
    if not width < d["sleeve_length"] < track - d["wheel_width"] < d["axle_length"]:
        raise ValueError("The tracks and wheels must clear both axle sleeves and the chassis")
    if not 0 < d["sample_travel"] < span / 2:
        raise ValueError("The tracked mark must stay on the straight section during the reading")
    print(
        f"Paper track neutral length {path_length:.2f} cm, overlap {overlap:.2f} cm, cap width {d['wheel_width']:.2f} cm"
    )

    kraft = material("Boxboard", (0.50, 0.30, 0.13), (6, 14, 14), 0.014)
    blue = material("Blue plastic caps", (0.036, 0.28, 0.63), (9, 9, 22), 0.009)
    paper = material("Ochre sheet", (0.96, 0.68, 0.13), (12, 12, 12), 0.003)
    ink = material("Track mark", (0.08, 0.17, 0.21), (12, 12, 12), 0.003)
    wood = material("Bamboo axles", (0.65, 0.43, 0.22), (21, 1, 21), 0.005)
    green = material("Green straw", (0.09, 0.43, 0.25), (9, 9, 9), 0.006)
    wheel_height = radius + d["paper_thickness"]
    deck_bottom = wheel_height + d["sleeve_radius"]
    body_top = deck_bottom + body_height
    box("Box body", (0, 0, deck_bottom + body_height / 2), (body_length, width, body_height), kraft, 0.03)
    cab_length, cab_width, cab_height = d["cab"]
    box("Folded card cab", (-2.5, 0, body_top + cab_height / 2), (cab_length, cab_width, cab_height), kraft, 0.04)
    box("Front mark", (body_length / 2 - 0.3, 0, body_top + 0.015), (0.30, 0.17, 0.03), ink, 0)
    for x in (-span / 2, span / 2):
        for name, material_, r, length in [
            ("Bamboo axle", wood, d["axle_radius"], d["axle_length"]),
            ("Straw bearing", green, d["sleeve_radius"], d["sleeve_length"]),
        ]:
            part = flat_disc(name, (x, 0, wheel_height), r, length, material_)
            part.rotation_euler.x = -pi / 2
        for side in (-1, 1):
            y = side * track / 2
            open_end = y - side * d["wheel_width"] / 2
            cap = cardboard_ring("Cap wall", (0, 0, 0), radius, 0.12, d["wheel_width"], blue)
            cap.rotation_euler.x = -side * pi / 2
            cap.location = (x, open_end, wheel_height)
            lid = flat_disc("Cap face", (x, y + side * (d["wheel_width"] / 2 - 0.09), wheel_height), radius, 0.18, blue)
            lid.rotation_euler.x = pi / 2
    for y in (-track / 2, track / 2):
        paper_track = _track(d, y, paper)
        check_length("Track lower contact", mesh_extent(paper_track, 2)[0], 0)
    box("Track mark", (0, -track / 2, 2 * wheel_height + 0.007), (0.26, d["tape_width"], 0.015), ink, 0)
    floor = material("Grey floor", (0.62, 0.68, 0.74), (8, 8, 12), 0.008)
    box("Floor", (0, 0, -1), (100, 84, 2), floor, 0.08)
    box("Wooden ruler", (0, -7, 0.085), (17, 1.4, 0.17), wood, 0.025)
    for x in range(-8, 9):
        plan_stroke("Ruler centimetre tick", (x, -7.5), (x, -6.7), 0.175, ink, width=0.07)
    for position, power in [((-20, -14, 31), 4800), ((15, 17, 26), 2400)]:
        light(position, Vector((0, 0, 3)), power, 22)
