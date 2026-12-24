"""Model the folded sight card and verify the placement of its two marks.

Purpose: Give the illustrator a consistent view of the card used in all three viewing conditions.
Scope: Read centimetres from out/geometry.json and place the dot horizontally to the right of the fixation cross.
    These checked meshes represent the card only. They do not model an eye or predict a viewing distance.
Usage: Run make model blind-spot or make render blind-spot from the repository root.
Outputs: Add the folded paper, ink, tabletop and lighting to the shared studio scene.
Failure: Raise an error before publishing the model if the marks fail the spacing or fit checks.
Used by: The Little Makers Lab Blender model and rendering workflow for the blind spot card.
"""

from math import isclose

import bpy
from studio import box, dimensions, light, material


def assemble() -> None:
    """Place the ink marks on the paper and measure their centres and edges."""
    d = dimensions()
    width, length, thickness = d["sheet"]
    paper = material("Ivory paper", (1.0, 0.96, 0.86), (16, 16, 20), 0.004)
    ink = material("Dark marker", (0.012, 0.019, 0.024), (19, 19, 19), 0.001)
    table = material("Lagoon tabletop", (0.055, 0.25, 0.27), (0.5, 0.5, 4), 0.014)
    sheet = box("Folded A4 sheet", (0, 0, thickness / 2), (width, length, thickness), paper, 0.01)
    cross_x = -d["spacing"] / 2
    cross = box("Cross horizontal", (cross_x, 0, thickness), (d["cross_size"], d["stroke"], 0.01), ink, 0.004)
    box("Cross vertical", (cross_x, 0, thickness), (d["stroke"], d["cross_size"], 0.011), ink, 0.004)
    bpy.ops.mesh.primitive_cylinder_add(radius=d["dot_diameter"] / 2, depth=0.01, location=(-cross_x, 0, thickness))
    dot = bpy.context.object
    dot.name = "Dot"
    dot.data.materials.append(ink)

    spacing = dot.location.x - cross.location.x
    if not isclose(spacing, d["spacing"], abs_tol=0.00001) or dot.location.y != cross.location.y:
        raise ValueError(f"Marks must be level and {d['spacing']:g} cm apart. Measured {spacing:g} cm.")
    for mark in (cross, dot):
        if abs(mark.location.x) + mark.dimensions.x / 2 >= sheet.dimensions.x / 2:
            raise ValueError(f"{mark.name} extends beyond the paper")
    if max(d["cross_size"], d["dot_diameter"]) >= sheet.dimensions.y:
        raise ValueError("Both marks must fit inside the short edge of the paper")
    print(f"Sight card verified: {width:g} × {length:g} cm, marks level and {spacing:g} cm apart")

    box("Tabletop", (0, 0, -0.5), (180, 160, 1), table, 0.2)
    light((-16, -13, 30), (0, 0, 0), 9000, 26)
    light((17, 7, 18), (0, 0, 0), 2600, 18)
