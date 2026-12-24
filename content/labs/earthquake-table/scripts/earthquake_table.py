"""Build two bendable card towers on a shared sliding board.

Purpose: Check the positions of two folded feet and the intended travel past two floor marks.
    Also measure the optional towers stacked from toilet-roll rings and card floors on the same board.
Scope: Resolve static dimensions in centimetres for the short tower, tall tower and marker positions.
    The ring towers are checked for the narrowest and widest roll and hidden from the opening render.
    Tower deflection, sliding storeys and the hand-driven movement are left to the family trial.
Usage: Run make model earthquake-table from the repository root.
Outputs: Populate the Blender scene and report the two tower heights, cuts, feet and stroke.
    Report the rolls needed, the stacked ring tower heights and the clearances on each floor.
Failure: Raise ValueError if either tower loses contact or its foot exceeds the board, or the marks cross the track.
    Raise ValueError if a roll gives too few rings, a ring overhangs its floor or a ring tower misses its height.
Used by: The earthquake shake table card via tools/build.py and tools/studio.py.
"""

from math import ceil, floor, isclose

from geometry import cardboard_ring, check_marking_band, mesh_bounds
from studio import box, dimensions, light, material

#: Smallest card margin left around a ring on its floor so that a slightly off-centre ring still stands on card.
MIN_FLOOR_RIM = 0.5
#: Smallest gap between the floors of the two towers so that they never touch at rest.
MIN_FLOOR_GAP = 1.0


def _roll_supply(d: dict) -> tuple[int, int]:
    """Count the rings one roll gives and the rolls both towers need.

    Args:
        d: Lab dimensions in centimetres.

    Returns:
        Rings cut from one roll and the number of rolls for all storeys.

    Raises:
        ValueError: If the rings would not match the card tower heights or a roll gives fewer than three rings.

    Examples:
        >>> _roll_supply({"roll_length": 10, "ring_height": 3, "storeys": [3, 6], "tower_heights": [9, 18]})
        (3, 3)
    """
    per_roll = floor(d["roll_length"] / d["ring_height"] + 1e-9)
    if per_roll < 3:
        raise ValueError("Each roll must give at least three rings of the marked height")
    for storeys, height in zip(d["storeys"], d["tower_heights"], strict=True):
        if not isclose(storeys * d["ring_height"], height, abs_tol=1e-5):
            raise ValueError("The rings must stack to the same heights as the card towers")
    return per_roll, ceil(sum(d["storeys"]) / per_roll)


def _stack_tower(d: dict, x: float, storeys: int, radius: float, base: float, finishes: tuple) -> list:
    """Stack rings and square floors from the board and tape the bottom ring.

    Args:
        d: Lab dimensions in centimetres.
        x: Centre of the tower along the board's long side.
        storeys: Number of ring and floor pairs.
        radius: Outer roll radius.
        base: Height of the board top.
        finishes: Materials for the roll, the floors and the tape.

    Returns:
        All parts of the tower, bottom first.

    Examples:
        >>> parts = _stack_tower(d, 6, 3, 2.25, 0.4, (roll, card, tape))  # doctest: +SKIP
    """
    roll, card, tape = finishes
    thickness, size = d["card_thickness"], d["floor_size"]
    tab_width, tab_length, tab_rise = d["ring_tape"]
    parts, top = [], base
    for _ in range(storeys):
        parts.append(cardboard_ring("Toilet-roll ring", (x, 0, top), radius, d["roll_wall"], d["ring_height"], roll))
        top += d["ring_height"]
        parts.append(box("Card floor", (x, 0, top + thickness / 2), (size, size, thickness), card, 0))
        top += thickness
    # Each tape piece lies on the board and folds up the outside of the bottom ring, front and back.
    for sign in (-1, 1):
        flat = (x, sign * (radius + tab_length / 2), base + 0.008)
        parts.append(box("Ring tape", flat, (tab_width, tab_length, 0.016), tape, 0))
        rise = (x, sign * (radius + 0.008), base + tab_rise / 2)
        parts.append(box("Ring tape", rise, (tab_width, 0.016, tab_rise), tape, 0))
    return parts


def _check_tower(d: dict, parts: list, storeys: int, base: float) -> float:
    """Measure one stacked tower and return its height above the board.

    Args:
        d: Lab dimensions in centimetres.
        parts: Tower parts from the stacking step.
        storeys: Number of ring and floor pairs.
        base: Height of the board top.

    Returns:
        Height of the roof above the board in centimetres.

    Raises:
        ValueError: If the tower misses its height, a part leaves the board or a part floats.

    Examples:
        >>> _check_tower(d, parts, 3, 0.4)  # doctest: +SKIP
        9.135
    """
    width, length, _ = d["board_size"]
    limits = [mesh_bounds(part) for part in parts]
    height = max(z for _, _, (_, z) in limits) - base
    if not isclose(height, storeys * (d["ring_height"] + d["card_thickness"]), abs_tol=1e-4):
        raise ValueError("A ring tower does not reach the height of its rings and floors")
    if any(
        x0 <= -width / 2 or x1 >= width / 2 or y0 <= -length / 2 or y1 >= length / 2 for (x0, x1), (y0, y1), _ in limits
    ):
        raise ValueError("Every ring, floor and tape tab must stay on the board")
    if not isclose(min(z for _, _, (z, _) in limits), base, abs_tol=1e-4):
        raise ValueError("The bottom ring and its tape must rest on the board")
    return height


def _ring_towers(d: dict, base: float, finishes: tuple) -> None:
    """Check the toilet-roll towers for the narrowest and widest roll, then hide them from the render.

    Args:
        d: Lab dimensions in centimetres.
        base: Height of the board top.
        finishes: Materials for the roll, the floors and the tape.

    Raises:
        ValueError: If a ring overhangs its floor or the two floors come too close.

    Examples:
        >>> _ring_towers(d, 0.4, (roll, card, tape))  # doctest: +SKIP
    """
    per_roll, rolls = _roll_supply(d)
    size = d["floor_size"]
    tab_width, _, tab_rise = d["ring_tape"]
    if d["tower_spacing"] - size < MIN_FLOOR_GAP:
        raise ValueError("The two ring towers need a gap between their floors")
    if tab_rise >= d["ring_height"] or tab_width >= min(d["roll_diameters"]):
        raise ValueError("The tape must fit on the bottom ring below its floor")
    positions = (-d["tower_spacing"] / 2, d["tower_spacing"] / 2)
    for diameter in d["roll_diameters"]:
        rim = (size - diameter) / 2
        if rim < MIN_FLOOR_RIM:
            raise ValueError("Each ring must stand on its floor with card to spare")
        overlap = check_marking_band(d, diameter)
        heights = []
        for x, storeys in zip(positions, d["storeys"], strict=True):
            parts = _stack_tower(d, x, storeys, diameter / 2, base, finishes)
            heights.append(_check_tower(d, parts, storeys, base))
            for part in parts:
                part.hide_render = True
                part.hide_set(True)
        print(
            f"Ring towers, {diameter} cm roll: heights {heights[0]:.3f} and {heights[1]:.3f} cm, "
            f"height to floor width {heights[0] / size:.2f} and {heights[1] / size:.2f}, "
            f"{rim:.2f} cm floor rim, {overlap:.2f} cm band overlap"
        )
    print(
        f"Ring supply: {per_roll} rings of {d['ring_height']} cm per {d['roll_length']} cm roll, {rolls} rolls, "
        f"{sum(d['storeys'])} floors {size} × {size} cm, {d['tower_spacing'] - size} cm between floors"
    )


def assemble() -> None:
    """Check that the two feet share one board and both floor marks clear its path."""
    d = dimensions()
    width, length, depth = d["board_size"]
    strip = d["tower_width"]
    thickness = d["card_thickness"]
    foot = d["foot_length"]
    stroke = d["stroke"]
    marker = d["mark_width"]

    kraft = material("Reclaimed corrugated card", (0.50, 0.26, 0.13), (11, 25, 16), 0.018)
    card = material("Cream cereal carton", (0.82, 0.70, 0.49), (22, 22, 22), 0.011)
    tape = material("Yellow masking tape", (0.95, 0.55, 0.07), (15, 15, 15), 0.009)
    floor = material("Slate blue floor", (0.12, 0.19, 0.25), (7, 7, 7), 0.015)
    roll = material("Grey toilet-roll card", (0.58, 0.50, 0.40), (18, 18, 18), 0.012)
    box("Floor", (0, 0, -0.5), (220, 220, 1), floor, 0.1)
    board = box("Sliding board", (0, 0, depth / 2), (width, length, depth), kraft, 0.025)
    board_top = board.location.z + board.dimensions.z / 2

    positions = (-d["tower_spacing"] / 2, d["tower_spacing"] / 2)
    if d["tower_spacing"] <= strip + 0.9:
        raise ValueError("Both tower feet need room for tape without overlapping")
    for x, height in zip(positions, d["tower_heights"], strict=True):
        base = box("Folded foot", (x, foot / 2, board_top + thickness / 2), (strip, foot, thickness), card, 0)
        blade = box("Standing tower", (x, -thickness / 2, board_top + height / 2), (strip, thickness, height), card, 0)
        base_left, base_right = (base.location.x + sign * base.dimensions.x / 2 for sign in (-1, 1))
        if not (-width / 2 < base_left < base_right < width / 2 and foot < length / 2 and 0 < thickness < height):
            raise ValueError("The feet and folded towers must fit inside the board")
        if not isclose(base.location.z - base.dimensions.z / 2, board_top, abs_tol=1e-5):
            raise ValueError("A foot floats off the board")
        if not isclose(
            base.location.y - base.dimensions.y / 2, blade.location.y + blade.dimensions.y / 2, abs_tol=1e-5
        ):
            raise ValueError("The tower and its folded foot do not meet along the crease")
        if not isclose(blade.location.z + blade.dimensions.z / 2 - board_top, height, abs_tol=1e-5):
            raise ValueError("A tower does not reach its marked height")
        # A pair of narrow tape pieces straddles the edges of each folded foot.
        for edge in (base_left, base_right):
            box("Foot tape", (edge, foot / 2, board_top + thickness + 0.008), (0.9, foot, 0.016), tape, 0)

    track_x = -board.dimensions.x / 2 - 0.2
    stops = [
        box("Floor mark", (track_x - 0.7, sign * stroke / 2, 0.009), (1.4, marker, 0.018), tape, 0) for sign in (-1, 1)
    ]
    box("Board reference mark", (track_x + 0.65, 0, board_top + 0.008), (0.9, marker, 0.016), tape, 0)
    if not isclose(stops[1].location.y - stops[0].location.y, stroke, abs_tol=1e-5):
        raise ValueError("The floor marks do not set the requested stroke")
    if marker >= stroke or any(mark.location.x + mark.dimensions.x / 2 >= -width / 2 for mark in stops):
        raise ValueError("The floor marks must be distinct and visible throughout the travel")

    # The optional ring towers replace the card towers on the same board, so they stay out of the opening render.
    _ring_towers(d, board_top, (roll, card, tape))

    light((-20, -14, 26), (0, 0, 7), 6100, 17)
    light((17, 15, 20), (0, 0, 7), 3400, 19)
    print(
        f"Shake table fit: {width} × {length} cm board, {foot} cm feet, heights {d['tower_heights']} cm, {stroke} cm stroke"
    )
