"""Assemble the cardboard tower and verify the geometry of its two brace settings.

Purpose: Check that the same lengths of string fit on adjacent and opposite faces and that the
    roof pointer hangs outside the base below the pulled corner.
Scope: Dimensions are in centimetres. The test applies an illustrative rigid horizontal
    shift to the top attachment points. Card stiffness, elastic force and physical
    deflections remain to be tested on a real model.
Usage: Run make model truss-tower or make render truss-tower from the repository root.
Outputs: Draw the tower resting on a table and report brace span, attachment tail and indicator geometry.
Failure: Raise ValueError if either brace arrangement or pointer geometry cannot be assembled.
Used by: The shared Blender studio and the lab's illustrated opening.
"""

from itertools import pairwise
from math import hypot

from geometry import check_length, smooth_cylinder
from mathutils import Vector
from studio import box, dimensions, light, material


def _rod(name, start, end, radius, finish):
    """Align a cylinder with its two measured endpoints."""
    delta = end - start
    rod = smooth_cylinder(name, (start + end) / 2, radius, delta.length, finish, sides=24)
    rod.rotation_euler = delta.to_track_quat("Z", "Y").to_euler()
    return rod


def assemble() -> None:
    """Check all nominal brace and pointer positions and render the adjacent setting."""
    d = dimensions()
    base, roof, gap = d["base"], d["roof"], d["post_spacing"]
    thickness, height, width = d["card_thickness"], d["post_height"], d["post_width"]
    if not gap + width <= base < roof:
        raise ValueError("Posts must fit the base and the roof must overhang the base")
    card = material("Reused cardboard", (0.66, 0.39, 0.17), (8, 24, 21), 0.007)
    tape = material("Masking tape", (0.95, 0.65, 0.14), (22, 23, 23), 0.004)
    teal = material("Teal string", (0.05, 0.22, 0.28), (32, 32, 32), 0.01)
    red = material("Red string", (0.65, 0.06, 0.03), (32, 32, 32), 0.01)
    purple = material("Purple string", (0.16, 0.05, 0.5), (32, 32, 32), 0.01)
    metal = material("Steel wire", (0.45, 0.5, 0.55), (32, 32, 32), 0.0)
    elastic = material("Elastic band", (0.8, 0.18, 0.1), (32, 32, 32), 0.0)
    graph = material("Graph paper", (0.78, 0.85, 0.81), (24, 24, 24), 0.015)
    surface = material("Table", (0.55, 0.62, 0.63), (0.5, 14, 14), 0.006)
    paper = 0.02
    low, high = paper + thickness, paper + thickness + height
    box("Table", (0, 0, -0.5), (80, 80, 1), surface, 0)
    box("Squared paper", (0, 0, paper / 2), (23, 23, paper), graph, 0.005)
    for mark in range(-10, 11):
        box("Graph line x", (mark, 0, paper), (0.018, 22, 0.003), teal, 0)
        box("Graph line y", (0, mark, paper), (22, 0.018, 0.003), teal, 0)
    box("Base", (0, 0, low - thickness / 2), (base, base, thickness), card, 0.025)
    box("Roof", (0, 0, high + thickness / 2), (roof, roof, thickness), card, 0.025)

    half = gap / 2
    for x, y in ((-half, -half), (half, -half), (half, half), (-half, half)):
        box("Upright", (x, y, (low + high) / 2), (width, thickness, height), card, 0.015)
        for z in (low, high):
            box("Folded and taped tab", (x, y - 0.96 if y > 0 else y + 0.96, z), (width, 2, 0.02), tape, 0.008)

    pull_direction = Vector((1, -1, 0)).normalized()
    pairs = {
        "front": (Vector((-half, -half, low)), Vector((half, -half, high))),
        "right": (Vector((base / 2, half, low)), Vector((base / 2, -half, high))),
        "back": (Vector((-half, half, low)), Vector((half, half, high))),
    }
    nominal_span = hypot(height, gap)
    grip = (d["brace_cut"] - nominal_span) / 2
    if grip < 1:
        raise ValueError("Allow 1 cm of string at each end under the tape")
    for face, (start, end) in pairs.items():
        check_length(f"{face} diagonal", (end - start).length, nominal_span)
        if (end + pull_direction - start).length <= nominal_span:
            raise ValueError(f"Pull along the marked diagonal must tighten the {face} string")
        brace = _rod(f"{face} string", start, end, 0.045, red if face == "front" else purple)
        brace.hide_render = face == "back"
    print(f"Adjacent and opposite braces: {nominal_span:.2f} cm span and {grip:.2f} cm string tail per end")

    p = roof / 2 - 0.5
    if p <= base / 2:
        raise ValueError("The pointer must hang outside the base")
    clip_top = paper + d["plumb_clearance"] + d["clip_length"]
    _rod("Pointer thread", Vector((p, -p, high)), Vector((p, -p, clip_top)), 0.03, teal)
    for x, bottom, top in ((-0.35, 0.3, 2.5), (0.35, 0.3, 2.5), (-0.18, 0.7, 2.7), (0.18, 0.7, 2.2)):
        foot = clip_top - d["clip_length"]
        _rod("Clip wire", Vector((p + x, -p, foot + bottom)), Vector((p + x, -p, foot + top)), 0.045, metal)
    for x, z in ((0.0, 0.3), (0.0, 2.6)):
        foot = clip_top - d["clip_length"] + z
        _rod("Clip bend", Vector((p + x - 0.35, -p, foot)), Vector((p + x + 0.35, -p, foot)), 0.045, metal)
    print(
        f"The pointer hangs {p - base / 2:.2f} cm outside two base edges, {d['plumb_clearance']:.2f} cm above the paper"
    )

    band_height = high + thickness + 0.05
    start = Vector((p, -p, band_height))
    end = start + pull_direction * (d["band_reach"] + 0.7)
    # The slack band droops from the roof edge. The checks below use its straightened end.
    droop = [start + (end - start) * (i / 8) - Vector((0, 0, 3.2 * max(0, i / 8 - 0.15) ** 2)) for i in range(9)]
    for a, b in pairwise(droop):
        _rod("Elastic band", a, b, 0.12, elastic)
    box("Band tape", (p - 0.2, 0.2 - p, band_height), (1.8, 1.0, 0.04), tape, 0.01)
    cross = end + pull_direction * d["band_stretch"]
    if max(abs(cross.x), abs(cross.y)) > base / 2 + 9:
        raise ValueError("The cross must stay on an A4 sheet with the base 2 cm from two edges")
    print(f"The cross lies {cross.x - base / 2:.2f} cm outside the base corner along each axis")
    light((-12, -16, 25), (0, 0, 5), 2600, 14)
    light((15, 15, 20), (0, 0, 5), 1100, 12)
