"""Check the two linkage settings on a cardboard wiper.

Purpose: Check continuous crank rotation and measure the two wiper sweeps.
Scope: Model rigid planar links, glued spacers, the folded handle, the car outline and the envelope of each split pin.
Usage: Run make model crank-wiper from the repository root.
Outputs: Add the shorter-arm setting to the scene and report both sweep angles, scale readings and joint clearances.
Failure: Raise ValueError when links cannot complete a cycle or clear the support.
Used by: tools/studio.py during model checks and illustrated opening builds.
"""

from math import acos, asin, atan2, cos, degrees, hypot, inf, pi, radians, sin

from geometry import flat_disc, mesh_object, plan_stroke, segment_gap
from mathutils import Vector
from studio import box, dimensions, material


def _car_outline(d: dict) -> list[tuple[float, float]]:
    """List the corners of the car front with the line at zero and the middle between A and B at zero."""
    width, height, _ = d["base"]
    wheel, notch = d["wheel"]
    low, high = -d["base_line"], height - d["base_line"]
    half = [
        (width / 2 - d["cabin_top_inset"], high),
        (width / 2 - d["cabin_bottom_inset"], 0),
        (width / 2, 0),
        (width / 2, low),
        (width / 2 - wheel, low),
        (width / 2 - wheel, low + notch),
    ]
    middle = width / 2 - d["first_axle"] - d["axles"] / 2
    return [(middle + x, y) for x, y in half] + [(middle - x, y) for x, y in reversed(half)]


def _windscreen(d: dict) -> list[tuple[float, float]]:
    """List the corners of the printed windscreen on the same axes."""
    width, height = d["windscreen"]
    middle = d["base"][0] / 2 - d["first_axle"] - d["axles"] / 2
    top = width / 2 - d["windscreen_slant"]
    return [(middle + x, y) for x, y in ((-width / 2, 0), (width / 2, 0), (top, height), (-top, height))]


def _inside(point: Vector, corners: list[tuple[float, float]]) -> bool:
    """Count how often a ray to the right crosses the outline."""
    odd = False
    for (ax, ay), (bx, by) in zip(corners, corners[1:] + corners[:1], strict=True):
        if (ay > point.y) != (by > point.y) and point.x < ax + (point.y - ay) * (bx - ax) / (by - ay):
            odd = not odd
    return odd


def _check_handle(d: dict) -> float:
    """Return the height of the folded handle after checking its room for the pin head."""
    reach = d["handle_span"] / 2
    height = (d["handle_side"] ** 2 - reach**2) ** 0.5
    if d["rod_tail"] < reach + d["handle_flap"]:
        raise ValueError("The rod end is too short for the glued flap of the handle.")
    if height * (1 - d["pin_head_radius"] / reach) <= 3 * d["pin_head"]:
        raise ValueError("The handle presses on the pin head.")
    return height


def assemble() -> None:
    """Close each four-bar loop over a full turn and build one representative pose."""
    d = dimensions()
    left = Vector((-d["axles"] / 2, 0))
    right = -left
    throw = d["crank_throw"]
    gauge = d["strip_thickness"]
    spacer = d["washer_thickness"]
    card_top = d["base"][2]
    car = _car_outline(d)
    glass = _windscreen(d)
    handle_height = _check_handle(d)
    for corner in glass:
        if not _inside(Vector(corner) + Vector((0, 0.001 if corner[1] == 0 else 0)), car):
            raise ValueError("The windscreen hangs over the edge of the car.")
    if spacer <= d["pin_head"]:
        raise ValueError("Leave space above the fixed heads and below the moving split pins.")

    spacer_corner = d["washer_side"] / 2 * 2**0.5
    if throw - d["pin_leg_width"] / 2 <= spacer_corner:
        raise ValueError("The sideways legs under the disc catch the spacer at A.")
    if throw - d["pin_head_radius"] <= spacer_corner:
        raise ValueError("The spacer under the rod catches the pin head at A.")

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
    # The child reads the right edge where it crosses the scale, a fixed angle below the centreline.
    edge = degrees(asin(half_width / d["scale_radius"]))

    def edge_gap(drive: Vector, joint: Vector, tip: Vector) -> float:
        """Measure from the rod to the reading edge along the tick marks."""
        along = (joint - drive).normalized()
        blade = (tip - right).normalized()
        gaps = []
        for radius in (d["scale_radius"] - 0.5, d["scale_radius"]):
            reach = (radius**2 - half_width**2) ** 0.5
            spot = right + reach * blade + half_width * Vector((blade.y, -blade.x))
            offset = spot - joint
            ahead = offset.dot(along)
            aside = abs(offset.x * along.y - offset.y * along.x)
            gaps.append(hypot(max(ahead - 1, 0), max(aside - half_width, 0)))
        return min(gaps)

    for arm in d["wiper_holes"]:
        readings = []
        joints = []
        clear = []
        reach = []
        overhang = inf
        for tick in range(361):
            drive, joint, tip = points(radians(tick), arm)
            # Check the blade's trailing end as well as its tip against the disc and the board.
            tail = right - (tip - right).normalized()
            gap = segment_gap(left.to_3d(), left.to_3d(), tail.to_3d(), tip.to_3d())
            if gap <= d["crank_radius"] + half_width:
                raise ValueError("The blade collides with the crank disc.")
            if abs((joint - drive).length - d["rod"]) > 0.001:
                raise ValueError("The moving holes drift out of alignment.")
            side = half_width * Vector((-(tip - right).y, (tip - right).x)).normalized()
            if not all(_inside(end + turn * side, car) for end in (tip, tail) for turn in (-1, 1)):
                raise ValueError("Keep the full blade sweep over the car.")
            rod = (joint - drive).normalized()
            corner = drive.x - d["rod_tail"] * rod.x - half_width * abs(rod.y)
            overhang = min(overhang, corner - min(x for x, _ in car))
            joints.append(joint)
            clear.append(edge_gap(drive, joint, tip))
            readings.append(degrees(atan2(tip.y, tip.x - right.x)))
            reach.append(gap - d["crank_radius"] - half_width)
        if min(clear) <= 0:
            raise ValueError("The rod covers the reading edge.")
        if overhang <= 0:
            raise ValueError("The rod end sticks out beyond the car.")
        travel = max((a - b).length for a in joints[::5] for b in joints[::5])
        print(
            f"  Scale {min(readings) - edge:.1f} to {max(readings) - edge:.1f} degrees, "
            f"joint travel {travel:.2f} cm, rod to reading edge {min(clear):.2f} cm, "
            f"rod end to car side {overhang:.2f} cm."
        )
        print(f"Joint {arm:g} cm: sweep {max(readings) - min(readings):.1f} degrees, disc gap {min(reach):.2f} cm.")

    print(f"Handle {handle_height:.2f} cm high over a {d['handle_span']:g} cm opening.")
    board = material("Cardboard base", (0.62, 0.44, 0.26), (17, 22, 19), 0.006)
    yellow = material("Yellow cereal-box card", (0.89, 0.62, 0.14), (15, 15, 15), 0.003)
    blue = material("Blue wiper card", (0.08, 0.31, 0.51), (16, 16, 16), 0.003)
    rod_card = material("Coral card drawbar", (0.73, 0.23, 0.16), (16, 16, 16), 0.003)
    brass = material("Brass split pins", (0.61, 0.43, 0.18), (18, 19, 18), 0.001)
    ink = material("Pencil angle marks", (0.22, 0.16, 0.10), (18, 19, 18), 0.001)
    count = len(car)
    base = mesh_object(
        "Base",
        [(x, y, z) for z in (0, card_top) for x, y in car],
        [
            tuple(range(count)),
            tuple(range(2 * count - 1, count - 1, -1)),
            *((i, i + count, (i + 1) % count + count, (i + 1) % count) for i in range(count)),
        ],
        board,
    )
    soft = base.modifiers.new("Rounded edges", "BEVEL")
    soft.width = 0.03
    soft.segments = 3
    arm_top = card_top + spacer + gauge
    link_top = arm_top + spacer + gauge
    drive, joint, tip = points(0, d["wiper_holes"][0])
    tail = right - (tip - right).normalized()

    flat_disc("Crank disc", (*left, arm_top - gauge / 2), d["crank_radius"], gauge, yellow)
    for name, a, b, top, finish in (
        ("Wiper blade", tail, tip, arm_top, blue),
        (
            "Connecting strip",
            drive - d["rod_tail"] * (joint - drive).normalized(),
            joint + (joint - drive).normalized(),
            link_top,
            rod_card,
        ),
    ):
        midpoint = (a + b) / 2
        piece = box(name, (*midpoint, top - gauge / 2), ((b - a).length, d["strip_width"], gauge), finish, 0.025)
        piece.rotation_euler.z = atan2(b.y - a.y, b.x - a.x)
    for position, top in ((left, arm_top), (right, arm_top), (drive, link_top), (joint, link_top)):
        side = d["washer_side"]
        box("Card spacer", (*position, top - gauge - spacer / 2), (side, side, spacer), board, 0.02)
        flat_disc("Split pin head", (*position, top + d["pin_head"] / 2), d["pin_head_radius"], d["pin_head"], brass)
    free_hole = right + (tip - right).normalized() * d["wiper_holes"][1]
    flat_disc("Alternate hole mark", (*free_hole, arm_top + 0.002), 0.14, 0.004, ink)
    along = (joint - drive).normalized()
    turn = atan2(along.y, along.x)
    grip = material("Green card handle", (0.16, 0.42, 0.24), (16, 16, 16), 0.003)
    flap = d["handle_flap"]
    foot = (d["handle_span"] + flap) / 2
    slope = atan2(handle_height, d["handle_span"] / 2)
    for way in (-1, 1):
        spot = drive + way * foot * along
        flange = box("Handle flap", (*spot, link_top + gauge / 2), (flap, d["strip_width"], gauge), grip, 0.02)
        flange.rotation_euler.z = turn
        spot = drive + way * d["handle_span"] / 4 * along
        face = box(
            "Handle side",
            (*spot, link_top + gauge / 2 + handle_height / 2),
            (d["handle_side"], d["strip_width"], gauge),
            grip,
            0.02,
        )
        face.rotation_euler = (0, way * slope, turn)
    paper = material("Pale blue paper windscreen", (0.74, 0.86, 0.92), (15, 15, 15), 0.001)
    mesh_object("Paper windscreen", [(x, y, card_top + 0.006) for x, y in glass], [(0, 1, 2, 3)], paper)
    radius = d["scale_radius"]
    for angle in range(d["scale_angles"][0], d["scale_angles"][1] + 1, 5):
        theta = angle * pi / 180
        direction = Vector((cos(theta), sin(theta)))
        length = 0.25 if angle % 10 else 0.5
        plan_stroke(
            "Scale mark",
            tuple(right + (radius - length) * direction),
            tuple(right + radius * direction),
            card_top + 0.018,
            ink,
            0.07,
        )
    line_left, line_right = car[-3][0], car[2][0]
    for name, start, end in (("Base line left", line_left, glass[0][0]), ("Base line right", glass[1][0], line_right)):
        plan_stroke(name, (start, 0), (end, 0), card_top + 0.004, ink, 0.07)
    plan_stroke("Start mark", tuple(left - Vector((2, 0))), tuple(left - Vector((3, 0))), arm_top + 0.012, ink, 0.16)
    blade = (tip - right).normalized()
    rim = (half_width - 0.15) * Vector((blade.y, -blade.x))
    plan_stroke("Reading edge", tuple(tail + rim), tuple(tip + rim), arm_top + 0.004, ink, 0.3)
    middle = (line_left + line_right) / 2
    lamp = material("Yellow crayon lights", (0.93, 0.70, 0.16), (15, 15, 15), 0.001)
    for way in (-1, 1):
        flat_disc("Headlight rim", (middle + way * 8.2, -4.7, card_top + 0.004), 1.3, 0.008, ink)
        flat_disc("Headlight", (middle + way * 8.2, -4.7, card_top + 0.008), 1.15, 0.01, lamp)
        plan_stroke("Wheel", (middle + way * 7.6, -8.25), (middle + way * 10.9, -8.25), card_top + 0.004, ink, 1.4)
    for height in (-3.9, -4.6, -5.3):
        plan_stroke("Grille", (middle - 4.5, height), (middle + 4.5, height), card_top + 0.004, ink, 0.18)
