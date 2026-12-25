"""Trace the upper arm in its short sleeve and the forearm with an open hand.

Purpose: Give the model, the cutting sheet and the step drawings one outline.
Scope: Points in centimetres. The pin axis is the origin. Each piece points along x, away from the elbow.
"""

from math import cos, radians, sin


def smooth(points: list[tuple], count: int = 8) -> list[tuple]:
    """Pass a Catmull-Rom curve through the points."""
    ends = [points[0], *points, points[-1]]
    curve = []
    for a, b, c, d in zip(ends, ends[1:], ends[2:], ends[3:]):
        for i in range(count):
            t = i / count
            curve.append(
                tuple(
                    0.5
                    * (2 * q + (r - p) * t + (2 * p - 5 * q + 4 * r - s) * t * t + (3 * q - p - 3 * r + s) * t * t * t)
                    for p, q, r, s in zip(a, b, c, d)
                )
            )
    return [*curve, points[-1]]


def elbow(radius: float, count: int = 24) -> list[tuple]:
    """Return the round end from its upper side round to its lower side, without either end point."""
    steps = [radians(90 + 180 * i / count) for i in range(1, count)]
    return [(radius * cos(a), radius * sin(a)) for a in steps]


def upper_arm(d: dict) -> list[tuple]:
    """Return the glued piece: round elbow, bare arm and a short sleeve that ends at the shoulder."""
    r, (hem, end) = d["elbow_radius"], d["sleeve"]
    low = smooth([(0, -r), (2, -1.95), (hem, -2.05)])
    high = smooth([(hem, 2.05), (2, 1.95), (0, r)])
    shoulder = smooth([(end - 0.5, -2.75), (end + 0.25, -1.5), (end + 0.4, 0), (end + 0.25, 1.5), (end - 0.5, 2.75)])
    return [*low, (hem, -2.45), *shoulder, (hem, 2.45), *high, *elbow(r)]


def stripes(d: dict) -> list[list[tuple]]:
    """Return the drawn hem and stripes across the sleeve."""
    hem, end = d["sleeve"]
    rows = []
    for x in (hem + 0.7, hem + 1.9, hem + 3.1, hem + 4.3):
        half = 2.45 + 0.3 * (x - hem) / (end - 0.5 - hem)
        rows.append(smooth([(x, -half), (x + 0.2, 0), (x, half)], 6))
    return rows


def forearm(d: dict) -> list[tuple]:
    """Return the moving piece: round elbow, tapered forearm and an open hand with its thumb to the side."""
    r, tip = d["elbow_radius"], d["fingertip"]
    little = smooth([(0, -r), (2.5, -1.9), (5, -1.65), (7.2, -1.4), (8.4, -1.42), (9.5, -1.95), (10.6, -2.3)])
    fingers = [
        *smooth([(11.7, -2.5), (12.35, -2.4), (12.6, -1.95), (12.4, -1.5), (11.75, -1.25)], 5),
        *smooth([(13.1, -1.4), (13.75, -1.2), (13.95, -0.7), (13.75, -0.25), (12.5, -0.05)], 5),
        *smooth([(tip - 0.5, 0), (tip - 0.15, 0.2), (tip, 0.6), (tip - 0.15, 1), (tip - 0.5, 1.18), (12.5, 1.2)], 5),
        *smooth([(13, 1.35), (13.6, 1.5), (13.75, 1.95), (13.5, 2.35), (12.8, 2.4)], 5),
    ]
    thumb = smooth([(11.2, 2.2), (10.75, 2.35), (11.35, 2.75), (11.85, 3), (11.8, 3.4), (11.3, 3.42), (10, 2.75)])
    high = smooth([(10, 2.75), (9, 1.9), (8.2, 1.42), (7.2, 1.4), (5, 1.65), (2.5, 1.9), (0, r)])
    return [*little, *fingers, *thumb, *high[1:], *elbow(r)]


def creases() -> list[list[tuple]]:
    """Return the drawn lines between the fingers and at the base of the thumb."""
    return [
        [(11.75, -1.25), (10.9, -1.15)],
        [(12.5, -0.05), (11, 0)],
        [(12.5, 1.2), (11, 1.12)],
        smooth([(10.75, 2.35), (10.1, 1.7), (9.2, 1.1)], 6),
    ]


def turned(points: list[tuple], angle: float) -> list[tuple]:
    """Turn points about the pin by an angle in degrees, anticlockwise."""
    c, s = cos(radians(angle)), sin(radians(angle))
    return [(c * x - s * y, s * x + c * y) for x, y in points]
