"""Arrange paper letters as a line and pile on a tabletop.

Purpose: Give the publication an editable opening scene and check that all four
    card letters can fit in a line or sit on each other in a pile.
Scope: Dimensions are in centimetres. The opening displays two representations
    of the same four letters. The ordering check compares removal policies for
    each of the three arrival sequences defined in the activity.
Usage: Run make model mail-queue or make lab mail-queue from the repository root.
Outputs: Add the playing mat, cards and lighting to the Blender scene. Report
    card spacing, edge margins, pile height and paired delivery sequences.
Failure: Raise ValueError if the cards touch in line, the pile cannot seat, or
    the trial input fails to use each letter exactly once.
Used by: tools/studio.py for standalone and collected edition assets.
"""

from collections import deque
from itertools import pairwise
from math import isclose

import bpy
from studio import box, dimensions, light, material


def _letter(mark, center, size, paper, ink):
    """Make one coloured letter with a drawn fold and identifying mark."""
    card = box(f"Letter {mark}", center, size, paper, 0.045)
    x, y, z = center
    width, length, height = size
    bpy.ops.object.text_add(location=(x, y - 0.85, z + height / 2 + 0.005))
    label = bpy.context.object.data
    label.body, label.align_x, label.align_y, label.size = mark, "CENTER", "CENTER", 2
    label.materials.append(ink)
    path_points = (
        (x - width / 2 + 0.16, y + length / 2 - 0.17),
        (x, y + 0.24),
        (x + width / 2 - 0.16, y + length / 2 - 0.17),
    )
    curve = bpy.data.curves.new(f"Envelope folds {mark}", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = 0.04
    path = curve.splines.new("POLY")
    path.points.add(len(path_points) - 1)
    for vertex, (px, py) in zip(path.points, path_points, strict=True):
        vertex.co = (px, py, z + height / 2, 1)
    folds = bpy.data.objects.new(curve.name, curve)
    bpy.context.collection.objects.link(folds)
    folds.data.materials.append(ink)
    return card


def assemble() -> None:
    """Place both representations and check the assembly and trial inputs."""
    d = dimensions()
    mat_width, mat_length, mat_depth = d["mat"]
    card_width, card_length, card_depth = d["card"]
    queue = d["queue"]
    stack_x, stack_y = d["stack"]
    arrivals = d["arrivals"]
    if len(queue) != 4 or len(arrivals) != 3 or any(sorted(order) != list("ABCD") for order in arrivals):
        raise ValueError("Provide four letter spaces and three complete arrival sequences")
    ink = material("Dark ink", (0.057, 0.091, 0.13), (13, 13, 13), 0.008)
    ivory = material("Cream paper", (0.86, 0.83, 0.73), (10, 10, 10), 0.015)
    colours = (
        ("Apricot", (0.92, 0.46, 0.20)),
        ("Pale gold", (0.92, 0.70, 0.26)),
        ("Mint", (0.40, 0.72, 0.58)),
        ("Blue", (0.43, 0.67, 0.88)),
    )
    box("Letter sorting mat", (0, 0, mat_depth / 2), d["mat"], ivory, 0.015)
    line, pile = [], []
    for i, (mark, x, (label, colour)) in enumerate(zip("ABCD", queue, colours, strict=True)):
        finish = material(f"{label} envelope", colour, (18, 19, 13), 0.019)
        line.append(_letter(mark, (x, 0, mat_depth + card_depth / 2), d["card"], finish, ink))
        pile.append(_letter(mark, (stack_x, stack_y, mat_depth + (i + 0.5) * card_depth), d["card"], finish, ink))

    # Fit the real box meshes to the mat and check clearance at the two displays.
    bpy.context.view_layer.update()
    w, length, depth = line[0].dimensions
    centres = [part.location.x for part in line] + [pile[0].location.x]
    gap = min(b - a - w for a, b in pairwise(centres))
    margin = min(mat_width / 2 - max(abs(x) for x in centres) - w / 2, mat_length / 2 - abs(stack_y) - length / 2)
    if (
        gap <= 0
        or margin <= 0
        or not isclose(w, card_width, abs_tol=0.0001)
        or not isclose(length, card_length, abs_tol=0.0001)
    ):
        raise ValueError("Keep the full letters on the mat, with clear space between neighbours")
    for low, high in pairwise(pile):
        if not isclose(high.location.z - low.location.z, depth, abs_tol=0.0001):
            raise ValueError("Seat each letter directly on the one below it")
    print(f"Card gap {gap:.2f} cm; mat margin {margin:.2f} cm; stack height {len(pile) * depth:.2f} cm")
    for order in arrivals:
        front, top = deque(order), deque(order)
        first = "".join(front.popleft() for _ in order)
        last = "".join(top.pop() for _ in order)
        if first[0] == last[0] or first != order or last != order[::-1]:
            raise ValueError("The two removal rules must select opposite ends of each arrival sequence")
        print(f"{order}: queue {first}; pile {last}")
    table = material("Matte petrol-green tabletop", (0.04, 0.17, 0.18), (6, 7, 9), 0.025)
    box("Table", (0, 0, -0.5), (140, 140, 1), table, 0.08)
    light((-16, -12, 22), (0, 0, 0), 4700, 17)
    light((17, 14, 23), (0, 0, 0), 2800, 15)
