"""Model whole pasta tubes joined by a tape hinge and stopped by rim contact.

Purpose: Check the effect of removable card stops on the closing angle at one tabletop joint.
Scope: Treat the tubes as straight open cylinders and tape as an ideal in-plane hinge at the outer edge.
    The dimensions cover the stated diameter range. Ignore tape migration, crushed rims and variation in cut ends.
Usage: Run make model pasta-finger-joints or make render pasta-finger-joints from the repository root.
Outputs: Draw the straight control joint and unmounted card stops. Print the angle at first ideal contact with and
    without stops for each checked diameter.
Failure: Raise ValueError if the tape cannot span the opening, the stops touch in the starting position or
    the calculated contact points fail to coincide.
Used by: The shared Blender studio for illustrated lab, chapter and book openings.
"""

from math import atan, cos, degrees, sin

from geometry import cardboard_ring, check_length, mesh_extent
from studio import box, dimensions, light, material


def assemble() -> None:
    """Render the common starting position and verify both contact angles throughout the size range."""
    d = dimensions()
    length, opening = d["length"], d["opening"]
    bumper_length, bumper_width, bumper_height = d["bumper"]
    half = opening / 2
    if not 0 < d["wall"] < min(d["diameters"]) / 2 or not opening < d["tape_length"] < 2 * length + opening:
        raise ValueError("Check tube wall and tape length")
    if not 0 < bumper_length < length or not 0 < bumper_width < min(d["diameters"]) or bumper_height <= 0:
        raise ValueError("Each stop must fit and extend past the inside of a tube")

    pasta = material("Dry pasta", (0.90, 0.62, 0.20), (155, 175, 120), 0.08)
    paper = material("White paper", (0.94, 0.95, 0.92), (150, 200, 150), 0.03)
    card = material("Card stops", (0.48, 0.25, 0.12), (185, 140, 180), 0.10)
    tape = material("Blue tape", (0.18, 0.40, 0.70), (145, 145, 120), 0.03)
    wood = material("Tabletop", (0.50, 0.35, 0.24), (4, 20, 6), 0.03)
    box("Table", (0, 0, -0.5), (35, 30, 1), wood, 0)
    box("Paper", (0, 0, 0.015), (20, 14, 0.03), paper, 0)

    diameter = d["diameters"][1]
    radius = diameter / 2
    built = []
    for mark, x in (("A", -half - length), ("B", half)):
        tube = cardboard_ring(mark, (0, 0, 0), radius, d["wall"], length, pasta)
        tube.rotation_euler.y = atan(1) * 2
        tube.location = (x, 0, radius + 0.03)
        low, high = mesh_extent(tube, 0)
        check_length(f"Tube {mark}", high - low, length)
        built.append((low, high))
    check_length("Starting gap", built[1][0] - built[0][1], opening)
    box("Tape hinge", (0, -radius, radius + 0.03), (d["tape_length"], 0.055, 0.68), tape, 0.01)
    box("Tape on fixed tube", (-half - length / 2, 0, radius * 2 + 0.04), (0.7, 2.2, 0.03), tape, 0.01)
    for x in (-1.6, 1.6):
        box("Loose cardboard stop", (x, 1.85, bumper_height / 2 + 0.03), d["bumper"], card, 0.018)

    for size in d["diameters"]:
        angles = []
        for offset in (0, bumper_height):
            # The inside corners are each half a gap from the hinge and one combined width above it.
            reach = size + offset
            angle = 2 * atan(half / reach)
            hit_x = half * cos(angle) - reach * sin(angle)
            hit_y = half * sin(angle) + reach * cos(angle)
            check_length("Coincident stop x", hit_x, -half)
            check_length("Coincident stop y", hit_y, reach)
            angles.append(degrees(angle))
        if angles[1] >= angles[0]:
            raise ValueError("The stops should meet before the bare rims")
        print(f"Tube diameter {size:.2f} cm: bare {angles[0]:.1f} degrees, stops {angles[1]:.1f} degrees")

    light((-5, -8, 15), (0, 0, 0), 900, 12)
    light((4, 8, 12), (0, 0, 0), 600, 10)
