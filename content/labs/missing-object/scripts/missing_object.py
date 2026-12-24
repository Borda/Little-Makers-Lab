"""Build the tray used for the missing-object game.

Purpose: Show a tray of distinct household objects and verify that the example arrangement fits.
Scope: Read centimetres from out/geometry.json and place solid versions of the seven example objects on a
    rectangular tray. The opening scene shows the largest group. Smaller groups use subsets of the same layout.
Usage: Run make model missing-object to check the arrangement or make render missing-object for the opening image.
Outputs: Populate the shared Blender studio and print the verified item count and minimum edge clearance for each set.
Failure: Raise ValueError if an object overhangs the tray, floats above the deck or overlaps another example object.
Used by: The lab builder and both card editions' geometry verification.
"""

from itertools import combinations
from math import isclose

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _oval(name, center, size, surface):
    """Make a rounded household object with the supplied footprint."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=0.5, location=center)
    item = bpy.context.object
    item.name = name
    item.dimensions = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    item.data.materials.append(surface)
    for face in item.data.polygons:
        face.use_smooth = True
    return item


def _bounds(item, graph):
    """Read the evaluated world-space limits from Blender."""
    placed = item.evaluated_get(graph)
    corners = [placed.matrix_world @ Vector(corner) for corner in placed.bound_box]
    return tuple((min(axis), max(axis)) for axis in zip(*corners))


def assemble() -> None:
    """Place all seven household objects and check the three subsets."""
    d = dimensions()
    width, depth, base, rim = d["tray_width"], d["tray_depth"], d["base"], d["rim"]
    wood = material("Warm maple tray", (0.50, 0.28, 0.13), (2, 14, 14), 0.015)
    deck = box("Tray base", (0, 0, base / 2), (width, depth, base), wood, 0.25)
    wall_height = d["rim_height"]
    for sign in (-1, 1):
        box("Long rim", (0, sign * (depth - rim) / 2, base + wall_height / 2), (width, rim, wall_height), wood, 0.19)
        box(
            "Short rim",
            (sign * (width - rim) / 2, 0, base + wall_height / 2),
            (rim, depth - 2 * rim, wall_height),
            wood,
            0.19,
        )

    finishes = {
        "sponge": ((0.95, 0.62, 0.024), 0.15),
        "block": ((0.04, 0.31, 0.71), 0.09),
        "lid": ((0.10, 0.50, 0.46), 0.09),
        "pencil": ((0.64, 0.07, 0.08), 0.16),
        "eraser": ((0.91, 0.22, 0.28), 0.17),
        "spoon": ((0.55, 0.61, 0.63), 0.09),
        "paper": ((0.93, 0.91, 0.84), 0.025),
    }
    parts = []
    for name, (color, radius) in finishes.items():
        w, h, t, x, y = d[name]
        surface = material(name, color, (14, 14, 14), 0.025 if name == "sponge" else 0.004)
        if name == "lid":
            parts.append([_oval(name, (x, y, base + t / 2), (w, h, t), surface)])
        elif name == "spoon":
            # Use two touching rounded pieces and measure their union as one object.
            bowl = _oval("Spoon bowl", (x + (w - t * 5) / 2, y, base + t / 2), (t * 5, h, t), surface)
            handle = _oval("Spoon handle", (x - (w - w * 0.77) / 2, y, base + t / 2), (w * 0.77, h * 0.30, t), surface)
            parts.append([bowl, handle])
        elif name == "eraser":
            # A red and a blue half touch in the middle and count as one object.
            blue = material("Eraser blue half", (0.12, 0.38, 0.75), (14, 14, 14), 0.004)
            left = box(name, (x - w / 4, y, base + t / 2), (w / 2, h, t), surface, radius)
            right = box("Eraser blue half", (x + w / 4, y, base + t / 2), (w / 2, h, t), blue, radius)
            parts.append([left, right])
        elif name == "pencil":
            # Three adjoining parts make the example pencil recognisable at card scale.
            wood_tip = material("Pencil wood", (0.73, 0.47, 0.22), (9, 15, 15), 0.008)
            graphite = material("Graphite", (0.08, 0.09, 0.10), (18, 18, 18), 0.002)
            stick = box(name, (x - 0.7, y, base + t / 2), (w - 1.4, h, t), surface, radius)
            end = box("Wood tip", (x + w / 2 - 0.82, y, base + t / 2), (1.16, h * 0.8, t * 0.8), wood_tip, 0.08)
            lead = box("Graphite tip", (x + w / 2 - 0.12, y, base + t / 2), (0.24, h * 0.4, t * 0.4), graphite, 0.04)
            parts.append([stick, end, lead])
        else:
            parts.append([box(name, (x, y, base + t / 2), (w, h, t), surface, radius)])

    graph = bpy.context.evaluated_depsgraph_get()
    deck_height = _bounds(deck, graph)[2][1]
    limits = []
    for piece in parts:
        bounds = [_bounds(item, graph) for item in piece]
        limits.append(tuple((min(axis[0] for axis in sides), max(axis[1] for axis in sides)) for sides in zip(*bounds)))
    # Subsets use the same positions, so the nested sets measure the same tray opening.
    if d["counts"] != [3, 5, len(parts)]:
        raise ValueError("Check the 3-, 5- and 7-object games")
    for count in d["counts"]:
        clearances = []
        for (x0, x1), (y0, y1), (low, _) in limits[:count]:
            room = min(width / 2 - rim - max(abs(x0), abs(x1)), depth / 2 - rim - max(abs(y0), abs(y1)))
            if room <= 0 or not isclose(low, deck_height, abs_tol=1e-5):
                raise ValueError("Every object must sit flat inside the tray")
            clearances.append(room)
        for first, second in combinations(limits[:count], 2):
            if all(a1 > b0 and b1 > a0 for (a0, a1), (b0, b1) in zip(first[:2], second[:2])):
                raise ValueError("Tray objects overlap")
        print(f"Tray fit: {count} objects, minimum rim clearance {min(clearances):.2f} cm")

    table = material("Blue tabletop", (0.19, 0.38, 0.53), (5, 8, 8), 0.01)
    box("Table", (0, 0, -1), (150, 150, 2), table, 0.15)
    light((-30, -15, 45), (0, 0, 1), 18000, 25)
    light((26, 13, 30), (0, 0, 1), 5800, 28)
