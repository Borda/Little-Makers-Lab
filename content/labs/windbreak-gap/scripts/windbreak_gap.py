"""Model the interchangeable fences and the tissue indicator for a tabletop airflow test.

Purpose: Show a slatted fence in the test position, a solid replacement and the fixed fanning marks.
Scope: Read centimetres from out/geometry.json and model the indicator as a tissue strip at rest. The visible gaps
    model a porous barrier without prescribing an outcome for the airflow or modelling turbulence.
Usage: Run make model windbreak-gap or make render windbreak-gap from the repository root.
Outputs: Add the table, both fences, card fan, pencil, clay feet and tissue to the shared scene. Log measured gaps and
    the distances from the test fence to the fan and tape point.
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
    kraft = material("Brown corrugated card", (0.50, 0.25, 0.10), (34, 3, 32), 0.019)
    ribs = material("Dark card rails", (0.29, 0.14, 0.066), (4, 17, 15), 0.012)
    width, height, card = d["width"], d["height"], d["card"]
    solid_x, solid_y, working_x = 13, 6, -5.8
    for x, y in ((solid_x, solid_y), (working_x, 0)):
        for edge in (-1, 1):
            _clay_foot(x + edge * (width / 2 - 0.7), y, clay)
    solid = box("Solid windbreak", (solid_x, solid_y, height / 2), (width, card, height), kraft, 0.026)
    for z in (d["rail"] / 2, height - d["rail"] / 2):
        box("Card rail", (working_x, card, z), (width, card, d["rail"]), ribs, 0.018)

    slats = []
    for i in range(d["slat_count"]):
        x = working_x - width / 2 + d["slat"] / 2 + i * (d["slat"] + d["slat_gap"])
        slats.append(box("Card slat", (x, 0, height / 2), (d["slat"], card, height), kraft, 0.018))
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
    """Attach a draped tissue mesh to a pencil centred behind the screen."""
    y, z = d["strip_distance"], d["strip_height"]
    _clay_foot(x, y, clay)
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=6, radius=0.38, depth=d["pencil_height"], location=(x, y, d["pencil_height"] / 2)
    )
    pencil = bpy.context.object
    pencil.name = "Blunt pencil"
    pencil.data.materials.append(material("Mustard pencil lacquer", (0.97, 0.52, 0.055), (10, 10, 4), 0.009))

    front = _bounds(pencil)[1][0]
    vertices = []
    for i in range(13):
        t = i / 12
        for sign in (-1, 1):
            vertices.append(
                (
                    x + sign * d["strip_width"] / 2,
                    front - 0.018 - 0.20 * sin(t * 3.2 + sign * t * 1.4),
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
    box("Tape at test height", (x, front - 0.015, z), (d["strip_width"], 0.07, 0.45), tape, 0.015)
    horizontal, _, vertical = _bounds(tissue)
    if not (
        isclose(horizontal[1] - horizontal[0], d["strip_width"], abs_tol=1e-5)
        and isclose(vertical[1] - vertical[0], d["strip_length"], abs_tol=1e-5)
        and vertical[0] > 0
    ):
        raise ValueError("The hanging indicator must be full size and clear of the table")
    return pencil


def assemble() -> None:
    """Align the fan, fence and pencil along one direction over the table."""
    d = dimensions()
    clay = material("Heather modelling clay", (0.26, 0.18, 0.38), (4, 6, 9), 0.025)
    x = _fences(d, clay)
    pencil = _indicator(d, x, clay)
    blue = material("Green grey hand fan", (0.08, 0.33, 0.30), (11, 11, 11), 0.026)
    fan = box(
        "Hand-held fanning card at start mark",
        (x, -d["fan_distance"], d["fan_size"] / 2),
        (d["fan_size"], d["card"], d["fan_size"]),
        blue,
        0.04,
    )
    fan_y = sum(_bounds(fan)[1]) / 2
    pencil_y = sum(_bounds(pencil)[1]) / 2
    if not (isclose(-fan_y, d["fan_distance"], abs_tol=1e-5) and isclose(pencil_y, d["strip_distance"], abs_tol=1e-5)):
        raise ValueError("Fan and pencil distances must be measured from the panel centre")
    print(
        f"Test station: fan {-fan_y:g} cm before fence, indicator {pencil_y:g} cm behind, tape {d['strip_height']:g} cm up"
    )
    table = material("Pale blue tabletop", (0.54, 0.68, 0.71), (12, 12, 12), 0.014)
    box("Table", (0, 0, -0.5), (96, 96, 1), table, 0.1)
    light((-18, -9, 33), (0, 0, 5), 11000, 25)
    light((17, 23, 29), (0, 0, 5), 6100, 28)
