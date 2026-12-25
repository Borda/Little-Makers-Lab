"""Draw the outline of the giant finger and its marks from the measurements of the lab.

Purpose: Give the model and the drawings one shape, so that printed and modelled lengths agree.
Scope: Plain coordinates in centimetres. The finger points along x and its middle line is y = 0.
Used by: tendon_finger.py and the drawing script that wrote the SVGs of the lab.
"""

from math import cos, hypot, radians, sin

Point = tuple[float, float]

#: Root, tip and half width of the thumb drawn on the handle, below the string.
THUMB_ROOT, THUMB_TIP, THUMB_RADIUS = (0.95, -1.0), (3.75, -2.6), 0.55
#: Fingertip and knuckle of each curled finger drawn on the handle.
CURLED = (((2.2, -0.92), (6.15, -0.92)), ((2.7, -1.84), (5.9, -1.84)), ((3.2, -2.76), (5.0, -2.76)))
#: Half width of a curled finger.
CURLED_RADIUS = 0.44


def lengths(d: dict) -> list[float]:
    """Return the length of the pieces A, B and C.

    A carries the round handle behind its part of the finger.
    """
    return [d["handle"][0] + d["card_length"], d["card_length"], d["card_length"]]


def _rounded(corners: list[tuple[float, float, float]]) -> list[Point]:
    """Replace each right-angled corner by an arc with its own radius, or keep it sharp when the radius is zero."""
    points: list[Point] = []
    for index, (x, y, radius) in enumerate(corners):
        if not radius:
            points.append((x, y))
            continue
        before, after = corners[index - 1], corners[(index + 1) % len(corners)]
        into = [(a > b) - (a < b) for a, b in zip((x, y), before)]
        away = [(a > b) - (a < b) for a, b in zip(after, (x, y))]
        middle = [p - radius * i + radius * o for p, i, o in zip((x, y), into, away)]
        spokes = list(zip(middle, into, away))
        for step in range(9):
            turn = radians(90 * step / 8)
            across, along = (m - radius * o * cos(turn) + radius * i * sin(turn) for m, i, o in spokes)
            points.append((across, along))
    return points


def outline(d: dict, piece: int, inset: float = 0) -> list[Point]:
    """Return the outline of a piece from its own left edge.

    An inset moves the right and the lower edge inwards.
    """
    half = d["card_width"] / 2
    right, low = lengths(d)[piece] - inset, -half + inset
    if piece:
        tip = d["tip_corner"] - inset if piece == 2 else 0
        return _rounded([(0, low, 0), (right, low, tip), (right, half, tip), (0, half, 0)])
    end, wide, corner = d["handle"][0] - inset, d["handle"][1] / 2, d["handle_corner"]
    return _rounded(
        [
            (0, -wide + inset, corner),
            (end, -wide + inset, corner),
            (end, low, 0),
            (right, low, 0),
            (right, half, 0),
            (end, half, 0),
            (end, wide, corner),
            (0, wide, corner),
        ]
    )


def prints(d: dict) -> list[list[Point]]:
    """Return the pencil arcs of the fingerprint on C, measured from the left edge of C."""
    centre = d["card_length"] - d["string_end"][2]
    return [
        [(centre + radius * cos(radians(a)), radius * sin(radians(a))) for a in range(-reach, reach + 1, 10)]
        for radius, reach in ((0.65, 90), (0.93, 100), (1.21, 110))
    ]


def _strip(root: Point, tip: Point, radius: float, closed: bool) -> list[Point]:
    """Trace a strip with a round tip in short steps.

    A closed strip also has a round root.
    """
    length = hypot(tip[0] - root[0], tip[1] - root[1])
    along = ((tip[0] - root[0]) / length, (tip[1] - root[1]) / length)
    side = [length * n / 60 for n in range(61)]
    turns = [radians(a) for a in range(80, -90, -10)]
    local = [(s, radius) for s in side]
    local += [(length + radius * cos(a), radius * sin(a)) for a in turns]
    local += [(s, -radius) for s in reversed(side)]
    if closed:
        local += [(-radius * cos(a), -radius * sin(a)) for a in turns] + [(0, radius)]
    return [(root[0] + s * along[0] - t * along[1], root[1] + s * along[1] + t * along[0]) for s, t in local]


def _from_thumb(point: Point) -> float:
    """Return the distance of a point from the middle line of the drawn thumb."""
    span = (THUMB_TIP[0] - THUMB_ROOT[0], THUMB_TIP[1] - THUMB_ROOT[1])
    offset = (point[0] - THUMB_ROOT[0], point[1] - THUMB_ROOT[1])
    share = min(1.0, max(0.0, (offset[0] * span[0] + offset[1] * span[1]) / (span[0] ** 2 + span[1] ** 2)))
    return hypot(offset[0] - share * span[0], offset[1] - share * span[1])


def fist() -> list[list[Point]]:
    """Return the hand drawn on the handle: a thumb with its nail across three curled fingers.

    The fingers stop where the thumb covers them, as a child would draw them.
    """
    slope = ((THUMB_TIP[0] - THUMB_ROOT[0]) / 10, (THUMB_TIP[1] - THUMB_ROOT[1]) / 10)
    nail = (THUMB_TIP[0] - slope[0], THUMB_TIP[1] - slope[1])
    lines = [
        _strip(THUMB_ROOT, THUMB_TIP, THUMB_RADIUS, closed=False),
        _strip(nail, (THUMB_TIP[0] + slope[0] / 2, THUMB_TIP[1] + slope[1] / 2), 0.24, closed=True),
    ]
    for tip, knuckle in CURLED:
        run: list[Point] = []
        for point in _strip(tip, knuckle, CURLED_RADIUS, closed=True):
            if _from_thumb(point) > THUMB_RADIUS:
                run.append(point)
            elif run:
                lines.append(run)
                run = []
        if run:
            lines.append(run)
    return [line for line in lines if len(line) > 1]
