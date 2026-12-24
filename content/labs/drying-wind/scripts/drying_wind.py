"""Model the two taped papers, their equal wet stripes and the fanning card before a trial.

Purpose: Compare the two test stations visually and check the paper, stripe and fan positions.
Scope: Read centimetres from out/geometry.json. Both stripes are shown wet at full length.
    Drying time and the length left after fanning require a physical trial.
Usage: Run make model drying-wind or make render drying-wind from the repository root.
Outputs: Add ruled papers, tape, wet stripes and the resting cardboard to the shared studio.
    Print the gap, the stripe length and the room for the card at its fanning distance.
Failure: Raise ValueError if a stripe leaves its paper or the card misses the gap between the papers.
Used by: tools/studio.py during model preparation and publication.
"""

from math import isclose

import bpy
from studio import box, dimensions, light, material


def _extent(obj, axis):
    """Measure the world-space limits of the object along one axis."""
    bpy.context.view_layer.update()
    values = [(obj.matrix_world @ vertex.co)[axis] for vertex in obj.data.vertices]
    return min(values), max(values)


def _station(x, d, paints):
    """Tape one ruled paper to the table and paint its top line."""
    paper, wet, pencil, tape = paints
    width, length, top = d["paper_width"], d["paper_length"], d["paper_thickness"]
    sheet = box("Coloured paper", (x, 0, top / 2), (width, length, top), paper, 0)
    first = d["line_spacing"] * (d["line_count"] - 1) / 2
    for row in range(d["line_count"]):
        y = first - row * d["line_spacing"]
        box("Pencil line", (x, y, top + 0.016), (d["line_length"], 0.09, 0.008), pencil, 0)
    stripe = box("Wet stripe", (x, first, top + 0.005), (d["line_length"], d["stripe_width"], 0.01), wet, 0)
    for side in (-1, 1):
        box("Tape", (x, side * length / 2, top + 0.02), (4, 1.8, 0.02), tape, 0)
    for axis in (0, 1):
        outer, inner = _extent(sheet, axis), _extent(stripe, axis)
        if not outer[0] < inner[0] < inner[1] < outer[1]:
            raise ValueError("Keep the wet stripe inside its paper")
    return sheet, stripe


def assemble() -> None:
    """Lay matching papers apart with the cardboard resting between them."""
    d = dimensions()
    paints = (
        material("Coral coloured paper", (0.66, 0.15, 0.075), (30, 30, 30), 0.004),
        material("Darkened wet paper", (0.15, 0.022, 0.01), (30, 30, 30), 0.002),
        material("Graphite pencil line", (0.02, 0.03, 0.05), (20, 20, 20), 0),
        material("Cream paper tape", (0.86, 0.74, 0.42), (20, 20, 20), 0.002, finish="tape"),
    )
    centre = (d["paper_gap"] + d["paper_width"]) / 2
    (left, stripe_a), (right, stripe_b) = (_station(side * centre, d, paints) for side in (-1, 1))
    size, thickness = d["fan_width"], d["fan_thickness"]
    cardboard = material("Brown cardboard", (0.56, 0.33, 0.14), (12, 12, 12), 0.01)
    fan = box("Fanning cardboard", (0, 0, thickness / 2), (size, size, thickness), cardboard, 0.04)
    inner_left, inner_right = _extent(left, 0)[1], _extent(right, 0)[0]
    gap = inner_right - inner_left
    lengths = [hi - lo for lo, hi in (_extent(stripe_a, 0), _extent(stripe_b, 0))]
    fan_limits = _extent(fan, 0)
    if not (
        isclose(gap, d["paper_gap"], abs_tol=1e-4)
        and all(isclose(length, d["line_length"], abs_tol=1e-4) for length in lengths)
        and inner_left < fan_limits[0] < fan_limits[1] < inner_right
        and d["fan_distance"] < gap - d["fan_distance"]
    ):
        raise ValueError("Keep equal stripes and hold the cardboard nearer to the fanned paper")
    print(f"Papers {gap:g} cm apart; wet stripes {lengths[0]:g} and {lengths[1]:g} cm long")
    print(f"Cardboard {d['fan_distance']:g} cm from the fanned paper and {gap - d['fan_distance']:g} cm from the other")
    table = material("Light grey tabletop", (0.63, 0.67, 0.72), (8, 8, 8), 0.02)
    box("Table", (0, 0, -0.5), (103, 85, 1), table, 0.3)
    light((-20, -17, 36), (0, 0, 0), 12000, 25)
    light((25, 13, 30), (0, 0, 0), 6200, 29)
