"""Build the offline cardboard rolling model for the balloon listening worksheet.

Purpose: Let maintainers inspect the six equal contact sides and the single-turn distance along a level track.
Scope: Resolve regular hexagon and paper-track dimensions in centimetres and build a tabletop scene without loose metal or latex.
Usage: Run make model nut-in-balloon to check geometry or build the illustrated lab to render the opening.
Outputs: Provide the shared studio with the model and print the length of one turn and the number of contacts.
Failure: Raise an error if the roll cannot fit the paper track or the resting edge misses it.
Used by: Standalone proofing and opening artwork. The model checks distance, leaving the timing and acoustic comparison to their own evidence.
"""

from math import cos, dist, pi, sin

from geometry import check_length, mesh_extent, mesh_object
from studio import box, dimensions, light, material


def assemble() -> None:
    """Check that the six equal edges fit one turn along the paper."""
    d = dimensions()
    side, thickness = d["side"], d["thickness"]
    length, width = d["track"]
    if length <= 6 * side or width <= thickness:
        raise ValueError("The paper needs free space beyond the turn and both faces")
    hexagon = material("Ochre cardboard", (0.77, 0.49, 0.23), (20, 20, 21), 0.014)
    paper = material("Warm white paper", (0.92, 0.89, 0.77), (25, 25, 25), 0.004)
    ink = material("Blue ink", (0.13, 0.28, 0.52), (40, 40, 40), 0.006)
    table = material("Teal table", (0.09, 0.27, 0.29), (11, 11, 11), 0.008)

    inradius = side * cos(pi / 6)
    edge_start = -3 * side
    axis_x = edge_start + side / 2
    points = [(axis_x + side * cos(pi * index / 3), inradius + side * sin(pi * index / 3)) for index in range(6)]
    for index in range(6):
        check_length("Contact side", dist(points[index - 1], points[index]), side)
    vertices = [(x, y, z + 0.05) for y in (-thickness / 2, thickness / 2) for x, z in points]
    faces = [tuple(range(6)), tuple(reversed(range(6, 12)))]
    for index in range(6):
        next_index = (index + 1) % 6
        faces.append((index, index + 6, next_index + 6, next_index))
    card = mesh_object("Six-sided cardboard model", vertices, faces, hexagon)
    box("Starting-edge mark", (axis_x, -thickness / 2, 0.47), (side * 0.72, 0.025, 0.23), ink, 0)
    track = box("Paper track", (0, 0, 0.025), (length, width, 0.05), paper, 0)
    check_length("Starting edge contacts paper", mesh_extent(card, 2)[0], mesh_extent(track, 2)[1])
    for step in (0, 6):
        box("Track mark", (edge_start + step * side, 0, 0.056), (0.14, width * 0.85, 0.012), ink, 0)
    print(f"Six contact sides of {side:g} cm; one turn covers {6 * side:g} cm on a {length:g} cm track")
    box("Table", (0, 0, -0.5), (140, 90, 1), table, 0)
    light((-20, -14, 30), (0, 0, 0), 10200, 13)
    light((17, 11, 22), (0, 0, 0), 6100, 14)
