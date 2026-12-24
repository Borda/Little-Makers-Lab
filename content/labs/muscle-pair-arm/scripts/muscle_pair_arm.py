"""Model a flat cardboard elbow with a separate cord pulling towards each side.

Purpose: Check the card stack at the split pin and the cord lengths at the middle and both outer dots.
Scope: The lower strip is taped to the sheet and the upper strip rotates freely above it. The prop uses centimetres
    from dimensions.yaml. Cords represent tension-only lines, and the measurements ignore stretch, friction and tape peel.
Usage: Run make model muscle-pair-arm or make render muscle-pair-arm from the repository root.
Outputs: Draw the middle position on a dry tabletop and print available free cord, bore clearance and the lengths
    needed to turn the arrow to the two outer dots.
Failure: Raise ValueError if the pin does not fit, the lines rub on the lower card, or the two cords do not oppose.
Used by: The shared Blender studio for lab, chapter and book image assets.
"""

from itertools import pairwise
from math import atan2, cos, degrees, radians, sin

import bpy
from geometry import check_length, mesh_extent, plan_stroke, smooth_cylinder
from mathutils import Vector
from studio import box, dimensions, light, material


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
    """Model the two pieces and compare straight-line cord runs at the three positions."""
    d = dimensions()
    length, width, thickness = d["card"]
    inset = d["pivot_inset"]
    wrist = length - inset
    target = d["test_sideways"]
    bore_clearance = d["hole_radius"] - d["pin_radius"]
    if min(bore_clearance, wrist - d["attachment"], d["anchor_y"] - width / 2) <= 0:
        raise ValueError("Check pin, string attachment and side-mark clearances")

    wood = material("Tabletop", (0.58, 0.41, 0.27), (3, 32, 4), 0.04)
    white = material("Paper", (0.97, 0.96, 0.92), (210, 220, 100), 0.03)
    card = material("Brown card", (0.55, 0.32, 0.14), (190, 160, 110), 0.06)
    green = material("Green card", (0.16, 0.48, 0.28), (140, 180, 90), 0.06)
    brass = material("Brass pin", (0.80, 0.55, 0.17), (160, 160, 100), 0.04)
    tape = material("Tape", (0.96, 0.73, 0.26), (160, 160, 100), 0.03)
    ink = material("Pencil line", (0.04, 0.09, 0.14), (160, 160, 100), 0.02)
    blue = material("Cord A", (0.03, 0.12, 0.45), (160, 160, 100), 0.04)
    plum = material("Cord B", (0.45, 0.05, 0.06), (160, 160, 100), 0.04)
    box("Dry table", (0, 0, -0.5), (58, 40, 1), wood, 0)
    box("A4", (0, 0, 0.015), (29.7, 21, 0.03), white, 0)
    lower = box("Upper arm", (inset - length / 2, 0, 0.03 + thickness / 2), (length, width, thickness), card, 0.02)
    upper = box("Forearm", (length / 2 - inset, 0, 0.03 + 1.5 * thickness), (length, width, thickness), green, 0.02)
    for part in (lower, upper):
        low, high = mesh_extent(part, 0)
        check_length(part.name, high - low, length)
    smooth_cylinder("Split-pin head", (0, 0, 0.03 + 2 * thickness + 0.06), 0.28, 0.12, brass, sides=32)
    box("Upper arm tape", (-8, 0, thickness + 0.045), (1.4, 6.4, 0.02), tape, 0)
    for x, y in ((-1, -1), (-1, 1), (1, -1), (1, 1)):
        corner = box("Tape at a corner of the sheet", (14.6 * x, 10.2 * y, 0.042), (2.6, 1.3, 0.02), tape, 0)
        corner.rotation_euler.z = radians(45 * x * -y)
    pos = d["attachment"]
    height = 0.03 + 2 * thickness + 0.04
    attachment = Vector((pos, 0, height))
    box("Shared cord attachment tape", (pos, 0, height + 0.04), (0.8, 1.4, 0.02), tape, 0)
    angle = atan2(target, d["dot_x"])
    for side, mark, colour in ((1, "A", blue), (-1, "B", plum)):
        anchor = Vector((d["anchor_x"], side * d["anchor_y"], 0.07))
        neutral = (attachment - anchor).length
        lengths = []
        for turn in (side * angle, -side * angle):
            moving = Vector((pos * cos(turn), pos * sin(turn), height))
            lengths.append((moving - anchor).length)
            # At the fixed card's side edge, the route must be in front of its end.
            fraction = (side * width / 2 - moving.y) / (anchor.y - moving.y)
            if moving.lerp(anchor, fraction).x <= inset:
                raise ValueError(f"Cord {mark} clips the fixed arm")
        if not lengths[0] < neutral < lengths[1] < d["cord"]:
            raise ValueError(f"Cord {mark} does not oppose movement across both dots")
        print(
            f"{mark}: toward {lengths[0]:.2f} cm, straight {neutral:.2f} cm, away {lengths[1]:.2f} cm; "
            f"{d['cord'] - neutral:.2f} cm free"
        )
        # Show the string loose: a slack bow over its cross, then the free end waving across the sheet.
        route = [attachment]
        for start, control, end in (
            ((pos, 0), (0.95 * pos, 4.3), (0, 6)),
            ((0, 6), (-2.5, 7.6), (-5, 6.5)),
            ((-5, 6.5), (-7.2, 5.4), (-9, 7)),
        ):
            for i in range(1, 9):
                t = i / 8
                x, y = (
                    (1 - t) ** 2 * p + 2 * t * (1 - t) * q + t**2 * r
                    for p, q, r in zip(start, control, end, strict=True)
                )
                route.append(Vector((x, side * y, height if y < width / 2 + 0.3 else 0.09)))
        shown = sum((v - u).length for u, v in pairwise(route))
        if shown > d["cord"]:
            raise ValueError(f"The drawn cord {mark} is longer than its {d['cord']} cm")
        for start, end in pairwise(route):
            cord = smooth_cylinder("String", (start + end) / 2, 0.09, (end - start).length + 0.05, colour, sides=16)
            cord.rotation_euler = (end - start).to_track_quat("Z", "Y").to_euler()
        plan_stroke(f"Mark {mark}", (anchor.x - 0.55, anchor.y), (anchor.x + 0.55, anchor.y), 0.04, ink)
        plan_stroke(f"Mark {mark}", (anchor.x, anchor.y - 0.55), (anchor.x, anchor.y + 0.55), 0.04, ink)
        letter(mark, (anchor.x + 2.6, anchor.y + side * 0.9, 0.04), 3.2, ink)
    for y in (-target, 0, target):
        smooth_cylinder("Dot on the sheet", (d["dot_x"], y, 0.035), 0.3, 0.012, ink, sides=32)
    top = 0.03 + 2 * thickness + 0.006
    tip = (wrist - 0.3, 0)
    for start in ((wrist - 3.4, 0), (wrist - 1.1, 0.75), (wrist - 1.1, -0.75)):
        plan_stroke("Arrow on the forearm", start, tip, top, ink, 0.22)
    print(
        f"Pin radial clearance {bore_clearance:.2f} cm; outer dots ±{target:.1f} cm from the middle, {degrees(angle):.1f} degrees"
    )
    light((-24, 12, 20), (0, 0, 0), 3000, 14)
    light((24, 14, 18), (0, 0, 0), 2000, 14)
