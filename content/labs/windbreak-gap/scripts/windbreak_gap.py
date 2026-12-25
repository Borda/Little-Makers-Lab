"""Model the interchangeable fences and the tissue indicator for a tabletop airflow test.

Purpose: Show a slatted fence on the paper track, a solid replacement and the fanning card lying ready.
Scope: Read centimetres from out/geometry.json and model the indicator as a tissue strip at rest. The visible gaps
    model a porous barrier without prescribing an outcome for the airflow or modelling turbulence.
Usage: Run make model windbreak-gap or make render windbreak-gap from the repository root.
Outputs: Add the table, paper track, both fences, card feet, card fan, pencil, clay and tissue to the shared scene. Log measured gaps and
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
    """Form a low rounded mound where the pencil meets the table."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=1, location=(x, y, 0.20))
    foot = bpy.context.object
    foot.name = "Modelling clay foot"
    foot.scale = (1.55, 1.05, 0.34)
    foot.data.materials.append(clay)
    return foot


def _sheet(name, outline, place, axis, thickness, finish):
    """Cut one flat part from its outline.

    The axis is the direction through the card.
    """
    center = {"x": lambda a, z: (place[0], place[1] + a, z), "y": lambda a, z: (place[0] + a, place[1], z)}[axis]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata([center(a, z) for a, z in outline], [], [tuple(range(len(outline)))])
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    part.data.materials.append(finish)
    skin = part.modifiers.new("Card thickness", "SOLIDIFY")
    skin.thickness, skin.offset = thickness, 0
    return part


def _slotted(d, left, right, bottom, top):
    """Outline a board of a fence with the slots that open at its lower edge."""
    half = d["slot_width"] / 2
    points = [(left, bottom)]
    for center in (d["foot_inset"] - d["width"] / 2, d["width"] / 2 - d["foot_inset"]):
        if bottom == 0 and left < center < right:
            rise = min(d["slot_depth"], top)
            points += [(center - half, 0), (center - half, rise), (center + half, rise), (center + half, 0)]
    return [*points, (right, bottom), (right, top), (left, top)]


def _feet(d, x, y, card, clay):
    """Stand two folded feet under a fence, each with clay on the end nearer the fan."""
    reach, height, bevel = d["foot_length"] / 2, d["foot_height"], d["foot_bevel"]
    half, floor = d["slot_width"] / 2, height - d["slot_depth"]
    outline = [
        (-reach, 0),
        (reach, 0),
        (reach, height - bevel),
        (reach - bevel, height),
        (half, height),
        (half, floor),
        (-half, floor),
        (-half, height),
        (bevel - reach, height),
        (-reach, height - bevel),
    ]
    feet = []
    for side in (-1, 1):
        place = (x + side * (d["width"] / 2 - d["foot_inset"]), y)
        feet.append(_sheet("Folded card foot", outline, place, "x", 2 * d["card"], card))
        bpy.ops.mesh.primitive_uv_sphere_add(
            segments=24, ring_count=12, radius=1, location=(place[0], y - reach + 0.6, 0.75)
        )
        weight = bpy.context.object
        weight.name = "Modelling clay weight"
        weight.scale = (0.85, 0.95, 0.8)
        weight.data.materials.append(clay)
    return feet


def _fences(d, clay):
    """Cut both fences to one size, stand them in their feet and measure slots and openings."""
    kraft = material("Thin box card", (0.62, 0.38, 0.17), (20, 20, 20), 0.006)
    ribs = material("Dark card rails", (0.36, 0.17, 0.07), (20, 20, 20), 0.006)
    brown = material("Folded box card", (0.50, 0.29, 0.12), (20, 20, 20), 0.006)
    pen = material("Plank pen line", (0.20, 0.09, 0.03), (12, 12, 12), 0)
    width, height, card = d["width"], d["height"], d["card"]
    solid_y = 21
    feet = [*_feet(d, 0, 0, brown, clay), *_feet(d, 0, solid_y, brown, clay)]
    solid = _sheet("Solid windbreak", _slotted(d, -width / 2, width / 2, 0, height), (0, solid_y), "y", card, kraft)
    for i in range(1, 9):
        box(
            "Drawn plank line",
            (i * 2 - width / 2, solid_y - card / 2 - 0.004, height / 2 + 0.1),
            (0.07, 0.008, height - 0.6),
            pen,
            0,
        )
    for low in (0, height - d["rail"]):
        _sheet("Card rail", _slotted(d, -width / 2, width / 2, low, low + d["rail"]), (0, card), "y", card, ribs)

    slats = []
    for i in range(d["slat_count"]):
        left = i * (d["slat"] + d["slat_gap"]) - width / 2
        slats.append(_sheet("Card slat", _slotted(d, left, left + d["slat"], 0, height), (0, 0), "y", card, kraft))
    extent = [_bounds(panel) for panel in slats]
    openings = [right[0][0] - left[0][1] for left, right in pairwise(extent)]
    left, right, vertical = extent[0][0][0], extent[-1][0][1], extent[0][2]
    full = _bounds(solid)
    if not (
        isclose(right - left, full[0][1] - full[0][0], abs_tol=1e-5)
        and all(isclose(a, b, abs_tol=1e-5) for a, b in zip(vertical, full[2], strict=True))
        and isclose(left + right, 0, abs_tol=1e-5)
        and all(isclose(gap, d["slat_gap"], abs_tol=1e-5) for gap in openings)
    ):
        raise ValueError("Both fences must have the same silhouette and the slat openings must match")
    if not isclose(2 * d["slot_depth"], d["foot_height"], abs_tol=1e-5):
        raise ValueError("The two slots must add up to the height of a foot, or the fence hangs above the table")
    if not 2 * card < d["slot_width"] < 3 * card + 0.05 or not isclose(d["foot_inset"], d["slat"] / 2):
        raise ValueError("The slots must take two layers of card in the middle of the outer slats")
    if any(abs(_bounds(foot)[2][0]) > 1e-5 for foot in feet):
        raise ValueError("Every foot must stand on the table")
    # The first panel carries the solid fence, two rails, two feet and the strips. The second carries two feet and the fan.
    first = height + 2 * d["rail"] + d["foot_length"] + height
    if (
        first > d["panel_length"]
        or d["fan_size"] + d["foot_length"] > d["panel_length"]
        or 2 * d["foot_length"] > width
    ):
        raise ValueError("The parts do not fit on the two panels")
    if (d["slat_count"] + 1) * d["slat"] > width:
        raise ValueError("The slats and the spacer do not fit side by side")
    clear_area = sum(openings) * (height - 2 * d["rail"]) / (width * height)
    print(
        f"Windbreak fit: {right - left:g} x {vertical[1] - vertical[0]:g} cm, {len(openings)} openings of {openings[0]:g} cm"
    )
    print(f"Open area of card silhouette: {clear_area:.1%}")
    print(
        f"Feet: {len(feet)} of {d['foot_length']:g} x {d['foot_height']:g} cm, slots {d['slot_depth']:g} + {d['slot_depth']:g} cm deep "
        f"and {d['slot_width'] * 10:g} mm wide for {20 * card:.1f} mm of card"
    )
    return 0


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
    nearest = start + d["fan_stroke"]
    if -d["foot_length"] / 2 - 0.5 <= nearest or d["foot_length"] / 2 >= d["strip_distance"] - 1.5:
        raise ValueError("The feet must stay clear of the fan and of the strip")
    print(
        f"Test track: fan starts {-start:g} cm before the fence and moves {d['fan_stroke']:g} cm, "
        f"pencil {pencil_y:g} cm behind, strip top {d['strip_height']:g} cm up, mark {d['mark_height']:g} cm up"
    )
    table = material("Pale blue tabletop", (0.54, 0.68, 0.71), (12, 12, 12), 0.014)
    box("Table", (0, 0, -0.5), (96, 96, 1), table, 0.1)
    light((-18, -9, 33), (0, 0, 5), 11000, 25)
    light((17, 23, 29), (0, 0, 5), 6100, 28)
