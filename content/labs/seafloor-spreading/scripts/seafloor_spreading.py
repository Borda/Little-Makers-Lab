"""Build the shoebox sea floor and measure two matching paper strips at three pulls.

Purpose: Model how equal strips feed through a shared slit as their oldest bands move away from it.
Scope: Read centimetres from out/geometry.json. Follow each strip from its folded tab over the lid, round the edge of
    the slit and down to the floor of the box. Check the smallest lid and the reversed strips of the challenge too.
Usage: Run make model seafloor-spreading or make lab seafloor-spreading from the repository root.
Outputs: Add the finished box at the first setting to the shared studio and report clearances and stripe positions.
Failure: Raise ValueError if a strip jams in the slit, leaves the lid, slips inside or leaves the box.
Used by: The shared Blender studio for dimension checks and the illustrated opening.
"""

from itertools import pairwise
from math import cos, isclose, pi, radians, sin

import bpy
from studio import box, dimensions, light, material

ABOVE = 0.03  # Height of a strip over the lid, so that the paper faces stay apart.
CURL = 1.5  # Radius of the curl where a long tail meets the floor of the box.
LEAN = radians(72)  # The folded tab springs open a little.


def _plate(name: str, points: list, surface: bpy.types.Material) -> bpy.types.Object:
    """Add one flat face from its corners."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], [tuple(range(len(points)))])
    mesh.update()
    plate = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(plate)
    plate.data.materials.append(surface)
    return plate


def _route(data: dict, top: float, shown: float, tab: float, unit: float) -> list[tuple[float, float, float]]:
    """List distance along the strip, distance from the middle and height, from the tip to the hidden end."""
    edge, radius = data["slit"][1] / 2, data["bend_radius"]
    height = top + ABOVE
    points = [(-tab, edge + shown + tab * cos(LEAN), height + tab * sin(LEAN))] if tab else []
    stations = {0, shown} | {n * unit for n in range(1, 4) if n * unit < shown}
    points += [(t, edge + shown - t, height) for t in sorted(stations)]
    travel, hidden = shown, data["strip_length"] - tab - shown
    # Turn a quarter circle round the edge of the slit.
    points += [
        (travel + radius * a, edge - radius * sin(a), height - radius + radius * cos(a))
        for a in (pi / 2 * step / 8 for step in range(1, 9))
    ]
    hidden -= radius * pi / 2
    travel += radius * pi / 2
    x, z = edge - radius, height - radius
    drop = z - data["board"] - ABOVE - CURL
    straight = min(hidden, drop)
    points.append((travel + straight, x, z - straight))
    left = hidden - straight
    if left > 0:
        turn = min(left / CURL, pi / 2)
        points += [
            (travel + straight + CURL * a, x + CURL * (1 - cos(a)), z - straight - CURL * sin(a))
            for a in (turn * step / 8 for step in range(1, 9))
        ]
        rest = left - CURL * pi / 2
        if rest > 0:
            points.append((travel + hidden, x + CURL + rest, z - straight - CURL))
    return points


def _strip(data: dict, side: int, route: list, bands: list) -> bpy.types.Object:
    """Build one paper strip along its route and colour its bands."""
    half, unit = data["strip_width"] / 2, data["band_length"]
    vertices = [(side * x, y, z) for _, x, z in route for y in (-half, half)]
    mesh = bpy.data.meshes.new("Numbered paper strip")
    mesh.from_pydata(vertices, [], [(i, i + 1, i + 3, i + 2) for i in range(0, len(vertices) - 2, 2)])
    mesh.update()
    strip = bpy.data.objects.new("Paper strip", mesh)
    bpy.context.collection.objects.link(strip)
    for color in bands:
        mesh.materials.append(color)
    for face, start, end in zip(mesh.polygons, route, route[1:], strict=False):
        middle = (start[0] + end[0]) / 2
        face.material_index = 3 if middle < 0 else min(3, int(middle / unit))
    return strip


def _check(data: dict, top: float) -> None:
    """Measure every setting and the reversed strips of the challenge."""
    slit, width = data["slit"], data["strip_width"]
    side_play = (slit[0] - width) / 2
    between = 2 * (slit[1] / 2 - data["bend_radius"])
    if side_play <= 0 or between <= 0:
        raise ValueError("The slit must clear the width of a strip and both bends")
    paper, lid = data["floor_paper"], data["smallest_lid"]
    wider = 2 * (data["lid_play"] + data["board"])
    if any(sheet > side + wider for sheet, side in zip(paper, data["box_size"], strict=False)):
        raise ValueError("The blue paper must not hang over the lid")
    print(f"Slit: {side_play:g} cm beside a strip, {between:g} cm between the two strips")
    unit, tab = data["band_length"], data["tab_length"]
    settings = [("band", unit, n, tab) for n in data["band_counts"]]
    settings.append(("challenge band", data["challenge_band_length"], 3, 0))
    for name, length, count, fold in settings:
        shown = length * count
        route = _route(data, top, shown, fold, length)
        hidden = data["strip_length"] - fold - shown
        reach = max(x for travel, x, _ in route if travel <= 0)
        # The nearer edge of band 1 lies one band length behind the tip.
        gap = next((x for travel, x, _ in route if isclose(travel, length)), slit[1] / 2) - slit[1] / 2
        if not isclose(gap, shown - length, abs_tol=0.0001):
            raise ValueError(f"Band 1 is displaced: {gap:g} cm")
        if reach > lid[0] / 2 or hidden < 2:
            raise ValueError(f"{count} {name}(s): reach {reach:g} cm, only {hidden:g} cm stays inside")
        if min(z for _, _, z in route) < data["board"] or max(x for t, x, _ in route if t > 0) > lid[0] / 2:
            raise ValueError("A strip leaves the box")
        length_built = sum(((b[1] - a[1]) ** 2 + (b[2] - a[2]) ** 2) ** 0.5 for a, b in pairwise(route))
        if not isclose(length_built, data["strip_length"], abs_tol=0.05):
            raise ValueError(f"The strip changed its length to {length_built:g} cm")
        print(f"{count} {name}(s): gap to band 1 {abs(gap):.0f} cm, reach {reach:.1f} cm, {hidden:g} cm stays inside")


def _number(value: int, place: tuple, ink: bpy.types.Material) -> None:
    """Write a pencil number on a band."""
    bpy.ops.object.text_add(location=place)
    label = bpy.context.object
    label.name = f"Band {value} pencil mark"
    label.data.body = str(value)
    label.data.align_x = label.data.align_y = "CENTER"
    label.data.size = 1.9
    label.data.materials.append(ink)


def _shell(data: dict, top: float, card: bpy.types.Material, cover: bpy.types.Material) -> None:
    """Build the open box and its lid with the slit."""
    length, width, height = data["box_size"]
    board, rim, play = data["board"], data["lid_rim"], data["lid_play"]
    box("Shoebox floor card", (0, 0, board / 2), (length, width, board), card, 0.03)
    for side in (-1, 1):
        box("Shoebox long wall card", (0, side * (width - board) / 2, height / 2), (length, board, height), card, 0.03)
        box("Shoebox end wall card", (side * (length - board) / 2, 0, height / 2), (board, width, height), card, 0.03)
    outer, deep = length + 2 * (play + board), width + 2 * (play + board)
    middle = top - rim / 2
    for side in (-1, 1):
        y, x = side * (deep - board) / 2, side * (outer - board) / 2
        box("Lid long rim card", (0, y, middle), (outer, board, rim), cover, 0.03)
        box("Lid end rim card", (x, 0, middle), (board, deep, rim), cover, 0.03)
    # Four plates leave the slit open in the middle.
    across, along = data["slit"][1] / 2, data["slit"][0] / 2
    z = top - board / 2
    for side in (-1, 1):
        x = side * (outer / 2 + across) / 2
        box("Lid card", (x, 0, z), (outer / 2 - across, deep, board), cover, 0)
        y = side * (deep / 2 + along) / 2
        box("Lid card", (0, y, z), (2 * across, deep / 2 - along, board), cover, 0)


def _picture(data: dict, base: float, front: float, paper: bpy.types.Material, hot: bpy.types.Material) -> None:
    """Glue the picture of rising hot rock to the front wall under the lid."""
    length, high = data["picture_size"]
    if front <= 0 or base <= 0:
        raise ValueError("The picture does not fit under the lid")
    y = -front - 0.02
    half = length / 2
    _plate("Picture paper", [(-half, y, base), (half, y, base), (half, y, base + high), (-half, y, base + high)], paper)
    side = [(0.7 + 4.3 * (1 - step / 16) ** 2.4, high * step / 16) for step in range(17)]
    outline = [(-x, y - 0.02, base + z) for x, z in side] + [(x, y - 0.02, base + z) for x, z in reversed(side)]
    _plate("Hot rock pencil drawing", outline[::-1], hot)


def assemble() -> None:
    """Check every trial and display the finished box before the first pull."""
    data = dimensions()
    top = data["box_size"][2] + data["board"]
    _check(data, top)
    card = material("Shoebox kraft card", (0.55, 0.33, 0.15), (26, 26, 26), 0.016)
    cover = material("Lid kraft card", (0.62, 0.39, 0.19), (26, 26, 26), 0.016)
    sea = material("Ocean blue paper", (0.055, 0.35, 0.54), (26, 26, 26), 0.01)
    surface = material("Warm marble desktop", (0.62, 0.55, 0.44), (6, 6, 6), 0.01)
    white = material("White drawing paper", (0.89, 0.88, 0.82), (30, 30, 30), 0.004)
    hot = material("Orange pencil", (0.93, 0.30, 0.05), (30, 30, 30), 0.004)
    ink = material("Dark pencil", (0.035, 0.042, 0.06), (40, 40, 40), 0)
    colors = [(0.60, 0.42, 0.82), (0.93, 0.40, 0.16), (0.96, 0.70, 0.12), (0.89, 0.88, 0.80)]
    bands = [material(f"Paper band {index}", color, (30, 30, 30), 0.004) for index, color in enumerate(colors, 1)]
    box("Table", (0, 0, -1), (100, 100, 2), surface, 0)
    _shell(data, top, card, cover)
    across, along = data["slit"][1] / 2, data["slit"][0] / 2
    half, deep = data["floor_paper"][0] / 2, data["floor_paper"][1] / 2
    z = top + 0.012
    for side in (-1, 1):
        # One half of the blue paper with its notch in the crease.
        outline = [(0, -deep), (half, -deep), (half, deep), (0, deep), (0, along), (across, along), (across, -along)]
        outline.append((0, -along))
        points = [(side * x, y, z) for x, y in outline]
        _plate("Blue sea floor paper", points if side > 0 else points[::-1], sea)
        route = _route(data, top, data["band_length"], data["tab_length"], data["band_length"])
        _strip(data, side, route, bands)
        _number(1, (side * (across + data["band_length"] / 2), 0, top + ABOVE + 0.01), ink)
    base = data["box_size"][2] - data["lid_rim"] - 0.3 - data["picture_size"][1]
    _picture(data, base, data["box_size"][1] / 2, white, hot)
    light((-20, -30, 35), (0, 0, 5), 14500, 25)
    light((25, 12, 32), (0, 0, 5), 5500, 22)
