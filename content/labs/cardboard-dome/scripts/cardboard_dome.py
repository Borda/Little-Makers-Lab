"""Build the five cut pieces of a tabletop cardboard dome and the optional dome of toilet-roll rings.

Purpose: Check how four folded side panels join and support the square crown.
    Also check the optional ring dome: three taped tiers of 6, 3 and 1 rings stacked so that each upper rim
    crosses the rims below it, with a card plate on the crown for a stack of test blocks.
Scope: Resolve the cut widths and fold heights in centimetres, using ideal mid-surfaces for the seams and a modest
    material thickness for rendering. The trial stack of light blocks rests at the centre of the crown. It is
    checked there and hidden, while the opening render shows the same blocks waiting on the table and the
    corners at the table still without tape.
    The ring dome is checked for the narrowest and widest roll, with every ring in it cut from rolls of one size.
    Rims are treated as thin circles that touch at points. Each tier is taped into one piece, and the stacked
    tiers rest on the crossing points of the rims. The ring dome is hidden from the opening render.
    Tape adhesion, friction between tiers, crushing of the rings and the number of blocks a dome holds are left
    to the family trial.
Usage: Run make model cardboard-dome from the repository root.
Outputs: Populate the Blender scene and report the footprint, crown, rise and matched seams.
    Report the rolls needed and, for each roll size, the ring dome's footprint, height, contact points,
    tape joints, plate rim and the height of the block stack.
Failure: Raise ValueError if the cuts cannot close up to form the shell or the block does not fit.
    Raise ValueError if a roll gives too few rings, the rings of a tier do not touch, an upper ring does not
    rest on the rims below it, a taped tier would tip under the tier above or the crown plate is too small.
Used by: The lab model and illustration targets through tools/studio.py.
"""

from itertools import pairwise
from math import ceil, cos, floor, isclose, pi, sin, sqrt

import bpy
from geometry import cardboard_ring, check_marking_band, mesh_bounds, mesh_object
from mathutils import Vector
from studio import box, dimensions, light, material

#: Card left round the crown ring on the plate so that a slightly off-centre ring still carries it.
MIN_PLATE_RIM = 0.5
#: Directions sampled when testing whether a load point lies inside a set of support points.
HULL_DIRECTIONS = 720
#: Distance in centimetres below which two points or lengths count as equal.
TOLERANCE = 1e-6
#: Where the hidden ring dome stands beside the card dome, in centimetres along the table.
RING_DOME_OFFSET = 30


def _panel(name, points, faces, finish, thickness):
    """Make a thin piece from its outer surface and preserve the edge joins."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.update()
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    mesh.materials.append(finish)
    if thickness:
        solid = part.modifiers.new("Card thickness", "SOLIDIFY")
        solid.thickness = thickness
        solid.offset = -1
    return part


def _hide(part: bpy.types.Object) -> None:
    """Keep a checked part out of the opening render and the viewport.

    Args:
        part: Object that belongs to a later trial.
    """
    part.hide_render = True
    part.hide_set(True)


def _waiting_blocks(d: dict, half_base: float, finish) -> list[bpy.types.Object]:
    """Lay the trial blocks on the table beside the shell, so the opening picture gives no result away.

    Args:
        d: Lab dimensions in centimetres.
        half_base: Half the width of the shell at the table.
        finish: Material for the blocks.

    Returns:
        Four blocks on the table and one on top of two of them.

    Raises:
        ValueError: If a block stands inside the shell.
    """
    width, height = d["block_width"], d["block_height"]
    blocks = []
    for x, y, level in ((19.4, 5.6, 0), (16.2, 5.0, 0), (17.8, 5.3, 1), (17, -1.6, 0), (13.4, -4.6, 0)):
        if x - width / 2 <= half_base:
            raise ValueError("A waiting block stands inside the shell")
        blocks.append(box("Waiting block", (x, y, (level + 0.5) * height), (width, width, height), finish, 0.12))
    return blocks


def _roll_supply(d: dict) -> tuple[int, int]:
    """Count the rings one roll gives and the rolls the ring dome needs.

    Args:
        d: Lab dimensions in centimetres.

    Returns:
        Rings cut from one roll and the number of rolls for every tier.

    Raises:
        ValueError: If a roll gives fewer than three rings.

    Examples:
        >>> _roll_supply({"roll_length": 10, "ring_height": 3, "ring_tiers": [6, 3, 1]})
        (3, 4)
    """
    per_roll = floor(d["roll_length"] / d["ring_height"] + 1e-9)
    if per_roll < 3:
        raise ValueError("Each roll must give at least three rings of the marked height")
    return per_roll, ceil(sum(d["ring_tiers"]) / per_roll)


def _tier_centres(tiers: list[int], diameter: float) -> list[list[Vector]]:
    """Place each tier's rings in a closed circle of touching rings, turning each tier over the gaps below.

    Args:
        tiers: Number of rings in each tier, from the table up.
        diameter: Outer diameter of every ring.

    Returns:
        Ring centres in the table plane for each tier.

    Examples:
        >>> [round(c.length, 3) for c in _tier_centres([6, 3, 1], 4.5)[1]]  # doctest: +SKIP
        [2.598, 2.598, 2.598]
    """
    centres = []
    for level, count in enumerate(tiers):
        radius = diameter / (2 * sin(pi / count)) if count > 1 else 0
        turn = level * pi / tiers[0]
        centres.append(
            [
                Vector((radius * cos(turn + 2 * pi * k / count), radius * sin(turn + 2 * pi * k / count), 0))
                for k in range(count)
            ]
        )
    return centres


def _rim_crossings(first: Vector, second: Vector, radius: float) -> list[Vector]:
    """Return the points where the rims of two equal rings cross when one stands on the other.

    Args:
        first: Centre of one ring in the table plane.
        second: Centre of the other ring in the table plane.
        radius: Outer radius of both rings.

    Returns:
        Two crossing points, or none when the rims miss each other or only touch.

    Examples:
        >>> len(_rim_crossings(Vector((0, 0, 0)), Vector((3, 0, 0)), 2.25))  # doctest: +SKIP
        2
    """
    gap = (second - first).length
    if gap < TOLERANCE or gap > 2 * radius - TOLERANCE:
        return []
    middle = (first + second) / 2
    half_chord = sqrt(radius**2 - (gap / 2) ** 2)
    across = Vector((-(second - first).y, (second - first).x, 0)) / gap
    return [middle + across * half_chord, middle - across * half_chord]


def _inside(points: list[Vector], load: Vector) -> bool:
    """Report whether a load point lies strictly inside the outline of the support points around it.

    Args:
        points: Support points in the table plane.
        load: Point where the load presses down.

    Returns:
        True when every sideways direction has a support point beyond the load, so the part cannot tip.

    Examples:
        >>> square = [Vector((x, y, 0)) for x in (-1, 1) for y in (-1, 1)]  # doctest: +SKIP
        >>> _inside(square, Vector((0, 0, 0)))  # doctest: +SKIP
        True
    """
    directions = (
        Vector((cos(2 * pi * k / HULL_DIRECTIONS), sin(2 * pi * k / HULL_DIRECTIONS), 0))
        for k in range(HULL_DIRECTIONS)
    )
    return all(max((point - load).dot(direction) for point in points) > TOLERANCE for direction in directions)


def _check_stack(tiers: list[int], diameter: float) -> list[int]:
    """Check that touching rings close each tier and every taped tier carries the tier above without tipping.

    Args:
        tiers: Number of rings in each tier, from the table up.
        diameter: Outer diameter of every ring.

    Returns:
        Number of rim crossing points under each tier above the first.

    Raises:
        ValueError: If neighbours in a tier do not touch, an upper ring rests on fewer than two rings below,
            a ring could slip through the tier below or a taped tier would tip under the load above it.

    Examples:
        >>> _check_stack([6, 3, 1], 4.5)  # doctest: +SKIP
        [12, 6]
    """
    radius = diameter / 2
    centres = _tier_centres(tiers, diameter)
    for ring in centres:
        for first, second in zip(ring, ring[1:] + ring[:1]):
            if len(ring) > 1 and not isclose((second - first).length, diameter, abs_tol=TOLERANCE):
                raise ValueError("The rings of each tier must touch their neighbours all round")
    supports, counts = [], []
    for lower, upper in pairwise(centres):
        points = []
        for centre in upper:
            under = [_rim_crossings(centre, below, radius) for below in lower]
            own = [point for pair in under for point in pair]
            if sum(bool(pair) for pair in under) < 2 or not _inside(own, centre):
                raise ValueError("Each upper ring must stand on the rims of at least two rings below it")
            points.extend(own)
        supports.append(points)
        counts.append(len(points))
    # The crown carries the plate at its centre. Each lower tier carries the crossing points of the tier above.
    loads = [*supports[1:], [Vector((0, 0, 0))]]
    for level, (points, load) in enumerate(zip(supports, loads, strict=True), start=1):
        if not all(_inside(points, point) for point in load):
            raise ValueError(f"Taped tier {level + 1} would tip under the load from above")
    return counts


def _lone_ring_tips(tiers: list[int], diameter: float) -> bool:
    """Report whether one untaped middle ring would tip inward under the crown.

    Args:
        tiers: Number of rings in each tier, from the table up.
        diameter: Outer diameter of every ring.

    Returns:
        True when the crown presses on a middle ring outside that ring's own support points.

    Examples:
        >>> _lone_ring_tips([6, 3, 1], 4.5)  # doctest: +SKIP
        True
    """
    radius = diameter / 2
    lower, middle, crown = _tier_centres(tiers, diameter)[-3:]
    ring = middle[0]
    own = [point for below in lower for point in _rim_crossings(ring, below, radius)]
    pressed = [point for top in crown for point in _rim_crossings(top, ring, radius)]
    return not all(_inside(own, point) for point in pressed)


def _joint_tape(centres: list[Vector], radius: float, base: float, d: dict, finish) -> list[bpy.types.Object]:
    """Bridge the outer notch of every joint in a tier with a strip of tape that ends on both rings.

    Args:
        centres: Ring centres of the tier, already moved to the dome position.
        radius: Outer ring radius.
        base: Height of the tier's bottom edge.
        d: Lab dimensions in centimetres.
        finish: Material for the tape.

    Returns:
        One flat strip per pair of touching rings.

    Raises:
        ValueError: If a strip is wider than a ring or taller than the ring height.

    Examples:
        >>> strips = _joint_tape(centres, 2.25, 0, d, blue)  # doctest: +SKIP
    """
    width, height = d["joint_tape"]
    if width / 2 >= radius or height >= d["ring_height"]:
        raise ValueError("Each tape strip must fit on the wall of a single ring tier")
    middle = sum(centres, Vector()) / len(centres)
    pairs = list(zip(centres, centres[1:] + centres[:1])) if len(centres) > 2 else []
    strips = []
    for first, second in pairs:
        joint = (first + second) / 2
        outward = (joint - middle).normalized()
        along = (second - first).normalized()
        reach = sqrt(radius**2 - (radius - width / 2) ** 2)
        z0 = base + (d["ring_height"] - height) / 2
        corners = [joint + outward * reach + along * side * width / 2 for side in (-1, 1)]
        for corner, centre in zip(corners, (first, second), strict=True):
            if not isclose((corner - centre).length, radius, abs_tol=1e-5):
                raise ValueError("A tape strip must end on the walls of both rings")
        vertices = [(c.x, c.y, z) for z in (z0, z0 + height) for c in corners]
        strips.append(mesh_object("Ring joint tape", vertices, [(0, 1, 3, 2)], finish))
    return strips


def _ring_dome(d: dict, finishes: tuple) -> None:
    """Build and check the optional ring dome for the narrowest and widest roll, hidden from the render.

    Args:
        d: Lab dimensions in centimetres.
        finishes: Materials for the rolls, the crown plate, the tape and the blocks.

    Raises:
        ValueError: If the plate leaves too little rim, the blocks do not fit on it or a part floats.

    Examples:
        >>> _ring_dome(d, (roll, card, blue, foam))  # doctest: +SKIP
    """
    roll, card, blue, foam = finishes
    tiers, height, plate = d["ring_tiers"], d["ring_height"], d["crown_plate"]
    per_roll, rolls = _roll_supply(d)
    if d["block_width"] > plate:
        raise ValueError("The test blocks must fit on the crown plate")
    shift = Vector((RING_DOME_OFFSET, 0, 0))
    for diameter in d["roll_diameters"]:
        radius, rim = diameter / 2, (plate - diameter) / 2
        if rim < MIN_PLATE_RIM:
            raise ValueError("The crown plate must cover the crown ring with card to spare")
        overlap = check_marking_band(d, diameter)
        counts = _check_stack(tiers, diameter)
        parts = []
        for level, ring in enumerate(_tier_centres(tiers, diameter)):
            placed = [centre + shift for centre in ring]
            parts += [
                cardboard_ring("Toilet-roll ring", (*c.xy, level * height), radius, d["roll_wall"], height, roll)
                for c in placed
            ]
            parts += _joint_tape(placed, radius, level * height, d, blue)
        top = len(tiers) * height
        parts.append(
            box("Crown plate", (*shift.xy, top + d["card_thickness"] / 2), (plate, plate, d["card_thickness"]), card, 0)
        )
        seat = top + d["card_thickness"]
        for block in range(d["block_stack"]):
            centre = (*shift.xy, seat + (block + 0.5) * d["block_height"])
            parts.append(box("Test block", centre, (d["block_width"],) * 2 + (d["block_height"],), foam, 0.12))
        limits = [mesh_bounds(part) for part in parts]
        if not isclose(min(z for _, _, (z, _) in limits), 0, abs_tol=1e-5):
            raise ValueError("The bottom tier must stand on the table")
        width = max(x for (_, x), _, _ in limits) - min(x for (x, _), _, _ in limits)
        stack = max(z for _, _, (_, z) in limits) - seat
        for part in parts:
            _hide(part)
        print(
            f"Ring dome, {diameter} cm rolls: {width:.2f} cm across, {seat:.3f} cm to the plate top, "
            f"{counts[0]} and {counts[1]} rim crossings under tiers 2 and 3, "
            f"lone middle ring tips inward {_lone_ring_tips(tiers, diameter)}, "
            f"{rim:.2f} cm plate rim, {overlap:.2f} cm band overlap, {stack:.1f} cm stack of {d['block_stack']} blocks"
        )
    joints = sum(count if count > 2 else 0 for count in tiers)
    print(
        f"Ring supply: {per_roll} rings of {height} cm per {d['roll_length']} cm roll, {rolls} rolls for "
        f"{sum(tiers)} rings in tiers of {', '.join(map(str, tiers))}, {joints} tape joints, "
        f"{plate} × {plate} cm crown plate"
    )


def assemble() -> None:
    """Check all four matching side panels, the folded seams and the block seat."""
    d = dimensions()
    widths = d["ring_widths"]
    slant = d["panel_slant"]
    if (
        len(widths) != 3
        or widths[-1] <= d["block_width"]
        or not all(0 < (a - b) / 2 < slant for a, b in pairwise(widths))
    ):
        raise ValueError("Check three shrinking widths, positive rise and room for the block")
    rises = [sqrt(slant**2 - ((a - b) / 2) ** 2) for a, b in pairwise(widths)]
    levels = (0, rises[0], sum(rises))
    rings = [
        [Vector((x * width / 2, y * width / 2, z)) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        for width, z in zip(widths, levels)
    ]
    card = material("Reclaimed cereal card", (0.63, 0.33, 0.14), (26, 26, 26), 0.025)
    tape = material("Gold masking tape", (0.9, 0.62, 0.24), (18, 18, 18), 0.006)
    foam = material("Painted wood blocks", (0.04, 0.48, 0.51), (20, 20, 20), 0.022)
    worktop = material("Slate blue desk", (0.10, 0.20, 0.31), (10, 10, 10), 0.008)
    sides = []
    for side in range(4):
        next_side = (side + 1) % 4
        points = [ring[corner] for ring in rings for corner in (side, next_side)]
        part = _panel(f"Folded card side {side + 1}", points, [(0, 1, 3, 2), (2, 3, 5, 4)], card, d["card_thickness"])
        sides.append([vertex.co.copy() for vertex in part.data.vertices])
    cap = _panel("Square crown", rings[-1], [(0, 1, 2, 3)], card, d["card_thickness"])
    cap_points = [vertex.co for vertex in cap.data.vertices]
    size = (d["block_width"],) * 2 + (d["block_height"],)
    stack = [
        box("Trial block", (0, 0, levels[-1] + (level + 0.5) * d["block_height"]), size, foam, 0.12)
        for level in range(d["block_stack"])
    ]
    waiting = _waiting_blocks(d, widths[0] / 2, foam)

    for index, (left, right) in enumerate(zip(sides, sides[1:] + sides[:1])):
        for tier, (edge_left, edge_right) in enumerate(zip(left[::2], left[1::2])):
            if not isclose((edge_left - edge_right).length, widths[tier], abs_tol=1e-5):
                raise ValueError("A panel width differs from the flat pattern")
            if (edge_right - right[2 * tier]).length > 1e-5:
                raise ValueError("Neighbouring panels do not close at a corner")
            if tier:
                centre = (edge_left + edge_right) / 2
                lower = (left[2 * tier - 2] + left[2 * tier - 1]) / 2
                if not isclose((centre - lower).length, slant, abs_tol=1e-5):
                    raise ValueError("The fold-to-edge distance differs from the flat pattern")
        if (left[-2] - cap_points[index]).length > 1e-5:
            raise ValueError("The crown fails to meet all four panel corners")

        # Each tape patch follows the crease and overlaps both neighbouring faces.
        offset = (left[1] - left[0]).normalized() * (d["tape_width"] / 2)
        across = (right[1] - right[0]).normalized() * (d["tape_width"] / 2)
        patch: list[Vector] = []
        for point in left[1::2]:
            seam = point + Vector((0, 0, 0.012))
            patch.extend((seam - offset, seam, seam + across))
        _panel("Upper corner tape", patch[3:], [(0, 1, 4, 3), (1, 2, 5, 4)], tape, 0)
        # The first trial leaves the corners at the table loose, so the opening picture shows no tape there.
        _hide(_panel("Lower corner tape", patch[:6], [(0, 1, 4, 3), (1, 2, 5, 4)], tape, 0))
        crown_edge = (left[-2] + left[-1]) / 2
        shoulder_edge = (left[2] + left[3]) / 2
        down = (shoulder_edge - crown_edge).normalized() * (d["tape_width"] / 2)
        inward = Vector((-crown_edge.x, -crown_edge.y, 0)).normalized() * (d["tape_width"] / 2)
        tape_edge = [point + Vector((0, 0, 0.016)) for point in left[-2:]]
        _panel(
            "Crown seam tape",
            [point + shift for shift in (down, Vector((0, 0, 0)), inward) for point in tape_edge],
            [(0, 1, 3, 2), (2, 3, 5, 4)],
            tape,
            0,
        )

    if not isclose(mesh_bounds(stack[0])[2][0], levels[-1], abs_tol=1e-5):
        raise ValueError("The first block does not sit on the crown")
    if len(waiting) != len(stack):
        raise ValueError("The opening picture must show every block of the trial")
    for part in stack:
        _hide(part)
    roll = material("Toilet-roll card", (0.55, 0.38, 0.22), (22, 22, 22), 0.02)
    blue = material("Blue joint tape", (0.31, 0.6, 0.78), (14, 14, 14), 0.004)
    _ring_dome(d, (roll, card, blue, foam))
    box("Table", (0, 0, -0.5), (110, 110, 1), worktop, 0.05)
    light((-20, -14, 26), (0, 0, 4), 5500, 17)
    light((17, 15, 20), (0, 0, 4), 3400, 19)
    print(
        f"Dome fit: {widths[0]} cm base, {widths[-1]} cm crown, {levels[-1]:g} cm rise, 4 folds, "
        f"4 upper and 4 lower corner seams, 4 crown joins, stack of {len(stack)} blocks to {levels[-1] + len(stack) * d['block_height']:g} cm"
    )
