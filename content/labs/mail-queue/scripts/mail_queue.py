"""Arrange two sets of paper letters as a line and a pile on a tabletop.

Purpose: Give the publication an editable opening scene and check that both
    sets and their delivery rows fit the table space named on the card.
Scope: Dimensions are in centimetres. The pile is slightly untidy so that the
    lower letters show. The ordering check compares both removal rules.
Usage: Run make model mail-queue or make lab mail-queue from the repository root.
Outputs: Add the letters, table and lighting to the Blender scene. Report the
    letter spacing, table margins, pile height and delivery sequences.
Failure: Raise ValueError if letters do not fit the sheet, touch in the line,
    leave the table space, or if a trial fails to use each letter exactly once.
Used by: tools/studio.py for standalone and collected edition assets.
"""

from collections import deque
from itertools import pairwise
from math import radians

import bpy
from studio import box, dimensions, light, material

STAMPS = {
    "A": (0.88, 0.25, 0.07),
    "B": (0.90, 0.53, 0.08),
    "C": (0.10, 0.46, 0.26),
    "D": (0.16, 0.39, 0.72),
}


def _letter(
    mark: str,
    place: tuple,
    turn: float,
    size: list,
    paper: bpy.types.Material,
    ink: bpy.types.Material,
    stamp: bpy.types.Material,
) -> bpy.types.Object:
    """Make one paper letter with its mark and a coloured stamp, turned as one piece."""
    width, length, height = size
    sheet = box(f"Letter {mark}", place, tuple(size), paper, 0)
    top = height / 2
    corner = box(f"Stamp {mark}", (width / 2 - 1.8, length / 2 - 1.95, top + 0.002), (2.2, 2.5, 0.004), stamp, 0)
    bpy.ops.object.text_add(location=(-width * 0.12, 0, top + 0.005))
    label = bpy.context.object
    label.data.body, label.data.align_x, label.data.align_y, label.data.size = mark, "CENTER", "CENTER", 5.4
    label.data.offset = 0.06
    label.data.materials.append(ink)
    corner.parent = label.parent = sheet
    sheet.rotation_euler.z = radians(turn)
    return sheet


def _deliver(order: str) -> tuple[str, str]:
    """Return the delivery order from the line and from the pile."""
    line, pile = deque(order), deque(order)
    return "".join(line.popleft() for _ in order), "".join(pile.pop() for _ in order)


def assemble() -> None:
    """Place both sets and check the sheet, the table space and the trials."""
    d = dimensions()
    size, places, arrivals = d["letter"], d["line"], d["arrivals"]
    width, length, depth = size
    pile_x, pile_y = d["pile"]
    if len(places) != 4 or any(sorted(order) != list("ABCD") for order in arrivals):
        raise ValueError("Provide four places and complete arrival sequences")
    if 2 * width > d["sheet"][1] or 4 * length > d["sheet"][0]:
        raise ValueError("Eight letters must fit on the folded sheet")
    paper = material("White paper", (0.88, 0.87, 0.82), (10, 10, 10), 0.004)
    ink = material("Dark ink", (0.02, 0.04, 0.07), (13, 13, 13), 0.004)
    line, pile = [], []
    for i, (mark, x, (dx, dy, turn)) in enumerate(zip("ABCD", places, d["pile_offsets"], strict=True)):
        stamp = material(f"Stamp {mark} paper", STAMPS[mark], (18, 19, 13), 0.004)
        line.append(_letter(mark, (x, d["line_y"], depth / 2), 0, size, paper, ink, stamp))
        # Real sheets sag onto each other; the thin labels between them need this much room.
        place = (pile_x + dx, pile_y + dy, depth / 2 + i * (depth + 0.01))
        pile.append(_letter(mark, place, turn, size, paper, ink, stamp))

    bpy.context.view_layer.update()
    gap = min(b.location.x - a.location.x - a.dimensions.x for a, b in pairwise(line))
    clear = d["line_y"] - pile_y - length
    # The line is delivered into a row above it, the pile into four places to its right.
    pitch = places[1] - places[0]
    right = pile_x + 4 * pitch + width / 2
    rows = d["line_y"] - pile_y + 2 * length + clear
    across = right - min(places[0], pile_x) + width / 2
    if gap <= 0 or clear <= 0 or across > d["table"][0] or rows > d["table"][1]:
        raise ValueError("Keep both sets apart and every delivery row in the table space")
    print(f"Line gap {gap:.2f} cm; line to pile {clear:.2f} cm; space used {across:.1f} x {rows:.1f} cm")
    for order in arrivals:
        first, last = _deliver(order)
        if first != order or last != order[::-1]:
            raise ValueError("The two removal rules must select opposite ends of each arrival sequence")
        print(f"{order}: line {first}; pile {last}")
    later = ["A", "B"]
    late_order = [later.pop()]
    later += ["C", "D"]
    late_order += [later.pop() for _ in range(3)]
    if "".join(late_order) != "BDCA":
        raise ValueError("Later arrivals must cover the letter left in the pile")
    print("AB, one delivery, then CD: pile BDCA")
    table = material("Matte petrol-green tabletop", (0.04, 0.17, 0.18), (6, 7, 9), 0.025)
    box("Table", (0, 0, -0.5), (240, 240, 1), table, 0.08)
    light((-30, -24, 42), (0, 0, 0), 34000, 32)
    light((32, 26, 44), (0, 0, 0), 20000, 28)
