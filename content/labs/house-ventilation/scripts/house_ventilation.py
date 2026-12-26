"""Assemble the shoebox ventilation model and measure its openings.

Purpose: Give the lab an editable scene of a closed shoebox with three cut openings, tissue fringes and a card fan.
Scope: Import dimensions from the builder's prepared centimetre data. The walls consist of strips around the true
    openings, and one cover closes window B from inside for the first trial.
Usage: Run make model house-ventilation to check the geometry or make render house-ventilation to inspect the scene.
Outputs: Add checked cardboard pieces, paper indicators and lighting to the shared studio before it saves.
Failure: Raise an error before publishing if an opening, cover clearance or fan distance does not fit the design.
Used by: The studio loader for the model house experiment. The model describes placement and does not simulate air.
"""

from math import isclose

from studio import box, dimensions, light, material


def _wall(name, position, span, height, thickness, openings, card, *, along_x):
    """Fill the wall around each opening and measure actual inner strip edges."""
    start = -span / 2

    def panel(label, left, right, bottom, top):
        """Create one strip in the wall's local horizontal and vertical axes."""
        length, middle = right - left, (right + left) / 2
        center = (middle, position) if along_x else (position, middle)
        size = (length, thickness) if along_x else (thickness, length)
        return box(label, (*center, (bottom + top) / 2), (*size, top - bottom), card, 0)

    axis = 0 if along_x else 1
    measured = []
    for left, right, bottom, top in openings:
        if not start < left < right < span / 2 or not 0 <= bottom < top < height:
            raise ValueError(f"{name} opening exceeds the wall or overlaps another opening")
        before = panel(name, start, left, 0, height)
        sill = panel("Sill", left, right, 0, bottom) if bottom else None
        header = panel("Header", left, right, top, height)
        right_edge = header.location[axis] + header.dimensions[axis] / 2
        left_edge = before.location[axis] + before.dimensions[axis] / 2
        base = sill.location.z + sill.dimensions.z / 2 if sill else 0
        measured.append((right_edge - left_edge, header.location.z - header.dimensions.z / 2 - base))
        start = right
    panel(name, start, span / 2, 0, height)
    return measured


def assemble() -> None:
    """Check that the fringes and removable covers fit the measured apertures."""
    d = dimensions()
    width, depth, height, wall = (d[key] for key in ("width", "depth", "height", "wall"))
    door, door_center = d["door_size"], d["door_center"]
    win_w, win_h, sill = (d[key] for key in ("window_width", "window_height", "window_bottom"))
    a, b = d["window_a_center"], d["window_b_center"]
    card = material("Terracotta shoebox", (0.63, 0.21, 0.10), (6, 6, 19), 0.018)
    lid = material("Red ochre lid", (0.82, 0.34, 0.14), (6, 6, 19), 0.014)
    paper = material("Ivory tissue", (0.98, 0.96, 0.87), (15, 15, 15), 0.004)
    teal = material("Teal card", (0.04, 0.45, 0.49), (7, 7, 20), 0.012)

    front, side = -depth / 2, width / 2
    slot_a = (a - win_w / 2, a + win_w / 2, sill, sill + win_h)
    slot_b = (b - win_w / 2, b + win_w / 2, sill, sill + win_h)
    door_slot = (door_center - door / 2, door_center + door / 2, 0, door)
    openings = _wall("Front", front, width, height, wall, [door_slot, slot_a], card, along_x=True)
    openings += _wall("Side", side, depth, height, wall, [slot_b], card, along_x=False)
    for size, expected in zip(openings, [(door, door), (win_w, win_h), (win_w, win_h)], strict=True):
        if not all(isclose(actual, target, abs_tol=0.00001) for actual, target in zip(size, expected, strict=True)):
            raise ValueError(f"Opening measures {size}, expected {expected}")
    box("Left wall", (-side, 0, height / 2), (wall, depth, height), card, 0)
    box("Back wall", (0, -front, height / 2), (width, wall, height), card, 0)
    box("Bottom", (0, 0, -wall / 2), (width, depth, wall), card, 0)
    box("Lid", (0, 0, height + 0.3), (width + 0.66, depth + 0.66, 0.6), lid, 0.12)

    length = d["fringe_length"]
    strip_top = sill + win_h
    for offset in (-1.35, -0.45, 0.45, 1.35):
        box("Fringe A", (a + offset, front - wall, strip_top - length / 2), (0.55, 0.035, length), paper, 0.012)
        box("Fringe B", (side + wall, b + offset, strip_top - length / 2), (0.035, 0.55, length), paper, 0.012)
    tape = material("Yellow paper tape", (0.96, 0.62, 0.12), (15, 15, 15), 0.004)
    box("Tape A", (a, front - 1.3 * wall, strip_top + 0.5), (win_w + 0.6, 0.05, 1), tape, 0.012)
    box("Tape B", (side + 1.3 * wall, b, strip_top + 0.5), (0.05, win_w + 0.6, 1), tape, 0.012)
    cover = box(
        "Window cover",
        (side - 1.5 * wall, b, sill + win_h / 2),
        (wall, d["cover_width"], d["cover_height"]),
        teal,
        0.02,
    )
    if cover.dimensions.y <= win_w or cover.dimensions.z <= win_h:
        raise ValueError("The cover needs a margin around either window")
    if length >= win_h:
        raise ValueError("Fringes must end above the sill to swing freely")
    distance, fan_size = d["fan_distance"], d["fan_size"]
    # The fan rests flat on the table, because a thin card cannot stand on its edge without a hand.
    table, card_thickness = -wall, 0.12
    mark = box("Distance mark", (door_center, front - distance, table + 0.02), (fan_size, 1, 0.04), tape, 0.012)
    fan = box(
        "Card fan",
        (door_center, front - distance - 0.7 - fan_size / 2, table + card_thickness / 2),
        (fan_size, fan_size, card_thickness),
        teal,
        0.03,
    )
    if fan.location.x + fan_size / 2 >= slot_a[0]:
        raise ValueError("The fan must end before window A")
    if not isclose(front - mark.location.y, distance, abs_tol=0.00001):
        raise ValueError("The tape is off the distance mark")
    if fan.location.y + fan_size / 2 >= mark.location.y - 0.5:
        raise ValueError("The fan must rest behind the tape")
    print(f"Door {door:g} × {door:g} cm; windows {win_w:g} × {win_h:g} cm; fringes {length:g} cm; fan {distance:g} cm")

    stone = material("Pale blue worktop", (0.53, 0.68, 0.74), (13, 13, 13), 0.007)
    box("Table", (0, 0, -1.18), (170, 140, 2), stone, 0.16)
    light((-30, -22, 38), (0, 0, 5), 17000, 32)
    light((26, 15, 30), (0, 0, 5), 9000, 25)
