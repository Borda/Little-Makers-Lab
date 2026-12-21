"""Check the two linkage settings on a cardboard wiper.

Purpose: Check continuous crank rotation and measure the two wiper sweeps.
Scope: Model rigid planar links, stacked spacers and the envelope of each split pin.
Usage: Run make model crank-wiper from the repository root.
Outputs: Add the shorter-arm setting to the scene and report both sweep angles and joint clearances.
Failure: Raise ValueError when links cannot complete a cycle or clear the support.
Used by: tools/studio.py during model checks and illustrated opening builds.
"""

from math import acos, atan2, cos, degrees, pi, radians, sin

from geometry import flat_disc, plan_stroke, segment_gap
from mathutils import Vector
from studio import box, dimensions, material


def assemble() -> None:
    """Close each four-bar loop over a full turn and build one representative pose."""
    d = dimensions()
    left = Vector((-d["axles"] / 2, 0))
    right = -left
    throw = d["crank_throw"]
    gauge = d["strip_thickness"]
    spacer = d["washer_thickness"]
    card_top = d["base"][2]
    base_left, base_right = (-d["base"][0] / 2, d["base"][0] / 2)
    if spacer <= d["pin_head"]:
        raise ValueError("Leave space above the fixed heads and below the moving split pins.")

    def points(angle: float, arm: float) -> tuple[Vector, Vector, Vector]:
        drive = left + throw * Vector((cos(angle), sin(angle)))
        to_drive = drive - right
        distance = to_drive.length
        if not abs(d["rod"] - arm) < distance < d["rod"] + arm:
            raise ValueError("The chosen joint cannot close the four-bar loop.")
        alpha = atan2(to_drive.y, to_drive.x) - acos((arm**2 + distance**2 - d["rod"] ** 2) / (2 * arm * distance))
        direction = Vector((cos(alpha), sin(alpha)))
        return drive, right + arm * direction, right + d["wiper_tip"] * direction

    half_width = d["strip_width"] / 2
    for arm in d["wiper_holes"]:
        readings = []
        reach = []
        for tick in range(361):
            drive, joint, tip = points(radians(tick), arm)
            # Check the blade's trailing end as well as its tip against the disc and the board.
            tail = right - (tip - right).normalized()
            gap = segment_gap(left.to_3d(), left.to_3d(), tail.to_3d(), tip.to_3d())
            if gap <= d["crank_radius"] + half_width:
                raise ValueError("The blade collides with the crank disc.")
            if abs((joint - drive).length - d["rod"]) > 0.001:
                raise ValueError("The moving holes drift out of alignment.")
            if not all(
                base_left + half_width < point.x < base_right - half_width
                and -4 + half_width < point.y < 12 - half_width
                for point in (tip, tail)
            ):
                raise ValueError("Keep the full blade sweep over the base.")
            readings.append(degrees(atan2(tip.y, tip.x - right.x)))
            reach.append(gap - d["crank_radius"] - half_width)
        print(f"Joint {arm:g} cm: sweep {max(readings) - min(readings):.1f} degrees, disc gap {min(reach):.2f} cm.")

    board = material("Cardboard base", (0.62, 0.44, 0.26), (17, 22, 19), 0.006)
    yellow = material("Yellow cereal-box card", (0.89, 0.62, 0.14), (15, 15, 15), 0.003)
    blue = material("Blue wiper card", (0.08, 0.31, 0.51), (16, 16, 16), 0.003)
    rod_card = material("Coral card drawbar", (0.73, 0.23, 0.16), (16, 16, 16), 0.003)
    brass = material("Brass split pins", (0.61, 0.43, 0.18), (18, 19, 18), 0.001)
    ink = material("Pencil angle marks", (0.22, 0.16, 0.10), (18, 19, 18), 0.001)
    box("Base", (0, 4, card_top / 2), d["base"], board, 0.035)
    arm_top = card_top + spacer + gauge
    link_top = arm_top + spacer + gauge
    drive, joint, tip = points(0, d["wiper_holes"][0])
    tail = right - (tip - right).normalized()

    flat_disc("Crank disc", (*left, arm_top - gauge / 2), d["crank_radius"], gauge, yellow)
    for name, a, b, top, finish in (
        ("Wiper blade", tail, tip, arm_top, blue),
        (
            "Connecting strip",
            drive - (joint - drive).normalized(),
            joint + (joint - drive).normalized(),
            link_top,
            rod_card,
        ),
    ):
        midpoint = (a + b) / 2
        piece = box(name, (*midpoint, top - gauge / 2), ((b - a).length, d["strip_width"], gauge), finish, 0.025)
        piece.rotation_euler.z = atan2(b.y - a.y, b.x - a.x)
    for position, top in ((left, arm_top), (right, arm_top), (drive, link_top), (joint, link_top)):
        flat_disc("Card spacer", (*position, top - gauge - spacer / 2), 0.48, spacer, board)
        flat_disc("Split pin head", (*position, top + d["pin_head"] / 2), 0.23, d["pin_head"], brass)
    free_hole = right + (tip - right).normalized() * d["wiper_holes"][1]
    flat_disc("Alternate hole mark", (*free_hole, arm_top + 0.002), 0.14, 0.004, ink)
    radius = d["scale_radius"]
    for angle in range(d["scale_angles"][0], d["scale_angles"][1] + 1, 10):
        theta = angle * pi / 180
        direction = Vector((cos(theta), sin(theta)))
        plan_stroke(
            "Scale mark",
            tuple(right + (radius - 0.4) * direction),
            tuple(right + radius * direction),
            card_top + 0.012,
            ink,
        )
    plan_stroke("Start mark", tuple(left + Vector((1.7, 0))), tuple(left + Vector((2.3, 0))), arm_top + 0.012, ink)
