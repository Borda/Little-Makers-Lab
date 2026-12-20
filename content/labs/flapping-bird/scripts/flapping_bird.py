"""Build the tabletop bird and check its paired slotted wings.

Purpose: Check the two crank-pin settings, radial slot clearance and separation of the two wing layers.
Scope: Centimetres are used throughout. The wing poses follow the pin centre and ideal pivots.
    The setup assumes stiff flat card, a straight peg and an unforced dry joint.
Usage: Run make model flapping-bird or make render flapping-bird from the project root.
Outputs: Log full-turn travel and clearances for each setting. Leave the winged bird in the studio.
Failure: Raise if the peg can leave either slot, if the layers collide or if the spokes reach beyond the base.
Used by: Standalone PDF and chapter artwork through the shared Blender studio.
"""

from math import asin, atan2, cos, hypot, pi, sin, tau

import bpy
from geometry import check_length, flat_disc, mesh_object, plan_stroke
from studio import box, dimensions, light, material


def _wing(side, pivot, z, angle, d, finish):
    """Make one wing from a feather silhouette and a slotted inner tab."""
    inner = d["wing_tab"]
    outer = d["wing_tip"]
    near, far = d["slot_ends"]
    half_width = d["slot_width"] / 2
    thickness = d["wing_thickness"]
    root = 0.8
    # Keep the two rims and their ends solid without filling the running slot.
    shapes = [
        [
            (-0.9, -root),
            (0, -1.65),
            (2.7, -2.05),
            (5.0, -1.4),
            (outer, 0),
            (5.8, 1.25),
            (3.4, 2.15),
            (0.9, 2.4),
            (-near, root),
            (-near, -root),
        ],
        [(-near, half_width), (-near, root), (-inner, root), (-inner, half_width)],
        [(-near, -root), (-near, -half_width), (-inner, -half_width), (-inner, -root)],
        [(-far, -half_width), (-far, half_width), (-inner, half_width), (-inner, -half_width)],
    ]
    ca, sa = cos(angle), sin(angle)
    for outline in shapes:
        count = len(outline)
        vertices = [
            (pivot + side * (x * ca - y * sa), x * sa + y * ca, level)
            for level in (z, z + thickness)
            for x, y in outline
        ]
        faces = [tuple(reversed(range(count))), tuple(range(count, 2 * count))]
        faces.extend((i, (i + 1) % count, (i + 1) % count + count, i + count) for i in range(count))
        mesh_object("Wing card", vertices, faces, finish)


def assemble() -> None:
    """Check all wing angles and place the pin through both slots in the opening view."""
    d = dimensions()
    length, width, base = d["base"]
    radius, wheel = d["wheel_diameter"] / 2, d["wheel_thickness"]
    pivot = d["wing_pivot_offset"]
    slot_start, slot_end = d["slot_ends"]
    peg_radius = d["peg_diameter"] / 2
    lower, upper = d["spacer_height"]
    wing_t = d["wing_thickness"]
    spacer_radius = d["spacer_diameter"] / 2

    if pivot <= radius + spacer_radius or base + lower <= base + wheel + 0.13 or lower + wing_t >= upper:
        raise ValueError("The wheel, supports and overlapping wings need separate space")
    if not 2 * peg_radius < d["slot_width"] or d["peg_length"] <= upper + wing_t:
        raise ValueError("The peg must pass through both wings and reach the wheel")
    for sweep in d["crank_radii"]:
        radial_limits = (pivot - sweep, pivot + sweep)
        if radial_limits[0] - peg_radius <= slot_start or radial_limits[1] + peg_radius >= slot_end:
            raise ValueError("The peg needs free travel through both slots")
        if sweep + peg_radius >= radius:
            raise ValueError("Keep the peg away from the wheel edge")

        # The maximum wing angle is reached at a tangent from its pivot to the crank circle.
        extremum = asin(sweep / pivot)
        positions = [atan2(-sweep * sin(tau * i / 720), pivot - sweep * cos(tau * i / 720)) for i in range(720)]
        check_length(
            "Sampled wingtip span",
            d["wing_tip"] * (sin(max(positions)) - sin(min(positions))),
            2 * d["wing_tip"] * sin(extremum),
        )
        print(
            f"Radius {sweep:g} cm: wing swing {360 * extremum / pi:.2f}°, "
            f"tip span {2 * d['wing_tip'] * sin(extremum):.2f} cm across the table"
        )
        if hypot(d["wing_tip"], 2.4) + pivot >= length / 2:
            raise ValueError("Wing swings must stay over the base")

    kraft = material("Board kraft", (0.61, 0.39, 0.20), (12, 12, 12), 0.01)
    gold = material("Amber disk", (0.98, 0.51, 0.055), (14, 14, 14), 0.008)
    feather = material("Teal card", (0.022, 0.42, 0.43), (17, 15, 15), 0.01)
    second = material("Blue card", (0.08, 0.25, 0.57), (17, 15, 15), 0.01)
    dark = material("Black marker", (0.05, 0.06, 0.07), (9, 9, 9), 0.005)
    brass = material("Brass split pin", (0.55, 0.30, 0.075), (14, 14, 14), 0.002, 0.24)
    paper = material("Paper for marks", (0.88, 0.89, 0.79), (12, 12, 12), 0.004)

    box("Base", (0, 0, base / 2), (length, width, base), kraft, 0.05)
    box("Measuring paper", (9.5, 0, base + 0.01), (6.2, 11, 0.02), paper, 0)
    disk = flat_disc("Hand wheel", (0, 0, base + wheel / 2), radius, wheel, gold)
    view_angle = 0.84
    for sweep in d["crank_radii"]:
        x, y = sweep * cos(view_angle), sweep * sin(view_angle)
        cutter = flat_disc("Peg hole cutter", (x, y, base + wheel / 2), peg_radius, wheel + 1, dark)
        hole = disk.modifiers.new("Peg hole", "BOOLEAN")
        hole.object = cutter
        bpy.context.view_layer.objects.active = disk
        bpy.ops.object.modifier_apply(modifier=hole.name)
        bpy.data.objects.remove(cutter, do_unlink=True)
    flat_disc("Wheel axle head", (0, 0, base + wheel + 0.07), 0.3, 0.14, brass)

    sweep = d["crank_radii"][0]
    px, py = sweep * cos(view_angle), sweep * sin(view_angle)
    flat_disc("Removable wood peg", (px, py, base + d["peg_length"] / 2), peg_radius, d["peg_length"], kraft)
    for side, spacer, finish in ((-1, lower, feather), (1, upper, second)):
        x = side * pivot
        flat_disc("Cardboard spacer", (x, 0, base + spacer / 2), spacer_radius, spacer, kraft)
        wing_angle = atan2(-py, pivot - side * px)
        _wing(side, x, base + spacer, wing_angle, d, finish)
        flat_disc("Wing axle head", (x, 0, base + spacer + wing_t + 0.06), 0.3, 0.12, brass)

    flat_disc("Drawn head", (0, 4.4, base + 0.008), 1.25, 0.016, feather)
    for x in (-0.43, 0.43):
        flat_disc("Eye", (x, 4.85, base + 0.02), 0.13, 0.017, dark)
    mesh_object(
        "Beak", [(-0.36, 4.4, base + 0.02), (0.36, 4.4, base + 0.02), (0, 3.78, base + 0.02)], [(0, 2, 1)], gold
    )
    plan_stroke("Start mark on board", (0, -3.72), (0, -3.11), base + 0.02, dark)
    plan_stroke("Start mark on rim", (0, -2.82), (0, -2.41), base + wheel + 0.02, dark)
    table = material("Table", (0.64, 0.73, 0.78), (5, 5, 5), 0.006)
    box("Work table", (0, 0, -0.5), (180, 110, 1), table, 0.15)
    light((16, -25, 40), (0, 0, 2), 14500, 25)
    light((-30, 15, 30), (0, 0, 2), 9800, 23)
