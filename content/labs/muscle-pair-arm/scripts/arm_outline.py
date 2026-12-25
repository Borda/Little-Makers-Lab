"""Trace the shoulder with its upper arm and the forearm with a pointing hand.

Purpose: Give the model, the cutting sheet and the step drawings one outline.
Scope: Points in centimetres. The pin axis is the origin, the fingertip points along x and cross A lies along y.
"""

from math import cos, radians, sin


def arc(centre: tuple, radius: float, start: float, end: float, count: int = 24) -> list[tuple]:
    """Return points on a circular arc between two angles in degrees."""
    steps = [radians(start + (end - start) * i / count) for i in range(count + 1)]
    return [(centre[0] + radius * cos(a), centre[1] + radius * sin(a)) for a in steps]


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


def upper_arm(d: dict) -> list[tuple]:
    """Return the glued piece: round elbow, sleeve, shoulder, neckline and the side of the shirt."""
    r, edge, low, high = d["elbow_radius"], -d["torso_edge"], -d["torso_low"], d["shoulder_high"]
    top = smooth([(0, r), (-3, 1.85), (-6.8, 1.9), (-9.3, high - 0.12), (edge + 1.8, high)])
    neck = arc((edge, high), 1.8, 0, -90, 12)
    side = smooth([(-9.7, low), (-9.45, -4.4), (-8.7, -2.6), (-7.4, -1.95), (-5, -1.85), (-2.5, -1.85), (0, -r)])
    return [*arc((0, 0), r, -90, 90), *top[1:], *neck[1:], (edge, low), *side[:-1]]


def forearm(d: dict) -> list[tuple]:
    """Return the moving piece: round elbow, tapered forearm and a fist with one pointing finger."""
    r, half = d["elbow_radius"], 0.55
    tip = (d["fingertip"] - half, 0)
    low = smooth(
        [
            (0, -r),
            (2.5, -1.8),
            (5, -1.32),
            (6.1, -1.2),
            (6.7, -1.65),
            (7.5, -1.85),
            (8.2, -1.6),
            (8.45, -1),
            (8.2, -half),
        ]
    )
    high = smooth([(8, half), (7.7, 1.15), (7.1, 1.42), (6.4, 1.3), (5.8, 1.2), (5, 1.32), (2.5, 1.8), (0, r)])
    return [*low, *arc(tip, half, -90, 90, 14), *high, *arc((0, 0), r, 90, 270)[1:-1]]


def seams() -> list[list[tuple]]:
    """Return the drawn armhole and cuff of the shirt."""
    return [smooth([(-9.9, 2.36), (-9.35, 0.3), (-8.85, -2.85)]), [(-2.8, 1.85), (-2.8, -1.85)]]


def creases() -> list[list[tuple]]:
    """Return the drawn lines of the thumb and the three curled fingers."""
    return [
        smooth([(7.95, 0.58), (7.4, 0.72), (6.8, 0.6)]),
        [(8.2, -0.55), (7.2, -0.55)],
        [(8.42, -1.0), (7.25, -0.98)],
        [(8.15, -1.42), (7.35, -1.38)],
    ]
