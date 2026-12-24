"""Model the interchangeable fences and the tissue indicator for a tabletop airflow test.

Purpose: Show a slatted fence on the paper track, a solid replacement and the fanning card lying ready.
Scope: Read centimetres from out/geometry.json and model the indicator as a tissue strip at rest. The visible gaps
    model a porous barrier without prescribing an outcome for the airflow or modelling turbulence.
Usage: Run make model windbreak-gap or make render windbreak-gap from the repository root.
Outputs: Add the table, paper track, both fences, card fan, pencil, clay feet and tissue to the shared scene. Log measured gaps and
    the distances from the test fence to the fan start and the pencil.
Failure: Raise ValueError when the panels, openings or test positions disagree before saving a model.
Used by: tools/studio.py during local publication builds.
"""

from itertools import pairwise
from math import isclose, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _bounds(obj):
    """Read the mesh extent in world coordinates after positioning."""
    bpy.context.view_layer.update()
    corners = [obj.matrix_world @ Vector(vertex) for vertex in obj.bound_box]
    return tuple((min(axis), max(axis)) for axis in zip(*corners))


def _clay_foot(x, y, clay):
    """Form a low rounded mound where a fence or pencil meets the table."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=1, location=(x, y, 0.20))
    foot = bpy.context.object
    foot.name = "Modelling clay foot"
    foot.scale = (1.55, 1.05, 0.34)
    foot.data.materials.append(clay)
    return foot


def _fences(d, clay):
    """Cut equal-height panels and measure all four slat openings."""
    kraft = material("Thin box card", (0.62, 0.38, 0.17), (20, 20, 20), 0.006)
    ribs = material("Dark card rails", (0.36, 0.17, 0.07), (20, 20, 20), 0.006)
    tape = material("Slat tape", (0.94, 0.65, 0.18), (12, 12, 12), 0.008)
    width, height, card = d["width"], d["height"], d["card"]
    solid_x, solid_y, working_x = 0, 19, 0
    for x, y in ((solid_x, solid_y), (working_x, 0)):
        for edge in (-1, 1):
            _clay_foot(x + edge * (width / 2 - 0.7), y, clay)
    solid = box("Solid windbreak", (solid_x, solid_y, height / 2), (width, card, height), kraft, 0.01)
    for z in (d["rail"] / 2, height - d["rail"] / 2):
        box("Card rail", (working_x, card, z), (width, card, d["rail"]), ribs, 0.01)

    slats = []
    for i in range(d["slat_count"]):
        x = working_x - width / 2 + d["slat"] / 2 + i * (d["slat"] + d["slat_gap"])
        slats.append(box("Card slat", (x, 0, height / 2), (d["slat"], card, height), kraft, 0.01))
        for z in (0.5, height - 0.5):
            left = max(x - d["slat"] / 2 - 0.6, working_x - width / 2)
            right = min(x + d["slat"] / 2 + 0.6, working_x + width / 2)
            box("Slat tape", ((left + right) / 2, -card, z), (right - left, 0.03, 0.6), tape, 0.005)
    extent = [_bounds(panel) for panel in slats]
    openings = [right[0][0] - left[0][1] for left, right in pairwise(extent)]
    left, right, vertical = extent[0][0][0], extent[-1][0][1], extent[0][2]
    full = _bounds(solid)
    if not (
        isclose(right - left, full[0][1] - full[0][0], abs_tol=1e-5)
        and vertical == full[2]
        and isclose(sum((left, right)) / 2, working_x, abs_tol=1e-5)
        and all(isclose(gap, d["slat_gap"], abs_tol=1e-5) for gap in openings)
    ):
        raise ValueError("Both fences must have the same silhouette and the slat openings must match")
    clear_area = sum(openings) * (height - 2 * d["rail"]) / (width * height)
    print(
        f"Windbreak fit: {right - left:g} x {vertical[1] - vertical[0]:g} cm, {len(openings)} openings of {openings[0]:g} cm"
    )
    print(f"Open area of card silhouette: {clear_area:.1%}")
    return working_x


def _indicator(d, x, clay):
    """Hang a tissue mesh beside a pencil centred behind the screen, with a tape mark at the counting height."""
    y, z = d["strip_distance"], d["strip_height"]
    _clay_foot(x, y, clay)
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=6, radius=0.38, depth=d["pencil_height"], location=(x, y, d["pencil_height"] / 2)
    )
    pencil = bpy.context.object
    pencil.name = "Blunt pencil"
    pencil.data.materials.append(material("Blue pencil lacquer", (0.08, 0.30, 0.62), (10, 10, 4), 0.009))

    strip_x = _bounds(pencil)[0][1] + 0.3 + d["strip_width"] / 2
    vertices = []
    for i in range(13):
        t = i / 12
        for sign in (-1, 1):
            vertices.append(
                (
                    strip_x + sign * d["strip_width"] / 2,
                    y - 0.10 * sin(t * 3.2 + sign * t * 1.4),
                    z - t * d["strip_length"],
                )
            )
    mesh = bpy.data.meshes.new("Draped tissue")
    mesh.from_pydata(vertices, [], [(i, i + 1, i + 3, i + 2) for i in range(0, 24, 2)])
    mesh.update()
    tissue = bpy.data.objects.new("Tissue indicator at rest", mesh)
    bpy.context.collection.objects.link(tissue)
    tissue.data.materials.append(material("Off-white tissue", (0.94, 0.93, 0.84), (15, 15, 15), 0.020))
    tape = material("Pale tape", (0.94, 0.65, 0.18), (12, 12, 12), 0.008)
    right = strip_x + d["strip_width"] / 2 + 0.15
    box(
        "Tape holding the strip", ((x - 0.4 + right) / 2, y - 0.38, z - 0.25), (right - x + 0.4, 0.05, 0.7), tape, 0.015
    )
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.43, depth=0.3, location=(x, y, d["mark_height"]))
    bpy.context.object.name = "Counting mark"
    bpy.context.object.data.materials.append(tape)
    horizontal, _, vertical = _bounds(tissue)
    if not (
        isclose(horizontal[1] - horizontal[0], d["strip_width"], abs_tol=1e-5)
        and isclose(vertical[1] - vertical[0], d["strip_length"], abs_tol=1e-5)
        and 0 < vertical[0] < d["mark_height"] < vertical[1]
        and horizontal[0] > _bounds(pencil)[0][1]
    ):
        raise ValueError("The hanging indicator must be full size, beside the pencil and hang past the mark")
    return pencil


def assemble() -> None:
    """Align the fan, fence and pencil along one direction over the table."""
    d = dimensions()
    clay = material("Orange modelling clay", (0.78, 0.23, 0.10), (4, 6, 9), 0.025)
    x = _fences(d, clay)
    pencil = _indicator(d, x, clay)
    start = -d["fan_distance"]
    paper = material("White paper", (0.92, 0.92, 0.90), (12, 12, 12), 0.004)
    ink = material("Pen line", (0.02, 0.04, 0.09), (12, 12, 12), 0.002)
    box(
        "Paper track",
        (x, start + d["track_length"] / 2, 0.01),
        (d["track_width"], d["track_length"], 0.02),
        paper,
        0.004,
    )
    for y in (start + d["fan_stroke"], 0, d["strip_distance"]):
        box("Track line", (x, y, 0.025), (d["track_width"], 0.12, 0.012), ink, 0.002)
    teal = material("Teal box card", (0.10, 0.42, 0.38), (11, 11, 11), 0.006)
    size = d["fan_size"]
    fan = box("Fanning card lying ready", (x, start - 2 - size / 2, d["card"] / 2), (size, size, d["card"]), teal, 0.01)
    if _bounds(fan)[1][1] > start or size >= d["track_width"] or d["width"] >= d["track_width"]:
        raise ValueError("The fan and the fence must fit the width of the paper track")
    pencil_y = sum(_bounds(pencil)[1]) / 2
    end = start + d["track_length"]
    if not isclose(pencil_y, d["strip_distance"], abs_tol=1e-5) or pencil_y + 5 >= end:
        raise ValueError("The pencil needs its line and room for the farther test on the paper track")
    print(
        f"Test track: fan starts {-start:g} cm before the fence and moves {d['fan_stroke']:g} cm, "
        f"pencil {pencil_y:g} cm behind, strip top {d['strip_height']:g} cm up, mark {d['mark_height']:g} cm up"
    )
    table = material("Pale blue tabletop", (0.54, 0.68, 0.71), (12, 12, 12), 0.014)
    box("Table", (0, 0, -0.5), (96, 96, 1), table, 0.1)
    light((-18, -9, 33), (0, 0, 5), 11000, 25)
    light((17, 23, 29), (0, 0, 5), 6100, 28)
