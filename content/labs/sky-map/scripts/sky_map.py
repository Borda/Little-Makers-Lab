"""Build the sky wheel with three paper star groups and a fixed horizon.

Purpose: Check how far each group travels from the paper pivot and how that compares to the taped card edge.
Scope: Show the tabletop model and its deliberately simplified horizon. The paper stars are original marks for comparing
    three distances from the centre. Their positions do not encode named constellations or actual observing times.
Usage: Run make model sky-map or make render sky-map from the repository root.
Outputs: Add the tested assembly, contrasting tabletop and lights to the scene and print the verified dimensions.
Failure: Report an error if a star exceeds the wheel, a group reaches the wrong side of the horizon or parts intersect.
Used by: The shared Blender studio and the local builds for the sky wheel lab.
"""

from math import hypot, isclose

from geometry import flat_disc, plan_stroke
from studio import box, dimensions, light, material


def assemble() -> None:
    """Measure the radii of the visible star paths and the mask offset."""
    d = dimensions()
    blue = material("Midnight card stock", (0.025, 0.09, 0.22), (13, 13, 25), 0.009)
    white = material("Pale ink", (0.95, 0.89, 0.73), (14, 14, 24), 0.003)
    gold = material("Yellow pencil", (1.0, 0.80, 0.30), (14, 14, 24), 0.003)
    orange = material("Warm horizon card", (0.76, 0.30, 0.09), (14, 13, 28), 0.009)
    table = material("Slate blue tabletop", (0.20, 0.29, 0.38), (5, 5, 8), 0.012)
    thickness = d["paper_thickness"]
    wheel = flat_disc("Sky wheel", (0, 0, thickness / 2), d["wheel_radius"], thickness, blue)
    crease = material("Paper crease", (0.10, 0.20, 0.38), (13, 13, 25), 0.003)
    tape = material("Yellow paper tape", (0.95, 0.62, 0.12), (13, 13, 25), 0.005)
    for end in ((9.9, 0.0), (0.0, 9.9)):
        plan_stroke("Crease", (-end[0], -end[1]), end, thickness, crease, 0.06)
    for end in ((0.4, 0.4), (0.4, -0.4)):
        plan_stroke("Centre cross", (-end[0], -end[1]), end, thickness + 0.004, white, 0.13)
    offset = d["horizon_offset"]
    depth = d["card_depth"]
    width = d["card_width"]
    card_thickness = d["card_thickness"]
    card = box(
        "Horizon card",
        (0, -offset - depth / 2, thickness + 0.025 + card_thickness / 2),
        (width, depth, card_thickness),
        orange,
        0.02,
    )
    edge = card.location.y + card.dimensions.y / 2
    if not isclose(edge, -offset, abs_tol=0.00001) or card.location.z - card.dimensions.z / 2 <= thickness + 0.012:
        raise ValueError("The fixed straight edge must clear the sky wheel at the stated offset")
    far_edge = -offset - depth
    if -far_edge <= d["wheel_radius"] + 1:
        raise ValueError("The taped edge must lie on the table, clear of the turning wheel")
    top = card.location.z + card.dimensions.z / 2
    for side in (-1, 1):
        x = side * d["tape_offset"]
        # Each strip runs from the card, down its outer face and onto the table.
        box("Tape on card", (x, far_edge + 0.7, top + 0.01), (d["tape_width"], 1.4, 0.02), tape, 0)
        box("Tape at edge", (x, far_edge - 0.01, top / 2), (d["tape_width"], 0.02, top + 0.02), tape, 0)
        box("Tape on table", (x, far_edge - 0.7, 0.01), (d["tape_width"], 1.4, 0.02), tape, 0)
    radii = []
    for group_index, group in enumerate(d["sky_groups"]):
        dots = [
            flat_disc(f"Group {group_index + 1} star", (x, y, thickness + 0.006), 0.3 if n == 0 else 0.22, 0.012, gold)
            for n, (x, y) in enumerate(group)
        ]
        for start, stop in zip(group, group[1:] + group[:1], strict=True):
            plan_stroke("Star line", start, stop, thickness + 0.004, gold, 0.12)
        outer = max(dot.location.xy.length for dot in dots)
        if outer + 0.3 >= wheel.dimensions.x / 2 or (outer + 0.3 > -edge) != (group_index == 2):
            raise ValueError(f"Group {group_index + 1} has an unexpected horizon crossing or leaves the wheel")
        # At the outer star's lowest point, the card covers the full width of its track.
        if outer >= width / 2 or outer >= offset + depth or not isclose(outer, hypot(*group[0]), abs_tol=0.00001):
            raise ValueError(f"Group {group_index + 1} does not match the marked outer guide star")
        radii.append(round(outer, 2))
    print(f"Sky wheel fit: star paths {radii} cm, straight edge {offset:g} cm from the pivot, 0.025 cm paper clearance")
    box("Tabletop", (0, 0, -1), (80, 65, 2), table, 0.2)
    light((-15, -12, 30), (0, 0, 0), 6500, 20)
    light((16, 5, 19), (0, 0, 0), 3500, 18)
