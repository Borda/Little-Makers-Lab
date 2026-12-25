"""Model a cardboard arm on a firm board with a separate cord pulling towards each side.

Purpose: Check the card stack at the split pin and the cord lengths at the middle and both outer dots.
Scope: The shoulder and upper arm are glued to the board and the forearm with its hand rotates freely above them. The
    prop uses centimetres from dimensions.yaml. Cords represent tension-only lines, and the measurements ignore stretch,
    friction and tape peel.
Usage: Run make model muscle-pair-arm or make render muscle-pair-arm from the repository root.
Outputs: Draw the middle position on a dry tabletop and print available free cord, bore clearance, the length of pin leg
    left to spread and the cord lengths needed to turn the arrow to the two outer dots.
Failure: Raise ValueError if the pin does not fit, a part or mark leaves the board, the lines rub on the glued arm, or
    the two cords do not oppose.
Used by: The shared Blender studio for lab, chapter and book image assets.
"""

import sys
from itertools import pairwise
from math import atan2, cos, degrees, sin
from pathlib import Path

import bpy
from geometry import check_length, mesh_extent, mesh_object, plan_stroke, smooth_cylinder
from mathutils import Vector
from studio import box, dimensions, light, material

# Blender runs this file by path, so its folder is not searched for modules.
sys.path.insert(0, str(Path(__file__).parent))
from arm_outline import creases, forearm, seams, upper_arm


def sheet(name: str, outline: list, low: float, thickness: float, surface) -> bpy.types.Object:
    """Extrude a flat outline into a piece of card."""
    count = len(outline)
    corners = [(x, y, z) for z in (low, low + thickness) for x, y in outline]
    walls = [(i, (i + 1) % count, count + (i + 1) % count, count + i) for i in range(count)]
    return mesh_object(name, corners, [tuple(reversed(range(count))), tuple(range(count, 2 * count)), *walls], surface)


def draw_lines(rows: list, height: float, ink) -> None:
    """Draw printed lines on the face of a piece."""
    for row in rows:
        for start, end in pairwise(row):
            plan_stroke("Printed line", start, end, height, ink, 0.07)


def check_build(d: dict) -> float:
    """Raise if the pin, a mark or a piece does not fit and return the length of pin leg left to open."""
    length, width, base = d["board"]
    _, sheet_width, paper = d["marks_sheet"]
    fixed = upper_arm(d)
    if (
        min(d["hole_radius"] - d["pin_radius"], d["fingertip"] - d["attachment"], d["anchor_y"] - d["elbow_radius"])
        <= 0
    ):
        raise ValueError("Check pin, string attachment and side-mark clearances")
    spread = d["pin_leg"] - base - paper - 2 * (d["card_thickness"] + paper)
    if spread < 0.5:
        raise ValueError("The split-pin legs are too short to open under the board")
    if min(x for x, _ in fixed) < d["board_right"] - length + 1 or min(y for _, y in fixed) < 1 - width / 2:
        raise ValueError("The shoulder leaves the board")
    if d["dot_x"] + 0.3 > d["board_right"] or d["anchor_y"] + 0.3 > sheet_width / 2 or sheet_width > width:
        raise ValueError("A mark leaves the sheet or the board")
    if d["dot_x"] <= d["fingertip"]:
        raise ValueError("The finger covers the middle dot")
    return spread


def check_cord(d: dict, side: int, mark: str, attachment: Vector, anchor: Vector) -> None:
    """Compare the straight cord at the middle and both outer dots and print its lengths."""
    pos, angle = d["attachment"], atan2(d["test_sideways"], d["dot_x"])
    neutral = (attachment - anchor).length
    lengths = []
    for turn in (side * angle, -side * angle):
        place = Vector((pos * cos(turn), pos * sin(turn), attachment.z))
        lengths.append((place - anchor).length)
        # The run must stay clear of the round end of the glued arm in every position.
        if min(place.lerp(anchor, i / 200).to_2d().length for i in range(201)) <= d["elbow_radius"]:
            raise ValueError(f"Cord {mark} crosses the glued arm")
    if not lengths[0] < neutral < lengths[1] < d["cord"]:
        raise ValueError(f"Cord {mark} does not oppose movement across both dots")
    print(
        f"{mark}: toward {lengths[0]:.2f} cm, straight {neutral:.2f} cm, away {lengths[1]:.2f} cm; "
        f"{d['cord'] - neutral:.2f} cm free"
    )


def lay_cord(d: dict, side: int, attachment: Vector, low: float, surface) -> None:
    """Show a string loose: a slack bow over its cross, then the free end waving across the board."""
    pos = d["attachment"]
    tail = (
        (((0, 6), (-2.5, 7.6), (-5, 6.5)), ((-5, 6.5), (-7.2, 5.4), (-9, 7)))
        if side > 0
        else (((0, 6), (-2.2, 8.2), (-4.4, 7)), ((-4.4, 7), (-6, 6.1), (-7.6, 7.3)))
    )
    route = [attachment]
    for start, control, end in (((pos, 0), (0.95 * pos, 4.3), (0, 6)), *tail):
        for i in range(1, 11):
            t = i / 10
            x, y = (
                (1 - t) ** 2 * p + 2 * t * (1 - t) * q + t**2 * r for p, q, r in zip(start, control, end, strict=True)
            )
            route.append(Vector((x, side * y, attachment.z if y < 1.8 else low)))
    if sum((v - u).length for u, v in pairwise(route)) > d["cord"]:
        raise ValueError(f"The drawn cord is longer than its {d['cord']} cm")
    for start, end in pairwise(route):
        cord = smooth_cylinder("String", (start + end) / 2, 0.09, (end - start).length + 0.05, surface, sides=16)
        cord.rotation_euler = (end - start).to_track_quat("Z", "Y").to_euler()


def letter(name: str, place: tuple[float, float, float], size: float, surface: bpy.types.Material) -> None:
    """Write one letter flat on the sheet around the given place."""
    bpy.ops.object.text_add(location=place)
    sign = bpy.context.object
    sign.data.body = name
    sign.data.align_x = "CENTER"
    sign.data.align_y = "CENTER"
    sign.data.size = size
    sign.data.offset = 0.03 * size
    sign.data.materials.append(surface)


def assemble() -> None:
    """Model the board with both pieces and compare straight-line cord runs at the three positions."""
    d = dimensions()
    spread = check_build(d)
    length, width, base = d["board"]
    sheet_length, sheet_width, paper = d["marks_sheet"]
    # Each piece is the printed paper glued on thin card.
    thickness = d["card_thickness"] + paper
    right, left = d["board_right"], d["board_right"] - length
    target = d["test_sideways"]
    fixed, moving = upper_arm(d), forearm(d)

    table = material("Pale tabletop", (0.80, 0.86, 0.89), (4, 17, 4), 0.02)
    brown = material("Box cardboard", (0.55, 0.33, 0.16), (140, 180, 90), 0.06)
    white = material("Paper", (0.97, 0.96, 0.92), (210, 220, 100), 0.03)
    cream = material("Printed paper on card", (1.0, 0.80, 0.56), (120, 120, 120), 0.02)
    green = material("Green coloured paper", (0.16, 0.48, 0.28), (140, 180, 90), 0.06)
    brass = material("Brass pin", (0.80, 0.55, 0.17), (160, 160, 100), 0.04)
    tape = material("Tape", (0.96, 0.73, 0.26), (160, 160, 100), 0.03)
    ink = material("Pencil line", (0.04, 0.09, 0.14), (160, 160, 100), 0.02)
    blue = material("Cord A", (0.03, 0.12, 0.45), (160, 160, 100), 0.04)
    plum = material("Cord B", (0.45, 0.05, 0.06), (160, 160, 100), 0.04)
    box("Table", (0, 0, -0.5), (80, 60, 1), table, 0.04)
    # The flat, taped legs are not drawn, so the board rests level.
    board = box("Board", ((left + right) / 2, 0, base / 2), (length, width, base), brown, 0.04)
    top = base + paper
    face = top + 2 * thickness
    box("Sheet with marks", (right - sheet_length / 2, 0, base + 0.01), (sheet_length, sheet_width, 0.02), white, 0)
    lower = sheet("Shoulder and upper arm", fixed, top, thickness, green)
    upper = sheet("Forearm and hand", moving, top + thickness, thickness, cream)
    for part, expected in (
        (board, length),
        (lower, d["torso_edge"] + d["elbow_radius"]),
        (upper, d["fingertip"] + d["elbow_radius"]),
    ):
        low, high = mesh_extent(part, 0)
        check_length(part.name, high - low, expected)
    draw_lines([[*fixed, fixed[0]], *seams()], top + thickness + 0.004, ink)
    draw_lines([[*moving, moving[0]], *creases()], face + 0.004, ink)
    smooth_cylinder("Split-pin head", (0, 0, face + 0.06), 0.35, 0.12, brass, sides=32)
    attachment = Vector((d["attachment"], 0, face + 0.05))
    box("Shared cord attachment tape", (attachment.x, 0, attachment.z + 0.05), (0.9, 1.6, 0.02), tape, 0)
    for side, mark, colour in ((1, "A", blue), (-1, "B", plum)):
        anchor = Vector((d["anchor_x"], side * d["anchor_y"], top + 0.05))
        check_cord(d, side, mark, attachment, anchor)
        lay_cord(d, side, attachment, top + 0.06, colour)
        plan_stroke(f"Mark {mark}", (anchor.x - 0.4, anchor.y), (anchor.x + 0.4, anchor.y), top + 0.02, ink)
        plan_stroke(f"Mark {mark}", (anchor.x, anchor.y - 0.35), (anchor.x, anchor.y + 0.35), top + 0.02, ink)
        letter(mark, (4.6, side * 5.3, top + 0.02), 2.2, ink)
    for y in (-target, 0, target):
        smooth_cylinder("Dot on the sheet", (d["dot_x"], y, top + 0.02), 0.2, 0.012, ink, sides=32)
    tip = (d["fingertip"] - 0.3, 0)
    for start in ((7.4, 0), (tip[0] - 0.5, 0.32), (tip[0] - 0.5, -0.32)):
        plan_stroke("Arrow on the finger", start, tip, face + 0.006, ink, 0.12)
    angle = atan2(target, d["dot_x"])
    print(
        f"Pin radial clearance {d['hole_radius'] - d['pin_radius']:.2f} cm; {spread:.2f} cm of each leg opens under "
        f"the board; outer dots ±{target:.1f} cm from the middle, {degrees(angle):.1f} degrees"
    )
    print(f"Largest gap from the fingertip to a dot: {d['dot_x'] / cos(angle) - d['fingertip']:.2f} cm")
    light((-24, 12, 20), (0, 0, 0), 3000, 14)
    light((24, 14, 18), (0, 0, 0), 2000, 14)
