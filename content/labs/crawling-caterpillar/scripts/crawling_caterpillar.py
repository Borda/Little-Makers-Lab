"""Model a paper looper and compare its positions with two anchoring routines.

Purpose: Check the hinge geometry, the tabs on the support and the usable room for three trials on a tabletop.
Scope: Dimensions are centimetres from dimensions.yaml. The model uses straight hinged arms, fixed pinned feet
    and freely sliding unpinned feet. Glued stiffeners keep the arms flat. The waves and raised antennae shape the
    outline only. Friction, paper stiffness and the child's hand motion are outside this model.
Usage: Run make model crawling-caterpillar or make render crawling-caterpillar from the project root.
Outputs: Add the folded strip, height guide, taped guide foot and work surface to the scene and report geometric travel.
Failure: The model rejects a height beyond reach, a strip beyond the lane, a stiffener or wave too close to a fold or a guide that cannot show both limits.
Used by: The shared Blender studio and the illustrated crawling-caterpillar lab.
"""

from math import atan2, cos, hypot, isclose, sin, sqrt

from geometry import check_length, flat_disc, mesh_bounds, mesh_object
from studio import box, dimensions, light, material


def outline(length: float, half: float, depth: float, waves: int) -> list[tuple[float, float]]:
    """Return places along one half of the body with the half width at each of them."""
    points = []
    for index in range(waves):
        for part in range(9):
            t = part / 8
            points.append(((index + t) * length / waves, half - depth * (1 - 4 * t * (1 - t)) ** 2))
    return points


def cut_part(name: str, rows: list, thickness: float, surface) -> object:
    """Build one flat card part from pairs of opposite edge points and give it the thickness of card."""
    vertices = [point for row in rows for point in row]
    faces = [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(len(rows) - 1)]
    part = mesh_object(name, vertices, faces, surface)
    card = part.modifiers.new("Card thickness", "SOLIDIFY")
    card.thickness, card.offset = thickness, 0
    return part


def assemble() -> None:
    """Check both hinge heights and per-cycle positions, then build the opening view."""
    d = dimensions()
    length, width, thickness = d["strip_length"], d["strip_width"], d["paper_thickness"]
    foot, low, high = d["foot_length"], d["low_ridge"], d["high_ridge"]
    arm = (length - 2 * foot) / 2
    stiffener, stiffener_width, depth = d["stiffener_length"], d["stiffener_width"], d["wave_depth"]
    antenna, antenna_width = d["antenna_length"], d["antenna_width"]
    if stiffener > arm - 1 or stiffener_width > width - 2 * depth:
        raise ValueError("The stiffeners must stay clear of the folds and inside the waves")
    if antenna >= foot or width - 2 * antenna_width < stiffener_width:
        raise ValueError("The antennae must leave a flat head to press")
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
    tape = material("Yellow removable tape", (0.86, 0.6, 0.12), (15, 15, 15), 0.007)
    table = material("Warm pale table", (0.66, 0.51, 0.39), (16, 16, 16), 0.01)
    box("Table surface", (0, 0, -0.75), (130, 100, 1.5), table, 0.1)

    # Show the upper state without start marks, so the opening keeps the travel a question.
    initial_head -= lane / 2
    high_tail = initial_head - span_high
    ridge = (initial_head + high_tail) / 2
    for sign, state in ((-1, "Tail"), (1, "Head")):
        fold = ridge + sign * high_half
        # The tab starts at the fold with the narrow end of a wave. The antennae leave a narrower, rounded head.
        half, inner = width / 2, width / 2 - antenna_width
        if state == "Head":
            root = foot - antenna
            sizes = [(0, half - depth), (0.25, half - 0.12), (0.5, half - 0.03), (root, half), (root, inner)]
            sizes += [(foot - 0.8, inner), (foot - 0.4, inner - 0.1), (foot - 0.15, inner - 0.35), (foot, inner - 0.8)]
        else:
            sizes = [(0, half - depth), (0.25, half - 0.12), (0.7, half - 0.03), (1.4, half), (foot, half)]
        rows = [((fold + sign * u, -v, thickness / 2), (fold + sign * u, v, thickness / 2)) for u, v in sizes]
        tab = cut_part(f"{state} tab", rows, thickness, paper)
        rows = [
            ((ridge + sign * u * high_half / arm, -v, z), (ridge + sign * u * high_half / arm, v, z))
            for u, v in outline(arm, half, depth, d["waves"])
            for z in (high * (1 - u / arm) + thickness / 2,)
        ]
        cut_part(f"{state} arm", rows, thickness, paper)
        if not isclose(hypot(high, high_half), arm):
            raise ValueError("The folded arm cannot reach its tab")
        reach = [abs(x - ridge) for x in mesh_bounds(tab)[0]]
        check_length(f"{state} end", max(reach), high_half + foot)
        for index in range(1, d["waves"]):
            u = index * arm / d["waves"]
            seam = box(
                "Pencil seam",
                (ridge + sign * u * high_half / arm, 0, high * (1 - u / arm) + 2.2 * thickness),
                (0.07, width - 2 * depth, 0.012),
                pencil,
                0,
            )
            seam.rotation_euler.y = sign * atan2(high, high_half)
        under = box(
            f"{state} stiffener",
            (
                ridge + sign * (high_half / 2 - thickness * high / arm),
                0,
                high / 2 + thickness / 2 - thickness * high_half / arm,
            ),
            (stiffener, stiffener_width, thickness),
            paper,
            0,
        )
        under.rotation_euler.y = sign * atan2(high, high_half)
    lean = 0.25
    for side in (-1, 1):
        outer, inner = side * width / 2, side * (width / 2 - antenna_width)
        x = initial_head - antenna
        top = (x - antenna * sin(lean), thickness + antenna * cos(lean))
        rows = [
            ((x, outer, thickness), (x, inner, thickness)),
            ((top[0], outer, top[1]), (top[0], inner, top[1])),
        ]
        feeler = cut_part("Raised antenna", rows, thickness, paper)
        if mesh_bounds(feeler)[2][0] < 0 or mesh_bounds(feeler)[0][1] > initial_head:
            raise ValueError("A raised antenna must not touch the table or lengthen the head")
    for y in (-0.65, 0.65):
        flat_disc("Pencil eye dot", (initial_head - 0.8, y, thickness + 0.008), 0.24, 0.01, pencil, sides=24)
    guide_y = 3.5
    check_length("Clearance to the guide", guide_y - width / 2, 1.5)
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
            (guide_x + sign * (guide_width / 2 + 0.4), guide_y + guide_foot / 2, 0.035),
            (2.2, 1.5, 0.02),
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
