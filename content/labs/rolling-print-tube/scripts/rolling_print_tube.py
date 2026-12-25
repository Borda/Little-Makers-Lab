"""Model two rollers with one card foot each beside two clay paths.

Purpose: Check that the paths hold a clearly different number of prints and show the setup before the first run.
Scope: Rigid parts in centimetres. A glue stick and a stuffed cardboard tube wait on the table with their
    two-layer card feet on top, each at the start of its own path. The clear tape over the feet is not drawn.
    The clay is smooth and soft clay is not simulated.
Usage: Run make model rolling-print-tube or make render rolling-print-tube from the repository root.
Outputs: Populate the shared studio with the paper, the two paths and the two rollers on a wooden table.
Failure: Paths too short for the compared prints, a foot that is too flat, too thick or
    too large for its card, tape or roller, or colliding rollers stop generation.
Used by: The local studio workflow for the rolling-print-tube lab's illustrated opening.
"""

from math import cos, floor, pi, radians, sin, sqrt

import bpy
from playroom import kitchen_table
from studio import box, dimensions, light, material

TAPE = 0.02


def _lathe(
    name: str, profile: list, place: tuple, finish: bpy.types.Material, *, closed: bool = False
) -> bpy.types.Object:
    """Revolve (y, radius) pairs around a level axis at the given place."""
    n = 96
    points = [(r * cos(2 * pi * j / n), y, r * sin(2 * pi * j / n)) for y, r in profile for j in range(n)]
    rows = len(profile)
    faces: list = [
        (k * n + j, k * n + (j + 1) % n, (k + 1) % rows * n + (j + 1) % n, (k + 1) % rows * n + j)
        for k in range(rows if closed else rows - 1)
        for j in range(n)
    ]
    if not closed:
        faces += [tuple(range(n)), tuple(range((rows - 1) * n, rows * n))]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    part = bpy.data.objects.new(name, mesh)
    part.location = place
    bpy.context.collection.objects.link(part)
    return part


def _spans(d: dict, u: float, toes: bool) -> list[tuple[float, float]]:
    """Return the card across the foot at a distance from the heel, for the sole or for its three toes."""
    wide, long = d["foot_width"] / 2, d["foot_length"]
    root, toe = 0.77 * long, 0.28 * wide
    if not toes:
        heel = 0.25 * long
        if u < heel:
            half = 0.67 * wide * sqrt(max(1 - ((heel - u) / heel) ** 2, 0))
        else:
            half = wide * (0.67 + 0.33 * (u - heel) / (root - heel))
        return [(-half, half)]
    spans = []
    for middle, tip in ((toe - wide, 0.95 * long), (0, long), (wide - toe, 0.95 * long)):
        past = max(u - (tip - toe), 0) / toe
        half = toe * sqrt(max(1 - past**2, 0))
        spans.append((middle - half, middle + half))
    return spans


def _foot(d: dict, radius: float, place: tuple, finish: bpy.types.Material) -> None:
    """Bend the two-layer card foot over the top of a roller."""
    inner, height = radius, d["foot_layers"] * d["card_thickness"]
    rows = 120
    vertices: list[tuple] = []
    faces: list[tuple] = []

    def strip(first: int, last: int, column: int, toes: bool) -> None:
        start = len(vertices)
        for i in range(first, last + 1):
            u = d["foot_length"] * i / rows
            angle = radians(92) + (u - d["foot_length"] / 2) / radius
            low, high = _spans(d, u, toes)[column]
            for out, v in ((inner, low), (inner + height, low), (inner + height, high), (inner, high)):
                vertices.append((out * cos(angle), v, out * sin(angle)))
        for i in range(last - first):
            a = start + 4 * i
            faces.extend((a + j, a + (j + 1) % 4, a + 4 + (j + 1) % 4, a + 4 + j) for j in range(4))
        end = len(vertices) - 4
        if not toes:
            faces.append((start + 3, start + 2, start + 1, start))
        faces.append((end, end + 1, end + 2, end + 3))

    root = floor(0.77 * rows)
    strip(0, root, 0, False)
    for column, tip in enumerate((0.95, 1, 0.95)):
        strip(root, floor(tip * rows), column, True)
    mesh = bpy.data.meshes.new("Card foot")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    foot = bpy.data.objects.new("Card foot", mesh)
    foot.location = place
    bpy.context.collection.objects.link(foot)


def _prints(d: dict, diameter: float, feet: int = 1) -> int:
    """Count whole prints on one path when a run starts with the foot down."""
    free = d["path_length"] - d["foot_start"] - d["foot_length"] / 2
    return 1 + floor(free / (pi * diameter / feet))


def _check(d: dict) -> tuple[int, int]:
    """Compare both runs before anything is drawn."""
    thin, thick = _prints(d, d["thin_diameter"]), _prints(d, d["thick_diameter"])
    if thick < 2 or thin < thick + 2:
        raise ValueError("Each roller must repeat its print and the counts must differ by two or more")
    if _prints(d, 3.0) <= thick:
        raise ValueError("A slightly thicker glue stick must still leave more prints")
    height = d["foot_layers"] * d["card_thickness"]
    if not 0.08 <= height <= 0.3 * d["path_thickness"]:
        raise ValueError("The foot must stand out from the roller and must not cut through the clay")
    if d["foot_width"] >= d["path_width"] or d["foot_length"] / 2 >= d["foot_start"]:
        raise ValueError("The whole foot must land on the path")
    if d["foot_width"] + 2 > d["tape_width"] or d["tape_width"] >= d["tube_length"]:
        raise ValueError("One turn of tape must cover the foot and hold 1 cm on both sides")
    if d["foot_length"] > 0.45 * pi * d["thin_diameter"]:
        raise ValueError("The foot must leave most of the way round a roller free")
    card, folded = d["foot_card"][0], d["foot_card"][1] / 2
    if 3 * d["foot_width"] + 2 > card or d["foot_length"] + 0.5 > folded:
        raise ValueError("Three feet, one of them for the challenge, must fit on the folded card")
    if d["tube_length"] / 2 >= 2 * d["path_offset"] - d["path_width"] / 2:
        raise ValueError("A roller must stay clear of the other path")
    length, width = d["paper"]
    if d["path_length"] > length or 2 * d["path_offset"] + d["path_width"] > width:
        raise ValueError("Both paths must fit on the paper")
    if d["tube_length"] < 9:
        raise ValueError("The rollers must be too long for a mouth")
    return thin, thick


def assemble() -> None:
    """Lay two paths on the paper and rest one roller at the start of each."""
    d = dimensions()
    thin, thick = _check(d)
    clay = material("Soft orange clay", (0.90, 0.27, 0.04), (5, 5, 5), 0.01, 0.6)
    paper = material("Baking paper", (0.93, 0.90, 0.82), (4, 4, 4), 0.004)
    foot = material("Blue printed card", (0.03, 0.16, 0.55), (4, 4, 4), 0.002, 0.4)
    film = material("Pale plastic tape", (0.86, 0.90, 0.90), (5, 5, 5), 0.002, 0.3)
    stick = material("Teal plastic", (0.03, 0.45, 0.42), (5, 5, 5), 0.002, 0.35)
    cap = material("White plastic", (0.90, 0.92, 0.92), (5, 5, 5), 0.002, 0.35)
    core = material("Kraft cardboard tube", (0.62, 0.42, 0.24), (12, 12, 12), 0.008)
    wool = material("Coral cotton sock", (0.80, 0.16, 0.12), (16, 16, 16), 0.03)

    kitchen_table(58, 30, material("Pale blue cotton mat", (0.55, 0.70, 0.76), (9, 9, 9), 0.006))
    sheet = 0.03
    box("Baking paper", (0, 0, sheet / 2), (*d["paper"], sheet), paper, 0)
    for side in (-1, 1):
        size = (d["path_length"], d["path_width"], d["path_thickness"])
        box("Clay path", (0, side * d["path_offset"], sheet + size[2] / 2), size, clay, 0.35)

    half, band = d["tube_length"] / 2, d["tape_width"] / 2
    left = -d["paper"][0] / 2 - 1
    small, big = d["thin_diameter"] / 2, d["thick_diameter"] / 2

    # The front roller is the glue stick, with its cap towards the reader.
    spot = (left - small, -d["path_offset"], small + TAPE)
    _lathe("Glue stick", [(-half + 2.6, small), (half - 0.1, small), (half, small - 0.1)], spot, stick)
    _lathe("Glue stick cap", [(-half, small - 0.15), (-half + 0.15, small), (-half + 2.6, small)], spot, cap)
    _lathe("Tape", [(-band, small + TAPE), (band, small + TAPE)], spot, film)
    _foot(d, small + TAPE, spot, foot)

    spot = (left - big - 5, d["path_offset"], big + TAPE)
    rings = [(-half, big), (half, big), (half, big - 0.12), (-half, big - 0.12)]
    _lathe("Cardboard tube", rings, spot, core, closed=True)
    _lathe("Rolled sock", [(-half + 0.8, 1.3), (-half + 0.4, 0.6), (-half + 0.4, 0.2)], spot, wool)
    _lathe("Rolled sock", [(-half + 0.8, big - 0.14), (half - 0.8, big - 0.14)], spot, wool)
    _lathe("Tape", [(-band, big + TAPE), (band, big + TAPE)], spot, film)
    _foot(d, big + TAPE, spot, foot)
    if spot[0] - big < -28:
        raise ValueError("The rollers must rest on the mat")

    light((-40, -50, 70), (0, 0, 0), 24000, 40)
    light((50, -30, 60), (0, 0, 0), 9000, 45)
    twice = _prints(d, d["thick_diameter"], 2)
    print(f"One turn: thin {2 * pi * small:.1f} cm, thick {2 * pi * big:.1f} cm")
    print(f"Whole prints on {d['path_length']} cm: thin {thin}, thick {thick}, thick with two feet {twice}")
