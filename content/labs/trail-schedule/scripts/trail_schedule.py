"""Model a paper timeline for the three possible lengths of a hiking break.

Purpose: Match the printed, equal-width time units to a physical tabletop worksheet and validate each plan.
Scope: A Blender mesh represents paper, ink and a pencil at centimetre scale. All three rows share the same
    start and finish. Consecutive cells carry the first walk, break and second walk before any spare time.
Usage: Run make model trail-schedule or make render trail-schedule from the repository root.
Outputs: Construct the checked worksheet, drawing tool, worktop and lighting in the shared studio.
Failure: Reject time divisions that do not fit whole cells, overruns or worksheet rows that extend off the paper.
Used by: The local studio workflow for the hiking schedule lab's illustrated opening.
"""

import bpy
from studio import box, dimensions, light, material


def _row(x: float, y: float, cell: float, counts: list[int], inks: list[bpy.types.Material]) -> None:
    """Lay out contiguous time cells with consistent lines and task colours."""
    for count, ink in zip(counts, inks):
        for _ in range(count):
            box("Five-minute cell", (x + cell / 2, y, 0.027), (cell - 0.075, cell - 0.075, 0.012), ink, 0)
            x += cell


def assemble() -> None:
    """Fit the three time plans on the sheet and show their different margins."""
    d = dimensions()
    cell = d["cell"]
    minute = d["minutes_per_cell"]
    width, depth = d["sheet"]
    intervals = [d["window"], d["first_leg"], *d["breaks"], d["second_leg"]]
    if min(intervals) <= 0 or any(interval % minute for interval in intervals):
        raise ValueError("Walks, breaks and the whole window must use full positive time cells")
    n_cells, first, *break_cells, second = [interval // minute for interval in intervals]
    if d["rows"] != len(break_cells) or width <= n_cells * cell or depth <= d["rows"] * 1.5 * cell:
        raise ValueError("The timeline must fit completely on paper")

    finishes = [
        ("Marine pencil", (0.03, 0.40, 0.55)),
        ("Amber pencil", (0.95, 0.47, 0.055)),
        ("Leaf pencil", (0.31, 0.54, 0.10)),
        ("Uncoloured cell", (0.86, 0.85, 0.76)),
    ]
    inks = [material(name, colour, (18, 19, 20), 0.008) for name, colour in finishes]
    paper = material("Warm squared paper", (0.97, 0.94, 0.84), (19, 38, 21), 0.005)
    grid = material("Grid lines", (0.12, 0.17, 0.18), (10, 10, 10), 0)
    box("Worksheet", (0, 0, 0.012), (width, depth, 0.024), paper, 0)
    for row, pause in enumerate(break_cells):
        spare = n_cells - first - pause - second
        if spare < 0:
            raise ValueError("The plan goes beyond the printed deadline")
        y = (len(break_cells) // 2 - row) * cell * 1.5
        box("Grid under the ink", (0, y, 0.025), (n_cells * cell, cell, 0.004), grid, 0)
        _row(-n_cells * cell / 2, y, cell, [first, pause, second, spare], inks)
        print(f"Break {pause * minute} min, deadline margin {spare * minute} min, {n_cells} cells fit")

    for i, ink in enumerate(inks[:3]):
        pencil_y = -depth / 2 - 0.65 - i * 0.75
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=6, radius=0.32, depth=10, location=(3 + i, pencil_y, 0.32), rotation=(0, 1.5708, 0)
        )
        bpy.context.object.name = "Coloured pencil"
        bpy.context.object.data.materials.append(ink)
        bpy.ops.mesh.primitive_cone_add(
            vertices=32,
            radius1=0.32,
            radius2=0,
            depth=1.2,
            location=(8.6 + i, pencil_y, 0.32),
            rotation=(0, 1.5708, 0),
        )
        bpy.context.object.data.materials.append(ink)
    surface = material("Matte walnut", (0.34, 0.18, 0.07), (0.3, 12, 20), 0.015, 0.8)
    box("Worktop", (0, 0, -1), (100, 100, 2), surface, 0.12)
    light((-20, -12, 28), (0, 0, 0), 9000, 19)
    light((16, 17, 24), (0, 0, 0), 4100, 21)
