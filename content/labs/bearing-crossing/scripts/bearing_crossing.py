"""Show how a second line of sight can identify a single meeting point.

Purpose: Model two practice maps, first with one thread and then with two.
Scope: Three pairs of symbols and the three distinct intersections of their connecting segments.
Usage: Run make model bearing-crossing to check this indoor puzzle.
Outputs: Tabletop maps, raised threads and the ordered intersection letters.
Failure: Reject clipped marks, ambiguous sites, missed sites or a changed answer order.
Used by: The shared Blender studio and the illustrated map activity.
"""

from itertools import combinations
from math import atan2, hypot

import bpy
from studio import box, dimensions, light, material


def assemble() -> None:
    """Find the marked sites on each segment and check each pair has just one in common."""
    data = dimensions()
    width, height = data["sheet"]
    radius = data["symbol_radius"]
    lines = data["lines"]
    sites = data["sites"]
    hits = []
    for (x, y), (u, v) in lines:
        dx, dy = u - x, v - y
        length = hypot(dx, dy)
        if max(abs(x), abs(u)) + radius > width / 2 or max(abs(y), abs(v)) + radius > height / 2:
            raise ValueError("A landmark crosses the edge of the paper")
        on_line = {
            label
            for label, (a, b) in zip("ABC", sites, strict=True)
            if 0 < (a - x) * dx + (b - y) * dy < length**2 and abs((a - x) * dy - (b - y) * dx) < 0.001
        }
        if len(on_line) != 2:
            raise ValueError("One thread must pass through two marked positions")
        hits.append(on_line)
    answers = [a & b for a, b in combinations(hits, 2)]
    if answers != [{"A"}, {"B"}, {"C"}]:
        raise ValueError("The pairs must identify A, B and C in order")
    print(f"Thread crossings: {answers}, sites in cm: {sites}")

    desk = material("Ink blue desk", (0.06, 0.16, 0.23), (2, 12, 12), 0.02)
    paper = material("Map paper", (0.92, 0.84, 0.61), (10, 10, 10), 0.006)
    lake = material("Water", (0.12, 0.56, 0.86), (5, 5, 5), 0)
    ink = material("Ink", (0.02, 0.05, 0.11), (8, 8, 8), 0)
    colours = [
        material("Blue", (0.02, 0.23, 0.65), (7, 7, 7), 0.01),
        material("Orange", (0.92, 0.16, 0.02), (7, 7, 7), 0.01),
        material("Forest", (0.02, 0.4, 0.17), (7, 7, 7), 0.01),
    ]
    box("Desk", (0, 0, -0.5), (160, 160, 1), desk, 0)
    for count in (1, 2):
        centre = (count - 1.5) * (width + data["gap"])
        sheet = box("Map", (centre, 0, 0.06), (width, height, 0.12), paper, 0.04)
        if abs(sheet.dimensions.y - height) > 0.001:
            raise ValueError("The mesh and the printed map must have the same proportions")
        bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=1, depth=0.01, location=(centre + 6, 2.4, 0.125))
        bpy.context.object.scale = (1.85, 0.7, 1)
        bpy.context.object.data.materials.append(lake)
        for label, (x, y) in zip("ABC", sites, strict=True):
            bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.22, depth=0.02, location=(centre + x, y, 0.13))
            bpy.context.object.data.materials.append(ink)
            bpy.ops.object.text_add(location=(centre + x, y + (0.5 if y else -1.6), 0.14))
            letter = bpy.context.object
            letter.data.body = label
            letter.data.align_x = "CENTER"
            letter.data.size = 1.35
            letter.data.materials.append(ink)
        for i, segment in enumerate(lines):
            for x, y in segment:
                bpy.ops.mesh.primitive_cylinder_add(
                    vertices=(48, 4, 3)[i], radius=radius, depth=0.04, location=(centre + x, y, 0.14)
                )
                mark = bpy.context.object
                if i == 1:
                    mark.rotation_euler.z = 0.785398
                mark.data.materials.append(colours[i])
            if i < count:
                (x, y), (u, v) = segment
                thread = box(
                    "Taut cord",
                    (centre + (x + u) / 2, (y + v) / 2, 0.22 + i * 0.12),
                    (hypot(u - x, v - y), 0.12, 0.12),
                    colours[i],
                    0.055,
                )
                thread.rotation_euler.z = atan2(v - y, u - x)
    light((-20, -14, 33), (0, 0, 0), 11000, 25)
    light((17, 15, 30), (0, 0, 0), 7600, 20)
