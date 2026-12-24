"""Model two rollers with one string foot each beside two clay paths.

Purpose: Check that the paths hold a clearly different number of prints and show the setup before the first run.
Scope: Rigid parts in centimetres. A glue stick and a stuffed cardboard tube wait on the table with their string feet
    on top, each at the start of its own path. The clay is smooth and soft clay is not simulated.
Usage: Run make model rolling-print-tube or make render rolling-print-tube from the repository root.
Outputs: Populate the shared studio with the paper, the two paths and the two rollers on a wooden table.
Failure: Paths too short for the compared prints, a string thicker than the clay or colliding rollers stop generation.
Used by: The local studio workflow for the rolling-print-tube lab's illustrated opening.
"""

from math import cos, floor, pi, sin, sqrt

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


def _foot(d: dict, radius: float, place: tuple, finish: bpy.types.Material) -> None:
    """Wrap a V of string over the top of a roller."""
    half = d["foot_width"] / 2
    reach = sqrt((d["string_length"] / 2) ** 2 - half**2)
    out = radius + TAPE + d["string_diameter"] / 2
    curve = bpy.data.curves.new("String foot", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = d["string_diameter"] / 2
    curve.bevel_resolution = 6
    curve.use_fill_caps = True
    line = curve.splines.new("POLY")
    steps = 48
    line.points.add(steps)
    for i, point in enumerate(line.points):
        t = 2 * i / steps - 1
        angle = pi / 2 - (0.5 - abs(t)) * reach / radius
        point.co = (out * cos(angle), t * half, out * sin(angle), 1)
    curve.materials.append(finish)
    string = bpy.data.objects.new("String foot", curve)
    string.location = place
    bpy.context.collection.objects.link(string)


def _prints(d: dict, diameter: float, feet: int = 1) -> int:
    """Count whole prints on one path when a run starts with the foot down."""
    reach = sqrt((d["string_length"] / 2) ** 2 - (d["foot_width"] / 2) ** 2)
    free = d["path_length"] - d["foot_start"] - reach / 2
    return 1 + floor(free / (pi * diameter / feet))


def _check(d: dict) -> tuple[int, int]:
    """Compare both runs before anything is drawn."""
    thin, thick = _prints(d, d["thin_diameter"]), _prints(d, d["thick_diameter"])
    if thick < 2 or thin < thick + 2:
        raise ValueError("Each roller must repeat its print and the counts must differ by two or more")
    if _prints(d, 3.0) <= thick:
        raise ValueError("A slightly thicker glue stick must still leave more prints")
    if d["string_diameter"] >= 0.7 * d["path_thickness"]:
        raise ValueError("The string must not cut through the clay")
    if d["foot_width"] >= d["path_width"]:
        raise ValueError("The whole foot must land on the path")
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
    string = material("Red cotton string", (0.70, 0.05, 0.04), (20, 20, 20), 0.01)
    film = material("Pale plastic tape", (0.86, 0.90, 0.90), (5, 5, 5), 0.002, 0.3)
    stick = material("Teal plastic", (0.03, 0.45, 0.42), (5, 5, 5), 0.002, 0.35)
    cap = material("White plastic", (0.90, 0.92, 0.92), (5, 5, 5), 0.002, 0.35)
    core = material("Kraft cardboard tube", (0.62, 0.42, 0.24), (12, 12, 12), 0.008)
    wool = material("Blue cotton sock", (0.10, 0.30, 0.62), (16, 16, 16), 0.03)

    kitchen_table(58, 30, material("Pale blue cotton mat", (0.55, 0.70, 0.76), (9, 9, 9), 0.006))
    sheet = 0.03
    box("Baking paper", (0, 0, sheet / 2), (*d["paper"], sheet), paper, 0)
    for side in (-1, 1):
        size = (d["path_length"], d["path_width"], d["path_thickness"])
        box("Clay path", (0, side * d["path_offset"], sheet + size[2] / 2), size, clay, 0.35)

    half = d["tube_length"] / 2
    left = -d["paper"][0] / 2 - 1
    small, big = d["thin_diameter"] / 2, d["thick_diameter"] / 2

    # The front roller is the glue stick, with its cap towards the reader.
    spot = (left - small, -d["path_offset"], small + TAPE)
    _lathe("Glue stick", [(-half + 2.6, small), (half - 0.1, small), (half, small - 0.1)], spot, stick)
    _lathe("Glue stick cap", [(-half, small - 0.15), (-half + 0.15, small), (-half + 2.6, small)], spot, cap)
    _lathe("Tape", [(-2.1, small + TAPE), (2.1, small + TAPE)], spot, film)
    _foot(d, small, spot, string)

    spot = (left - big - 5, d["path_offset"], big + TAPE)
    rings = [(-half, big), (half, big), (half, big - 0.12), (-half, big - 0.12)]
    _lathe("Cardboard tube", rings, spot, core, closed=True)
    _lathe("Rolled sock", [(-half + 0.8, 1.3), (-half + 0.4, 0.6), (-half + 0.4, 0.2)], spot, wool)
    _lathe("Rolled sock", [(-half + 0.8, big - 0.14), (half - 0.8, big - 0.14)], spot, wool)
    _lathe("Tape", [(-2.1, big + TAPE), (2.1, big + TAPE)], spot, film)
    _foot(d, big, spot, string)
    if spot[0] - big < -28:
        raise ValueError("The rollers must rest on the mat")

    light((-40, -50, 70), (0, 0, 0), 24000, 40)
    light((50, -30, 60), (0, 0, 0), 9000, 45)
    twice = _prints(d, d["thick_diameter"], 2)
    print(f"One turn: thin {2 * pi * small:.1f} cm, thick {2 * pi * big:.1f} cm")
    print(f"Whole prints on {d['path_length']} cm: thin {thin}, thick {thick}, thick with two feet {twice}")
