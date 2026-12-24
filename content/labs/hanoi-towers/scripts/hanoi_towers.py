"""Build the three-station tabletop Towers of Hanoi puzzle.

Purpose: Model a liftable tower of solid card discs on a marked sheet of A4 paper and check
    the clearances shared by the one-, two- and three-disc puzzles.
Scope: Dimensions are in centimetres. The opening shows the three-disc starting
    position. A breadth-first search of legal moves also checks the comparison's
    minimum move counts independently of the rendered objects.
Usage: Run make model hanoi-towers or make lab hanoi-towers from the repository root.
Outputs: Add the parts, light and tabletop to the shared Blender scene and report
    the mat margin, station gap, stack height and shortest move counts.
Failure: Raise ValueError if the discs spill off the mat or touch a neighbouring
    station, or the sizes and legal move counts fail the activity design.
Used by: tools/studio.py for standalone and collected edition assets.
"""

from collections import deque
from itertools import pairwise

import bpy
from studio import box, dimensions, light, material


def _disc(name, center, diameter, depth, finish):
    """Make a thin cardboard disc or printed station circle."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=diameter / 2, depth=depth, location=center)
    part = bpy.context.object
    part.name = name
    part.data.materials.append(finish)
    return part


def _moves(count):
    """Find the shortest legal route from station A to station B."""
    start = (0,) * count
    goal = (1,) * count
    seen = {start}
    pending = deque([(start, 0)])
    while pending:
        state, steps = pending.popleft()
        if state == goal:
            return steps
        # The first disc listed at a station is the smallest there and therefore on top.
        tops = tuple(state.index(spot) if spot in state else count for spot in range(3))
        for source in tops:
            for spot, target in enumerate(tops):
                if source >= target:
                    continue
                next_state = (*state[:source], spot, *state[source + 1 :])
                if next_state not in seen:
                    seen.add(next_state)
                    pending.append((next_state, steps + 1))
    raise ValueError("No legal route to B")


def assemble() -> None:
    """Set the tower at A and check fit and the three comparison cases."""
    d = dimensions()
    width, length, thickness = d["mat"]
    spots, diameters = d["stations"], d["disc_diameters"]
    station, row = d["station_diameter"], d["station_row"]
    disc_depth = d["disc_thickness"]
    paper = material("Cream paper", (0.94, 0.88, 0.74), (13, 13, 13), 0.008)
    ink = material("Dark blue ink", (0.035, 0.092, 0.17), (14, 14, 14), 0.004)
    teal = material("Teal card", (0.034, 0.42, 0.39), (12, 12, 18), 0.02)
    coral = material("Coral card", (0.82, 0.22, 0.13), (12, 12, 18), 0.02)
    gold = material("Gold card", (0.94, 0.56, 0.055), (12, 12, 18), 0.02)
    box("Station mat", (0, 0, thickness / 2), (width, length, thickness), paper, 0.015)
    for letter, x in zip("ABC", spots, strict=True):
        _disc(f"Station {letter} outline", (x, row, thickness + 0.005), station + 0.12, 0.01, ink)
        _disc(f"Station {letter} inside", (x, row, thickness + 0.009), station, 0.01, paper)
        bpy.ops.object.text_add(location=(x, row - 5.3, thickness + 0.007))
        label = bpy.context.object.data
        label.body, label.align_x, label.align_y, label.size = letter, "CENTER", "CENTER", 2
        label.materials.append(ink)
    stack_floor = thickness + 0.014
    discs = []
    for i, (diameter, finish) in enumerate(zip(reversed(diameters), (teal, coral, gold), strict=True)):
        disc = _disc(
            f"{diameter} cm cardboard disc",
            (spots[0], row, stack_floor + (i + 0.5) * disc_depth),
            diameter,
            disc_depth,
            finish,
        )
        discs.append(disc)
    bpy.context.view_layer.update()
    radii = [disc.dimensions.x / 2 for disc in discs]
    margin = min(width / 2 - max(abs(x) for x in spots), length / 2 - row) - station / 2 - 0.06
    gap = min(b - a for a, b in pairwise(spots)) - station - 0.12
    if margin <= 0 or gap <= 0 or radii[0] > station / 2 or any(a <= b for a, b in pairwise(radii)):
        raise ValueError("Keep the three stations separate and the discs strictly nested")
    contacts = [disc.location.z - disc.dimensions.z / 2 for disc in discs]
    if any(abs(z - (stack_floor + i * disc_depth)) > 1e-5 for i, z in enumerate(contacts)):
        raise ValueError("Keep every disc seated on the one below")
    counts = [_moves(n) for n in (1, 2, 3)]
    if counts != [1, 3, 7]:
        raise ValueError(f"Unexpected shortest move counts: {counts}")
    print(f"Station margin {margin:.2f} cm; gap {gap:.2f} cm; stack height {disc_depth * len(discs):.2f} cm")
    print(f"Shortest legal move counts for one to three discs: {counts}")
    tabletop = material("Matte blue table", (0.07, 0.20, 0.29), (6, 4, 8), 0.017)
    box("Table", (0, 0, -0.5), (140, 140, 1), tabletop, 0.08)
    light((-20, -14, 22), (0, 0, 0), 4700, 18)
    light((17, 12, 26), (0, 0, 0), 2900, 16)
