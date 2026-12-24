"""Check four paper snapshots of an unravelling chain.

Purpose: Check the card margins and the released and connected stick marks on all four cards.
Scope: Work in centimetres on paper cards. Marks depict states, with no loaded parts or dynamics.
Usage: Run make model woven-stick-chain or make render woven-stick-chain from the project root.
Outputs: Print card margin and mark counts and leave the shuffled cards in the studio.
Failure: Reject marks outside a card, missing contacts or strokes joining separate released sticks.
Used by: The opening artwork and chapter preview for Woven stick chain.
"""

from math import cos, radians, sin

from geometry import mesh_bounds, plan_stroke
from studio import box, dimensions, light, material


def assemble() -> None:
    """Lay out four independently checked card states in a shuffled order."""
    d = dimensions()
    width, height, thickness = d["card"]
    gap = d["card_spacing"]
    length, pitch = d["stick_length"], d["stick_pitch"]
    a = radians(d["stick_angle"])
    if not pitch < length * cos(a) < 2 * pitch:
        raise ValueError("A connected mark must overlap only its immediate neighbours")
    paper = material("Paper", (0.95, 0.91, 0.72), (8, 8, 8), 0.003)
    orange = material("Orange pencil", (0.55, 0.06, 0.02), (7, 7, 7), 0.003)
    blue = material("Blue pencil", (0.01, 0.09, 0.32), (7, 7, 7), 0.003)
    pen = material("Letter ink", (0.012, 0.016, 0.02), (7, 7, 7), 0.003)
    table = material("Table", (0.18, 0.33, 0.27), (4, 10, 7), 0.01)

    count = 6
    letters = {
        "A": [((-0.41, 0), (0, 0.65)), ((0, 0.65), (0.41, 0)), ((-0.23, 0.24), (0.23, 0.24))],
        "B": [
            ((-0.32, 0), (-0.32, 0.65)),
            ((-0.32, 0.65), (0.21, 0.65)),
            ((0.21, 0.65), (0.29, 0.34)),
            ((0.29, 0.34), (-0.32, 0.34)),
            ((0.29, 0.34), (0.32, 0)),
            ((0.32, 0), (-0.32, 0)),
        ],
        "C": [((0.3, 0.65), (-0.28, 0.65)), ((-0.28, 0.65), (-0.39, 0)), ((-0.39, 0), (0.30, 0))],
        "D": [
            ((-0.3, 0), (-0.3, 0.65)),
            ((-0.3, 0.65), (0.12, 0.65)),
            ((0.12, 0.65), (0.34, 0.42)),
            ((0.34, 0.42), (0.34, 0.23)),
            ((0.34, 0.23), (0.12, 0)),
            ((0.12, 0), (-0.3, 0)),
        ],
    }
    for slot, (name, strokes) in enumerate(letters.items()):
        centre = (slot % 2 - 0.5) * (width + gap)
        middle = (0.5 - slot // 2) * (height + gap)
        released = d["released_sticks"][name]
        card = box(f"Paper card {name}", (centre, middle, thickness / 2), (width, height, thickness), paper, 0.02)
        x_bounds, y_bounds, _ = mesh_bounds(card)
        marks = []
        free_tops, held_bottoms = [], []
        for i in range(count):
            x = centre + (i - (count - 1) / 2) * pitch
            detached = i + 1 in released
            y = middle + (-1.66 if detached else 0.65)
            angle = (1 if i % 2 == 0 else -1) * (radians(80) if detached else a)
            dx, dy = length / 2 * cos(angle), length / 2 * sin(angle)
            z = thickness + 0.006 + 0.013 * i
            finish = blue if i % 2 == 0 else orange
            marks.append(
                plan_stroke(f"Stick mark {i + 1}", (x - dx, y - dy), (x + dx, y + dy), z, finish, d["stick_width"])
            )
            low, high = mesh_bounds(marks[-1])[1]
            if detached:
                free_tops.append(high)
            else:
                held_bottoms.append(low)
        for start, end in strokes:
            marks.append(
                plan_stroke(
                    "Card letter",
                    (centre + start[0], middle + start[1] + 1.94),
                    (centre + end[0], middle + end[1] + 1.94),
                    thickness + 0.018,
                    pen,
                    0.12,
                )
            )
        if any(
            lo < left - 0.001 or hi > right + 0.001
            for mark in marks
            for (lo, hi), (left, right) in zip(mesh_bounds(mark), (x_bounds, y_bounds))
        ):
            raise ValueError("Each mark must fit on its paper card")
        if free_tops and held_bottoms and max(free_tops) >= min(held_bottoms):
            raise ValueError("Detached sticks must be distinguishable from the connected chain")
        print(
            f"Card {name}: {count - len(released)} connected and {len(released)} separate marks, {width:g} × {height:g} cm"
        )
    box("Table", (0, 0, -0.5), (90, 90, 1), table, 0.1)
    light((-8, -8, 14), (0, 0, 0), 1800, 8)
    light((10, 7, 19), (0, 0, 0), 1700, 11)
