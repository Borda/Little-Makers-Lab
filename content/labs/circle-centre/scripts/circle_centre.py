"""Build the traced circle beside its lid and check the ideal folds and ruler distances.

Purpose: Model a circle cut from a lid tracing and verify the four distances measured with a ruler.
Scope: Dimensions are centimetres. The opening shows an unmarked disc and lid so it leaves the
    centre to be discovered. The numeric checks use exact diameters, an example guess and a
    hypothetical short cut.
Usage: Run make model circle-centre or make lab circle-centre from the project root.
Outputs: Add the circular parts and their contrasting worktop to the shared studio scene.
Failure: Raise ValueError if the tracing and lid differ in size or the distances do not distinguish
    the example guess from the crossing.
Used by: tools/studio.py when checking the model or rendering the illustrated card.
"""

from math import cos, radians, sin

from geometry import check_length, flat_disc, mesh_extent
from mathutils import Vector
from studio import box, dimensions, light, material


def assemble() -> None:
    """Check all four rim points, the example guess and the short cut before lighting the scene."""
    d = dimensions()
    diameter = d["diameter"]
    radius = diameter / 2
    distance = radius + 1
    paper_height = d["paper_thickness"]
    lid_height = d["lid_thickness"]
    paper = material("Pale tracing paper", (0.95, 0.88, 0.65), (28, 28, 22), 0.008)
    lid = material("Deep teal lid", (0.032, 0.35, 0.39), (10, 10, 10), 0.005)
    rim = material("Teal lid rim", (0.086, 0.55, 0.57), (10, 10, 10), 0.005)
    centre = Vector((-distance, 0, paper_height))
    disc = flat_disc(
        "Unmarked paper tracing", (centre.x, centre.y, centre.z - paper_height / 2), radius, paper_height, paper
    )
    pattern = flat_disc("Round lid", (distance, 0, lid_height / 2), radius, lid_height, rim)
    flat_disc("Lid inset", (distance, 0, lid_height + 0.014), radius - 0.35, 0.028, lid)
    for part in (disc, pattern):
        left, right = mesh_extent(part, 0)
        check_length(f"{part.name} diameter", right - left, diameter)

    # The endpoints of crossed diameters give separate places to measure the same distance.
    first, second = map(radians, d["fold_angles"])
    if abs(sin(second - first)) < 0.5:
        raise ValueError("The ideal demonstration folds need well-separated directions")
    guess = centre + Vector((*d["guess_offset"], 0))
    from_guess = []
    for direction in (first, second):
        axis = Vector((cos(direction), sin(direction), 0))
        for side in (-1, 1):
            endpoint = centre + side * radius * axis
            check_length("distance from the crossing to a crease end", (endpoint - centre).length, radius)
            from_guess.append((endpoint - guess).length)
    spread = max(from_guess) - min(from_guess)
    if spread < 1:
        raise ValueError("The example guess must give clearly different distances")

    shortfall = d["shortfall"]
    if not 0 < shortfall < radius:
        raise ValueError("The short cut must move a rim point towards the centre")
    short_endpoint = centre + (radius - shortfall) * Vector((1, 0, 0))
    check_length("gap at short cut", radius - (short_endpoint - centre).length, shortfall)
    print(f"Tracing and lid diameter {diameter:g} cm; four distances {radius:g} cm; short-cut gap {shortfall:g} cm")
    print(f"From the example guess {min(from_guess):.1f} to {max(from_guess):.1f} cm")

    worktop = material("Grey-blue painted worktop", (0.36, 0.50, 0.58), (4, 20, 25), 0.012)
    box("Indoor worktop", (0, 0, -0.75), (120, 110, 1.5), worktop, 0.12)
    light((-20, -12, 30), (0, 0, 0), 9500, 22)
    light((22, 14, 27), (0, 0, 0), 5500, 20)
