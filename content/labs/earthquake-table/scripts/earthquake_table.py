"""Build two bendable card towers on a shared board that slides between two books.

Purpose: Check two towers pushed up through slits, their feet under the board and the travel between two stops.
    Also measure the optional towers stacked from toilet-roll rings and card floors on the same board.
Scope: Resolve static dimensions in centimetres for the short tower, tall tower, slits and books.
    The ring towers are checked for the narrowest and widest roll and hidden from the opening render.
    Tower deflection, sliding storeys and the hand-driven movement are left to the family trial.
Usage: Run make model earthquake-table from the repository root.
Outputs: Populate the Blender scene and report the two tower heights, cuts, feet and stroke.
    Report the rolls needed, the stacked ring tower heights and the clearances on each floor.
Failure: Raise ValueError if a tower misses its slit, its foot exceeds the board or the books set another stroke.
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


def _draw_storeys(d: dict, x: float, height: float, base: float, ink) -> None:
    """Draw a door, windows and floor lines on both faces of one tower.

    Args:
        d: Lab dimensions in centimetres.
        x: Centre of the tower along the board's long side.
        height: Height of the tower above its foot.
        base: Level on which the foot rests.
        ink: Material of the drawn marks.

    Examples:
        >>> _draw_storeys(d, -6, 9, 0.016, ink)  # doctest: +SKIP
    """
    storey, wide, thickness = d["storey"], d["tower_width"], d["card_thickness"]
    for face in (0.002, -thickness - 0.002):
        for level in range(round(height / storey)):
            low = base + level * storey
            if level:
                box("Drawn floor line", (x, face, low), (wide, 0.004, 0.07), ink, 0)
                for side in (-0.72, 0.72):
                    box("Drawn window", (x + side, face, low + 1.55), (0.85, 0.004, 1.3), ink, 0)
            else:
                box("Drawn door", (x, face, low + 1.45), (1.05, 0.004, 1.9), ink, 0)


def _tower(d: dict, x: float, height: float, board_top: float, finishes: tuple) -> None:
    """Push one folded strip up through its slit and tape its foot under the board.

    Args:
        d: Lab dimensions in centimetres.
        x: Centre of the tower along the board's long side.
        height: Height of the tower from the lower face of its foot.
        board_top: Level of the upper face of the board.
        finishes: Materials for the strip, the tape and the drawn marks.

    Raises:
        ValueError: If the strip does not fit its slit, the foot leaves the board or the tower misses its height.

    Examples:
        >>> _tower(d, -6, 9, 0.461, (card, tape, ink))  # doctest: +SKIP
    """
    card, tape, ink = finishes
    width, length, _ = d["board_size"]
    strip, foot, thickness, film = d["tower_width"], d["foot_length"], d["card_thickness"], d["tape_thickness"]
    if not strip < d["slit_length"] <= strip + 1:
        raise ValueError("The slit must let the strip through and still guide it")
    if abs(x) + (strip + 1.6) / 2 >= width / 2 or foot + 0.8 >= length / 2:
        raise ValueError("The foot and its tape must stay under the board")
    box("Tape under the foot", (x, foot / 2 + 0.3, film / 2), (strip + 1.6, foot + 1, film), tape, 0)
    base = box("Folded foot", (x, foot / 2, film + thickness / 2), (strip, foot, thickness), card, 0)
    blade = box("Standing tower", (x, -thickness / 2, film + height / 2), (strip, thickness, height), card, 0)
    if not isclose(base.location.z + base.dimensions.z / 2, board_top - d["board_size"][2], abs_tol=1e-5):
        raise ValueError("The foot must lie against the lower face of the board")
    if not isclose(base.location.y - base.dimensions.y / 2, blade.location.y + blade.dimensions.y / 2, abs_tol=1e-5):
        raise ValueError("The tower and its folded foot do not meet along the crease")
    _draw_storeys(d, x, height, film, ink)
    print(f"Tower {height} cm from its foot, {film + height - board_top:.2f} cm above the board")


def _books(d: dict, finishes: tuple) -> None:
    """Lay one book against the board and the other one stroke away.

    Args:
        d: Lab dimensions in centimetres.
        finishes: Materials for the two covers and the pages.

    Raises:
        ValueError: If the books do not leave the requested stroke or are lower than the board.

    Examples:
        >>> _books(d, (blue, red, pages))  # doctest: +SKIP
    """
    blue, red, pages = finishes
    length, depth = d["board_size"][1:]
    long, wide, thick = d["book"]
    if thick < depth + 1:
        raise ValueError("A stop must stand clearly higher than the board")
    # The camera looks along the child's view, so the right-hand book lies towards negative Y.
    near = -length / 2 - d["stroke"] - wide / 2
    far = length / 2 + wide / 2
    if not isclose((far - wide / 2) - (near + wide / 2) - length, d["stroke"], abs_tol=1e-5):
        raise ValueError("The books do not set the requested stroke")
    for y, cover, inner in ((far, blue, -1), (near, red, 1)):
        box("Book pages", (0, y, thick / 2), (long - 0.6, wide - 0.3, thick - 0.4), pages, 0.02)
        for level in (0.1, thick - 0.1):
            box("Book cover", (0, y, level), (long, wide, 0.2), cover, 0.05)
        box("Book spine", (0, y + inner * (wide / 2 - 0.1), thick / 2), (long, 0.2, thick), cover, 0.05)


def assemble() -> None:
    """Check that both towers sit in one board and two books set its travel."""
    d = dimensions()
    width, length, depth = d["board_size"]
    thickness, film = d["card_thickness"], d["tape_thickness"]

    kraft = material("Reclaimed corrugated card", (0.50, 0.26, 0.13), (11, 25, 16), 0.018)
    card = material("Cream cereal carton", (0.82, 0.70, 0.49), (22, 22, 22), 0.011)
    tape = material("Yellow masking tape", (0.95, 0.55, 0.07), (15, 15, 15), 0.009)
    ground = material("Slate blue floor", (0.12, 0.19, 0.25), (7, 7, 7), 0.015)
    roll = material("Grey toilet-roll card", (0.58, 0.50, 0.40), (18, 18, 18), 0.012)
    ink = material("Dark pencil marks", (0.035, 0.06, 0.10), (8, 8, 8), 0)
    blue = material("Blue book cover", (0.05, 0.22, 0.46), (8, 8, 8), 0.01, 0.5)
    red = material("Red book cover", (0.46, 0.07, 0.05), (8, 8, 8), 0.01, 0.5)
    pages = material("Book pages", (0.86, 0.82, 0.70), (2, 2, 40), 0.01)
    box("Floor", (0, 0, -0.5), (220, 220, 1), ground, 0.1)
    # The board rides on the two taped feet, less than a millimetre above the floor.
    board_top = film + thickness + depth
    box("Sliding board", (0, 0, board_top - depth / 2), (width, length, depth), kraft, 0.025)

    positions = (-d["tower_spacing"] / 2, d["tower_spacing"] / 2)
    if d["tower_spacing"] <= d["slit_length"] + 1.6:
        raise ValueError("Both feet need room for tape without overlapping")
    for x, height in zip(positions, d["tower_heights"], strict=True):
        if not isclose(height % d["storey"], 0, abs_tol=1e-5):
            raise ValueError("Each tower must divide into whole storeys")
        _tower(d, x, height, board_top, (card, tape, ink))
        dark = box("Slit", (x, -thickness / 2, board_top), (d["slit_length"], thickness + 0.03, 0.01), ink, 0)
        dark.name = "Slit line"
    _books(d, (blue, red, pages))

    # The optional ring towers replace the card towers on the same board, so they stay out of the opening render.
    _ring_towers(d, board_top, (roll, card, tape))

    light((-20, -14, 26), (0, 0, 7), 6100, 17)
    light((17, 15, 20), (0, 0, 7), 3400, 19)
    print(
        f"Shake table fit: {width} × {length} cm board, {d['foot_length']} cm feet, heights {d['tower_heights']} cm, "
        f"{d['stroke']} cm from book to book"
    )
