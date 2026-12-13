"""Model a labelled grid and eight removable paper counters.

Purpose: Give the child a visible starting arrangement and show how each counter lies in one cell.
Scope: A four-by-four grid sits on a paper board. The starting positions give exactly two counters
    in every row and column. The model also checks the row and column clues for every single removal.
Usage: Run make model missing-bead to verify the geometry or make render missing-bead to make the opening.
Outputs: Populate the shared studio scene and print the counter clearance and starting arrangement checks.
Failure: Raise ValueError if counters cross the grid lines or a removal gives an incorrect clue.
Used by: Standalone lab, chapter and book artwork generation through the shared studio.
"""

from collections import Counter
from math import isclose

import bpy
from studio import box, dimensions, light, material

LAYOUT = ((0, 0), (0, 2), (1, 1), (1, 3), (2, 0), (2, 3), (3, 1), (3, 2))


def _label(body, x, y, top, ink):
    """Place an upright row or column label on the sheet."""
    text = bpy.data.curves.new(body, "FONT")
    text.body = body
    text.size = 0.9
    text.align_x = "CENTER"
    text.align_y = "CENTER"
    label = bpy.data.objects.new(body, text)
    bpy.context.collection.objects.link(label)
    label.location = (x, y, top + 0.001)
    text.materials.append(ink)


def _check_fit(d, counters, grid_width):
    """Check all measured counters and test the clue from each possible removal."""
    step = d["square_side"]
    top = d["paper_thickness"]
    if grid_width >= d["board_side"]:
        raise ValueError("The grid must leave space for labels")
    clearances = []
    for (row, column), part in counters.items():
        cell_center = ((column - 1.5) * step, (1.5 - row) * step)
        offsets = [abs(part.location[i] - cell_center[i]) for i in range(2)]
        clearance = min(step / 2 - offset - part.dimensions[i] / 2 for i, offset in enumerate(offsets))
        if clearance <= 0 or not isclose(part.location.z - part.dimensions.z / 2, top, abs_tol=1e-5):
            raise ValueError(f"Counter at row {row + 1}, column {column + 1} must fit flat in its cell")
        clearances.append(clearance)

    for axis in (0, 1):
        keys = Counter(cell[axis] for cell in counters)
        if keys != Counter({index: 2 for index in range(4)}):
            raise ValueError("Every row and column must start with two counters")
        # A missing piece changes one count in each direction and leaves all others unchanged.
        for cell in counters:
            remaining = Counter(p[axis] for p in counters if p != cell)
            if [index for index in keys if remaining[index] % 2] != [cell[axis]]:
                raise ValueError(f"Unexpected odd line after removing {cell}")
    print(f"Grid {grid_width:g} × {grid_width:g} cm; cell {step:g} cm; counter diameter {d['counter_diameter']:g} cm.")
    print(f"Eight counters clear the nearest line by {min(clearances):.2f} cm or more.")
    print("All eight single removals point to the correct intersection.")


def assemble() -> None:
    """Lay the labelled board flat and set out the eight counters."""
    d = dimensions()
    step, top = d["square_side"], d["paper_thickness"]
    side = d["board_side"]
    grid_width = 4 * step
    paper = material("Soft ivory paper", (0.91, 0.85, 0.7), (15, 15, 15), 0.003)
    ink = material("Pencil grid", (0.065, 0.13, 0.15), (10, 10, 10), 0.001)
    card = material("Ochre card", (0.95, 0.42, 0.06), (9, 9, 9), 0.008)
    box("Paper board", (0, 0, top / 2), (side, side, top), paper, 0)
    for index in range(5):
        edge = (index - 2) * step
        box("Column line", (edge, 0, top), (0.038, grid_width, 0.002), ink, 0)
        box("Row line", (0, edge, top), (grid_width, 0.038, 0.002), ink, 0)
    for index in range(4):
        distance = (index - 1.5) * step
        outer = (grid_width + side) / 4
        _label("ABCD"[index], distance, outer, top, ink)
        _label(str(index + 1), -outer, -distance, top, ink)
    counters = {}
    height = d["counter_thickness"]
    for row, column in LAYOUT:
        x, y = (column - 1.5) * step, (1.5 - row) * step
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=64, radius=d["counter_diameter"] / 2, depth=height, location=(x, y, top + height / 2)
        )
        counter = bpy.context.object
        counter.name = f"Counter {'ABCD'[column]}{row + 1}"
        counter.data.materials.append(card)
        counters[(row, column)] = counter
    _check_fit(d, counters, grid_width)
    tabletop = material("Blue tabletop", (0.075, 0.27, 0.34), (2, 15, 15), 0.012)
    box("Table", (0, 0, -0.5), (140, 140, 1), tabletop, 0.06)
    light((-12, -9, 26), (0, 0, 0), 8300, 15)
    light((11, 12, 21), (0, 0, 0), 3400, 13)
