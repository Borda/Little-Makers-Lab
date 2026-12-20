"""Measure the slit pattern and model paper loops for a tabletop comparison.

Purpose: Check the bridge dimensions and maximum possible opening length for two equal cards with one cut changed.
Scope: Dimensions are in centimetres. The circular view maps the exact projected opening edge length to a polygon.
    The irregular outer ribbon is illustrative. Crease stiffness, paper tearing and physical gauge passage are unmodelled.
Usage: Run make model walk-through-card or make render walk-through-card from the repository root.
Outputs: Add both ideal loops and three exact card gauges to the studio and log the unstretched boundary lengths.
Failure: Raise an error on an interrupted edge, wrong cutting intervals, inconsistent boundary length or incorrect gauge size.
Used by: The guide's illustrated opening and its geometry proof.
"""

from math import cos, dist, pi, sin

from geometry import check_length, mesh_extent, mesh_object
from studio import box, dimensions, light, material


def _opening_boundary(length: int, reach: int, cuts: list[int]) -> list[tuple[int, int]]:
    """Trace both sides of the central slit between the two preserved end bridges."""
    if not 0 < cuts[0] < cuts[-1] < length:
        raise ValueError(f"Opening breaks the end of the card: {cuts}")
    upper = [point for cut in cuts for point in ((cut, 0), (cut, reach), (cut, 0))]
    lower = [point for cut in reversed(cuts) for point in ((cut, 0), (cut, -reach), (cut, 0))]
    # Both sides of a zero-width slit occupy the same coordinates before the paper opens.
    return upper + lower


def assemble() -> None:
    """Check the altered cut, the uncut bridges and the gauges' geometric limits."""
    data = dimensions()
    length, width, bridge, pitch = (data[key] for key in ("length", "width", "bridge", "pitch"))
    reach = int(width / 2 - bridge)
    folded_cuts = list(range(bridge, length, pitch * 2))
    edge_cuts = list(range(bridge + pitch, length, pitch * 2))
    check_length("Uncut strip at each cut stop", width / 2 - reach, 1)
    check_length("End bridge at left", folded_cuts[0], 1)
    check_length("End bridge at right", length - folded_cuts[-1], 1)
    cut_order = sorted(folded_cuts + edge_cuts)
    if cut_order != list(range(1, 18, 2)):
        raise ValueError(f"Unexpected alternating cutting order: {cut_order}")
    paper = material("Leaf green paper", (0.53, 0.79, 0.35), (5, 5, 5), 0.017)
    cutouts = [folded_cuts, [x for x in folded_cuts if x != length // 2]]
    for index, (cuts, expected) in enumerate(zip(cutouts, (92, 80), strict=True)):
        boundary = _opening_boundary(length, reach, cuts)
        perimeter = sum(dist(p, q) for p, q in zip(boundary, boundary[1:] + boundary[:1], strict=True))
        check_length("Boundary perimeter", perimeter, expected)
        sides = 144
        radius = perimeter / (2 * sides * sin(pi / sides))
        angles = [2 * pi * i / sides for i in range(sides)]
        inner = [(radius * cos(a), radius * sin(a), data["paper_thickness"]) for a in angles]
        outer = [
            ((radius + 0.8) * cos(a), (radius + 0.8) * sin(a), data["paper_thickness"] + 1.3 * sin(a * len(cuts)) ** 2)
            for a in angles
        ]
        check_length(
            "Rendered inner edge", sum(dist(p, q) for p, q in zip(inner, inner[1:] + inner[:1], strict=True)), expected
        )
        ribbon = mesh_object(
            "Opened paper loop",
            inner + outer,
            [(i, (i + 1) % sides, (i + 1) % sides + sides, i + sides) for i in range(sides)],
            paper,
        )
        ribbon.hide_render = bool(index)
        ribbon.location.x = 35 * index
        print(f"Loop {index + 1}: {len(cuts)} fold-side slits, continuous cut edge {perimeter} cm.")
    card = material("Card gauges", (0.85, 0.73, 0.54), (4, 4, 4), 0.012)
    height = data["gauge_height"]
    widths = data["gauge_widths"]
    if not 80 < 2 * (height + widths[-1]) < 92:
        raise ValueError("The largest gauge does not separate the two geometric limits")
    for pos, span in enumerate(widths):
        gauge = box("Card gauge", (0, 27 + 17 * pos, 0.025), (span, height, 0.05), card, 0)
        gauge.hide_render = True
        left, right = mesh_extent(gauge, 0)
        down, up = mesh_extent(gauge, 1)
        check_length("Gauge width", right - left, span)
        check_length("Gauge height", up - down, 14)
    print(f"Gauge perimeters {[2 * (height + span) for span in widths]} cm.")
    worktop = material("Table surface", (0.29, 0.22, 0.16), (0.25, 4, 4), 0.008)
    box("Table surface", (0, 0, -0.5), (120, 120, 1), worktop, 0)
    light((-8, -9, 20), (0, 0, 0), 1600, 18)
    light((10, 7, 16), (0, 0, 0), 900, 12)
