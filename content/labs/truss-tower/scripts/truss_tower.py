"""Assemble the cardboard tower and verify the geometry of its two brace settings.

Purpose: Check that the same lengths of string fit on adjacent and opposite faces and that the
    roof pointers hang outside the base and straddle the pull axis.
Scope: Dimensions are in centimetres. The test applies an illustrative rigid horizontal
    shift to the top attachment points. Card stiffness, elastic force and physical
    deflections remain to be tested on a real model.
Usage: Run make model truss-tower or make render truss-tower from the repository root.
Outputs: Draw the tower resting on a table and report brace span, attachment tail and indicator geometry.
Failure: Raise ValueError if either brace arrangement or pointer geometry cannot be assembled.
Used by: The shared Blender studio and the lab's illustrated opening.
"""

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
    if not gap + width < base < roof:
        raise ValueError("Posts must fit the base and the roof must overhang the base")
    card = material("Reused cardboard", (0.66, 0.39, 0.17), (8, 24, 21), 0.007)
    tape = material("Masking tape", (0.95, 0.65, 0.14), (22, 23, 23), 0.004)
    teal = material("Teal string", (0.05, 0.22, 0.28), (32, 32, 32), 0.01)
    blue = material("Blue string", (0.02, 0.2, 0.65), (32, 32, 32), 0.01)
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
        "right": (Vector((half, half, low)), Vector((half, -half, high))),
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
        brace = _rod(f"{face} string", start, end, 0.045, teal if face == "front" else blue)
        brace.hide_render = face == "back"
    print(f"Adjacent and opposite braces: {nominal_span:.2f} cm span and {grip:.2f} cm string tail per end")

    for sign in (-1, 1):
        p = sign * (roof / 2 - 0.2)
        top = Vector((p, p, high))
        end = Vector((p, p, paper + d["plumb_clearance"] + 1.5))
        if abs(p) <= base / 2 or abs(top.dot(pull_direction)) > 1e-5:
            raise ValueError("Pointers must overhang the base on the perpendicular diagonal")
        _rod("Plumb thread", top, end, 0.019, teal)
        box("Paper-clip indicator", (p, p, end.z - 0.75), (0.35, 0.08, 1.5), teal, 0.025)
    print(
        f"Pointers overhang each base edge by {abs(p) - base / 2:.2f} cm, target clearance {d['plumb_clearance']:.2f} cm"
    )

    band_height = high + thickness + 0.05
    _rod("Elastic band", Vector((5.5, -5.5, band_height)), Vector((9, -9, band_height)), 0.07, tape)
    box("Band tape", (5.5, -5.5, band_height), (1.8, 1.0, 0.025), tape, 0.01)
    light((-12, -16, 25), (0, 0, 5), 2600, 14)
    light((15, 15, 20), (0, 0, 5), 1100, 12)
