"""Build the shoebox, circular opening and hanging paper target.

Purpose: Check the target alignment, support clearance and marked trial distances.
Scope: Dimensions are centimetres. The shoebox is modelled in its resting state and the
    books are represented by rectangular volumes. Flex, air motion and tissue response are unmeasured.
Usage: Run make model air-vortex-cannon or make render air-vortex-cannon from the repository root.
Outputs: Report the opening diameter and the three start distances and leave the nearest setup in Blender.
Failure: Raise if the opening is obstructed, the target cannot reach its line, or the ruler cannot span the books.
Used by: The studio for the standalone card and its chapter thumbnail.
"""

from geometry import cardboard_ring, check_length, mesh_extent
from studio import box, dimensions, light, material


def assemble() -> None:
    """Place the tissue on the centreline and measure each distance from the box face."""
    d = dimensions()
    length, width, height, wall = (d[key] for key in ("length", "width", "height", "wall"))
    kraft = material("Shoe box kraft", (0.50, 0.28, 0.13), (11, 11, 11), 0.01)
    dark = material("Cardboard hole edge", (0.32, 0.16, 0.06), (6, 6, 6), 0.008)
    gold = material("Seam tape", (0.98, 0.62, 0.08), (11, 11, 11), 0.004)
    teal = material("Books", (0.04, 0.26, 0.30), (8, 8, 8), 0.01)
    pale = material("Book pages", (0.81, 0.74, 0.60), (21, 21, 21), 0.005)
    red = material("Coloured tissue", (0.71, 0.12, 0.07), (12, 12, 12), 0.006)

    for z in (wall / 2, height - wall / 2):
        box("Floor or lid", (-length / 2, 0, z), (length, width, wall), kraft, 0.025)
    for y in (-(width - wall) / 2, (width - wall) / 2):
        box("Long wall", (-length / 2, y, height / 2), (length, wall, height), kraft, 0.015)
        box("Tape over lid seam", (-length / 2, y * 1.012, height - 1), (length, 0.06, 1.2), gold, 0.01)
    box("Tap panel", (-length + wall / 2, 0, height / 2), (wall, width, height), kraft, 0.01)

    # Deform only the outside of a cardboard ring into a rectangle for the opening wall.
    radius = d["opening"] / 2
    face = cardboard_ring("Outlet panel", (0, 0, 0), 1.5 * radius, 0.5 * radius, wall, dark)
    for vertex in face.data.vertices[:128]:
        x, y, z = vertex.co
        scale = 1 / max(abs(x) / (height / 2), abs(y) / (width / 2))
        vertex.co = (x * scale, y * scale, z)
    for vertex in face.data.vertices:
        x, y, z = vertex.co
        vertex.co = (-z, y, height / 2 + x)

    gap = d["gaps"][0]
    support_height = d["support_height"]
    half_span = d["support_gap"] / 2
    ruler = d["ruler_length"]
    strip_length = d["strip_length"]
    for side in (-1, 1):
        for level in range(4):
            thickness = support_height / 4
            y = side * (half_span + 5)
            z = (level + 0.5) * thickness
            box("Book cover", (gap + 1, y, z), (12, 10.1, thickness), teal, 0.12)
            box("Book pages", (gap + 0.85, y, z), (11.8, 9.5, thickness - 0.34), pale, 0.07)
    bridge = box("Ruler", (gap, 0, support_height + 0.08), (2.5, ruler, 0.16), gold, 0.025)
    strip = box(
        "Free tissue strip",
        (gap, 0, support_height - strip_length / 2),
        (0.025, d["strip_width"], strip_length),
        red,
        0,
    )
    # The paper clears the tabletop and its height bracket contains the nozzle axis.
    low, high = mesh_extent(strip, 2)
    if not 0 < low < height / 2 < high or ruler <= d["support_gap"]:
        raise ValueError("The hanging paper and its ruler cannot reach the outlet line")
    check_length("Ruler on books", mesh_extent(bridge, 2)[0], high)
    check_length("Outlet span", 2 * max(v.co.y for v in face.data.vertices[128:]), d["opening"])
    for distance in d["gaps"]:
        strip.location.x = distance
        check_length("Tissue centre to opening", sum(mesh_extent(strip, 0)) / 2 - mesh_extent(face, 0)[1], distance)
        print(f"Outlet to hanging tissue: {distance:g} cm")
    strip.location.x = gap
    print(f"Outlet diameter: {2 * radius:g} cm, target above table: {low:g} cm")

    table = material("Table", (0.68, 0.74, 0.79), (5, 5, 5), 0.006)
    box("Tabletop", (0, 0, -0.5), (180, 110, 1), table, 0.15)
    light((15, -30, 43), (0, 0, 8), 16500, 25)
    light((-30, 15, 30), (0, 0, 8), 9500, 23)
