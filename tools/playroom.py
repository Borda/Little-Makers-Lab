"""Stage working models on recognisable household surfaces.

Purpose: Let children recognise the test site and the scale of the object.
Scope: Draw the surroundings only. Dimensions and contact heights are in centimetres.
Usage: Call the appropriate surface builder from a lab's Blender assembly.
Outputs: Add meshes and materials to the active scene.
Failure: Blender geometry and material errors propagate to the lab build.
Used by: Vehicle and kitchen experiment models rendered through tools/studio.py.
"""

from studio import box, material


def floorboards(height: float = 0, *, cool: bool = False) -> None:
    """Lay flush staggered boards under the wheels, using a cool stain beneath kraft paper."""
    tint = (0.105, 0.26, 0.39) if cool else (0.71, 0.54, 0.34)
    boards = [
        material("Brushed ash", tuple(c * value for c in tint), (0.18, 6, 8), 0.008, 0.56)
        for value in (0.91, 1.05, 0.98)
    ]
    # A continuous underlay keeps the hairline joints dark even in grazing views.
    box("Underlay", (0, 0, height - 1.1), (640, 480, 1), boards[0], 0)
    for row in range(-19, 20):
        joint = (row * 37 + 13) % 90 - 45
        for column in range(-3, 3):
            centre = (joint + (column + 0.5) * 110, row * 12 + 1, height - 0.3)
            box("Ash floorboard", centre, (110, 12, 0.6), boards[(row + column) % 3], 0.025)


def kitchen_table(width: float, depth: float, finish) -> None:
    """Frame samples on a washable bordered mat over a maple kitchen table."""
    maple = material("Maple", (0.72, 0.48, 0.27), (0.2, 9, 6), 0.009)
    binding = material("Cotton edging", (0.98, 0.9, 0.7), (22, 22, 10), 0.007)
    box("Kitchen table", (0, 0, -1.12), (160, 90, 2), maple, 0.22)
    box("Bound edge", (0, 0, -0.08), (width + 0.45, depth + 0.45, 0.08), binding, 0.035)
    box("Washable mat", (0, 0, -0.02), (width, depth, 0.04), finish, 0.016)
