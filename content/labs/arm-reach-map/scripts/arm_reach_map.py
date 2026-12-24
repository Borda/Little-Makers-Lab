"""Build the cardboard arm and check the target positions at both joint settings.

Purpose: Model the pinned arm and validate the printed map under the ordinary studio entry point.
Scope: Dimensions are centimetres. The straight pose keeps the elbow fixed. The free pose uses an
    intersecting pair of circles to position the elbow, then checks the brad stack clearance.
Usage: Run make model arm-reach-map or make lab arm-reach-map from the repository root.
Outputs: Add the work surface, map, brads and the straight arm to the shared studio scene.
Failure: Raise ValueError if the links cannot span the targets or parts leave insufficient clearance.
Used by: tools/studio.py during standalone model checks and the illustrated guide build.
"""

from math import hypot, sqrt

from geometry import check_length, flat_disc, mesh_object
from mathutils import Vector
from studio import box, dimensions, light, material


def _link(
    name: str, a: Vector, b: Vector, width: float, thickness: float, finish, pivot_cover: float, pointed: bool
) -> None:
    """Place a cardboard body along the two defined endpoints."""
    direction = (b - a).normalized()
    side = Vector((-direction.y, direction.x, 0)) * width / 2
    start = a - direction * pivot_cover
    if pointed:
        outline = [start - side, b - direction + (-side), b, b - direction + side, start + side]
    else:
        rear = b + direction * pivot_cover
        outline = [start - side, rear - side, rear + side, start + side]
    count = len(outline)
    mesh_object(
        name,
        outline + [point + Vector((0, 0, thickness)) for point in outline],
        [
            tuple(reversed(range(count))),
            tuple(range(count, 2 * count)),
            *((i, (i + 1) % count, (i + 1) % count + count, i + count) for i in range(count)),
        ],
        finish,
    )


def assemble() -> None:
    """Check all targets and set out the locked pose at the lower map edge."""
    d = dimensions()
    front = d["links"][0] - 2 * d["end_margin"]
    tip = d["links"][1] - d["end_margin"]
    check_length("matching spans", front, tip)
    map_w, map_d, base = d["map"]
    spacer_w, spacer_d, lift = d["spacer"]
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
        locked = abs(distance - (front + tip)) < 1e-5
        if not locked and abs(distance - (front + tip)) <= 2 * d["target_radius"]:
            raise ValueError(f"{name} is too close to the straight reach to tell a hit from a miss")
        if locked != (name == "C"):
            raise ValueError(f"{name} landed on the wrong side of the straight reach test")
        print(f"Target {name}: {distance:g} cm; {'both settings' if locked else 'free elbow only'}")
    clearance = lift - d["pin_legs"]
    if clearance <= 0 or d["pin_radius"] >= min(spacer_d, spacer_w, d["width"]) / 2:
        raise ValueError("The spacer must clear the underside fastener and support its head")
    print(f"Elbow brad clearance above the map: {clearance:g} cm")

    board = material("Kraft map card", (0.74, 0.56, 0.35), (16, 16, 17), 0.01)
    shoulder_card = material("Blue cardboard link", (0.06, 0.28, 0.49), (18, 19, 20), 0.02)
    tip_card = material("Terracotta cardboard link", (0.65, 0.20, 0.10), (18, 19, 20), 0.02)
    brass = material("Brass split pins", (0.8, 0.62, 0.22), (12, 12, 12), 0.004, 0.32)
    paper = material("Pale masking tape", (0.96, 0.78, 0.39), (16, 18, 20), 0.01)
    paint = material("White target middle", (0.95, 0.95, 0.92), (16, 16, 16), 0.002)
    ink = material("Graphite marks", (0.085, 0.12, 0.14), (16, 16, 16), 0.002)
    box("Map", (0, 0, base / 2), d["map"], board, 0.03)
    box("Shoulder spacer", (shoulder.x, shoulder.y, base + lift / 2), (spacer_w, spacer_d, lift), board, 0.01)
    for xy in d["targets"].values():
        flat_disc("Drawn target", (xy[0], xy[1] + shoulder.y, base + 0.007), d["target_radius"], 0.014, ink)
        flat_disc("Target middle", (xy[0], xy[1] + shoulder.y, base + 0.010), d["target_radius"] - 0.09, 0.020, paint)
    for x in (-map_w / 2, map_w / 2):
        for y in (-map_d / 2, map_d / 2):
            box("Map corner tape", (x, y, base + 0.015), (2, 1, 0.03), paper, 0.01)

    # The straight pose lies beside the three targets so the cover does not resolve the prediction.
    elbow = shoulder + Vector((-front, 0, 0))
    upper_elbow = elbow + Vector((0, 0, thickness))
    end = upper_elbow + Vector((-tip, 0, 0))
    _link("Shoulder link", shoulder, elbow, d["width"], thickness, shoulder_card, d["end_margin"], False)
    _link("Pointed link", upper_elbow, end, d["width"], thickness, tip_card, d["end_margin"], True)
    for pin in (shoulder + Vector((0, 0, thickness)), upper_elbow + Vector((0, 0, thickness))):
        flat_disc("Split pin head", (pin.x, pin.y, pin.z + 0.05), d["pin_radius"], 0.10, brass)
    box("Removable elbow tape", (elbow.x, elbow.y, upper_elbow.z + thickness + 0.12), d["elbow_tape"], paper, 0.01)
    tabletop = material("White tabletop", (0.80, 0.81, 0.80), (5, 24, 21), 0.014)
    box("Table", (0, 0, -0.75), (110, 110, 1.5), tabletop, 0.1)
    light((-20, -14, 33), (0, 0, 0), 9500, 23)
    light((24, 18, 26), (0, 0, 0), 5800, 21)
