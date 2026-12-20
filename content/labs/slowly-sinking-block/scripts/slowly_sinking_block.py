"""Assemble the paired modelling-clay tests at their starting heights.

Purpose: Let maintainers inspect the two equal contact areas and the position of the fixed scales.
Scope: Resolve both pads, matching cubes and the centred load from dimensions in centimetres.
Usage: Run make model slowly-sinking-block to check surfaces, clearances and mark alignment.
Outputs: Provide the shared studio with a tabletop opening and report matched base sizes and starting clearances.
Failure: Raise an error if either block, mark, scale, support or the load cannot fit in the paired starting arrangement.
Used by: Standalone lab proofing and opening artwork. The setup cannot predict creep or certify a measurable change for a particular modelling clay.
"""

from geometry import check_length, mesh_extent
from studio import box, dimensions, light, material


def assemble() -> None:
    """Check that the two contact faces and initial measurement heights agree."""
    d = dimensions()
    pad_x, pad_y, pad_z = d["pad"]
    side = d["cube"]
    ruler_x, ruler_y, ruler_z = d["ruler"]
    gap, mark = d["gap"], d["mark"]
    if min(pad_x, pad_y) < side or not 0 < mark < side or ruler_z <= pad_z + mark:
        raise ValueError("Both blocks must fit on the pads and read within the ruler range")
    clay = material("Blue modelling clay", (0.18, 0.51, 0.58), (19, 17, 15), 0.019)
    wood = material("Wooden block", (0.71, 0.49, 0.27), (10, 14, 99), 0.011)
    paper = material("Sealed paper bag", (0.91, 0.86, 0.72), (15, 15, 15), 0.01)
    ruler = material("Ruler yellow", (0.98, 0.74, 0.17), (25, 25, 25), 0.005)
    ink = material("Black marks", (0.04, 0.06, 0.06), (40, 40, 40), 0.002)
    finish = material("Tray blue grey", (0.11, 0.22, 0.32), (14, 14, 10), 0.006)

    for x, loaded in ((-5.0, False), (5.0, True)):
        pad = box("Clay pad", (x, 0, pad_z / 2), (pad_x, pad_y, pad_z), clay, 0.03)
        cube = box("Cube", (x, 0, pad_z + side / 2), (side, side, side), wood, 0)
        box("Height mark", (x, -side / 2 - 0.01, pad_z + mark), (1.9, 0.02, 0.06), ink, 0)
        scale_x = x + side / 2 + gap + ruler_x / 2
        scale = box("Fixed ruler", (scale_x, -side / 2, ruler_z / 2), (ruler_x, ruler_y, ruler_z), ruler, 0)
        box("Cardboard support", (scale_x, 0.55, ruler_z / 2), (ruler_x, 3.8, ruler_z), wood, 0)
        for mm in range(1, round(10 * ruler_z)):
            width = 0.8 if mm % 10 == 0 else 0.4
            box(
                "Ruler graduation",
                (scale_x - (ruler_x - width) / 2, -side / 2 - ruler_y / 2, mm / 10),
                (width, 0.01, 0.025),
                ink,
                0,
            )
        if loaded:
            bag = box("Rice bag", (x, 0, pad_z + side + 1.25), (7, 7, 2.5), paper, 0.18)
            check_length("Load contacts cube", mesh_extent(bag, 2)[0], mesh_extent(cube, 2)[1])
        check_length("Cube-to-pad contact", mesh_extent(cube, 2)[0], mesh_extent(pad, 2)[1])
        check_length("Ruler clearance", mesh_extent(scale, 0)[0] - mesh_extent(cube, 0)[1], gap)
        print(f"Cube side {side:g} cm, pad height {pad_z:g} cm, scale gap {gap:g} cm, initial mark {pad_z + mark:g} cm")
    box("Tray", (0, 0, -0.5), (21, 12, 1), finish, 0.25)
    box("Table", (0, 0, -1.5), (140, 90, 1), finish, 0)
    light((-12, -16, 25), (0, 0, 0), 10200, 13)
    light((17, 11, 20), (0, 0, 0), 5900, 13)
