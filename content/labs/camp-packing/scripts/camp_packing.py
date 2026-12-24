"""Check how many snack cards fit on a square base and show the loose puzzle.

Purpose: Check how turning a card changes the use of floor space.
Scope: Rectangular footprints in one layer. The opening shows the empty base, so no answer is visible.
Usage: Run make model camp-packing from the project root.
Outputs: A squared sheet with the drawn base, four snack cards and a report of unused areas.
Failure: Raise ValueError for overlaps, overhangs or an incorrect rotation count.
Used by: The shared Blender studio and the two Czech opening views.
"""

import bpy
from studio import box, dimensions, light, material


def _spare(base: tuple, pack: tuple, arrangement: list) -> float:
    """Return the free area of a base after checking every card against its rim and the other cards."""
    placed: list[tuple[float, float, float, float]] = []
    for x, y, turn in arrangement:
        w, h = reversed(pack) if turn else pack
        if min(x, y, base[0] - x - w, base[1] - y - h) < 0:
            raise ValueError("Card extends beyond the base")
        if any(x < b and x + w > a and y < d and y + h > c for a, b, c, d in placed):
            raise ValueError("Two cards overlap")
        placed.append((x, x + w, y, y + h))
    return base[0] * base[1] - sum((b - a) * (d - c) for a, b, c, d in placed)


def _oval(name: str, place: tuple, size: tuple, finish: bpy.types.Material, turn: float = 0) -> None:
    """Lay a flat oval patch of colour on a card."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=0.5, depth=1, location=place, rotation=(0, 0, turn))
    patch = bpy.context.object
    patch.name = name
    patch.scale = (*size, 0.03)
    patch.data.materials.append(finish)


def _snack(kind: str, x: float, y: float, top: float) -> None:
    """Colour one simple snack in the middle of a card."""
    leaf = material("Green crayon paper", (0.05, 0.36, 0.13), (8, 8, 8), 0)
    if kind == "apple":
        red = material("Red crayon paper", (0.8, 0.01, 0.01), (8, 8, 8), 0)
        _oval("Apple", (x, y - 0.25, top), (2.4, 2.2), red)
        _oval("Apple leaf", (x + 0.45, y + 1.15, top), (0.95, 0.45), leaf, 0.5)
    elif kind == "lemon":
        yellow = material("Yellow crayon paper", (1, 0.62, 0), (8, 8, 8), 0)
        _oval("Lemon", (x, y - 0.1, top), (2.6, 1.9), yellow, 0.6)
        _oval("Lemon tip", (x - 1.1, y - 0.85, top), (0.6, 0.5), yellow, 0.6)
        _oval("Lemon leaf", (x + 0.75, y + 1.2, top), (0.95, 0.45), leaf, 0.3)
    elif kind == "egg":
        shell = material("Cream crayon paper", (1, 0.86, 0.66), (8, 8, 8), 0)
        _oval("Egg", (x, y - 0.2, top), (2, 2.1), shell)
        _oval("Egg top", (x, y + 0.2, top + 0.002), (1.6, 2.4), shell)
    else:
        brown = material("Brown crayon paper", (0.16, 0.055, 0.02), (8, 8, 8), 0)
        for column in range(2):
            for row in range(3):
                place = (x - 0.45 + 0.9 * column, y - 0.9 + 0.9 * row, top)
                box("Chocolate", place, (0.8, 0.8, 0.03), brown, 0.01)


def assemble() -> None:
    """Check the three trials and the challenge, then lay out the sheet and the loose cards."""
    data = dimensions()
    side, pack = data["side"], tuple(data["pack"])
    for index, arrangement in enumerate(data["arrangements"]):
        if sum(turn for _, _, turn in arrangement) != index or len(arrangement) != index + 2:
            raise ValueError("Check the number of upright cards in this trial")
        spare = _spare((side, side), pack, arrangement)
        print(f"{index} upright, {len(arrangement)} cards, {spare:g} cm² free.")
    spare = _spare(tuple(data["long_base"]), pack, data["long_arrangement"])
    print(f"Long base, {len(data['long_arrangement'])} cards, {spare:g} cm² free.")

    table = material("Blue painted table", (0.2, 0.42, 0.48), (12, 12, 5), 0.01)
    paper = material("White paper", (1, 1, 0.98), (8, 8, 8), 0)
    rule = material("Pale blue printed paper", (0.5, 0.68, 0.82), (8, 8, 8), 0)
    pencil = material("Dark pencil paper", (0.02, 0.05, 0.09), (8, 8, 8), 0)
    box("Table", (0, 0, -0.5), (180, 180, 1), table, 0)

    # The opening matches the drawn cover: the sheet on the left and two rows of cards on the right.
    wide, deep = data["sheet"]
    left, low = -17.25, -deep / 2
    box("Squared sheet", (left + wide / 2, 0, 0.02), (wide, deep, 0.04), paper, 0)
    step = data["grid"]
    for index in range(1, int(wide / step)):
        box("Grid", (left + index * step, 0, 0.042), (0.03, deep, 0.006), rule, 0)
    for index in range(1, int(deep / step) + 1):
        box("Grid", (left + wide / 2, -low - index * step, 0.042), (wide, 0.03, 0.006), rule, 0)
    x, y = left + 2 + side / 2, -low - 2.5 - side / 2
    for sign in (-1, 1):
        box("Base line", (x + sign * side / 2, y, 0.048), (0.13, side + 0.13, 0.012), pencil, 0)
        box("Base line", (x, y + sign * side / 2, 0.048), (side + 0.13, 0.13, 0.012), pencil, 0)

    colours = [(0.16, 0.62, 0.36), (0.12, 0.38, 0.85), (0.85, 0.16, 0.1), (1, 0.5, 0.04)]
    for index, kind in enumerate(("apple", "lemon", "egg", "chocolate")):
        fill = material(f"{kind.title()} coloured paper", colours[index], (8, 8, 8), 0)
        cx, cy = 7.85 + 6.6 * (index % 2), 2.74 - 5.48 * (index // 2)
        box("Snack card", (cx, cy, 0.03), (*pack, 0.06), fill, 0.01)
        _snack(kind, cx, cy, 0.07)
    light((-20, -14, 33), (0, 0, 0), 15000, 25)
    light((17, 15, 30), (0, 0, 0), 10000, 20)
