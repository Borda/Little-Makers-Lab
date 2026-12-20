"""Check both arrangements of a double cone on inclined rails.

Purpose: Check support and the change in axle height in both track layouts.
Scope: Model identical rigid cones rolled from semicircles and supported by straight edges.
Usage: Run make model cone-rolling-uphill from the repository root.
Outputs: Add the splayed setup to the opening scene and report axle heights at both marks.
Failure: Raise ValueError if either layout loses contact, clearance or its intended height change.
Used by: tools/studio.py during model checks and illustrated opening builds.
"""

from itertools import pairwise
from math import cos, hypot, pi, sin, sqrt

from geometry import mesh_object
from studio import box, dimensions, material


def assemble() -> None:
    """Check both rails for tangency across the measured span and show the splayed setup."""
    data = dimensions()
    length = data["baseline"]
    near, far = data["marks"]
    low, high = data["low_height"], data["high_height"]
    radius = data["sector_radius"] / 2
    half = sqrt(data["sector_radius"] ** 2 - radius**2)
    cone_slope = radius / half
    rise = (high - low) / length
    half_gap = data["near_gap"] / 2

    def support(at: float, spread: float) -> float:
        # A rail is tangent when the quadratic for its intersection with the cone has one root.
        taper = cone_slope * spread
        local_radius = radius - cone_slope * (half_gap + at * spread)
        quadratic = 1 + rise**2 - taper**2
        offset = local_radius * (sqrt(quadratic) - rise * taper) / (1 - taper**2)
        contact_x = (rise * offset - taper * local_radius) / quadratic + at
        contact_y = half_gap + contact_x * spread
        height = low + at * rise + offset
        if not (0 < contact_x < length and 0 < contact_y < half and height > radius):
            raise ValueError("Both rail contacts must stay on the cone and above the floor.")
        return height

    splay = (data["far_gap"] - data["near_gap"]) / (2 * length)
    for label, spread, expected_direction in (("Parallel", 0.0, 1), ("Splayed", splay, -1)):
        positions = [near + (far - near) * step / 24 for step in range(25)]
        heights = [support(at, spread) for at in positions]
        if any((next_height - height) * expected_direction <= 0 for height, next_height in pairwise(heights)):
            raise ValueError(f"{label} rails do not give the intended slope of the axle.")
        print(f"{label} axle heights {heights[0]:.2f} cm and {heights[-1]:.2f} cm.")

    width = data["ruler_width"]
    thickness = data["ruler_thickness"]
    timber = material("Wooden rulers", (0.85, 0.66, 0.34), (11, 28, 12), 0.003)
    kraft = material("Cardboard blocks", (0.52, 0.31, 0.15), (13, 19, 17), 0.008)
    paper = material("Blue card cone", (0.13, 0.44, 0.63), (15, 15, 15), 0.002)
    seam = material("Yellow joining tape", (0.93, 0.70, 0.12), (15, 15, 15), 0.002)
    ruler_span = hypot(length, splay * length)
    extension = length * (data["ruler_length"] / ruler_span - 1) / 2
    if extension < 0:
        raise ValueError("The rulers must reach both supports.")
    for side in (-1, 1):
        outline = [(0, half_gap, low), (length, data["far_gap"] / 2, high)]
        top = [
            (x, side * (half_gap + splay * x + extra), low + rise * x)
            for extra in (0, width)
            for x in (-extension, length + extension)
        ]
        solid = top + [(x, y, z - thickness) for x, y, z in top]
        mesh_object(
            "Ruler",
            solid,
            [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)],
            timber,
        )
        for x, y, height in outline:
            support_height = height - thickness
            box(
                "Cardboard support",
                (x, side * (y + width / 2), support_height / 2),
                (1.4, width + 0.25, support_height),
                kraft,
                0,
            )
    height = support(near, splay)
    steps = 96
    rim = [
        (near + radius * cos(2 * pi * index / steps), 0, height + radius * sin(2 * pi * index / steps))
        for index in range(steps)
    ]
    for side in (-1, 1):
        faces = [(index, (index + 1) % steps, steps) for index in range(steps)]
        if side < 0:
            faces = [face[::-1] for face in faces]
        mesh_object("Paper cone", [*rim, (near, side * half, height)], faces, paper)
    tape = [(x, side * 0.3, z) for side in (-1, 1) for x, _, z in rim]
    mesh_object(
        "Tape seam",
        tape,
        [(i, (i + 1) % steps, (i + 1) % steps + steps, i + steps) for i in range(steps)],
        seam,
    )
    print(f"Cone radius {radius:.2f} cm, half-length {half:.2f} cm, supported ruler span {ruler_span:.2f} cm.")
