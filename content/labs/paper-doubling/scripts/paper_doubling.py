"""Model equal paper strips and the sections made by repeated halving.

Purpose: Show a fold across the short ends of a paper strip, with equal stock for the other trials.
Scope: Centimetres define four strips cut parallel to the long side of A4 paper; three are shown. One sits
    partly reopened. The Blender file also holds the subdivided open strips after two and three
    folds, hidden in the opening artwork so the learner can predict the counts.
Usage: Run make model paper-doubling to check the meshes or make render paper-doubling for artwork.
Outputs: Populate the shared studio scene and print the measured section lengths and counts.
Failure: Raise ValueError if the strips do not fit the sheet or subdivision changes their width or length.
Used by: Standalone lab, chapter and book artwork generation through the shared studio.
"""

from itertools import pairwise
from math import cos, dist, isclose, radians, sin

import bpy
from studio import box, dimensions, light, material


def _strip(name, d, y, folds, paper, *, angle=0):
    """Make one continuous strip with joined faces at each crease."""
    length, width, thick = d["strip_length"], d["strip_width"], d["paper_thickness"]
    positions = [0, length]
    # Each crease through the stack bisects all previous panels when reopened.
    for _ in range(folds):
        positions = sorted(positions + [(a + b) / 2 for a, b in pairwise(positions)])
    if angle and folds != 1:
        raise ValueError("The opening view only lifts the first fold")
    points = []
    for position in positions:
        x = position - length / 2
        if angle and x > 0:
            x, z = x * cos(angle), thick / 2 + x * sin(angle)
        else:
            z = thick / 2
        points.extend([(x, y - width / 2, z), (x, y + width / 2, z)])
    faces = [(i, i + 2, i + 3, i + 1) for i in range(0, len(points) - 2, 2)]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.update()
    strip = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(strip)
    mesh.materials.append(paper)
    sheet = strip.modifiers.new("Paper thickness", "SOLIDIFY")
    sheet.thickness = thick
    sheet.offset = 0

    # Measure the actual mid-surface edges so the raised display keeps its full paper length.
    lower = [vertex.co for vertex in mesh.vertices][::2]
    upper = [vertex.co for vertex in mesh.vertices][1::2]
    sections = [dist(a, b) for a, b in pairwise(lower)]
    count = 2**folds
    if (
        len(sections) != count
        or not isclose(sum(sections), length, abs_tol=1e-5)
        or any(not isclose(size, length / count, abs_tol=1e-5) for size in sections)
        or any(not isclose(dist(a, b), width, abs_tol=1e-5) for a, b in zip(lower, upper))
    ):
        raise ValueError(f"{name} must preserve strip dimensions and the expected equal sections")
    if folds:
        print(f"{folds} fold(s): {len(sections)} sections × {sections[0]:g} cm, {sum(sections):g} cm total.")
    return strip


def assemble() -> None:
    """Stage a single open crease and two matching strips on a contrasting table."""
    d = dimensions()
    if d["strip_length"] > d["sheet_length"] or d["strip_width"] * 4 > d["sheet_width"]:
        raise ValueError("The four strips must fit side by side on one sheet")
    paper = material("Warm stationery paper", (0.95, 0.72, 0.38), (19, 19, 19), 0.008)
    tabletop = material("Indigo worktop", (0.075, 0.15, 0.26), (3, 18, 19), 0.012)
    spacing = d["strip_width"] + 1.0
    _strip("First strip partly opened", d, -spacing, 1, paper, angle=radians(27))
    for folds, y in ((2, 0), (3, spacing)):
        _strip(f"Uncreased stock for trial {folds}", d, y, 0, paper)
        checked = _strip(f"Reopened strip after {folds} folds", d, y, folds, paper)
        checked.hide_render = True
        checked.hide_set(True)
    box("Table", (0, 0, -0.5), (150, 150, 1), tabletop, 0.06)
    light((-13, -11, 25), (0, 0, 0), 7500, 14)
    light((12, 9, 23), (0, 0, 0), 3300, 15)
