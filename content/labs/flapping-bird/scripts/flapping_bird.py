"""Build the tabletop bird and check its paired forked wings.

Purpose: Check the two peg holes, the peg's free travel in both forks and the space between the layers.
Scope: Centimetres are used throughout. The wing poses follow the peg centre and ideal pivots.
    The setup assumes flat card, a straight peg and an unforced dry joint.
Usage: Run make model flapping-bird or make render flapping-bird from the project root.
Outputs: Log full-turn travel and clearances for each hole. Leave the winged bird in the studio.
Failure: Raise if the peg can leave a fork or reach its end, if parts collide or if a wing leaves the base.
Used by: Standalone PDF and chapter artwork through the shared Blender studio.
"""

from math import asin, atan2, cos, hypot, pi, sin, tau

import bpy
from geometry import check_length, flat_disc, mesh_object, plan_stroke, smooth_cylinder
from studio import box, dimensions, light, material

# Feathered edge from the front shoulder round the tip to the back shoulder, as cubic curves from the pivot.
FEATHERS = (
    ((-1.2, 1.3), (-0.2, 1.9), (1.2, 2.4), (3.0, 2.3)),
    ((3.0, 2.3), (5.0, 2.2), (6.6, 1.2), (7.5, 0.0)),
    ((7.5, 0.0), (7.0, -1.0), (6.0, -1.4), (5.2, -1.2)),
    ((5.2, -1.2), (5.1, -1.9), (4.0, -2.3), (3.2, -1.9)),
    ((3.2, -1.9), (3.0, -2.5), (1.6, -2.7), (0.8, -2.1)),
    ((0.8, -2.1), (0.2, -2.0), (-0.6, -1.7), (-1.2, -1.3)),
)


def _outline(d):
    """Trace one wing with its open fork, tip along positive x and pivot at the origin."""
    points = []
    for a, b, c, e in FEATHERS:
        for i in range(12):
            t = i / 12
            k = ((1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t**3)
            points.append(tuple(sum(w * p[axis] for w, p in zip(k, (a, b, c, e))) for axis in (0, 1)))
    end, root, half, slot = -d["fork_end"], -d["fork_root"], d["fork_width"] / 2, d["slot_width"] / 2
    return [*points, (-1.2, -half), (end, -half), (end, -slot), (root, -slot), (root, slot), (end, slot), (end, half)]


def _wing(side, pivot, z, angle, d, finish):
    """Place one wing with its fork over the wheel."""
    ca, sa = cos(angle), sin(angle)
    outline = _outline(d)
    count = len(outline)
    vertices = [
        (pivot + side * (x * ca - y * sa), x * sa + y * ca, level)
        for level in (z, z + d["wing_thickness"])
        for x, y in outline
    ]
    faces = [tuple(reversed(range(count))), tuple(range(count, 2 * count))]
    faces.extend((i, (i + 1) % count, (i + 1) % count + count, i + count) for i in range(count))
    mesh_object("Wing card", vertices, faces, finish)


def _check(d):
    """Raise on a collision or a lost peg and log the wing travel for both holes."""
    length, _, _ = d["base"]
    pivot, radius, column = d["wing_pivot_offset"], d["wheel_diameter"] / 2, d["column_width"] / 2
    layer, wing_t, stick = d["card_layer"], d["wing_thickness"], d["stick_diameter"] / 2
    low, high = (layer * n for n in d["column_layers"])
    wheel_top = layer * d["wheel_layers"] + d["pin_head"]

    if radius >= pivot - column or hypot(d["fork_end"], d["fork_width"] / 2) - pivot >= pivot - column:
        raise ValueError("Keep the wheel and each fork away from the columns")
    if wheel_top >= low or low + wing_t >= high:
        raise ValueError("The wheel and the two wings need separate layers")
    if not 2 * stick < d["slot_width"] or d["peg_gap"] + d["stick_length"] <= high + wing_t:
        raise ValueError("The peg must pass loosely through both forks")
    size, count = d["washer"]
    spare = d["stick_length"] - d["base"][2] - high - wing_t - d["washer_gap"] - count * layer
    if spare < 0.3:
        raise ValueError("The wing sticks need a free end above the washer")
    # Worst case: the left washer is turned by 45 degrees while the corner of the right fork passes it.
    passing = 2 * pivot - hypot(d["fork_end"], d["fork_width"] / 2) - size / 2**0.5
    # The left wing may lift by the washer gap and must still pass under the right one.
    if passing <= 0.2 or high - low - wing_t < d["washer_gap"] + 0.05:
        raise ValueError("The left washer and wing need room under the right fork")
    print(f"Washers {count * layer:.1f} cm high, stick end {spare:.2f} cm above, right fork {passing:.2f} cm away")
    print(
        f"Wheel to column {pivot - column - radius:.2f} cm, wheel pin to lower wing {low - wheel_top:.2f} cm, "
        f"between wings {high - low - wing_t:.2f} cm"
    )
    for sweep in d["crank_radii"]:
        inner, outer = pivot - sweep - stick - d["fork_root"], d["fork_end"] - pivot - sweep - stick
        if min(inner, outer) <= 0 or sweep + stick >= radius:
            raise ValueError("The peg needs free travel along both forks")
        extremum = asin(sweep / pivot)
        poses = [atan2(-sweep * sin(tau * i / 720), pivot - sweep * cos(tau * i / 720)) for i in range(720)]
        span = d["wing_tip"] * (sin(max(poses)) - sin(min(poses)))
        # The peg is thinner than the fork, so the wing loses this much of the peg's travel.
        play = d["slot_width"] / 2 - stick
        real = 2 * d["wing_tip"] * (sweep - play) / pivot
        if abs(span - 2 * d["wing_tip"] * sweep / pivot) > 0.001:
            raise ValueError("The sampled turn misses the end of the swing")
        print(
            f"Hole {sweep:g} cm: wing swing {360 * extremum / pi:.1f}°, tip span {span:.2f} cm, "
            f"{real:.2f} cm with a loose peg, fork spare {inner:.2f} and {outer:.2f} cm"
        )
    if pivot + d["wing_tip"] >= length / 2:
        raise ValueError("Wing swings must stay over the base")
    check_length("Wing length", d["wing_tip"] + d["fork_end"], 15.5)


def assemble() -> None:
    """Check all wing angles and place the peg through both forks in the opening view."""
    d = dimensions()
    _check(d)
    length, width, base = d["base"]
    radius, wheel = d["wheel_diameter"] / 2, d["card_layer"] * d["wheel_layers"]
    pivot, stick = d["wing_pivot_offset"], d["stick_diameter"] / 2

    kraft = material("Kraft cardboard", (0.61, 0.39, 0.20), (12, 12, 12), 0.01)
    column = material("Column cardboard", (0.47, 0.28, 0.13), (12, 12, 12), 0.01)
    gold = material("Amber cardboard", (0.98, 0.51, 0.055), (14, 14, 14), 0.008)
    feather = material("Teal card", (0.05, 0.50, 0.42), (17, 15, 15), 0.01)
    second = material("Blue card", (0.12, 0.38, 0.75), (17, 15, 15), 0.01)
    skewer = material("Wooden skewer", (0.72, 0.50, 0.26), (14, 14, 3), 0.004)
    red = material("Red pencil on wood", (0.72, 0.05, 0.03), (9, 9, 9), 0.003)
    dark = material("Black marker line", (0.05, 0.06, 0.07), (9, 9, 9), 0.005)
    brass = material("Brass split pin", (0.55, 0.30, 0.075), (14, 14, 14), 0.002, 0.24)
    paper = material("Paper for marks", (0.88, 0.89, 0.79), (12, 12, 12), 0.004)
    drawn = material("Orange crayon mark", (0.85, 0.25, 0.05), (12, 12, 12), 0.004)

    box("Base", (0, 0, base / 2), (length, width, base), kraft, 0.05)
    box("Measuring paper", (11.4, 0, base + 0.01), (3.8, 12, 0.02), paper, 0)
    flat_disc("Drawn head", (0, 4.6, base + 0.008), 1.6, 0.016, feather)
    for x in (-0.55, 0.55):
        flat_disc("Eye", (x, 5.2, base + 0.02), 0.2, 0.017, dark)
    mesh_object(
        "Beak", [(-0.5, 6.05, base + 0.02), (0.5, 6.05, base + 0.02), (0, 7.4, base + 0.02)], [(0, 1, 2)], drawn
    )
    mesh_object(
        "Tail",
        [(-0.9, -3, base + 0.01), (-2.1, -6.6, base + 0.01), (2.1, -6.6, base + 0.01), (0.9, -3, base + 0.01)],
        [(0, 1, 2, 3)],
        feather,
    )

    disk = flat_disc("Hand wheel", (0, 0, base + wheel / 2), radius, wheel, gold)
    view_angle = 0.9
    for sweep in d["crank_radii"]:
        x, y = sweep * cos(view_angle), sweep * sin(view_angle)
        cutter = flat_disc("Peg hole cutter", (x, y, base + wheel / 2), stick, wheel + 1, dark)
        hole = disk.modifiers.new("Peg hole", "BOOLEAN")
        hole.object = cutter
        bpy.context.view_layer.objects.active = disk
        bpy.ops.object.modifier_apply(modifier=hole.name)
        bpy.data.objects.remove(cutter, do_unlink=True)
    flat_disc("Wheel pin head", (0, 0, base + wheel + d["pin_head"] / 2), 0.42, d["pin_head"], brass)

    sweep, long = d["crank_radii"][0], d["stick_length"]
    px, py = sweep * cos(view_angle), sweep * sin(view_angle)
    foot = base + d["peg_gap"]
    smooth_cylinder("Peg", (px, py, foot + long / 2), stick, long, skewer, sides=32)
    smooth_cylinder("Red peg top", (px, py, foot + long - 0.4), stick + 0.012, 0.82, red, sides=32)
    for side, layers, finish in ((-1, d["column_layers"][0], feather), (1, d["column_layers"][1], second)):
        x, height = side * pivot, layers * d["card_layer"]
        for i in range(layers):
            box("Column layer", (x, 0, base + (i + 0.5) * d["card_layer"]), (2, 2, 0.285), column, 0.02)
        _wing(side, x, base + height, atan2(-py, pivot - side * px), d, finish)
        smooth_cylinder("Wing stick", (x, 0, long / 2), stick, long, skewer, sides=32)
        size, count = d["washer"]
        seat = base + height + d["wing_thickness"] + d["washer_gap"]
        for i in range(count):
            box("Washer layer", (x, 0, seat + (i + 0.5) * d["card_layer"]), (size, size, 0.285), column, 0.02)

    turn = view_angle - pi / 2
    plan_stroke("Start mark on tail", (0, -4.6), (0, -3.6), base + 0.03, dark, 0.16)
    rim = [(r * sin(turn), -r * cos(turn)) for r in (2.4, 3.4)]
    plan_stroke("Start mark on rim", rim[0], rim[1], base + wheel + 0.02, dark, 0.16)
    table = material("Table", (0.64, 0.73, 0.78), (5, 5, 5), 0.006)
    box("Work table", (0, 0, -0.5), (180, 110, 1), table, 0.15)
    light((16, -25, 40), (0, 0, 2), 14500, 25)
    light((-30, 15, 30), (0, 0, 2), 9800, 23)
