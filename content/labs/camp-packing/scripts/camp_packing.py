"""Model three lunch boxes with different arrangements of the same snack packs.

Purpose: Check how turning a pack changes the use of floor space.
Scope: Rectangular footprints in one layer, with all seams inside the footprints.
Usage: Run make model camp-packing from the project root.
Outputs: Three open trays with folded wrappers and a report of unused areas.
Failure: Raise ValueError for overlaps, overhangs or an incorrect rotation count.
Used by: The shared Blender studio and the two Czech opening views.
"""

from studio import box, dimensions, light, material


def assemble() -> None:
    """Check the actual pack footprints against the tray floor and one another."""
    data = dimensions()
    side, rim = data["side"], data["rim"]
    paper = material("Birch fibre", (0.94, 0.75, 0.42), (1, 15, 5), 0.02)
    cloth = material("Blue picnic cloth", (0.055, 0.17, 0.27), (12, 12, 5), 0.035)
    stripe = material("Paper band", (1, 0.94, 0.76), (8, 8, 8), 0.01)
    wrappers = [
        material("Apple", (0.08, 0.57, 0.37), (8, 8, 8), 0.02),
        material("Tomato", (0.95, 0.19, 0.09), (8, 8, 8), 0.02),
        material("Blueberry", (0.14, 0.43, 0.87), (8, 8, 8), 0.02),
        material("Mango", (1, 0.58, 0.03), (8, 8, 8), 0.02),
    ]
    box("Picnic cloth", (0, 0, -0.5), (180, 180, 1), cloth, 0)
    for index, arrangement in enumerate(data["arrangements"]):
        centre = (index - 1) * (side + data["gap"])
        box("Floor", (centre, 0, 0.1), (side + 2 * rim, side + 2 * rim, 0.2), paper, 0.06)
        for sign in (-1, 1):
            edge = sign * (side + rim) / 2
            box("End", (centre + edge, 0, 0.85), (rim, side, 1.3), paper, 0.04)
            box("Side", (centre, edge, 0.85), (side + 2 * rim, rim, 1.3), paper, 0.04)
        if sum(turn for _, _, turn in arrangement) != index or len(arrangement) != index + 2:
            raise ValueError("Check the number of upright packs in this trial")
        bounds: list[tuple[float, float, float, float]] = []
        for (x, y, turn), colour in zip(arrangement, wrappers, strict=False):
            w, h = reversed(data["pack"]) if turn else data["pack"]
            cx, cy = centre - side / 2 + x + w / 2, y + h / 2 - side / 2
            pack = box("Snack", (cx, cy, 0.85), (w, h, 1.3), colour, 0.19)
            width, height, _ = pack.dimensions
            if min(x, y, side - x - width, side - y - height) < -0.001:
                raise ValueError("Pack extends beyond the usable floor")
            if any(x < b and x + width > a and y < d and y + height > c for a, b, c, d in bounds):
                raise ValueError("Two packs overlap")
            bounds.append((x, x + width, y, y + height))
            band = (w - 0.22, 1, 0.04) if turn else (1, h - 0.22, 0.04)
            box("Band", (cx, cy, 1.52), band, stripe, 0.02)
            for sign in (-1, 1):
                dx, dy = (0, h / 2 - 0.35) if turn else (w / 2 - 0.35, 0)
                seam = (w - 0.5, 0.09, 0.03) if turn else (0.09, h - 0.5, 0.03)
                box("Fold", (cx + sign * dx, cy + sign * dy, 1.51), seam, colour, 0.012)
        spare = side**2 - sum((b - a) * (d - c) for a, b, c, d in bounds)
        print(f"{index} upright, {len(bounds)} packs, {spare:g} cm² free.")
    light((-20, -14, 33), (0, 0, 0), 11000, 25)
    light((17, 15, 30), (0, 0, 0), 7600, 20)
