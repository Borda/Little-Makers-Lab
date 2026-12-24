"""Build the printed card with three drawn claps and the ruler used to read them.

Purpose: Give the lab a tabletop opening view of the phone-free activity at its printed size. Show three drawn claps on
    one centre line and check that the tallest upward tip belongs to a different clap than the largest swing.
Scope: Read centimetres from out/geometry.json. Place the centre line, claps, letters and ruler on dimensioned objects.
    The claps are drawn examples, with no simulation or audio recording in the scene.
Usage: Run make model applause-drawing or make render applause-drawing at the repository root.
Outputs: Populate the shared tabletop scene and print the swing of each clap measured in Blender.
Failure: Raise if claps overlap, if swings differ by less than 2 mm or if the ruler covers a clap or a letter.
Used by: The applause-drawing model and render workflow.
"""

from itertools import pairwise

import bpy
from studio import box, dimensions, light, material


def _ink(name: str, vertices: list[tuple], z: float, ink, width: float):
    """Make a visible ink stroke across a flat face."""
    path = bpy.data.curves.new(name, "CURVE")
    path.dimensions = "3D"
    path.bevel_depth = width
    path.bevel_resolution = 2
    spline = path.splines.new("POLY")
    spline.points.add(len(vertices) - 1)
    for point, (x, y) in zip(spline.points, vertices, strict=True):
        point.co = (x, y, z, 1)
    obj = bpy.data.objects.new(name, path)
    bpy.context.collection.objects.link(obj)
    path.materials.append(ink)
    return spline


def _letter(value: str, x: float, y: float, z: float, size: float, ink) -> float:
    """Print a mark centred on a point and return its lowest edge."""
    bpy.ops.object.text_add()
    mark = bpy.context.object
    mark.name = f"Mark {value}"
    mark.data.body = value
    mark.data.size = size
    mark.data.offset = size * 0.035
    mark.data.materials.append(ink)
    bpy.ops.object.convert(target="MESH")
    bpy.ops.object.origin_set(type="ORIGIN_GEOMETRY", center="BOUNDS")
    mark.location = (x, y, z)
    return y - mark.dimensions.y / 2


def _draw_claps(d: dict, top: float) -> tuple[dict[str, tuple[float, float]], float]:
    """Draw the claps and letters, then return each upward and downward reach and the lowest printed edge."""
    axis_ink = material("Grey centre line ink", (0.03, 0.06, 0.10), (40, 40, 40), 0)
    trace_ink = material("Violet clap ink", (0.07, 0.012, 0.24), (42, 42, 42), 0)
    _ink("Centre line", [(0, 0), (d["line"], 0)], top, axis_ink, 0.02)
    reach, ends, lowest = {}, [], 0.0
    for start, (name, points) in zip(d["clap_starts"], d["claps"].items(), strict=True):
        trace = _ink(f"Clap {name}", [(start + dx, height) for dx, height in points], top + 0.004, trace_ink, 0.036)
        heights = [point.co.y for point in trace.points]
        reach[name] = (max(heights), -min(heights))
        ends.append((start, start + points[-1][0]))
        lowest = min(
            lowest, *heights, _letter(name, start + d["letter_right"], -d["letter_drop"], top + 0.004, 0.62, axis_ink)
        )
    if ends[0][0] < 0 or ends[-1][1] > d["line"] or any(b[0] - a[1] < 0.5 for a, b in pairwise(ends)):
        raise ValueError("Leave a quiet gap around each clap on the centre line")
    return reach, lowest


def _place_ruler(d: dict, top: float) -> float:
    """Lay the divided ruler on the card and return its far edge."""
    rx, ry, rz = d["ruler"]
    x, y = d["ruler_centre"]
    plastic = material("Blue plastic ruler", (0.10, 0.42, 0.78), (6, 40, 40), 0.004)
    mark_ink = material("Navy division ink", (0.01, 0.05, 0.13), (40, 40, 40), 0)
    ruler = box("Ruler", (x, y, top + rz / 2), (rx, ry, rz), plastic, 0.04)
    ruler_top = max((ruler.matrix_world @ vertex.co).z for vertex in ruler.data.vertices)
    far_edge = max((ruler.matrix_world @ vertex.co).y for vertex in ruler.data.vertices)
    for tick in range(151):
        tx = x - rx / 2 + 0.5 + tick / 10
        length = 0.6 if tick % 10 == 0 else 0.45 if tick % 5 == 0 else 0.3
        _ink("Ruler division", [(tx, far_edge - 0.05), (tx, far_edge - 0.05 - length)], ruler_top, mark_ink, 0.011)
        if tick % 10 == 0:
            _letter(str(tick // 10), tx, far_edge - 0.95, ruler_top + 0.002, 0.42, mark_ink)
    return far_edge


def assemble() -> None:
    """Place the card, compare the drawn swings and lay a ruler below them."""
    d = dimensions()
    width, depth, top = d["sheet"]
    paper = material("White paper card", (0.93, 0.92, 0.88), (33, 39, 61), 0.002)
    box("Printed card", (width / 2 - d["graph_left"], depth / 2 - d["graph_above_edge"], top / 2), d["sheet"], paper, 0)
    reach, lowest = _draw_claps(d, top)
    swings = {name: max(both) for name, both in reach.items()}
    for name, (up, down) in reach.items():
        print(f"Clap {name}: {up * 10:.0f} mm up, {down * 10:.0f} mm down, swing {swings[name] * 10:.0f} mm")
    ordered = sorted(swings.values())
    if any(b - a < 0.199 for a, b in pairwise(ordered)):
        raise ValueError("Swings must differ by at least 2 mm to be read with a ruler")
    if max(swings, key=lambda name: swings[name]) == max(reach, key=lambda name: reach[name][0]):
        raise ValueError("The largest swing should not belong to the highest tip")
    gap = lowest - _place_ruler(d, top)
    if gap <= 0:
        raise ValueError("The ruler covers part of the graph")
    print(f"Card {width:g} x {depth:g} cm, ruler {gap * 10:.0f} mm below the graph")
    desk = material("Blue-green worktop", (0.25, 0.47, 0.44), (8, 14, 12), 0.007)
    box("Table", (0, 0, -0.5), (95, 84, 1), desk, 0.14)
    light((-14, 9, 13), (4, 0, 0), 2600, 9)
    light((18, 8, 13), (4, 0, 0), 1300, 9)
