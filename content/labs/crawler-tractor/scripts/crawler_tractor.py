"""Model paper tracks on a four-wheel cardboard tractor.

Purpose: Check the assembled track fit and visible reading zone.
Scope: Model static, ideal belt geometry, the flag and the ruler in centimetres.
Usage: Run make model crawler-tractor.
Outputs: Blender scene and geometric overlap and clearance checks.
Failure: Raise if strips cannot fit, clear the body or keep the flag on a straight run and clear of the ruler.
Used by: The crawler tractor model and render workflow.
"""

from math import cos, pi, sin, tau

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
    strip_length = 2 * d["half_strip"] - d["joint"]
    overlap = strip_length - path_length
    if not (0.5 <= overlap <= 1.5 and 0 < d["tape_width"] < d["wheel_width"]):
        raise ValueError("The paper needs a tape overlap and both edges must fit on the caps")
    body_length, width, body_height = d["chassis"]
    track = d["track"]
    if not width < d["sleeve_length"] < track - d["wheel_width"] < d["axle_length"]:
        raise ValueError("The tracks and wheels must clear both axle sleeves and the chassis")
    if not 0 < d["sample_travel"] < span / 2:
        raise ValueError("The flag must stay on the straight section during the reading")
    flag_tip = track / 2 - d["tape_width"] / 2 + d["flag_length"]
    axle_tip = d["axle_length"] / 2 + d["tip_cover"]
    if not track / 2 + d["wheel_width"] / 2 < axle_tip < flag_tip < d["ruler_edge"]:
        raise ValueError("The axle end and the flag must point at the ruler without touching it")
    print(
        f"Paper track neutral length {path_length:.2f} cm, overlap {overlap:.2f} cm, cap width {d['wheel_width']:.2f} cm, "
        f"flag to ruler {d['ruler_edge'] - flag_tip:.2f} cm"
    )

    kraft = material("Kraft cardboard", (0.50, 0.30, 0.13), (6, 14, 14), 0.014)
    blue = material("Blue plastic caps", (0.036, 0.28, 0.63), (9, 9, 22), 0.009)
    paper = material("Yellow paper", (0.96, 0.60, 0.07), (12, 12, 12), 0.003)
    green = material("Green paper", (0.09, 0.45, 0.22), (12, 12, 12), 0.003)
    glass = material("Pale blue paper", (0.52, 0.77, 0.88), (12, 12, 12), 0.003)
    white = material("White paper", (0.88, 0.91, 0.94), (12, 12, 12), 0.003)
    red = material("Red paper", (0.82, 0.09, 0.05), (12, 12, 12), 0.003)
    ink = material("Dark ink", (0.08, 0.17, 0.21), (12, 12, 12), 0.003)
    wood = material("Bamboo", (0.65, 0.43, 0.22), (21, 1, 21), 0.005)
    straw = material("White paper straw", (0.86, 0.90, 0.92), (9, 9, 9), 0.006)
    wheel_height = radius + d["paper_thickness"]
    deck_bottom = wheel_height + d["sleeve_radius"]
    body_top = deck_bottom + body_height
    box("Box body", (0, 0, deck_bottom + body_height / 2), (body_length, width, body_height), kraft, 0.03)
    cab_length, cab_width, cab_height = d["cab"]
    box("Folded card cab", (-2.5, 0, body_top + cab_height / 2), (cab_length, cab_width, cab_height), green, 0.02)
    for x in (-3.43, -1.57):
        for side in (-1, 1):
            box("Side window", (x, side * cab_width / 2, body_top + 1.1), (1.35, 0.03, 1), glass, 0)
    box("Front window", (-2.5 + cab_length / 2, 0, body_top + 1.1), (0.03, 4.2, 1), glass, 0)
    for x in (-span / 2, span / 2):
        for name, material_, r, length in [
            ("Bamboo axle", wood, d["axle_radius"], d["axle_length"]),
            ("Straw bearing", straw, d["sleeve_radius"], d["sleeve_length"]),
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
            face = y + side * (d["wheel_width"] / 2 + 0.01)
            decor = [("Wheel face", x, wheel_height, d["face_radius"], white, 0.02)]
            decor += [
                ("Printed dot", x + 1.08 * cos(a), wheel_height + 1.08 * sin(a), 0.3, blue, 0.05)
                for a in (tau * (i + 0.5) / 6 for i in range(6))
            ]
            for name, dot_x, dot_z, size, finish, thick in decor:
                dot = flat_disc(name, (dot_x, face, dot_z), size, thick, finish)
                dot.rotation_euler.x = pi / 2
            tip = flat_disc("Tape on the axle end", (x, side * (axle_tip - 0.3), wheel_height), 0.26, 0.6, paper)
            tip.rotation_euler.x = pi / 2
    for y in (-track / 2, track / 2):
        paper_track = _track(d, y, paper)
        check_length("Track lower contact", mesh_extent(paper_track, 2)[0], 0)
    half, inner, top = d["flag_width"] / 2, flag_tip - d["flag_length"], 2 * wheel_height + 0.01
    outline = [(-half, -inner), (-half, 0.6 - flag_tip), (0, -flag_tip), (half, 0.6 - flag_tip), (half, -inner)]
    flag_points = [(x, y, z) for z in (top, top + 0.03) for x, y in outline]
    sides = [(i, (i + 1) % 5, 5 + (i + 1) % 5, 5 + i) for i in range(5)]
    mesh_object("Red flag", flag_points, [(4, 3, 2, 1, 0), (5, 6, 7, 8, 9), *sides], red)
    floor = material("Grey floor", (0.62, 0.68, 0.74), (8, 8, 12), 0.008)
    box("Floor", (0, 0, -1), (100, 84, 2), floor, 0.08)
    edge = -d["ruler_edge"]
    box("Wooden ruler", (2, edge - 1.2, 0.085), (17, 2.4, 0.17), wood, 0.025)
    for i in range(17):
        x, size = i - 6, 1.2 if i % 5 == 0 else 0.7
        plan_stroke("Ruler centimetre tick", (x, edge - size), (x, edge - 0.05), 0.175, ink, width=0.07)
    for position, power in [((-20, -14, 31), 4800), ((15, 17, 26), 2400)]:
        light(position, Vector((0, 0, 3)), power, 22)
