"""Build the traffic counter and check the ratchet stroke, the wedge push and the lane clearances.

Purpose: Check that one pass of a car turns the toothed wheel by one tooth and that the car clears every other part.
Scope: Work in centimetres in plan view on the card base. Treat the lever as a rigid arm turning about the tape
    hinge: the rest pose and the pushed pose are the two ends of one swing. The toothpick pawl pushes one radial
    face and slides over the next slope on the way back. Card flex, friction and the grip of the holding strip
    are outside the static model.
Usage: Run make model traffic-counter or make render traffic-counter from the project root.
Outputs: Print the tooth travel, the pawl stroke, the wedge push, the lane width and the clearances, and leave the
    counter with a short car ready in the shared Blender studio.
Failure: Reject a stroke that cannot clear the tooth or that would skip one, a wedge push the stroke cannot
    follow, a car that touches the wheel, or parts that leave the card.
Used by: The studio for the traffic counter card and the chapter preview.
"""

from math import asin, atan2, cos, hypot, pi, radians, sin, sqrt, tan

import bpy
from geometry import mesh_bounds, mesh_object
from studio import box, dimensions, light, material


def _turn(point, pivot, angle):
    """Rotate a plan point anticlockwise about the pivot."""
    x, y = point[0] - pivot[0], point[1] - pivot[1]
    return (pivot[0] + x * cos(angle) - y * sin(angle), pivot[1] + x * sin(angle) + y * cos(angle))


def _wheel(d, orientation):
    """Cut eight radial faces into a disc with a bore.

    Each face has material on its anticlockwise side.
    """
    cx, cy = d["wheel_centre"]
    outer, inner = d["wheel_diameter"] / 2, d["root_diameter"] / 2
    hole, thickness, depth = d["hole_diameter"] / 2, d["wheel_thickness"], d["base"][2]
    rim, bore = [], []
    for tooth in range(d["teeth"]):
        angle = orientation + tooth * 2 * pi / d["teeth"]
        rim.extend((cx + r * cos(angle), cy + r * sin(angle)) for r in (inner, outer))
        bore.extend((cx + hole * cos(angle + offset), cy + hole * sin(angle + offset)) for offset in (-0.004, 0.004))
    count = len(rim)
    vertices = [(x, y, z) for z in (depth, depth + thickness) for x, y in rim + bore]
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
    gear = material("Teal card", (0.09, 0.48, 0.5), (22, 22, 24), 0.004)
    wheel = mesh_object("Cardboard wheel", vertices, faces, gear)
    # Centre each digit between radial cuts, clear of the split pin and the pawl.
    ink = material("Pencil marks", (0.015, 0.025, 0.035), (22, 22, 24), 0.001)
    radius = inner * 0.72
    # A tooth moves anticlockwise past the fixed left tick, so numbers increase clockwise.
    box("Count tick", (cx - outer - 0.6, cy, depth + 0.002), (0.8, 0.12, 0.004), ink, 0)
    for number in range(d["teeth"]):
        angle = pi + orientation + (0.5 - number) * 2 * pi / d["teeth"]
        bpy.ops.object.text_add(
            location=(cx + radius * cos(angle), cy + radius * sin(angle), depth + thickness + 0.002)
        )
        digit = bpy.context.object
        digit.parent = wheel
        digit.data.body = str(number)
        digit.data.align_x = "CENTER"
        digit.data.align_y = "CENTER"
        digit.data.size = 0.95
        digit.data.materials.append(ink)
    metal = material("Split pin", (0.81, 0.77, 0.65), (8, 8, 9), 0.002)
    for name, radius, height, z in (("shaft", d["brad_diameter"] / 2, depth + thickness, 0), ("head", 0.41, 0.085, 1)):
        centre = (depth + thickness) / 2 if not z else depth + thickness + 0.06
        bpy.ops.mesh.primitive_cylinder_add(radius=radius, depth=height, location=(cx, cy, centre))
        bpy.context.object.name = f"Split pin {name}"
        bpy.context.object.data.materials.append(metal)
    return wheel


def _geometry(d):
    """Derive the swing, the tooth travel and the first radial face from the design lengths."""
    contact = (d["wheel_diameter"] + d["root_diameter"]) / 4
    line = d["toothpick_tip"] - d["wheel_centre"][0]
    pivot = (d["pivot_x"], d["lever_y"])
    reach = pivot[0] - d["toothpick_tip"]
    swing = asin(d["stroke"] / 2 / reach)
    orientation = atan2(-d["stroke"] / 2 + d["margin"], line)
    return contact, line, pivot, reach, swing, orientation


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
        raise ValueError("Keep the toothpick between the root and the tip of the tooth along the whole stroke")
    arm = d["arm_x"] - d["arm_width"] / 2 - d["pivot_x"]
    push_low, push_high = low * abs(arm) / reach, high * abs(arm) / reach
    print(
        f"{d['teeth']} teeth; the toothpick line is {line:g} cm from the centre and reaches {far:.2f} cm at the ends "
        f"(root {inner:g}, tip {outer:g}); one tooth needs {travel:.2f} cm of travel; stroke {stroke:g} cm "
        f"(allowed {low:.2f} to {high:.2f}); swing {2 * swing * 180 / pi:.1f} degrees"
    )
    return push_low, push_high


def _lever(d, swing, pivot):
    """Place the strip, the arm, the wedge and the toothpick at rest; return the apex at rest and pushed."""
    base_z = d["base"][2]
    purple = material("Violet card", (0.55, 0.42, 0.85), (22, 22, 24), 0.004)
    tape = material("Yellow tape", (1.0, 0.8, 0.2), (12, 12, 12), 0.006)
    wood = material("Birch toothpick", (0.78, 0.55, 0.25), (24, 24, 24), 0.003)
    z = base_z + d["lever_depth"] / 2
    ly, width, depth = d["lever_y"], d["lever_width"], d["lever_depth"]
    parts = (
        ("Lever strip", (d["lever_tip"], d["lever_end"], ly - width / 2, ly + width / 2)),
        (
            "Lever arm",
            (d["arm_x"] - d["arm_width"] / 2, d["arm_x"] + d["arm_width"] / 2, d["arm_bottom"], ly - width / 2),
        ),
    )
    for name, (x0, x1, y0, y1) in parts:
        centre = _turn(((x0 + x1) / 2, (y0 + y1) / 2), pivot, swing)
        part = box(name, (centre[0], centre[1], z), (x1 - x0, y1 - y0, depth), purple, 0)
        part.rotation_euler = (0, 0, swing)
    clamp = _turn((pivot[0], ly), pivot, swing)
    clamp_box = box("Tape hinge", (clamp[0], clamp[1], base_z + depth + 0.02), (1, width + 0.2, 0.04), tape, 0.01)
    clamp_box.rotation_euler = (0, 0, swing)
    x0 = d["arm_x"] - d["arm_width"] / 2
    triangle = [
        _turn(point, pivot, swing)
        for point in (
            (x0 - d["wedge_length"], d["arm_bottom"]),
            (x0, d["arm_bottom"] - d["wedge_depth"]),
            (x0, d["arm_bottom"]),
        )
    ]
    height = d["wedge_height"]
    vertices = [(x, y, base_z) for x, y in triangle] + [(x, y, base_z + height) for x, y in triangle]
    faces = [(0, 2, 1), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)]
    mesh_object("Wedge", vertices, faces, purple)
    tip = _turn((d["toothpick_tip"], ly), pivot, swing)
    end = _turn((d["toothpick_tip"] + d["toothpick_length"], ly), pivot, swing)
    angle = atan2(end[1] - tip[1], end[0] - tip[0])
    bpy.ops.mesh.primitive_cylinder_add(
        radius=d["toothpick_radius"],
        depth=d["toothpick_length"],
        location=((tip[0] + end[0]) / 2, (tip[1] + end[1]) / 2, base_z + depth + d["toothpick_radius"]),
        rotation=(0, pi / 2, angle),
    )
    bpy.context.object.name = "Toothpick pawl"
    bpy.context.object.data.materials.append(wood)
    apex = (x0, d["arm_bottom"] - d["wedge_depth"])
    return tip, _turn(apex, pivot, swing), _turn(apex, pivot, -swing)


def _hold(d, contact, orientation):
    """Seat the holding strip with its tip just clockwise of the radial face nearest the top."""
    cx, cy = d["wheel_centre"]
    base_z = d["base"][2]
    length, width, depth = d["hold_strip"]
    face = orientation + 2 * 2 * pi / d["teeth"]
    angle = face - radians(d["hold_gap_deg"])
    tip = (cx + contact * cos(angle), cy + contact * sin(angle))
    clockwise, outward = (sin(angle), -cos(angle)), (cos(angle), sin(angle))
    tilt = radians(d["hold_angle"])
    direction = (
        cos(tilt) * clockwise[0] + sin(tilt) * outward[0],
        cos(tilt) * clockwise[1] + sin(tilt) * outward[1],
    )
    end = (tip[0] + length * direction[0], tip[1] + length * direction[1])
    red = material("Red sprung card", (0.77, 0.2, 0.1), (20, 20, 26), 0.004)
    centre = ((tip[0] + end[0]) / 2, (tip[1] + end[1]) / 2)
    strip = box("Holding strip", (centre[0], centre[1], base_z + depth / 2), (length, width, depth), red, 0)
    strip.rotation_euler = (0, 0, atan2(direction[1], direction[0]))
    tape = material("Cream tape", (0.94, 0.73, 0.32), (18, 19, 22), 0.002)
    box("Strip tape", (end[0] - 0.1, end[1], base_z + depth + 0.02), (1.1, 1.3, 0.04), tape, 0.01)
    return tip, end


def _lane(d, pushed, wheel_bottom):
    """Lay the ruler against the far side of the car and park a short car before the wedge."""
    base_z = d["base"][2]
    near = pushed[1]
    far = near - d["car_width"]
    if wheel_bottom - near < 1.0:
        raise ValueError("Leave at least 1 cm between the wheel and the car")
    ruler = material("Pale ruler", (0.96, 0.9, 0.69), (16, 16, 18), 0.003)
    box("Ruler guide", (0, far - d["ruler_width"] / 2, base_z + 0.075), (19, d["ruler_width"], 0.15), ruler, 0.03)
    paint = material("Red toy car", (0.85, 0.12, 0.08), (30, 30, 30), 0.001, 0.3)
    glass = material("Pale glass", (0.7, 0.85, 0.92), (10, 10, 10), 0.001, 0.2)
    black = material("Black tyre", (0.03, 0.03, 0.03), (4, 4, 4), 0.001, 0.8)
    length, wheel = d["cars"][0], d["car_wheel_radius"]
    x0 = -9.5
    cy = (near + far) / 2
    body = d["car_height"] - 0.5
    box(
        "Car body",
        (x0 + length / 2, cy, base_z + wheel * 0.8 + body / 2),
        (length, d["car_width"] - 0.4, body),
        paint,
        0.3,
    )
    box(
        "Car cabin",
        (x0 + length / 2, cy, base_z + wheel * 0.8 + body + 0.4),
        (length * 0.5, d["car_width"] - 0.8, 0.8),
        glass,
        0.2,
    )
    for sx in (x0 + 1.2, x0 + length - 1.2):
        for sy in (near - 0.2, far + 0.2):
            bpy.ops.mesh.primitive_cylinder_add(
                radius=wheel, depth=0.4, location=(sx, sy, base_z + wheel), rotation=(pi / 2, 0, 0)
            )
            bpy.context.object.name = "Car wheel"
            bpy.context.object.data.materials.append(black)
    return near, far


def assemble() -> None:
    """Check one pass of a car turns the wheel by one tooth, then leave the counter at rest with a car beside it."""
    d = dimensions()
    cx, cy = d["wheel_centre"]
    outer = d["wheel_diameter"] / 2
    board_length, board_width, board_depth = d["base"]
    contact, line, pivot, reach, swing, orientation = _geometry(d)
    push_low, push_high = _check_stroke(d, line, reach, swing)
    board = material("Kraft card", (0.5, 0.31, 0.16), (22, 23, 24), 0.005)
    box("Base", (0, 0, board_depth / 2), d["base"], board, 0.06)
    wheel = _wheel(d, orientation)
    (x0, x1), (y0, y1), _ = mesh_bounds(wheel)
    if not 0.9 * d["wheel_diameter"] <= min(x1 - x0, y1 - y0) <= max(x1 - x0, y1 - y0) <= d["wheel_diameter"] + 0.01:
        raise ValueError("The wheel does not match its diameter")
    bore_clearance = d["hole_diameter"] / 2 * cos(pi / d["teeth"]) - d["brad_diameter"] / 2
    tip, apex_rest, apex_pushed = _lever(d, swing, pivot)
    stroke = hypot(*(a - b for a, b in zip(tip, _turn(tip, pivot, -2 * swing))))
    push = abs(apex_pushed[1] - apex_rest[1])
    hold_tip, hold_end = _hold(d, contact, orientation)
    near, far = _lane(d, apex_pushed, cy - outer)
    gap = cy + line * tan(orientation) - tip[1]
    car_tolerance = min(push - push_low, push_high - push)
    extent = max(abs(cx) + outer, abs(d["lever_end"]), abs(hold_end[0]))
    problems = {
        "bore": bore_clearance <= 0,
        f"toothpick {gap:.3f} cm from the first face": abs(gap - d["margin"]) > 0.1,
        f"stroke {stroke:.3f} cm": abs(stroke - d["stroke"]) > 0.01,
        f"wedge push {push:.3f} cm outside {push_low:.3f} to {push_high:.3f}": not push_low <= push <= push_high,
        "width": extent >= board_length / 2,
        "height": max(cy + outer, hold_end[1] + d["hold_strip"][1], d["lever_y"] + 1) >= board_width / 2,
        "ruler": far - d["ruler_width"] < -board_width / 2 - 3,
    }
    failed = [name for name, bad in problems.items() if bad]
    if failed:
        raise ValueError("Keep the stroke, the wedge push and every part inside the card: " + "; ".join(failed))
    print(
        f"Pawl stroke {stroke:.2f} cm, toothpick {gap:.2f} cm from the first face; wedge push {push:.2f} cm "
        f"(allowed {push_low:.2f} to {push_high:.2f}, so a car {d['car_width']:g} cm wide may vary by "
        f"{car_tolerance:.2f} cm either way); lane {near - far:.2f} cm wide; "
        f"wheel to car {cy - outer - near:.2f} cm; bore clearance {bore_clearance:.3f} cm; "
        f"holding strip tip {hold_tip[0]:.2f}, {hold_tip[1]:.2f} cm, end {hold_end[0]:.2f}, {hold_end[1]:.2f} cm"
    )
    floor = material("Pale worktop", (0.62, 0.71, 0.65), (10, 10, 10), 0.007)
    box("Worktop", (0, 0, -0.5), (90, 90, 1), floor, 0)
    light((-12, -20, 30), (0, 0, 0), 9000, 16)
    light((14, 10, 20), (0, 0, 0), 5000, 14)
