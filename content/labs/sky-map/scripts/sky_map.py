"""Build a pinned star wheel that turns behind a folded card horizon.

Purpose: Check how far each group travels from the pin and how that compares with the edge of the folded flap.
Scope: Show the finished hand-sized instrument and its deliberately simplified horizon. The paper stars are original
    marks for comparing three distances from the centre. Their positions do not encode named constellations or actual
    observing times. Friction at the pin and the spring of the fold need a real build.
Usage: Run make model sky-map or make render sky-map from the repository root.
Outputs: Add the tested assembly, contrasting tabletop and lights to the scene and print the verified dimensions.
Failure: Report an error if the wheel meets the fold or the tape, the rim cannot be reached, a group reaches the wrong
    side of the horizon or the pin does not hold.
Used by: The shared Blender studio and the local builds for the sky wheel lab.
"""

from itertools import pairwise
from math import cos, hypot, isclose, sin, sqrt, tau

import bpy
from geometry import flat_disc, plan_stroke
from studio import box, dimensions, light, material


def _pocket(d: dict, card, print_side, tape) -> float:
    """Fold one card into a back and a horizon flap, tape its sides and return the height of the flap's face."""
    half, radius, thickness = d["pocket_width"] / 2, d["wheel_radius"], d["card_thickness"]
    top = d["pin_from_top"]
    fold = top - (d["pocket_length"] - d["flap_height"])
    horizon = fold + d["flap_height"]
    if not isclose(horizon, -d["horizon_offset"], abs_tol=0.00001):
        raise ValueError("The folded flap must end at the stated distance below the pin")
    if -fold - radius < 0.5:
        raise ValueError("The fold must stay clear of the turning wheel")
    if hypot(half, top) >= radius:
        raise ValueError("The wheel must cover the upper corners of the pocket")
    if radius - half < 0.8:
        raise ValueError("Leave a rim wide enough for a fingertip beside the pocket")
    if sqrt(radius**2 - horizon**2) >= half:
        raise ValueError("The horizon must cover the whole width of the wheel")
    flap_base = 2 * thickness + d["paper_thickness"] + d["flap_clearance"]
    face = flap_base + thickness
    box("Pocket back", (0, (top + fold) / 2, thickness / 2), (2 * half, top - fold, thickness), card, 0)
    box("Printed face", (0, (top + fold) / 2, thickness), (2 * half, top - fold, 0.004), print_side, 0)
    box("Horizon flap", (0, (fold + horizon) / 2, face - thickness / 2), (2 * half, horizon - fold, thickness), card, 0)
    box("Fold", (0, fold - thickness / 2, face / 2), (2 * half, thickness, face), card, 0.02)
    length, overlap = d["tape_length"], d["tape_overlap"]
    # The upper inner corner of each strip is the point nearest to the wheel.
    gap = hypot(half - overlap, fold + length) - radius
    if gap < 0.3 or length >= d["flap_height"]:
        raise ValueError("The side tape must stay below the horizon and outside the wheel")
    for side in (-1, 1):
        middle = side * (half - overlap / 2)
        for name, height in (("Tape on the flap", face + 0.006), ("Tape on the back", -0.006)):
            box(name, (middle, fold + length / 2, height), (overlap, length, 0.012), tape, 0)
        box("Tape round the side", (side * (half + 0.006), fold + length / 2, face / 2), (0.012, length, face), tape, 0)
    rim = radius - half
    print(
        f"Pocket: horizon {-horizon:g} cm and fold {-fold:g} cm below the pin, free rim {rim:g} cm, tape {gap:.2f} cm"
    )
    return face


def _pin(d: dict, stack: float, tape) -> None:
    """Join the wheel to the pocket and tape both open legs behind it."""
    stem, hole, head = d["pin_radius"], d["hole_radius"], d["head_radius"]
    leg = d["pin_length"] - stack
    if not 0 < stem < hole < head or not head < leg < min(d["leg_tape_length"] / 2, d["pin_from_top"]):
        raise ValueError("Allow a turning gap, a head wider than the hole and tape beyond both legs")
    brass = material("Brass split pin", (0.95, 0.48, 0.045), (9, 9, 9), 0.002, 0.24)
    flat_disc("Pin shank", (0, 0, stack / 2), stem, stack, brass)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=head, location=(0, 0, stack + 0.09))
    cap = bpy.context.object
    cap.name = "Pin head"
    cap.scale.z = 0.09 / head
    cap.data.materials.append(brass)
    bpy.ops.object.shade_smooth()
    for side in (-1, 1):
        box("Pin leg", (side * leg / 2, 0, -0.015), (leg, 2 * stem, 0.03), brass, 0)
    box("Tape over the legs", (0, 0, -0.035), (d["leg_tape_length"], 1.5, 0.01), tape, 0)
    print(f"Pin: play {hole - stem:.2f} cm, legs {leg:.2f} cm under {d['leg_tape_length']:g} cm of tape")


def _landscape(face: float, ink) -> None:
    """Draw a house and two trees on the flap, all below its straight edge."""
    z = face + 0.004
    house = [(-1.6, -9.0), (-1.6, -7.2), (0, -5.9), (1.6, -7.2), (1.6, -9.0), (-1.6, -9.0)]
    door = [(-0.4, -9.0), (-0.4, -8.0), (0.4, -8.0), (0.4, -9.0)]
    for line in (house, door):
        for start, end in pairwise(line):
            plan_stroke("House line", start, end, z, ink, 0.13)
    for x in (-4.6, 4.6):
        plan_stroke("Trunk", (x, -9.0), (x, -7.9), z, ink, 0.2)
        crown = [(x + 0.95 * cos(tau * i / 24), -6.95 + 0.95 * sin(tau * i / 24)) for i in range(25)]
        for start, end in pairwise(crown):
            plan_stroke("Tree crown", start, end, z, ink, 0.13)


def assemble() -> None:
    """Measure the star paths against the horizon, including a hole pierced a little off its cross."""
    d = dimensions()
    blue = material("Midnight paper", (0.025, 0.09, 0.22), (13, 13, 25), 0.009)
    card = material("Kraft cereal card", (0.70, 0.47, 0.25), (18, 19, 20), 0.009)
    print_side = material("Printed box face", (0.90, 0.48, 0.36), (18, 19, 20), 0.004)
    gold = material("Yellow pencil", (1.0, 0.80, 0.30), (14, 14, 24), 0.003)
    crease = material("Paper crease", (0.10, 0.20, 0.38), (13, 13, 25), 0.003)
    tape = material("Yellow paper tape", (0.95, 0.62, 0.12), (13, 13, 25), 0.005)
    ink = material("Pencil line", (0.05, 0.05, 0.07), (13, 13, 25), 0.001)
    table = material("Slate blue tabletop", (0.20, 0.29, 0.38), (5, 5, 8), 0.012)
    thickness, radius = d["card_thickness"], d["wheel_radius"]
    stack = 2 * thickness + d["paper_thickness"]
    flat_disc("Wheel card", (0, 0, 1.5 * thickness), radius, thickness, card, sides=192)
    flat_disc("Sky paper", (0, 0, stack - d["paper_thickness"] / 2), radius, d["paper_thickness"], blue, sides=192)
    for end in ((radius - 0.1, 0.0), (0.0, radius - 0.1)):
        plan_stroke("Crease", (-end[0], -end[1]), end, stack - 0.004, crease, 0.06)
    face = _pocket(d, card, print_side, tape)
    _pin(d, stack, tape)
    _landscape(face, ink)
    offset, size, error = d["horizon_offset"], d["star_radius"], d["centre_error"]
    radii = []
    for index, group in enumerate(d["sky_groups"]):
        for start, stop in zip(group, group[1:] + group[:1], strict=True):
            plan_stroke("Star line", start, stop, stack - 0.001, gold, 0.12)
        for n, (x, y) in enumerate(group):
            flat_disc(f"Group {index + 1} star", (x, y, stack + 0.004), size if n == 0 else 0.22, 0.012, gold)
        outer = hypot(*group[0])
        if any(hypot(*star) >= outer for star in group[1:]):
            raise ValueError(f"The lettered star of group {index + 1} must lie farthest from the pin")
        # Each hole can miss its cross, so the path shifts by both errors.
        nearest, farthest = outer - size - 2 * error, outer + size + 2 * error
        hides = index == 2
        if (hides and (nearest <= offset or outer + size >= radius)) or (not hides and farthest >= offset):
            raise ValueError(f"Group {index + 1} would change sides of the horizon with a misplaced hole")
        radii.append(round(outer, 2))
    if min(hypot(*star) for group in d["sky_groups"] for star in group) - 0.22 <= d["head_radius"]:
        raise ValueError("The pin head must not cover a star")
    print(f"Sky wheel fit: star paths {radii} cm, horizon {offset:g} cm, unchanged with both holes {error:g} cm off")
    box("Tabletop", (0, 0, -1.045), (80, 65, 2), table, 0.2)
    light((-15, -12, 30), (0, 0, 0), 6500, 20)
    light((16, 5, 19), (0, 0, 0), 3500, 18)
