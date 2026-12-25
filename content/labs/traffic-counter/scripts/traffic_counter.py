"""Build the traffic counter and check the ratchet stroke, the push on the wedge and the lane clearances.

Purpose: Check that one pass of a car turns the toothed wheel by one tooth, that the car pushes the lever the right
    way from first touch to full push, that both runs fit on the road and that every part clears its neighbours.
Scope: Work in centimetres in plan view on the card base. Treat the lever as a rigid arm turning about its split pin:
    the rest pose and the pushed pose are the two ends of one swing. The pushing tongue meets one radial face and
    bends aside on the next slope on the way back. Bending of the card, the pull of the rubber band and the friction
    at the pins are outside the static model.
Usage: Run make model traffic-counter or make render traffic-counter from the project root.
Outputs: Print the tooth travel, the stroke, the wedge push, its turning arm and the clearances, and leave the counter
    with a short car ready in the shared Blender studio.
Failure: Reject a stroke that cannot clear the tooth or that would skip one, a wedge that would lock the lever, a car
    or lever that touches another part, or parts that leave the card.
Used by: The studio for the traffic counter card and the chapter preview.
"""

from math import asin, atan2, cos, hypot, pi, radians, sin, sqrt, tan

import bpy
from geometry import mesh_bounds, mesh_object, plan_stroke
from studio import box, dimensions, light, material


def _turn(point, pivot, angle):
    """Rotate a plan point anticlockwise about the pivot."""
    x, y = point[0] - pivot[0], point[1] - pivot[1]
    return (pivot[0] + x * cos(angle) - y * sin(angle), pivot[1] + x * sin(angle) + y * cos(angle))


def _plate(name, outline, bottom, depth, surface):
    """Extrude a plan outline, listed anticlockwise, into a flat part."""
    count = len(outline)
    vertices = [(x, y, z) for z in (bottom, bottom + depth) for x, y in outline]
    faces = [tuple(reversed(range(count))), tuple(range(count, 2 * count))]
    faces.extend((i, (i + 1) % count, (i + 1) % count + count, i + count) for i in range(count))
    return mesh_object(name, vertices, faces, surface)


def _washer(name, place, d):
    """Lay a card washer on the base below a turning part."""
    radius = d["washer_diameter"] / 2
    rim = [(place[0] + radius * cos(k * pi / 24), place[1] + radius * sin(k * pi / 24)) for k in range(48)]
    _plate(name, rim, d["base"][2], d["card_depth"], material("Pale card", (0.86, 0.8, 0.68), (22, 22, 24), 0.004))


def _wheel(d, orientation):
    """Cut eight radial faces into a disc with a bore.

    Each face has material on its anticlockwise side.
    """
    cx, cy = d["wheel_centre"]
    outer, inner = d["wheel_diameter"] / 2, d["root_diameter"] / 2
    hole, thickness, depth = d["hole_diameter"] / 2, d["wheel_thickness"], d["base"][2]
    low = depth + d["card_depth"]
    _washer("Wheel washer", (cx, cy), d)
    rim, bore = [], []
    for tooth in range(d["teeth"]):
        angle = orientation + tooth * 2 * pi / d["teeth"]
        rim.extend((cx + r * cos(angle), cy + r * sin(angle)) for r in (inner, outer))
        bore.extend((cx + hole * cos(angle + offset), cy + hole * sin(angle + offset)) for offset in (-0.004, 0.004))
    count = len(rim)
    vertices = [(x, y, z) for z in (low, low + thickness) for x, y in rim + bore]
    faces = []
    for i in range(count):
        j = (i + 1) % count
        faces.extend(
            (
                (i, j, j + 2 * count, i + 2 * count),
                (i + count, i + 3 * count, j + 3 * count, j + count),
                (i, i + count, j + count, j),
                (i + 2 * count, j + 2 * count, j + 3 * count, i + 3 * count),
            )
        )
    wheel = mesh_object(
        "Cardboard wheel", vertices, faces, material("Teal card", (0.09, 0.48, 0.5), (22, 22, 24), 0.004)
    )
    # Centre each digit between radial cuts, clear of the split pin and the tongues.
    ink = material("Pencil marks", (0.015, 0.025, 0.035), (22, 22, 24), 0.001)
    radius = inner * 0.72
    # A tooth moves anticlockwise past the fixed left tick, so numbers increase clockwise.
    zero = pi + orientation + pi / d["teeth"]
    length, width = d["pointer"]
    near, far = outer + 0.2, outer + 0.2 + length
    corners = [(near, 0), (far, width / 2), (far, -width / 2)]
    _plate(
        "Pointer",
        [(cx + a * cos(zero) - b * sin(zero), cy + a * sin(zero) + b * cos(zero)) for a, b in corners],
        depth,
        d["card_depth"],
        material("Red pointer", (0.77, 0.2, 0.1), (20, 20, 26), 0.004),
    )
    for number in range(d["teeth"]):
        angle = zero - number * 2 * pi / d["teeth"]
        bpy.ops.object.text_add(location=(cx + radius * cos(angle), cy + radius * sin(angle), low + thickness + 0.002))
        digit = bpy.context.object
        digit.parent = wheel
        digit.data.body = str(number)
        digit.data.align_x = "CENTER"
        digit.data.align_y = "CENTER"
        digit.data.size = 0.95
        digit.data.materials.append(ink)
    _pin("Wheel pin", (cx, cy), low + thickness, d)
    return wheel


def _pin(name, place, top, d):
    """Set a split pin whose head rests on the part it holds."""
    metal = material("Split pin", (0.81, 0.77, 0.65), (8, 8, 9), 0.002)
    for part, radius, height, z in (
        ("shaft", d["brad_diameter"] / 2, top, top / 2),
        ("head", 0.41, 0.085, top + 0.05),
    ):
        bpy.ops.mesh.primitive_cylinder_add(radius=radius, depth=height, location=(*place, z))
        bpy.context.object.name = f"{name} {part}"
        bpy.context.object.data.materials.append(metal)


def _geometry(d):
    """Derive the swing and the first radial face; the wheel centre, the tongue's tip and the pin share one line."""
    (cx, cy), (px, py) = d["wheel_centre"], d["pivot"]
    line = d["contact_radius"]
    axis = atan2(py - cy, px - cx)
    reach = hypot(px - cx, py - cy) - line
    swing = asin(d["stroke"] / 2 / reach)
    orientation = axis + atan2(-d["stroke"] / 2 + d["margin"], line)
    return axis, line, reach, swing, orientation


def _check_stroke(d, line, reach, swing):
    """Require a stroke that carries one face by a full tooth, never skips a tooth and keeps the tip on the faces."""
    stroke, margin = d["stroke"], d["margin"]
    outer, inner = d["wheel_diameter"] / 2, d["root_diameter"] / 2
    sag = reach * (1 - cos(swing))
    far = sqrt((line + sag) ** 2 + (stroke / 2) ** 2)
    travel = 2 * line * tan(pi / d["teeth"])
    low, high = travel + margin, 2 * sqrt(outer**2 - (line + sag) ** 2) - margin
    if not low <= stroke <= high:
        raise ValueError(f"Stroke {stroke:g} cm must lie between {low:.2f} and {high:.2f} cm")
    if line < inner or far > outer - 0.05:
        raise ValueError("Keep the tongue between the root and the tip of the tooth along the whole stroke")
    arm = d["lever_hole"] - d["pad_start"]
    print(
        f"{d['teeth']} teeth; the tongue meets a tooth {line:g} cm from the centre and reaches {far:.2f} cm at the "
        f"ends (root {inner:g}, tip {outer:g}); one tooth needs {travel:.2f} cm of travel; stroke {stroke:g} cm "
        f"(allowed {low:.2f} to {high:.2f}); swing {2 * swing * 180 / pi:.1f} degrees"
    )
    return low * arm / reach, high * arm / reach


def _lever_outline(d):
    """List the lever's outline in its middle pose, anticlockwise from the lower left corner."""
    px, py = d["pivot"]
    length, width = d["lever"]
    left, low, high = px - d["lever_hole"], py - width / 2, py + width / 2
    pad, deep = left + d["pad_start"], low - d["pad_depth"]
    notch = left + d["notch"]
    apex = (pad, deep - d["wedge"][1])
    slope_top = (pad + d["wedge"][0], deep)
    outline = [(left, low), (pad, low), apex, slope_top, (pad + d["wedge"][0], low)]
    outline += [(notch - 0.2, low), (notch, low + 0.3), (notch + 0.2, low), (left + length, low)]
    return [*outline, (left + length, high), (left, high)], apex, slope_top


def _push_arm(d, apex, slope_top, swing, near):
    """Return the smallest arm with which the car turns the lever clockwise, friction included."""
    arms = []
    for step in range(21):
        angle = swing * (1 - step / 10)
        a, b = _turn(apex, d["pivot"], angle), _turn(slope_top, d["pivot"], angle)
        share = (near - a[1]) / (b[1] - a[1])
        if not -0.02 <= share <= 1:
            raise ValueError("Keep the car's corner on the slope of the wedge until the full push")
        point = (a[0] + share * (b[0] - a[0]), near)
        length = hypot(b[0] - a[0], b[1] - a[1])
        # The car runs left. It presses across the slope and drags the wedge along it.
        along = ((a[0] - b[0]) / length, (a[1] - b[1]) / length)
        across = (along[1], -along[0])
        force = [n + d["friction"] * t for n, t in zip(across, along)]
        x, y = point[0] - d["pivot"][0], point[1] - d["pivot"][1]
        arms.append(-(x * force[1] - y * force[0]) / hypot(*force))
    return min(arms)


def _tongue(name, tip, direction, bottom, d, surface, tape):
    """Stand a card tongue on its long edge and fold its foot flat at the far end."""
    length, height, foot, width = d["tongue"]
    depth = d["card_depth"]
    end = tuple(t + length * u for t, u in zip(tip, direction))
    fold = tuple(t + (length - foot) * u for t, u in zip(tip, direction))
    side = (-direction[1], direction[0])
    angle = atan2(direction[1], direction[0])
    centre = ((tip[0] + end[0]) / 2, (tip[1] + end[1]) / 2, bottom + height / 2)
    box(name, centre, (length, depth, height), surface, 0).rotation_euler = (0, 0, angle)
    corners = [fold, end] + [tuple(p + width * s for p, s in zip(q, side)) for q in (end, fold)]
    middle = tuple(sum(c[i] for c in corners) / 4 for i in (0, 1))
    box(f"{name} foot", (*middle, bottom + depth / 2), (foot, width, depth), surface, 0).rotation_euler = (0, 0, angle)
    patch = tuple(m + 0.1 * s for m, s in zip(middle, side))
    box(f"{name} tape", (*patch, bottom + depth + 0.01), (0.9, 1.1, 0.02), tape, 0).rotation_euler = (0, 0, angle)
    return corners


def _direction(angle, tilt):
    """Lean a tongue outward by the tilt from the clockwise tangent at the given angle."""
    clockwise, outward = (sin(angle), -cos(angle)), (cos(angle), sin(angle))
    return tuple(cos(tilt) * c + sin(tilt) * o for c, o in zip(clockwise, outward))


def _band(d, notch):
    """Hang the rubber band between the notch in the lever and the two slits in the back edge."""
    rubber = material("Red rubber band", (0.75, 0.08, 0.05), (12, 12, 12), 0.001)
    top, z = d["base"][1] / 2 - d["slit_depth"], d["base"][2] + 0.25
    for side in (-0.5, 0.5):
        slit = d["pivot"][0] + d["notch"] - d["lever_hole"] + side
        plan_stroke("Rubber band", (notch[0] + side * 0.2, notch[1]), (slit, top), z, rubber, 0.2)
        plan_stroke("Rubber band", (slit, top), (slit, d["base"][1] / 2 + 0.02), z, rubber, 0.2)
    slit = d["pivot"][0] + d["notch"] - d["lever_hole"]
    plan_stroke("Rubber band", (notch[0] - 0.12, notch[1]), (notch[0] + 0.12, notch[1]), z, rubber, 0.2)
    box("Rubber band behind the edge", (slit, d["base"][1] / 2 + 0.05, 0.15), (1.1, 0.1, 0.12), rubber, 0)
    return top - notch[1]


def _lane(d, near):
    """Colour the road, glue the kerb against the far side of the car and park a short car before the wedge."""
    base_z = d["base"][2]
    far = near - d["car_width"]
    length, width, height = d["strip"]
    left = d["base_left"]
    kraft = material("Kerb card", (0.62, 0.41, 0.23), (22, 23, 24), 0.005)
    ink = material("Pencil marks", (0.015, 0.025, 0.035), (22, 22, 24), 0.001)
    grey = material("Grey crayon road", (0.2, 0.23, 0.27), (14, 14, 18), 0.003)
    pale = material("Bare card dashes", (0.86, 0.72, 0.5), (22, 23, 24), 0.003)
    middle = left + length / 2
    box("Kerb", (middle, far - width / 2, base_z + height / 2), (length, width, height), kraft, 0.02)
    box("Road", (middle, (near + far) / 2, base_z + 0.002), (length, d["car_width"], 0.004), grey, 0)
    for dash in range(int(length // 3)):
        box("Road dash", (left + 1.5 + 3 * dash, (near + far) / 2, base_z + 0.006), (1.5, 0.3, 0.004), pale, 0)
    plan_stroke("Lane line", (left + 0.05, near), (left + length - 0.05, near), base_z + 0.008, ink, 0.06)
    paint = material("Red toy car", (0.85, 0.12, 0.08), (30, 30, 30), 0.001, 0.3)
    glass = material("Pale glass", (0.7, 0.85, 0.92), (10, 10, 10), 0.001, 0.2)
    black = material("Black tyre", (0.03, 0.03, 0.03), (4, 4, 4), 0.001, 0.8)
    length, wheel = d["cars"][0], d["car_wheel_radius"]
    x0, cy = d["car_start"], (near + far) / 2
    body = d["car_height"] - 0.5
    centre = x0 + length / 2
    box("Car body", (centre, cy, base_z + wheel * 0.8 + body / 2), (length, d["car_width"] - 0.1, body), paint, 0.3)
    top = base_z + wheel * 0.8 + body
    box("Car cabin", (centre + 0.4, cy, top + 0.35), (length * 0.5, d["car_width"] - 0.6, 0.7), glass, 0.2)
    box("Car roof", (centre + 0.4, cy, top + 0.72), (length * 0.38, d["car_width"] - 0.9, 0.12), paint, 0.05)
    for sx in (x0 + 1.2, x0 + length - 1.2):
        for sy in (near - 0.2, far + 0.2):
            bpy.ops.mesh.primitive_cylinder_add(
                radius=wheel, depth=0.4, location=(sx, sy, base_z + wheel), rotation=(pi / 2, 0, 0)
            )
            bpy.context.object.name = "Car wheel"
            bpy.context.object.data.materials.append(black)
    return far, x0


def _place_lever(d, outline, axis, swing):
    """Set the two glued layers of the lever, its washer, wedge, pin and pushing tongue in the rest pose."""
    base_z, depth, pivot = d["base"][2] + d["card_depth"], d["lever_layers"] * d["card_depth"], d["pivot"]
    _washer("Lever washer", pivot, d)
    violet = material("Violet card", (0.55, 0.42, 0.85), (22, 22, 24), 0.004)
    red = material("Red sprung card", (0.77, 0.2, 0.1), (20, 20, 26), 0.004)
    tape = material("Yellow tape", (1.0, 0.8, 0.2), (12, 12, 12), 0.006)
    rest = [_turn(p, pivot, swing) for p in outline]
    _plate("Lever", rest, base_z, depth, violet)
    apex, slope_top = outline[2], outline[3]
    corner = (apex[0], slope_top[1])
    _plate("Wedge", [_turn(p, pivot, swing) for p in (apex, slope_top, corner)], base_z + depth, d["wedge"][2], violet)
    _pin("Lever pin", pivot, base_z + depth, d)
    reach = hypot(pivot[0] - d["wheel_centre"][0], pivot[1] - d["wheel_centre"][1]) - d["contact_radius"]
    tip = (pivot[0] - reach * cos(axis), pivot[1] - reach * sin(axis))
    lean = _direction(axis, radians(d["push_angle"]))
    middle = _turn(tuple(t + u for t, u in zip(tip, lean)), pivot, swing)
    tip_rest = _turn(tip, pivot, swing)
    foot = _tongue(
        "Pushing tongue", tip_rest, tuple(m - t for m, t in zip(middle, tip_rest)), base_z + depth, d, red, tape
    )
    flat = [_turn(p, pivot, -swing) for p in foot]
    left, right = outline[0][0], outline[-2][0]
    low, high = outline[0][1], outline[-1][1]
    if not all(left <= x <= right and low <= y <= high for x, y in flat):
        raise ValueError("Keep the foot of the pushing tongue on the lever")
    return rest, tip_rest


def _place_hold(d, orientation):
    """Tape the holding tongue to the base with its tip just clockwise of the radial face near the top."""
    cx, cy = d["wheel_centre"]
    angle = orientation + 2 * 2 * pi / d["teeth"] - radians(d["hold_gap_deg"])
    tip = (cx + d["contact_radius"] * cos(angle), cy + d["contact_radius"] * sin(angle))
    red = material("Red sprung card", (0.77, 0.2, 0.1), (20, 20, 26), 0.004)
    tape = material("Yellow tape", (1.0, 0.8, 0.2), (12, 12, 12), 0.006)
    return _tongue("Holding tongue", tip, _direction(angle, radians(d["hold_angle"])), d["base"][2], d, red, tape)


def _base(d):
    """Lay the base on two feet that lift the legs of the split pins off the table."""
    kraft = material("Kraft card", (0.5, 0.31, 0.16), (22, 23, 24), 0.005)
    (_, width, depth), middle = d["base"], d["base_left"] + d["base"][0] / 2
    box("Base", (middle, 0, depth / 2), d["base"], kraft, 0.03)
    for side in (-1, 1):
        y = side * (width / 2 - d["foot_inset"] - d["strip"][1] / 2)
        box("Foot", (middle, y, -d["strip"][2] / 2), d["strip"], kraft, 0.02)


def _run(d, apex, slope_top, swing):
    """Return how much road is left before the long car at its start and beyond it when it has passed the wedge."""
    longest, right = max(d["cars"]), d["base_left"] + d["base"][0]
    start = _turn(slope_top, d["pivot"], swing)[0] + 0.1
    end = min(_turn(apex, d["pivot"], pose)[0] for pose in (swing, -swing)) - 0.1
    return right - start - longest, end - longest - d["base_left"]


def assemble() -> None:
    """Check one pass of a car turns the wheel by one tooth, then leave the counter at rest with a car beside it."""
    d = dimensions()
    cx, cy = d["wheel_centre"]
    outer, pivot = d["wheel_diameter"] / 2, d["pivot"]
    board_length, board_width, board_depth = d["base"]
    board_left = d["base_left"]
    axis, line, reach, swing, orientation = _geometry(d)
    push_low, push_high = _check_stroke(d, line, reach, swing)
    outline, apex, slope_top = _lever_outline(d)
    near = _turn(apex, pivot, -swing)[1]
    push = near - _turn(apex, pivot, swing)[1]
    arm = _push_arm(d, apex, slope_top, swing, near)
    _base(d)
    (x0, x1), (y0, y1), _ = mesh_bounds(_wheel(d, orientation))
    if not 0.9 * d["wheel_diameter"] <= min(x1 - x0, y1 - y0) <= max(x1 - x0, y1 - y0) <= d["wheel_diameter"] + 0.01:
        raise ValueError("The wheel does not match its diameter")
    bore_clearance = d["hole_diameter"] / 2 * cos(pi / d["teeth"]) - d["brad_diameter"] / 2
    rest, tip = _place_lever(d, outline, axis, swing)
    hold = _place_hold(d, orientation)
    # The stop touches the lower edge of the lever left of the wedge.
    left, pad = rest[0], rest[1]
    lean = atan2(pad[1] - left[1], pad[0] - left[0])
    stop_length, stop_width = d["stop"]
    along, down = (cos(lean), sin(lean)), (sin(lean), -cos(lean))
    stop = [
        (left[0] + a * along[0] + b * down[0], left[1] + a * along[1] + b * down[1])
        for a, b in ((0, stop_width), (stop_length, stop_width), (stop_length, 0), (0, 0))
    ]
    _plate("Stop", stop, board_depth, 0.3, material("Orange card", (0.85, 0.42, 0.1), (22, 22, 24), 0.004))
    notch = rest[6]
    stretched = _band(d, notch)
    far, car_nose = _lane(d, near)
    clear_wheel = min(
        hypot(p[0] - cx, p[1] - cy) for pose in (swing, -swing) for p in (_turn(q, pivot, pose) for q in outline)
    )
    # A push swings the pad and the wedge towards the stop.
    pushed_pad = min(_turn(p, pivot, -swing)[0] for p in outline[1:3])
    stop_gap = pushed_pad - max(x for x, _ in stop)
    before, beyond = _run(d, apex, slope_top, swing)
    # The pushing tongue stands on the lever, above the washer. Its lower edge must stay well below the wheel's top.
    grip = d["wheel_thickness"] - d["lever_layers"] * d["card_depth"]
    foot_gap = board_width / 2 - d["foot_inset"] - d["strip"][1] - (cy + d["washer_diameter"] / 2)
    problems = {
        "long car runs off the base": min(before, beyond) < 0,
        "pushing tongue passes over the wheel": grip < 0.15,
        "foot under the wheel pin": foot_gap < 0,
        "bore": bore_clearance <= 0,
        f"push arm {arm:.2f} cm, the wedge would lock": arm < 1,
        f"wedge push {push:.3f} cm outside {push_low:.3f} to {push_high:.3f}": not push_low <= push <= push_high,
        "lever and wheel": clear_wheel < outer + 0.2,
        "stop and pushed wedge": stop_gap < 0.2,
        "stop and car": min(y for _, y in stop) < near + 0.1,
        "car and wheel": cy - outer - near < 1,
        "car starts on the wedge": car_nose < _turn(slope_top, pivot, swing)[0],
        "band": not 1.1 * d["band_diameter"] * pi / 2 <= stretched <= 1.6 * d["band_diameter"] * pi / 2,
        "parts on the card": any(
            not board_left <= x <= board_left + board_length or abs(y) > board_width / 2
            for x, y in [*rest, *hold, *stop]
        ),
        "kerb": far - d["strip"][1] < -board_width / 2,
    }
    failed = [name for name, bad in problems.items() if bad]
    if failed:
        raise ValueError("Correct these parts of the counter: " + "; ".join(failed))
    print(
        f"Tongue at rest {tip[0]:.2f}, {tip[1]:.2f} cm; wedge push {push:.2f} cm (allowed {push_low:.2f} to "
        f"{push_high:.2f}); the push turns the lever with an arm of at least {arm:.2f} cm at friction "
        f"{d['friction']:g}; lane from {near:.2f} to {far:.2f} cm; lever to wheel {clear_wheel - outer:.2f} cm; stop to "
        f"car {min(y for _, y in stop) - near:.2f} cm, stop to pushed wedge {stop_gap:.2f} cm; wheel to car {cy - outer - near:.2f} cm; band stretched to "
        f"{stretched:.2f} cm; bore clearance {bore_clearance:.3f} cm; tongue on the wheel over {grip:.2f} cm; road left "
        f"for the long car {before:.2f} cm before and {beyond:.2f} cm after; washer to foot {foot_gap:.2f} cm"
    )
    table = -d["strip"][2]
    box(
        "Worktop",
        (4, 0, table - 0.5),
        (110, 110, 1),
        material("Pale worktop", (0.62, 0.71, 0.65), (10, 10, 10), 0.007),
        0,
    )
    light((-12, -20, 30), (0, 0, 0), 9000, 16)
    light((14, 10, 20), (0, 0, 0), 5000, 14)
