"""Model a paper looper and compare its positions with two anchoring routines.

Purpose: Check the hinge geometry, the tabs on the support and the usable room for three trials on a tabletop.
Scope: Dimensions are centimetres from dimensions.yaml. The model uses straight hinged arms, fixed pinned feet
    and freely sliding unpinned feet. Friction, paper stiffness and the child's hand motion are outside this model.
Usage: Run make model crawling-caterpillar or make render crawling-caterpillar from the project root.
Outputs: Add the folded strip, height guide, marked start and work surface to the scene and report geometric travel.
Failure: The model rejects a height beyond reach, a strip beyond the lane or a guide that cannot show both limits.
Used by: The shared Blender studio and the illustrated crawling-caterpillar lab.
"""

from math import atan2, hypot, isclose, sqrt

from geometry import flat_disc
from studio import box, dimensions, light, material


def assemble() -> None:
    """Check both hinge heights and per-cycle positions, then build the opening view."""
    d = dimensions()
    length, width, thickness = d["strip_length"], d["strip_width"], d["paper_thickness"]
    foot, low, high = d["foot_length"], d["low_ridge"], d["high_ridge"]
    arm = (length - 2 * foot) / 2
    lane, start, rounds = d["lane_length"], d["start_offset"], d["rounds"]
    if not 0 < low < high < min(arm, d["gauge_height"]):
        raise ValueError("Both ridge heights must fit the body and height guide")
    low_half, high_half = sqrt(arm**2 - low**2), sqrt(arm**2 - high**2)
    span_low = 2 * (foot + low_half)
    span_high = 2 * (foot + high_half)
    step = span_low - span_high
    if rounds < 1 or start + span_low + rounds * step > lane:
        raise ValueError("The folded caterpillar needs a clear lane for all trials")

    initial_head = start + span_low
    for switch in (False, True):
        head = initial_head
        for _ in range(rounds):
            tail = head - span_high
            if switch:
                head = tail + span_low
            else:
                tail = head - span_low
        expected = rounds * step if switch else 0
        if not isclose(head - initial_head, expected, abs_tol=1e-8) or not isclose(
            tail - start, expected, abs_tol=1e-8
        ):
            raise ValueError("The comparison must use identical complete fold cycles")

    paper = material("Leaf green paper", (0.25, 0.47, 0.12), (22, 22, 22), 0.0)
    pencil = material("Dark pencil marks", (0.095, 0.14, 0.16), (12, 12, 12), 0.01)
    card = material("Warm white height guide", (0.85, 0.81, 0.69), (18, 18, 18), 0.005)
    tape = material("Blue removable marker tape", (0.075, 0.27, 0.47), (15, 15, 15), 0.007)
    table = material("Warm pale table", (0.66, 0.51, 0.39), (16, 16, 16), 0.01)
    box("Table surface", (0, 0, -0.75), (130, 100, 1.5), table, 0.1)

    # Show the upper state with the head still aligned with its start mark.
    initial_head -= lane / 2
    high_tail = initial_head - span_high
    ridge = (initial_head + high_tail) / 2
    for sign, state in ((-1, "Tail"), (1, "Head")):
        box(
            f"{state} tab",
            (ridge + sign * (high_half + foot / 2), 0, thickness / 2),
            (foot, width, thickness),
            paper,
            0,
        )
        seg = box(
            f"{state} arm",
            (ridge + sign * high_half / 2, 0, high / 2 + thickness / 2),
            (arm, width, thickness),
            paper,
            0,
        )
        seg.rotation_euler.y = sign * atan2(high, high_half)
        if not isclose(hypot(high, high_half), arm):
            raise ValueError("The folded arm cannot reach its tab")
    for y in (-0.68, 0.68):
        flat_disc("Pencil eye dot", (initial_head - 0.68, y, thickness + 0.005), 0.22, 0.01, pencil, sides=24)
    for position in (start - lane / 2, initial_head):
        box("Low position start marker", (position, 2.8, 0.008), (0.26, 1.1, 0.016), tape, 0)
    guide_y = 3.5
    guide_width, guide_height, guide_foot = d["gauge_width"], d["gauge_height"], d["gauge_foot"]
    if guide_width <= rounds * step:
        raise ValueError("The same height marks must span all three steps")
    guide_x = ridge + (rounds - 1) * step / 2
    box("Gauge upright", (guide_x, guide_y, guide_height / 2), (guide_width, thickness, guide_height), card, 0)
    box(
        "Gauge fold foot",
        (guide_x, guide_y + guide_foot / 2, thickness / 2),
        (guide_width, guide_foot, thickness),
        card,
        0,
    )
    for sign in (-1, 1):
        box(
            "Tape at gauge foot",
            (guide_x + sign * (guide_width / 2 - 0.6), guide_y + guide_foot - 0.35, 0.035),
            (0.9, 1.5, 0.02),
            tape,
            0,
        )
    for z in (low, high):
        box(
            "Guide height line",
            (guide_x, guide_y - thickness / 2 - 0.006, z),
            (guide_width - 1, 0.012, 0.09),
            pencil,
            0,
        )
    light((-23, -29, 34), (0, 0, 0), 9700, 24)
    light((20, 8, 30), (0, 0, 0), 4300, 17)
    print(
        f"Flat tabs at both heights, {step:.2f} cm per ideal switch cycle, {rounds * step:.2f} cm after {rounds} cycles"
    )
