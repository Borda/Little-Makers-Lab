"""Model a canal lock with a pair of open cups and floating bottle caps.

Purpose: Check the positions of two identical boats relative to a common tabletop at three filling stages and the marks
    on the tape that tell the child when to stop pouring.
Scope: Read centimetres from out/geometry.json. The draft is an illustrative assumption. Water has a recess for the
    submerged portion of each cap. The mesh does not predict displacement, stability or the flow through a gate.
Usage: Run make model water-lock or make render water-lock from the repository root.
Outputs: Add the cups, marked tapes, water, caps and lighting to the studio and print measured gaps between the rims.
Failure: Raise ValueError before export if the cups overlap, a cap does not fit, a mark leaves its tape or the trial
    levels disagree.
Used by: tools/studio.py during local geometry checks and illustrated builds.
"""

from math import cos, isclose, sin, tau

import bpy
from liquids import clear_wall, liquid
from mathutils import Vector
from studio import box, dimensions, light, material


def _vessel(name, x, profile, finish):
    """Turn a radial section into a closed solid with an open recess at the top."""
    n = 128
    vertices = [(r * cos(tau * i / n), r * sin(tau * i / n), z) for r, z in profile for i in range(n)]
    faces = [tuple(reversed(range(n))), tuple(range(len(vertices) - n, len(vertices)))]
    for start in range(0, len(vertices) - n, n):
        for i in range(n):
            a, b = start + i, start + (i + 1) % n
            faces.append((a, b, b + n, a + n))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = abs(face.normal.z) < 0.01
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.location.x = x
    return obj


def _boat(d, cup, level, water, orange):
    """Fit the water around the cap and measure its rim from the tabletop."""
    radius = d["cup_diameter"] / 2 - d["wall"]
    r = d["cap_diameter"] / 2
    bottom = level - d["draft"]
    top = bottom + d["cap_height"]
    inside = r - d["cap_wall"]
    base = bottom + d["cap_wall"]
    x = cup.location.x
    fill = _vessel("Water", x, [(radius - 0.003, d["wall"]), (radius - 0.003, level), (r, level), (r, bottom)], water)
    cap = _vessel("Boat", x, [(r, bottom), (r, top), (inside, top), (inside, base)], orange)
    bpy.context.view_layer.update()
    floor = cup.data.polygons[1].center.z
    surface = max(v.co.z for v in fill.data.vertices)
    low, high = min(v.co.z for v in cap.data.vertices), max(v.co.z for v in cap.data.vertices)
    clearance = (fill.dimensions.x - cap.dimensions.x) / 2
    if clearance <= 0 or not floor < low < surface < high < cup.dimensions.z:
        raise ValueError("The boat must clear the cup floor and walls with its rim above water inside the cup")
    for measured, expected in (
        (min(v.co.z for v in fill.data.vertices), floor),
        (surface, level),
        (surface - low, d["draft"]),
        (high - low, d["cap_height"]),
        (high, level + d["cap_height"] - d["draft"]),
    ):
        if not isclose(measured, expected, abs_tol=0.00001):
            raise ValueError(f"Measured {measured} cm, expected {expected} cm")
    print(f"{cup.name}: water {surface:g} cm, rim {high:.2f} cm, side clearance {clearance:.2f} cm")
    return fill, cap, high


def _patch(name, cup, radius, bottom, top, centre, width, finish):
    """Wrap a thin upright strip around the outside of a cup, centred at an angle seen from above."""
    n = 16
    half = width / radius / 2
    vertices = []
    for r in (radius, radius + 0.02):
        for z in (bottom, top):
            for i in range(n + 1):
                a = centre - half + 2 * half * i / n
                vertices.append((r * cos(a), r * sin(a), z))
    row = n + 1
    faces = []
    for i in range(n):
        faces.append((i, i + row, i + row + 1, i + 1))
        faces.append((i + 2 * row, i + 2 * row + 1, i + 3 * row + 1, i + 3 * row))
        faces.append((i, i + 1, i + 2 * row + 1, i + 2 * row))
        faces.append((i + row, i + 3 * row, i + 3 * row + 1, i + row + 1))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.location.x = cup.location.x
    return obj


def _scale(d, cup, marks, tape, ink):
    """Stick a tape on the front of a cup and mark the levels measured from the table."""
    radius = d["cup_diameter"] / 2 + 0.01
    centre = tau * 0.75 - 0.7
    low, high = 0.1, d["tape_length"] + 0.1
    if high > d["cup_height"] - 0.2 or not all(low < mark < high for mark in marks):
        raise ValueError("Every mark must lie on a tape that stays below the cup rim")
    _patch("Tape", cup, radius, low, high, centre, d["tape_width"], tape)
    for mark in marks:
        _patch("Mark", cup, radius + 0.02, mark - 0.05, mark + 0.05, centre, d["tape_width"] - 0.1, ink)
    print(f"{cup.name}: tape {low:g} to {high:g} cm, marks at {', '.join(f'{mark:g}' for mark in marks)} cm")


def assemble() -> None:
    """Compare the lock with the fixed canal, retaining the first stage for the opening."""
    d = dimensions()
    low, middle, high = d["lock_levels"]
    if not 0 < low < middle < high == d["canal_level"]:
        raise ValueError("Raise the lock in three stages until the water reaches the upper canal")
    plastic = material("Clear cups", (0.78, 0.92, 0.98), (1, 1, 1), 0, 0.10)
    water = material("Water", (0.30, 0.78, 0.95), (1, 1, 1), 0, 0.04)
    clear_wall(plastic)
    liquid(water)
    orange = material("Orange caps", (1.0, 0.16, 0.004), (18, 18, 0.2), 0.025, 0.32)
    outer, h, wall = d["cup_diameter"] / 2, d["cup_height"], d["wall"]
    # Widen the molded rim above the highest fill without changing the bore.
    section = [
        (outer - 0.1, 0),
        (outer, 0.1),
        (outer, h - 0.2),
        (outer + 0.09, h - 0.16),
        (outer + 0.1, h - 0.05),
        (outer, h),
        (outer - wall, h - 0.04),
        (outer - wall, wall),
    ]
    lock = _vessel("Lock", -d["spacing"] / 2, section, plastic)
    canal = _vessel("Canal", d["spacing"] / 2, section, plastic)
    _, _, reference = _boat(d, canal, d["canal_level"], water, orange)
    if canal.location.x - lock.location.x <= (lock.dimensions.x + canal.dimensions.x) / 2:
        raise ValueError("Leave a gap between the cups")
    for level in (high, middle, low):
        fill, cap, rim = _boat(d, lock, level, water, orange)
        if not isclose(reference - rim, d["canal_level"] - level, abs_tol=0.00001):
            raise ValueError("The cap rims must rise by the same amount as the water")
        print(f"Rim difference at {level:g} cm: {reference - rim:.2f} cm")
        if level != low:
            bpy.data.objects.remove(cap, do_unlink=True)
            bpy.data.objects.remove(fill, do_unlink=True)
    tape = material("Yellow paper tape", (0.96, 0.62, 0.10), (2, 2, 2), 0.004, 0.6)
    ink = material("Black ink", (0.02, 0.04, 0.07), (1, 1, 1), 0, 0.5)
    _scale(d, lock, d["lock_levels"], tape, ink)
    _scale(d, canal, [d["canal_level"]], tape, ink)
    wood = material("Ash", (0.78, 0.63, 0.43), (0.2, 8, 4), 0.014)
    box("Table", (0, 0, -1), (160, 160, 2), wood, 0.1)
    target = Vector((0, 0, 4))
    light((-16, -12, 24), target, 5400, 15)
    light((15, 8, 20), target, 5800, 12)
