"""Model a paper timeline with loose strips for two walks and up to three breaks.

Purpose: Check that every plan the child lays fits the printed time line and report the spare time it leaves.
Scope: A Blender mesh represents the sheet, the ink, the loose pieces and a pencil at centimetre scale. The opening
    shows the first walk in place and the remaining pieces waiting below the line, so it hides the result.
Usage: Run make model trail-schedule or make render trail-schedule from the repository root.
Outputs: Construct the checked worksheet, paper pieces, pencil, worktop and lighting in the shared studio.
Failure: Reject lengths that do not fill whole boxes, plans that overrun the line or parts that extend off the sheet.
Used by: The local studio workflow for the hiking schedule lab's illustrated opening.
"""

import bpy
from studio import box, dimensions, light, material


def _label(text: str, x: float, y: float, ink: bpy.types.Material) -> None:
    """Write one clock time flat on the sheet."""
    bpy.ops.object.text_add(location=(x, y, 0.035))
    mark = bpy.context.object
    mark.name = f"Time {text}"
    mark.data.body, mark.data.align_x, mark.data.align_y, mark.data.size = text, "CENTER", "CENTER", 2.6
    mark.data.offset = 0.05
    mark.data.materials.append(ink)


def _pencil(x: float, wood: bpy.types.Material, paint: bpy.types.Material, lead: bpy.types.Material) -> None:
    """Lay a sharpened hexagonal pencil beside the sheet with its tip towards the child."""
    for name, radius, tip, depth, y, finish in (
        ("Pencil barrel", 0.38, 0.38, 11, 1.4, paint),
        ("Pencil wood", 0.38, 0.12, 1.3, -4.75, wood),
        ("Pencil lead", 0.12, 0, 0.5, -5.65, lead),
    ):
        bpy.ops.mesh.primitive_cone_add(
            vertices=6, radius1=radius, radius2=tip, depth=depth, location=(x, y, 0.38), rotation=(1.5708, 0, 0)
        )
        bpy.context.object.name = name
        bpy.context.object.data.materials.append(finish)


def assemble() -> None:
    """Check all plans and lay out the time line with its loose pieces."""
    d = dimensions()
    cell, n_cells, minute = d["cell"], d["cells"], d["minutes_per_cell"]
    first, second = d["first_leg"], d["second_leg"]
    width, depth = d["sheet"]
    if first % cell or second % cell:
        raise ValueError("Both walks must fill whole boxes")
    length = n_cells * cell
    if length >= width or max(first, second) >= length:
        raise ValueError("The time line and its pieces must fit on the paper")
    for pause in range(1, d["breaks"] + 1):
        spare = n_cells - (first + second) // cell - pause
        if spare < 0:
            raise ValueError("The plan goes beyond the end of the time line")
        print(f"Break {pause * minute} min, spare time {spare * minute} min, {n_cells} boxes")

    paper = material("Warm squared paper", (0.97, 0.95, 0.88), (19, 38, 21), 0.005, 1.0)
    faint = material("Grid lines", (0.50, 0.66, 0.76), (10, 10, 10), 0, 1.0)
    ink = material("Pencil line ink", (0.05, 0.09, 0.14), (10, 10, 10), 0, 1.0)
    blue = material("Blue paper", (0.08, 0.30, 0.75), (18, 19, 20), 0.008, 1.0)
    green = material("Green paper", (0.14, 0.42, 0.07), (18, 19, 20), 0.008, 1.0)
    yellow = material("Yellow paper", (0.95, 0.45, 0.02), (18, 19, 20), 0.008, 1.0)

    middle = -2.9
    box("Worksheet", (middle, 0, 0.012), (width, depth, 0.024), paper, 0)
    for i in range(1, int(width)):
        box("Grid line", (middle - width / 2 + i, 0, 0.025), (0.03, depth, 0.002), faint, 0)
    for i in range(1, int(depth)):
        box("Grid line", (middle, depth / 2 - i, 0.025), (width, 0.03, 0.002), faint, 0)

    left, y = middle - length / 2, 3.4
    box("Time line outline", (middle, y, 0.026), (length + 0.12, cell + 0.12, 0.004), ink, 0)
    for i in range(n_cells):
        box("Five-minute box", (left + (i + 0.5) * cell, y, 0.028), (cell - 0.1, cell - 0.1, 0.004), paper, 0)
    _label("9.00", left, y + 2.6, ink)
    _label("9.50", left + length, y + 2.6, ink)

    lower = y - 7
    box("First walk", (left + first / 2, y, 0.05), (first, cell, 0.03), blue, 0)
    box("Second walk", (left + second / 2, lower, 0.05), (second, cell, 0.03), green, 0)
    for i in range(d["breaks"]):
        box("Break", (left + second + 4.3 + i * 3.3, lower, 0.05), (cell, cell, 0.03), yellow, 0)

    wood = material("Pencil wood", (0.80, 0.55, 0.30), (18, 19, 20), 0.008, 1.0)
    paint = material("Pencil paint", (0.95, 0.62, 0.08), (18, 19, 20), 0.008, 1.0)
    _pencil(16, wood, paint, ink)
    surface = material("Light beech", (0.70, 0.47, 0.26), (0.3, 12, 20), 0.015, 0.8)
    box("Worktop", (0, 0, -1), (100, 100, 2), surface, 0.12)
    light((-26, -10, 24), (0, 0, 0), 12000, 12)
    light((22, -14, 20), (0, 0, 0), 5000, 12)
