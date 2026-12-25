"""Model paper tracks on a four-wheel cardboard tractor.

Purpose: Check the assembled track fit and visible reading zone.
Scope: Model static, ideal belt geometry, the axles through the box, the flag and the ruler in centimetres.
Usage: Run make model crawler-tractor.
Outputs: Blender scene and geometric overlap and clearance checks.
Failure: Raise if strips cannot fit, the wheels can rub the box or the flag leaves the straight run or meets the ruler.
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


def _dress(d: dict, base: float, body_top: float) -> None:
    """Add the printed sides, the grille, the taped cab and the straw exhaust."""
    green = material("Green paper", (0.09, 0.45, 0.22), (12, 12, 12), 0.003)
    dark = material("Dark green paper", (0.03, 0.22, 0.11), (12, 12, 12), 0.003)
    glass = material("Pale blue paper", (0.52, 0.77, 0.88), (12, 12, 12), 0.003)
    lamp = material("Yellow print", (0.96, 0.60, 0.07), (12, 12, 12), 0.003)
    tape = material("Pale tape", (0.93, 0.80, 0.42), (12, 12, 12), 0.003)
    straw = material("White paper straw", (0.86, 0.90, 0.92), (9, 9, 9), 0.006)
    ink = material("Dark ink", (0.08, 0.17, 0.21), (12, 12, 12), 0.003)
    length, width = d["chassis"][:2]
    front = length / 2
    long, tall = d["side_panel"]
    for side in (-1, 1):
        y = side * width / 2
        box("Printed side", (front - long / 2, y, base + tall / 2), (long, 0.04, tall), green, 0)
        box("Front end mark", (front - 0.25, y, base + tall / 2), (0.5, 0.05, tall), lamp, 0)
        for i in range(5):
            box("Printed vent", (0.6 * (i - 2), y, base + 1.6), (0.12, 0.05, 1.2), dark, 0)
    wide, high = d["grille"]
    box("Printed grille", (front, 0, base + 0.1 + high / 2), (0.04, wide, high), dark, 0)
    for i in range(5):
        box("Grille bar", (front, 0.55 * (i - 2), base + 1.5), (0.05, 0.13, 1.8), ink, 0)
    for side in (-1, 1):
        box("Printed lamp", (front, side * 1.8, base + 1.5), (0.05, 0.8, 0.8), lamp, 0)
    x = d["cab_centre"]
    cab_length, cab_width, cab_height = d["cab"]
    box("Folded card cab", (x, 0, body_top + cab_height / 2), (cab_length, cab_width, cab_height), green, 0.02)
    for side in (-1, 1):
        for place in (x - 0.95, x + 0.95):
            box("Side window", (place, side * cab_width / 2, body_top + 1.2), (1.4, 0.03, 1), glass, 0)
        box("Cab tape", (x, side * cab_width / 2, body_top + 0.22), (3.2, 0.05, 0.44), tape, 0)
        box("Cab tape", (x, side * (cab_width / 2 + 0.3), body_top + 0.015), (3.2, 0.6, 0.03), tape, 0)
    box("Front window", (x + cab_length / 2, 0, body_top + 1.2), (0.03, 3.8, 1), glass, 0)
    x, size = front - d["exhaust_from_front"], d["exhaust_length"]
    cardboard_ring("Straw exhaust", (x, 0, base), d["sleeve_radius"], 0.03, size, straw)
    if base + size <= body_top + cab_height:
        raise ValueError("The exhaust must stand above the cab")


def _check_loop(d: dict) -> None:
    """Check the strip length, the reading zone and the travel."""
    radius, span, track = d["wheel_radius"], d["wheelbase"], d["track"]
    path_length = 2 * span + 2 * pi * (radius + d["paper_thickness"] / 2)
    overlap = 2 * d["half_strip"] - d["joint"] - path_length
    if not (0.5 <= overlap <= 1.5 and 0 < d["tape_width"] < d["wheel_width"]):
        raise ValueError("The paper needs a tape overlap and both edges must fit on the caps")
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


def _check_mount(d: dict) -> None:
    """Check the card in the caps, the straw through the box and the room under it."""
    width, height = d["chassis"][1:]
    opening = 2 * (d["wheel_radius"] - d["cap_wall"])
    diagonal = d["hub_square"] * 2**0.5
    if not opening - 0.2 <= diagonal <= opening:
        raise ValueError("The corners of the card square must just reach the wall of the cap")
    hub = d["hub_layers"] * d["card_thickness"]
    if hub > d["wheel_width"] - d["cap_face"]:
        raise ValueError("The card must fit inside the cap")
    between_hubs = d["track"] + d["wheel_width"] - 2 * (d["cap_face"] + hub)
    play = between_hubs - d["sleeve_length"]
    rim_gap = (d["track"] - d["wheel_width"] - width) / 2 - d["paper_thickness"]
    if not 0.1 <= play < rim_gap:
        raise ValueError("The straw must stop the wheels before a cap rubs the box")
    if d["sleeve_length"] - between_hubs / 2 <= width / 2:
        raise ValueError("The straw must reach through both walls wherever it slides")
    below = d["axle_above_base"] - d["sleeve_radius"]
    clearance = d["wheel_radius"] + d["paper_thickness"] - d["axle_above_base"]
    if below < 0.5 or height - d["axle_above_base"] - d["sleeve_radius"] < 0.5 or clearance < 0.8:
        raise ValueError("The box needs card round the holes and room above the floor")
    side_length, side_height = d["side_panel"]
    if side_length > d["chassis"][0] or side_height > height:
        raise ValueError("The printed sides must fit on the box")
    print(
        f"Card diagonal {diagonal:.2f} cm in a {opening:.2f} cm cap, axle play {play:.2f} cm, cap to box {rim_gap:.2f} cm, "
        f"card under the straw {below:.2f} cm, box above the floor {clearance:.2f} cm"
    )


def assemble() -> None:
    """Build the tractor and check its paper strips against the two wheel pairs."""
    d = dimensions()
    _check_loop(d)
    _check_mount(d)
    radius, span, track = d["wheel_radius"], d["wheelbase"], d["track"]
    body_length, width, body_height = d["chassis"]
    flag_tip = track / 2 - d["tape_width"] / 2 + d["flag_length"]
    axle_tip = d["axle_length"] / 2 + d["tip_cover"]

    kraft = material("Kraft cardboard", (0.50, 0.30, 0.13), (6, 14, 14), 0.014)
    blue = material("Blue plastic caps", (0.036, 0.28, 0.63), (9, 9, 22), 0.009)
    paper = material("Yellow paper", (0.96, 0.60, 0.07), (12, 12, 12), 0.003)
    white = material("White paper", (0.88, 0.91, 0.94), (12, 12, 12), 0.003)
    red = material("Red paper", (0.82, 0.09, 0.05), (12, 12, 12), 0.003)
    ink = material("Dark ink", (0.08, 0.17, 0.21), (12, 12, 12), 0.003)
    wood = material("Bamboo", (0.65, 0.43, 0.22), (21, 1, 21), 0.005)
    straw = material("White paper straw", (0.86, 0.90, 0.92), (9, 9, 9), 0.006)
    wheel_height = radius + d["paper_thickness"]
    base = wheel_height - d["axle_above_base"]
    body_top = base + body_height
    box("Box body", (0, 0, base + body_height / 2), (body_length, width, body_height), kraft, 0.03)
    _dress(d, base, body_top)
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
            cap = cardboard_ring("Cap wall", (0, 0, 0), radius, d["cap_wall"], d["wheel_width"], blue)
            cap.rotation_euler.x = -side * pi / 2
            cap.location = (x, open_end, wheel_height)
            lid = flat_disc(
                "Cap face",
                (x, y + side * (d["wheel_width"] / 2 - d["cap_face"] / 2), wheel_height),
                radius,
                d["cap_face"],
                blue,
            )
            lid.rotation_euler.x = pi / 2
            depth = d["hub_layers"] * d["card_thickness"]
            hub_y = y + side * (d["wheel_width"] / 2 - d["cap_face"] - depth / 2)
            box("Card in the cap", (x, hub_y, wheel_height), (d["hub_square"], depth, d["hub_square"]), kraft, 0)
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
