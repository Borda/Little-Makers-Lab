"""Check how the folded paper seed lines up with a hand fan and a ruler.

Purpose: Show the parts ready on the table and check all three wing sizes.
Scope: Read centimetres from the prepared geometry and measure the paper, fan and ruler
    in the shared Blender studio. Flat layers touch at each fold. The model omits the
    curve of a crease, the hands and the motion of the air and paper.
Usage: Run make model windborne-seeds or make render windborne-seeds at the project root.
Outputs: Print measurements and leave the unfolded wing leaning on the height post, the fan flat behind it.
Failure: Raise ValueError for wrong folds, missing clearance or misplaced reference edges.
Used by: The publication builder via tools/studio.py for the illustrated card and chapter.
"""

from math import acos, cos, degrees, pi, sin

import bpy
from geometry import check_length, mesh_bounds
from studio import box, dimensions, light, material


def _ruler(d, ink):
    """Place the zero tick directly below the front corner of the wing."""
    plastic = material("Blue ruler plastic", (0.1, 0.38, 0.75), (6, 6, 6), 0.004)
    length, width, thickness = d["ruler_length"], d["ruler_width"], d["ruler_thickness"]
    edge = -d["wing_width"] / 2
    ruler = box("Ruler", (length / 2, edge - width / 2, thickness / 2), (length + 1, width, thickness), plastic, 0.05)
    (start, end), _, (base, top) = mesh_bounds(ruler)
    check_length("Ruler on table", base, 0)
    check_length("Graduated length", end - start - 1, length)
    for cm in range(length + 1):
        reach = width * (0.75 if cm % 5 == 0 else 0.36)
        tick = box("Tick", (cm, edge - reach / 2, top), (0.1, reach, 0.012), ink, 0)
        if cm == 0:
            zero = mesh_bounds(tick)
    return zero


def _lines(d, card):
    """Lay three tape lines and stand the open post behind the last one."""
    tape = material("Yellow tape", (0.95, 0.62, 0.08), (9, 9, 9), 0.004)
    near, thick, length = -d["wing_width"] / 2, d["tape_thickness"], d["line_length"]
    for x in (0, -d["start_gap"] + d["stroke"], -d["start_gap"]):
        box("Tape line", (x, near + length / 2, thick / 2), (0.9, length, thick), tape, 0)
    leaf, height, gauge = d["post_width"] / 2, d["post_height"], d["card_thickness"]
    reach = leaf * cos(pi / 4)
    apex = near + length + 0.8 + reach
    for sign in (-1, 1):
        part = box("Height post", (-reach / 2, apex + sign * reach / 2, height / 2), (leaf, gauge, height), card, 0.02)
        part.rotation_euler.z = sign * pi / 4
        (_, _), (front, _), (base, top) = mesh_bounds(part)
        check_length("Post on table", base, 0)
        check_length("Post height is the release height", top, d["release_height"])
        if front <= near + length:
            raise ValueError("The post must stand behind the third line")
    foot = box("Tape foot", (-1.45, apex - 1.72, 0.9), (1.4, 0.03, 1.8), tape, 0)
    foot.rotation_euler.z = -pi / 4
    return apex


def _rest(d, wing, seed, fan, apex):
    """Lean the wing on the post with its seed outwards and lay the fan flat behind the lines."""
    length, foot, side = d["wing_length"], d["lean_foot"], d["fan_side"]
    tilt = acos(foot / length)
    post_face = d["card_thickness"]
    for part, along, lift in ((wing, length / 2, 0.0), (seed, 1.5, 0.02)):
        part.rotation_euler.y = tilt - pi / 2
        part.location = (
            post_face + foot - along * cos(tilt) + lift * sin(tilt),
            apex,
            along * sin(tilt) + lift * cos(tilt) + 0.005,
        )
    fan.rotation_euler.y = pi / 2
    fan.location = (-side / 2 - 4, apex + side / 2 + 1.5, d["card_thickness"] / 2)
    (_, _), (_, _), (base, _) = mesh_bounds(fan)
    check_length("Fan lies on the table", base, 0)
    (_, _), (_, _), (base, top) = mesh_bounds(wing)
    if base < -0.01 or top >= d["post_height"]:
        raise ValueError("The leaning wing must stand on the table and touch the post")
    print(f"Wing leans at {degrees(tilt):.0f} degrees against the {d['post_height']:g} cm post")


def assemble() -> None:
    """Check all three releases and both limits of the fan stroke before laying the parts to rest."""
    d = dimensions()
    if d["layers"] != [1, 2, 4] or not 0 < d["stroke"] < d["start_gap"]:
        raise ValueError("Fold twice in half and stop the fan short of the paper")
    table = material("Pale blue table", (0.5, 0.66, 0.72), (6, 6, 6), 0.006)
    box("Table", (0, 0, -1), (500, 500, 2), table, 0.2)
    graphite = material("Graphite", (0.048, 0.032, 0.025), (18, 18, 18), 0.01)
    zero = _ruler(d, graphite)
    card = material("Kraft card", (0.64, 0.342, 0.14), (9, 9, 9), 0.035)
    apex = _lines(d, card)
    side, gauge, height = d["fan_side"], d["card_thickness"], d["release_height"]
    fan = box("Hand fan", (0, 0, height), (gauge, side, side), card, 0.036)
    paper = material("Lime paper", (0.72, 0.91, 0.056), (15, 15, 15), 0.007)
    width, thickness = d["wing_width"], d["paper_thickness"]
    for count in reversed(d["layers"]):
        length = d["wing_length"] / count
        layers = []
        back = sum(zero[0]) / 2
        total = 0.0
        for index in range(count):
            position = (-(index + 0.5) * thickness, 0, height + length / 2)
            layer = box("Wing", position, (thickness, width, length), paper, 0)
            layers.append(layer)
            (left, right), (near, far), (bottom, top) = mesh_bounds(layer)
            check_length("Wing at zero or touching previous layer", right, back)
            check_length("Corner over ruler", near, zero[1][1])
            check_length("Release height", bottom, height)
            check_length("Width", far - near, width)
            check_length("Exposed length", top - bottom, length)
            total += top - bottom
            back = left
        check_length("Unfolded length", total, d["wing_length"])
        for gap in (d["start_gap"] - d["stroke"], d["start_gap"]):
            fan.location.x = back - gap - gauge / 2
            (_, face), (front, rear), (low, high) = mesh_bounds(fan)
            if low <= 0 or front > near or rear < far:
                raise ValueError("The fan must clear the table and span the width of the paper")
            check_length("Fan height", high - low, side)
            check_length("Fan width", rear - front, side)
            check_length("Fan centre at bottom edge", (high + low) / 2, bottom)
            check_length("Air gap", back - face, gap)
            print(f"Wing {width:g} × {top - bottom:g} cm at {bottom:g} cm, fan gap {back - face:g} cm")
        if count > 1:
            for layer in layers:
                bpy.data.objects.remove(layer, do_unlink=True)

    # The drawn seed stays below both creases on the outward face.
    bpy.ops.mesh.primitive_uv_sphere_add(location=(0, 0, height + 1.5))
    seed = bpy.context.object
    seed.name = "Pencil seed"
    seed.scale = (0.008, 1.55, 0.93)
    seed.data.materials.append(graphite)
    (_, _), (near, far), (bottom, top) = mesh_bounds(seed)
    if near < -width / 2 or far > width / 2 or bottom < height or top > height + d["wing_length"] / 4:
        raise ValueError("The pencil seed must stay inside the shortest wing")
    _rest(d, layers[0], seed, fan, apex)
    for pos, power, size in [((26, -21, 43), 18000, 24), ((-24, 5, 37), 9500, 22)]:
        light(pos, (-8, 0, 12), power, size)
