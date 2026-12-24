"""Build the shoebox, circular opening and hanging paper target.

Purpose: Check the target alignment, support clearance and marked trial distances.
Scope: Dimensions are centimetres. The shoebox is modelled in its resting state and the
    books are represented by rectangular volumes. Flex, air motion and tissue response are unmeasured.
Usage: Run make model air-vortex-cannon or make render air-vortex-cannon from the repository root.
Outputs: Report the opening diameter and the three start distances and leave the nearest setup in Blender.
Failure: Raise if the opening is obstructed, the target cannot reach its line, or the ruler is not held by the books.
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
    plastic = material("Ruler plastic", (0.10, 0.36, 0.72), (9, 9, 9), 0.004)
    red = material("Red paper napkin", (0.71, 0.12, 0.07), (12, 12, 12), 0.006)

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
    ruler = d["ruler_length"]
    overlap = d["strip_overlap"]
    hanging = d["strip_length"] - overlap
    near_end = -d["strip_width"] / 2
    book_edge = near_end + d["overhang"]
    # The ruler lies between the stack and one more book. Its free end reaches the centreline of the box.
    levels = [(level * support_height / 4, support_height / 4) for level in range(4)] + [(support_height + 0.3, 2.8)]
    for z, thickness in levels:
        box("Book cover", (gap + 4, book_edge + 7, z + thickness / 2), (18, 14, thickness), teal, 0.12)
        box("Book pages", (gap + 4, book_edge + 6.95, z + thickness / 2), (17.4, 14, thickness - 0.5), pale, 0.07)
    bridge = box("Ruler", (gap + 1.3, near_end + ruler / 2, support_height + 0.15), (2.6, ruler, 0.3), plastic, 0.03)
    top = support_height + 0.3
    strip = box("Free tissue strip", (gap - 0.015, 0, top - hanging / 2), (0.03, d["strip_width"], hanging), red, 0)
    box("Taped end of the strip", (gap + overlap / 2, 0, top + 0.02), (overlap, d["strip_width"], 0.03), red, 0)
    box("Tape on the ruler", (gap + 1.1, 0.3, top + 0.05), (1.7, 2.6, 0.03), gold, 0)
    # The strip clears the table and the books, and its height range contains the axis of the opening.
    low, high = mesh_extent(strip, 2)
    if not 0 < low < height / 2 < high or mesh_extent(strip, 1)[1] >= book_edge:
        raise ValueError("The hanging paper and its ruler cannot reach the outlet line")
    if ruler - d["overhang"] < 14:
        raise ValueError("The books do not hold the ruler")
    check_length("Ruler on books", mesh_extent(bridge, 2)[0], support_height)
    check_length("Outlet span", 2 * max(v.co.y for v in face.data.vertices[128:]), d["opening"])
    for distance in d["gaps"]:
        strip.location.x = distance - 0.015
        check_length("Hanging strip to opening", mesh_extent(strip, 0)[1] - mesh_extent(face, 0)[1], distance)
        print(f"Outlet to hanging strip: {distance:g} cm")
    strip.location.x = gap - 0.015
    print(f"Outlet diameter: {2 * radius:g} cm, target above table: {low:g} cm")

    table = material("Table", (0.68, 0.74, 0.79), (5, 5, 5), 0.006)
    box("Tabletop", (0, 0, -0.5), (180, 110, 1), table, 0.15)
    light((15, -30, 43), (0, 0, 8), 16500, 25)
    light((-30, 15, 30), (0, 0, 8), 9500, 23)
