"""Trace one flat hand with a fixed thumb and little finger and three fingers on a common hinge line.

Purpose: Give the model, the cutting sheet and the step drawings one outline.
Scope: Points in centimetres. The fingers point along x, the thumb along y and the hinge line is x = 0.
"""

from math import cos, hypot, radians, sin


def arc(centre: tuple, radius: float, start: float, end: float, count: int = 14) -> list[tuple]:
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


def digit(root: tuple, angle: float, length: float, widths: tuple) -> list[tuple]:
    """Return a tapered finger with a round tip, from its right edge at the root round to its left edge."""
    base, tip = widths[0] / 2, widths[1] / 2
    local = [(0, -base), *arc((length - tip, 0), tip, -90, 90), (0, base)]
    c, s = cos(radians(angle)), sin(radians(angle))
    return [(root[0] + x * c - y * s, root[1] + x * s + y * c) for x, y in local]


def moving(d: dict, index: int) -> list[tuple]:
    """Return finger A, B or C in front of the hinge line."""
    pitch, tip = d["lane_pitch"], d["finger_tip_width"] / 2
    y, length, notch = (1 - index) * pitch, d["finger_lengths"][index], d["notch"]
    # Each edge is one straight cut from the notch to the round tip.
    half = pitch / 2 - (pitch / 2 - tip) * notch / (length - tip + notch)
    return [(0, y - half), *arc((length - tip, y), tip, -90, 90), (0, y + half)]


def fixed(d: dict) -> list[tuple]:
    """Return the part glued to the board: palm, wrist, thumb and little finger, up to the hinge line."""
    pitch, notch = d["lane_pitch"], d["notch"]
    a, b, c = (moving(d, i) for i in range(3))
    palm, end = -d["palm_length"], -d["palm_length"] - d["wrist_length"]
    side = 1.5 * pitch
    thumb = digit((palm + 1.5, 3.3), 47, 6.9, (2.6, 1.9))
    little = digit((-1.2, -side - 1.15), -9, 6.3, (2.2, 1.7))
    heel = smooth([little[1], (-2.4, -side - 2.6), (-5.4, -side - 2.2), (palm, -4.5), (palm - 1, -4.2), (end, -4.2)])
    root = smooth([(end, 2.9), (palm - 0.9, 2.9), (palm + 0.6, 3.7), thumb[-2]])
    web = smooth([thumb[1], (-4.35, 4.35), (-3.2, 3.95), (-1.8, side), a[-1]])
    # Walk from the outer edge of A over both notches to C, along the little finger, wrist and thumb and back.
    return [
        a[0],
        (-notch, pitch / 2),
        b[-1],
        b[0],
        (-notch, -pitch / 2),
        c[-1],
        c[0],
        (-notch, -side),
        *reversed(little[2:-1]),
        *heel,
        *root,
        *reversed(thumb[2:-2]),
        *web,
    ]


def silhouette(d: dict) -> list[tuple]:
    """Return the whole cutting line of the hand."""
    outline, a, b, c = fixed(d), *(moving(d, i) for i in range(3))
    # The first seven points are the ends of the three hinge lines and the notches between them.
    points = [*reversed(a), outline[1], *reversed(b), outline[4], *reversed(c), *outline[7:]]
    return [p for p, q in zip(points, [points[-1], *points]) if hypot(p[0] - q[0], p[1] - q[1]) > 1e-6]
