"""Build the cardboard arm and check the target positions at both joint settings.

Purpose: Model the pinned arm and validate the printed map under the ordinary studio entry point.
Scope: Dimensions are centimetres. The straight pose keeps the elbow fixed. The free pose uses an
    intersecting pair of circles to position the elbow, then checks the brad stack clearance and the digger.
Usage: Run make model arm-reach-map or make lab arm-reach-map from the repository root.
Outputs: Add the work surface, map, brads and the straight arm to the shared studio scene.
Failure: Raise ValueError if the links cannot span the targets or parts leave insufficient clearance.
Used by: tools/studio.py during standalone model checks and the illustrated guide build.
"""

from math import cos, hypot, radians, sin, sqrt

from geometry import check_length, flat_disc, mesh_object
from mathutils import Vector
from studio import box, dimensions, light, material


def _plate(name: str, outline: list, bottom: float, thickness: float, finish) -> None:
    """Extrude a flat outline upwards from its underside."""
    count = len(outline)
    mesh_object(
        name,
        [(x, y, z) for z in (bottom, bottom + thickness) for x, y in outline],
        [
            tuple(reversed(range(count))),
            tuple(range(count, 2 * count)),
            *((i, (i + 1) % count, (i + 1) % count + count, i + count) for i in range(count)),
        ],
        finish,
    )


def _along(origin: Vector, target: Vector, outline: list) -> list:
    """Place an outline given across and along a link that points from origin to target."""
    direction = (target - origin).normalized()
    right = Vector((direction.y, -direction.x))
    return [tuple(origin.xy + right * across + direction.xy * along) for across, along in outline]


def _edge_gap(point: tuple, outline: list) -> float:
    """Measure from a point to the nearest edge of an outline."""
    spot = Vector(point)
    corners = [Vector(corner) for corner in outline]
    gaps = []
    for start, end in zip(corners, corners[1:] + corners[:1]):
        edge = end - start
        share = min(max((spot - start).dot(edge) / edge.length_squared, 0), 1)
        gaps.append((spot - start - edge * share).length)
    return min(gaps)


def _check_digger(d: dict, front: float, tip: float) -> None:
    """Keep the body below the map edge, inside the elbow circle and clear of every target."""
    body, bucket = d["body_outline"], d["bucket_outline"]
    check_length("tracks level with the map edge", -min(y for _, y in body), d["origin_from_bottom"])
    check_length("bucket tip", max(along for _, along in bucket), tip)
    check_length("straight edge for the ruler", max(across for across, _ in bucket), d["width"] / 2)
    farthest = max(hypot(x, y) for x, y in body)
    room = front - d["pin_leg_length"] - farthest
    target_gap = min(_edge_gap(xy, body) for xy in d["targets"].values()) - d["target_radius"]
    print(
        f"Digger corner {farthest:.2f} cm from P; elbow pin legs pass {room:.2f} cm outside; targets {target_gap:.2f} cm clear"
    )
    if room <= 0 or target_gap <= 0:
        raise ValueError("The digger body blocks the elbow pin or covers a target")
    if _edge_gap((0, 0), body) < d["width"] / 2:
        raise ValueError("The digger body must support the arm around P")


def _draw_digger(d: dict, shoulder: Vector, card, ink) -> None:
    """Add the body with its pencilled tracks and window."""
    top = shoulder.z
    lift = d["body_thickness"]

    def placed(points: list) -> list:
        return [(shoulder.x + x, shoulder.y + y) for x, y in points]

    _plate("Digger body", placed(d["body_outline"]), top - lift, lift, card)
    (left, low), (right, high) = d["track"]
    middle, radius = (low + high) / 2, (high - low) / 2
    ends = [(right - radius, a) for a in range(-90, 91, 15)] + [(left + radius, a) for a in range(90, 271, 15)]
    track = [(x + radius * cos(radians(a)), middle + radius * sin(radians(a))) for x, a in ends]
    _plate("Pencilled tracks", placed(track), top, 0.01, ink)
    for x in d["wheels"]:
        flat_disc("Bare card wheel", (shoulder.x + x, shoulder.y + middle, top + 0.012), d["wheel"], 0.012, card)
    window = [Vector(point) for point in d["window"]]
    centre = sum(window, Vector((0, 0))) / len(window)
    _plate("Pencilled window", placed(window), top, 0.01, ink)
    _plate("Bare card pane", placed([centre + (p - centre) * 0.82 for p in window]), top + 0.004, 0.012, card)


def assemble() -> None:
    """Check all targets and set out the locked pose at the lower map edge."""
    d = dimensions()
    front = d["links"][0] - 2 * d["end_margin"]
    tip = d["links"][1] - d["end_margin"]
    check_length("matching spans", front, tip)
    map_w, map_d, base = d["map"]
    lift = d["body_thickness"]
    thickness = d["thickness"]
    shoulder = Vector((0, -map_d / 2 + d["origin_from_bottom"], base + lift))

    for name, (x, y) in d["targets"].items():
        distance = hypot(x, y)
        if not (0 < distance <= front + tip and abs(x) < map_w / 2 and y + shoulder.y < map_d / 2):
            raise ValueError(f"{name} must be a reachable map target")
        half = Vector((x / 2, y / 2))
        elbow = half + Vector((-y, x)).normalized() * sqrt(front**2 - half.length_squared)
        check_length(f"{name} first link", elbow.length, front)
        check_length(f"{name} second link", (Vector((x, y)) - elbow).length, tip)
        if elbow.length < 2 * d["pin_radius"] or distance < 2 * d["pin_radius"]:
            raise ValueError(f"{name} needs clearance around the shoulder pins")
        bucket = _along(elbow.to_3d(), Vector((x, y, 0)), d["bucket_outline"])
        if _edge_gap((0, 0), bucket) < d["pin_radius"]:
            raise ValueError(f"{name} makes the bucket hit the shoulder pin")
        locked = abs(distance - (front + tip)) < 1e-5
        if not locked and abs(distance - (front + tip)) <= 2 * d["target_radius"]:
            raise ValueError(f"{name} is too close to the straight reach to tell a hit from a miss")
        if locked != (name == "C"):
            raise ValueError(f"{name} landed on the wrong side of the straight reach test")
        print(f"Target {name}: {distance:g} cm; {'both settings' if locked else 'free elbow only'}")
    clearance = lift - d["pin_legs"]
    if clearance <= 0 or d["pin_radius"] >= d["width"] / 2:
        raise ValueError("The digger body must lift the elbow fastener off the map")
    print(f"Elbow brad clearance above the map: {clearance:g} cm")
    _check_digger(d, front, tip)

    board = material("Kraft map card", (0.74, 0.56, 0.35), (16, 16, 17), 0.01)
    shoulder_card = material("Blue cardboard link", (0.06, 0.28, 0.49), (18, 19, 20), 0.02)
    tip_card = material("Terracotta cardboard link", (0.65, 0.20, 0.10), (18, 19, 20), 0.02)
    brass = material("Brass split pins", (0.8, 0.62, 0.22), (12, 12, 12), 0.004, 0.32)
    paper = material("Pale masking tape", (0.96, 0.78, 0.39), (16, 18, 20), 0.01)
    paint = material("White target middle", (0.95, 0.95, 0.92), (16, 16, 16), 0.002)
    ink = material("Graphite marks", (0.085, 0.12, 0.14), (16, 16, 16), 0.002)
    box("Map", (0, 0, base / 2), d["map"], board, 0.03)
    digger = material("Kraft digger card", (0.50, 0.29, 0.12), (16, 16, 17), 0.01)
    _draw_digger(d, shoulder, digger, ink)
    for xy in d["targets"].values():
        flat_disc("Drawn target", (xy[0], xy[1] + shoulder.y, base + 0.007), d["target_radius"], 0.014, ink)
        flat_disc("Target middle", (xy[0], xy[1] + shoulder.y, base + 0.010), d["target_radius"] - 0.09, 0.020, paint)
    for x in (-map_w / 2, map_w / 2):
        for y in (-map_d / 2, map_d / 2):
            box("Map corner tape", (x, y, base + 0.015), (2, 1, 0.03), paper, 0.01)

    # The straight arm stays clear of the three targets so the cover does not resolve the prediction.
    slope = radians(18)
    heading = Vector((-cos(slope), sin(slope), 0))
    elbow = shoulder + heading * front
    upper_elbow = elbow + Vector((0, 0, thickness))
    end = upper_elbow + heading * tip
    half, over = d["width"] / 2, d["end_margin"]
    strip = [(half, -over), (half, front + over), (-half, front + over), (-half, -over)]
    _plate("Shoulder link", _along(shoulder, elbow, strip), shoulder.z, thickness, shoulder_card)
    _plate("Bucket link", _along(upper_elbow, end, d["bucket_outline"]), upper_elbow.z, thickness, tip_card)
    for pin in (shoulder + Vector((0, 0, thickness)), upper_elbow + Vector((0, 0, thickness))):
        flat_disc("Split pin head", (pin.x, pin.y, pin.z + 0.05), d["pin_radius"], 0.10, brass)
    tape = box(
        "Removable elbow tape", (elbow.x, elbow.y, upper_elbow.z + thickness + 0.12), d["elbow_tape"], paper, 0.01
    )
    tape.rotation_euler.z = -slope
    tabletop = material("White tabletop", (0.80, 0.81, 0.80), (5, 24, 21), 0.014)
    box("Table", (0, 0, -0.75), (110, 110, 1.5), tabletop, 0.1)
    light((-20, -14, 33), (0, 0, 0), 9500, 23)
    light((24, 18, 26), (0, 0, 0), 5800, 21)
