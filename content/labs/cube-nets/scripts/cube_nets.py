"""Model paper cube nets and check face coverage after folding.

Purpose: Determine which of the three patterns covers the cube and render the flat patterns alongside a folded sample.
Scope: Dimensions are in centimetres. Each fold is an ideal 90-degree hinge. The folding check counts geometric faces
    and their edges without deforming the paper.
Usage: Run make model cube-nets or make render cube-nets from the repository root.
Outputs: Write face and edge counts to the Blender log and populate the shared studio scene with paper patterns.
Failure: Raise an error when the predicted face or edge counts do not match the assembled paper panels.
Used by: The local Blender workflow for the standalone cube nets card and its cover.
"""

from collections import Counter
from math import isclose

import bpy
from studio import box, dimensions, light, material


def _flat_pattern(label, cells, offset, side, thickness, finish, crease):
    """Show six paper squares and dark hairline folds at their shared edges."""
    ox, oy = offset
    for col, row in cells:
        x, y = ox + col * side, oy + row * side
        box(f"{label} square", (x, y, thickness / 2), (side, side, thickness), finish, 0)
        if (col + 1, row) in cells:
            box("Fold along short axis", (x + side / 2, y, thickness), (0.035, side, 0.003), crease, 0)
        if (col, row + 1) in cells:
            box("Fold along long axis", (x, y + side / 2, thickness), (side, 0.035, 0.003), crease, 0)


def _folded_mesh(label, tabs, side, finish):
    """Measure which full cube faces and edges the six folded squares cover."""
    # The four squares in the row wrap around one cross section. The tab's row chooses the cap.
    vertices = [(x * side, y * side, z * side) for z in (0, 1) for x, y in ((0, 0), (1, 0), (1, 1), (0, 1))]
    sides = [(i, (i + 1) % 4, (i + 1) % 4 + 4, i + 4) for i in range(4)]
    caps = {-1: (3, 2, 1, 0), 1: (4, 5, 6, 7)}
    panels = sides + [caps[row] for _, row in tabs]
    mesh = bpy.data.meshes.new(f"{label} folded paper")
    mesh.from_pydata(vertices, [], panels)
    mesh.update()
    coverage = Counter(frozenset(polygon.vertices) for polygon in mesh.polygons)
    edge_contacts = Counter(edge for polygon in mesh.polygons for edge in polygon.edge_keys)
    if any(not isclose(polygon.area, side**2, abs_tol=0.0001) for polygon in mesh.polygons):
        raise ValueError(f"{label} has a non-square panel")
    expected = (5, 4) if label == "C" else (6, 12)
    measured = len(coverage), sum(count == 2 for count in edge_contacts.values())
    if measured != expected:
        raise ValueError(f"{label}: expected {expected}, measured {measured}")
    print(f"{label}: {len(coverage)} distinct faces, {measured[1]} paired edges, each square {side:.2f} cm")
    if label == "A":
        sample = bpy.data.objects.new("Folded sample", mesh)
        bpy.context.collection.objects.link(sample)
        sample.location = (5, -1.5, 0)
        mesh.materials.append(finish)


def assemble() -> None:
    """Check all three fold patterns and stage the flat sheets with a finished cube."""
    d = dimensions()
    side, thickness = d["side"], d["paper_thickness"]
    paper = material("Mint paper", (0.18, 0.63, 0.48), (35, 38, 30), 0.003)
    table = material("Slate table", (0.09, 0.19, 0.32), (4, 6, 9), 0.012)
    crease = material("Graphite folds", (0.045, 0.059, 0.086), (11, 12, 14), 0.003)
    box("Table", (0, 0, -0.5), (90, 75, 1), table, 0.08)
    for label, tabs in d["tabs"].items():
        _folded_mesh(label, tabs, side, paper)
    cells = {(i, 0) for i in range(4)} | {tuple(tab) for tab in d["tabs"]["A"]}
    _flat_pattern("A", cells, (-12, 0), side, thickness, paper, crease)
    light((-16, -12, 29), (0, 0, 0), 13500, 21)
    light((17, 15, 22), (0, 0, 0), 6800, 17)
