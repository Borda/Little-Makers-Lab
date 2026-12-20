"""Model a flat cardboard elbow with a separate cord pulling towards each side.

Purpose: Check the card stack at the split pin and the cord lengths at the middle and both wrist marks.
Scope: The lower strip is taped to the sheet and the upper strip rotates freely above it. The prop uses centimetres
    from dimensions.yaml. Cords represent tension-only lines, and the measurements ignore stretch, friction and tape peel.
Usage: Run make model muscle-pair-arm or make render muscle-pair-arm from the repository root.
Outputs: Draw the middle position on a dry tabletop and print available free cord, bore clearance and the lengths
    needed to reach the two wrist marks.
Failure: Raise ValueError if the pin does not fit, the lines rub on the lower card, or the two cords do not oppose.
Used by: The shared Blender studio for lab, chapter and book image assets.
"""

from math import asin, cos, sin

from geometry import check_length, mesh_extent, plan_stroke, smooth_cylinder
from mathutils import Vector
from studio import box, dimensions, light, material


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
    card = material("Brown card", (0.67, 0.43, 0.22), (190, 160, 110), 0.06)
    green = material("Teal card", (0.22, 0.55, 0.45), (140, 180, 90), 0.06)
    brass = material("Brass pin", (0.80, 0.55, 0.17), (160, 160, 100), 0.04)
    tape = material("Tape", (0.96, 0.73, 0.26), (160, 160, 100), 0.03)
    blue = material("Cord A", (0.10, 0.28, 0.70), (160, 160, 100), 0.04)
    plum = material("Cord B", (0.66, 0.20, 0.28), (160, 160, 100), 0.04)
    box("Dry table", (0, 0, -0.5), (58, 40, 1), wood, 0)
    box("A4", (0, 0, 0.015), (29.7, 21, 0.03), white, 0)
    lower = box("Upper arm", (inset - length / 2, 0, 0.03 + thickness / 2), (length, width, thickness), card, 0.02)
    upper = box("Forearm", (length / 2 - inset, 0, 0.03 + 1.5 * thickness), (length, width, thickness), green, 0.02)
    for part in (lower, upper):
        low, high = mesh_extent(part, 0)
        check_length(part.name, high - low, length)
    smooth_cylinder("Split-pin head", (0, 0, 0.03 + 2 * thickness + 0.06), 0.28, 0.12, brass, sides=32)
    box("Upper arm tape", (-8, 0, thickness + 0.03), (1.2, 6, 0.02), tape, 0)
    for y in (-10, 10):
        box("Tape at edge of paper", (-10, y, 0.032), (3.2, 1.3, 0.02), tape, 0)
    pos = d["attachment"]
    height = 0.03 + 2 * thickness + 0.04
    attachment = Vector((pos, 0, height))
    box("Shared cord attachment tape", (pos, 0, height + 0.04), (0.8, 1.4, 0.02), tape, 0)
    angle = asin(target / wrist)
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
            raise ValueError(f"Cord {mark} does not oppose movement across both marks")
        print(
            f"{mark}: toward {lengths[0]:.2f} cm, straight {neutral:.2f} cm, away {lengths[1]:.2f} cm; "
            f"{d['cord'] - neutral:.2f} cm free"
        )
        # Lay the untaped surplus along the sheet instead of carrying it straight past the paper edge.
        bend = Vector((anchor.x - 3, anchor.y + side, anchor.z))
        tail_length = d["cord"] - neutral - (bend - anchor).length
        tail = Vector((bend.x - tail_length, bend.y, bend.z))
        for start, end in ((attachment, anchor), (anchor, bend), (bend, tail)):
            cord = smooth_cylinder("String", (start + end) / 2, 0.06, (end - start).length, colour, sides=16)
            cord.rotation_euler = (end - start).to_track_quat("Z", "Y").to_euler()
        plan_stroke(f"Anchor {mark}", (anchor.x - 0.3, anchor.y), (anchor.x + 0.3, anchor.y), 0.04, colour)
    for y in (-target, 0, target):
        plan_stroke("Sideways target", (wrist + 0.3, y), (wrist + 0.8, y), 0.04, blue, 0.065)
    plan_stroke("Wrist pointer", (wrist - 0.63, 0), (wrist - 0.05, 0), height, white, 0.085)
    print(f"Pin radial clearance {bore_clearance:.2f} cm; wrist marks ±{target:.1f} cm from the middle")
    light((4, -12, 21), (0, 0, 0), 1800, 18)
    light((-12, 8, 15), (0, 0, 0), 900, 16)
