"""Check the double cone on both ruler tracks.

Purpose: Check support, floor clearance, stopping points and the change in axle height in both track layouts.
Scope: Model identical rigid cones rolled from semicircles on rulers that rest on two stacks of books.
Usage: Run make model cone-rolling-uphill from the repository root.
Outputs: Add the spread track to the opening scene and report axle heights at the start and the stop.
Failure: Raise ValueError if either layout loses contact or clearance or does not lower the axle on the way.
Used by: tools/studio.py during model checks and illustrated opening builds.
"""

from math import cos, hypot, pi, sin, sqrt

from geometry import mesh_object
from studio import box, dimensions, material


def axle_height(data: dict, at: float, far_gap: float) -> float:
    """Return the height of the cone tips above the floor when the axle is `at` cm from the low books."""
    radius = data["sector_radius"] / 2
    half = sqrt(data["sector_radius"] ** 2 - radius**2)
    cone_slope = radius / half
    length = data["baseline"]
    spread = (far_gap - data["near_gap"]) / (2 * length)
    base, rise = rail(data, spread)
    half_gap = data["near_gap"] / 2
    # A rail is tangent when the quadratic for its intersection with the cone has one root.
    taper = cone_slope * spread
    local_radius = radius - cone_slope * (half_gap + at * spread)
    quadratic = 1 + rise**2 - taper**2
    offset = local_radius * (sqrt(quadratic) - rise * taper) / (1 - taper**2)
    contact_x = (rise * offset - taper * local_radius) / quadratic + at
    contact_y = half_gap + contact_x * spread
    height = base + at * rise + offset
    if not (0 < contact_x < length and 0 < contact_y < half and height > radius):
        raise ValueError("Both rail contacts must stay on the cone and above the floor.")
    return height


def rail(data: dict, spread: float) -> tuple[float, float]:
    """Return the height of the ruler top at the low books and its rise for each centimetre."""
    extension = (data["ruler_length"] / hypot(1, spread) - data["baseline"]) / 2
    if extension < 2:
        raise ValueError("The rulers must rest at least 2 cm on both stacks.")
    # The low end lies on the books and the ruler leans on the front edge of the high books.
    rise = (data["high_books"] - data["low_books"]) / (data["baseline"] + extension)
    return data["low_books"] + data["ruler_thickness"] + rise * extension, rise


def travel(data: dict, far_gap: float) -> tuple[list[float], list[float]]:
    """Follow the falling axle from the start until the cone touches a stack of books."""
    radius, at = data["sector_radius"] / 2, data["start"]
    uphill = axle_height(data, at + 0.1, far_gap) < axle_height(data, at, far_gap)
    edge = (data["baseline"], data["high_books"]) if uphill else (0, data["low_books"])
    places, heights = [at], [axle_height(data, at, far_gap)]
    while hypot(edge[0] - places[-1], edge[1] - heights[-1]) > radius:
        places.append(places[-1] + (0.05 if uphill else -0.05))
        heights.append(axle_height(data, places[-1], far_gap))
        if heights[-1] >= heights[-2]:
            raise ValueError("The axle must keep falling until the books stop the cone.")
    return places, heights


def assemble() -> None:
    """Check both tracks from start to stop and show the spread track."""
    data = dimensions()
    radius = data["sector_radius"] / 2
    half = sqrt(data["sector_radius"] ** 2 - radius**2)
    length, start = data["baseline"], data["start"]
    for label, far_gap, uphill in (("Narrow", data["near_gap"], False), ("Wide", data["far_gap"], True)):
        places, heights = travel(data, far_gap)
        if (places[-1] > start) != uphill or heights[0] - heights[-1] < 0.3:
            raise ValueError(f"The {label.lower()} track does not give the intended direction or a readable drop.")
        print(f"{label} track from {start} to {places[-1]:.1f} cm, tips from {heights[0]:.2f} to {heights[-1]:.2f} cm.")
    gaps = [data["near_gap"] + step / 20 for step in range(160)]
    level = min(gaps, key=lambda gap: abs(axle_height(data, start + 1, gap) - axle_height(data, start - 1, gap)))
    print(f"The axle stays level near a gap of {level:.1f} cm.")

    half_gap = data["near_gap"] / 2
    splay = (data["far_gap"] - data["near_gap"]) / (2 * length)
    base, rise = rail(data, splay)
    width, thickness = data["ruler_width"], data["ruler_thickness"]
    extension = (data["ruler_length"] / hypot(1, splay) - length) / 2
    if data["far_gap"] + 2 * (width + extension * splay) > data["book_length"]:
        raise ValueError("The books must be wide enough for both rulers.")
    timber = material("Wooden rulers", (0.85, 0.66, 0.34), (11, 28, 12), 0.003)
    paper = material("Teal card cone", (0.06, 0.48, 0.44), (15, 15, 15), 0.002)
    seam = material("Yellow paper tape", (0.93, 0.70, 0.12), (15, 15, 15), 0.002)
    pages = material("White paper pages", (0.93, 0.90, 0.82), (15, 15, 15), 0.002)
    covers = [
        material("Teal card cover", (0.03, 0.36, 0.34), (15, 15, 15), 0.002),
        material("Red card cover", (0.62, 0.13, 0.09), (15, 15, 15), 0.002),
        material("Purple card cover", (0.30, 0.20, 0.55), (15, 15, 15), 0.002),
    ]
    oak = material("Oak floor", (0.90, 0.80, 0.66), (15, 15, 15), 0.002)
    box("Floor", (length / 2, 0, -0.5), (160, 160, 1), oak, 0)
    deep, long = data["book_width"], data["book_length"]
    for middle, tops in ((-deep / 2, (0, 2, 4)), (length + deep / 2, (0, 2, 4, 5))):
        for cover, bottom, top in zip(covers, tops, tops[1:], strict=False):
            for z in (bottom + 0.1, top - 0.1):
                box("Book cover", (middle, 0, z), (deep, long, 0.2), cover, 0)
            box("Book pages", (middle, 0, (bottom + top) / 2), (deep - 0.5, long - 0.5, top - bottom - 0.4), pages, 0)
    for side in (-1, 1):
        upper = [
            (x, side * (half_gap + splay * x + extra), base + rise * x)
            for extra in (0, width)
            for x in (-extension, length + extension)
        ]
        solid = upper + [(x, y, z - thickness) for x, y, z in upper]
        mesh_object(
            "Ruler",
            solid,
            [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)],
            timber,
        )
        for x in (1.1 - extension, length + extension - 1.1):
            strip = [
                (x + dx, side * (half_gap + splay * x + dy), base + rise * x + lift)
                for dy, lift in ((-1.4, -0.27), (-0.03, 0.03), (width + 0.03, 0.03), (width + 1.4, -0.27))
                for dx in (-0.8, 0.8)
            ]
            mesh_object("Paper tape strip", strip, [(0, 1, 3, 2), (2, 3, 5, 4), (4, 5, 7, 6)], seam)
    height = axle_height(data, start, data["far_gap"])
    steps = 96
    rim = [
        (start + radius * cos(2 * pi * index / steps), 0, height + radius * sin(2 * pi * index / steps))
        for index in range(steps)
    ]
    for side in (-1, 1):
        faces = [(index, (index + 1) % steps, steps) for index in range(steps)]
        if side < 0:
            faces = [face[::-1] for face in faces]
        mesh_object("Paper cone", [*rim, (start, side * half, height)], faces, paper)
    # The tape lies on both cones, so its edges sit closer to the axle than the rim.
    reach = 0.8
    lean = 1 - reach / half
    bands = [
        [(start + (x - start) * k, y, height + (z - height) * k) for x, _, z in rim]
        for k, y in ((lean + 0.012, -reach), (1.012, 0), (lean + 0.012, reach))
    ]
    mesh_object(
        "Tape seam",
        [point for band in bands for point in band],
        [
            (i + band, (i + 1) % steps + band, (i + 1) % steps + band + steps, i + band + steps)
            for band in (0, steps)
            for i in range(steps)
        ],
        seam,
    )
    print(f"Cone radius {radius:.2f} cm, half-length {half:.2f} cm, ruler overlap {extension:.2f} cm on each stack.")
