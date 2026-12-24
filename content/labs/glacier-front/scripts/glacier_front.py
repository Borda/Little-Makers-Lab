"""Build the dough-and-pebble valley model and check its three travel settings.

Purpose: Reproduce the tabletop model at the same centimetre scale used to place the materials and compare each run.
Scope: Make a tray, paper liner, foil hillsides, a dough loaf with a flat front, three pencil lines and five starting pebbles. Check the footprint and contacts from the actual mesh.
Usage: Run make model glacier-front to verify assembly placements or make render glacier-front to see the starting position.
Outputs: Add the model to the shared studio and report the travel settings and clearances.
Failure: Raise ValueError if the lump leaves the valley or a starting pebble misses the floor or travel path.
Used by: The local model gate and Blender rendering for illustrated lab openings.
"""

from math import isclose
from random import Random

import bpy
from studio import box, dimensions, light, material


def _bounds(obj):
    """Measure an object's mesh in the world axes."""
    bpy.context.view_layer.update()
    points = [obj.matrix_world @ vertex.co for vertex in obj.data.vertices]
    return [(min(axis), max(axis)) for axis in zip(*points)]


def _shaped(name, location, size, finish, pattern, kind="stone"):
    """Shape a lumpy stone, a crumpled foil roll or a dough loaf with a flat front to the given outside size."""
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3 if kind == "stone" else 5)
    obj = bpy.context.object
    obj.name = name
    rng = Random(pattern)
    spread = {"stone": (0.78, 1.13), "roll": (0.95, 1.05), "loaf": (0.998, 1.002)}[kind]
    for vertex in obj.data.vertices:
        x, y, z = (abs(value) for value in vertex.co)
        if kind == "loaf":
            vertex.co /= (x**7 + y**7 + z**7) ** (1 / 7)
        elif kind == "roll":
            vertex.co /= (x**9 + (y * y + z * z) ** 4.5) ** (1 / 9)
        vertex.co *= rng.uniform(*spread)
    for axis, (low, high) in enumerate(_bounds(obj)):
        for vertex in obj.data.vertices:
            vertex.co[axis] = size[axis] * ((vertex.co[axis] - low) / (high - low) - 0.5)
    obj.data.update()
    obj.location = location
    obj.data.materials.append(finish)
    for face in obj.data.polygons:
        face.use_smooth = kind == "loaf"
    return obj


def assemble() -> None:
    """Check clearance in the foil valley and show the five pebbles before the push."""
    d = dimensions()
    length, width = d["tray"]
    base, rim = d["base"], d["rim"]
    floor = base + 0.02
    lump_l, lump_w, lump_h = d["dough"]
    _, roll_w, roll_h = d["roll"]
    side = (d["valley_width"] + roll_w) / 2
    front = d["start_front"]

    tray = material("Dark teal tray", (0.025, 0.28, 0.34), (8, 8, 8), 0.014)
    paper = material("Sand coloured liner", (0.75, 0.58, 0.35), (9, 9, 12), 0.012)
    foil = material("Wrinkled foil", (0.51, 0.60, 0.63), (0.9, 6, 8), 0.13, 0.36)
    foil.node_tree.nodes.get("Principled BSDF").inputs["Metallic"].default_value = 0.70
    dough = material("Ice blue modelling dough", (0.16, 0.61, 0.78), (5, 4, 6), 0.022)
    shale = material("Dark marked pebble", (0.075, 0.09, 0.12), (11, 9, 12), 0.07)
    stones = material("Warm river stones", (0.48, 0.26, 0.15), (8, 9, 11), 0.09)
    pencil = material("Pencil line", (0.10, 0.12, 0.15), (5, 5, 5), 0.0)
    desk = material("Soft grey tabletop", (0.27, 0.35, 0.33), (9, 9, 9), 0.015)

    box("Tray floor", (0, 0, base / 2), (length + 0.6, width + 0.6, base), tray, 0.10)
    box("Paper liner", (0, 0, base + 0.01), (length, width, 0.02), paper, 0)
    for run in d["runs"]:
        box("Pencil line", (front + run, 0, floor + 0.002), (0.12, width - 0.02, 0.004), pencil, 0)
    for sign in (-1, 1):
        box("Tray edge", (0, sign * (width + 0.3) / 2, base + rim / 2), (length + 0.6, 0.3, rim), tray, 0.13)
        box("Tray end", (sign * (length + 0.3) / 2, 0, base + rim / 2), (0.3, width, rim), tray, 0.13)
    near, far = [
        _shaped("Foil hillside", (0, sign * side, floor + roll_h / 2), d["roll"], foil, 30 + sign, "roll")
        for sign in (-1, 1)
    ]
    open_near, open_far = _bounds(near)[1][1], _bounds(far)[1][0]
    model = _shaped("Glacier dough", (0, 0, floor + lump_h / 2), d["dough"], dough, 22, "loaf")

    for shift in d["runs"]:
        model.location.x = front + shift - lump_l / 2
        (x0, x1), (y0, y1), (z0, _) = _bounds(model)
        if not (-length / 2 < x0 < x1 < length / 2 and open_near < y0 < y1 < open_far):
            raise ValueError("A dough position leaves the lined valley")
        if not isclose(x1, front + shift, abs_tol=0.0001) or not isclose(z0, floor, abs_tol=0.0001):
            raise ValueError("The front must reach its mark with the underside on the liner")
        print(
            f"Travel {shift:g} cm; front {x1:g} cm; minimum side clearance {min(y0 - open_near, open_far - y1):.2f} cm."
        )
    model.location.x = front - lump_l / 2

    stone_h = d["pebble_size"][2]
    for index, (x, y) in enumerate(d["pebbles"]):
        finish = shale if index == d["target_stone"] else stones
        pebble = _shaped("Pebble", (x, y, floor + stone_h / 2), d["pebble_size"], finish, index + 10)
        (x0, x1), (y0, y1), (z0, _) = _bounds(pebble)
        if not (front < x0 < x1 < front + max(d["runs"]) and -lump_w / 2 < y0 < y1 < lump_w / 2):
            raise ValueError("A pebble starts outside the swept footprint")
        if not isclose(z0, floor, abs_tol=0.0001):
            raise ValueError("Every pebble must start on the paper")
    print(f"Valley width {open_far - open_near:.2f} cm; {len(d['pebbles'])} pebbles start on the liner.")
    box("Desk", (0, 0, -0.5), (250, 250, 1), desk, 0)
    light((-20, -14, 33), (0, 0, 0), 11500, 25)
    light((17, 15, 30), (0, 0, 0), 7800, 20)
