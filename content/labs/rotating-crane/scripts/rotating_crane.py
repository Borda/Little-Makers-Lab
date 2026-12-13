"""Build the rotating cardboard crane and verify the three landing positions.

Purpose: Model a rotating arm with a folded cab, a freely hanging foam cube and a movable landing tray.
Scope: Read centimetres from the studio geometry. Check the holes, compare the square openings with the circular
    suspension path and check room for a slow vertical descent at the middle mark. Assume the load hangs straight,
    the arm is rigid and the adult holds the tower still. The scene does not simulate inertia or material strength.
Usage: Run make model rotating-crane or make lab rotating-crane from the repository root.
Outputs: Add the tested middle position, tabletop and lighting to the lab and chapter illustration scene.
Failure: Raise ValueError when a hole, the sweep or an intended landing position does not fit.
Used by: tools/studio.py during model preparation and illustration of the rotating crane card.
"""

from math import atan2, cos, hypot, pi, sin, sqrt

import bpy
from studio import box, dimensions, light, material


def _panel(name, left, right, half, z, thickness, hole_x, radius, finish):
    """Build a flat rectangular piece with a full-depth circular hole."""
    angles = sorted(
        {2 * pi * i / 64 - pi for i in range(64)} | {atan2(y, x - hole_x) for y in (-half, half) for x in (left, right)}
    )
    count = len(angles)
    points = []
    for side in (-1, 1):
        for outside in (False, True):
            for angle in angles:
                ux, uy = cos(angle), sin(angle)
                x_edge = right - hole_x if ux > 0 else hole_x - left
                edge = min(x_edge / max(abs(ux), 1e-8), half / max(abs(uy), 1e-8))
                r = edge if outside else radius
                points.append((hole_x + ux * r, uy * r, z + side * thickness / 2))
    faces = []
    for i in range(count):
        j = (i + 1) % count
        faces.extend(
            [
                (i, j, count + j, count + i),
                (2 * count + j, 2 * count + i, 3 * count + i, 3 * count + j),
                (j, i, 2 * count + i, 2 * count + j),
                (count + i, count + j, 3 * count + j, 3 * count + i),
            ]
        )
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(finish)


def _check_fit(d):
    """Distinguish the reachable opening from the nearer and farther positions."""
    reach = d["reach"]
    tower = d["tower"]
    arm_start = -d["pivot_from_end"]
    arm_end = arm_start + d["arm_length"]
    arm_half_width = d["arm_width"] / 2
    pin_play = d["pivot_hole_radius"] - d["pivot_radius"]
    line_play = d["line_hole_radius"] - d["line_radius"]
    if min(pin_play, line_play) <= 0 or min(-arm_start, arm_half_width) <= d["pivot_hole_radius"]:
        raise ValueError("Both holes need a little play and enough cardboard around the edges")
    if min(arm_end - reach, arm_half_width) <= d["line_hole_radius"]:
        raise ValueError("The cord hole must sit inside the arm")
    cab_start = d["cab_start"]
    cab_end = cab_start + d["cab_length"]
    # Leave room to work the split pin and grip the string with the cab fitted.
    pin_gap = cab_start - 0.36
    cord_gap = reach - cab_end - d["line_hole_radius"]
    tape_room = arm_half_width - d["cab_width"] / 2
    if pin_gap < 1 or cord_gap < 2 or tape_room < 0.8:
        raise ValueError("Keep the cab off the pin and cord and leave both feet room for tape")
    half = d["box_inside"] / 2
    cube_radius = d["cube"] / sqrt(2)
    if half <= cube_radius:
        raise ValueError("The cube must fit into the centred opening even after turning")
    tower_clearance = reach - cube_radius - tower / sqrt(2)
    bottom = tower - d["hanging_line"] - d["cube"]
    rim_clearance = bottom - d["box_height"]
    descent = bottom - d["board"] - d["marker_height"]
    if min(tower_clearance, rim_clearance) <= 0 or d["line_length"] <= d["hanging_line"] + descent + d["board"] + 4:
        raise ValueError("Give the cube room to sweep and enough string to land")
    near, middle, far = d["targets"]
    if not near - half - d["board"] > tower / 2:
        raise ValueError("The landing box hits the tower")
    inner_gap = reach - hypot(near + half, half)
    outer_gap = far - half - reach
    if not (inner_gap > 0 and outer_gap > 0 and middle == reach):
        raise ValueError("Place one opening over the reach and the other two clear of the circle")
    print(
        f"Reach {reach:g} cm; gaps from the suspension circle: near opening {inner_gap:.2f} cm, "
        f"far opening {outer_gap:.2f} cm. Centre cube fit: aligned {half - d['cube'] / 2:.2f} cm, "
        f"diagonal {half - cube_radius:.2f} cm per side."
    )
    print(
        f"Clearances: sweep to tower {tower_clearance:.2f} cm, raised load above rim {rim_clearance:.2f} cm. "
        f"Descent to box floor {descent:.2f} cm. Radial play: pin {pin_play:.2f} cm, cord {line_play:.2f} cm."
    )
    print(f"Cab clearances: pin {pin_gap:.2f} cm, cord {cord_gap:.2f} cm, tape {tape_room:.2f} cm per side.")


def assemble() -> None:
    """Leave the cube poised over the middle landing mark."""
    d = dimensions()
    _check_fit(d)
    tower, board, reach = d["tower"], d["board"], d["reach"]
    kraft = material("Reused kraft packaging", (0.62, 0.39, 0.22), (15, 15, 27), 0.017)
    uncoated = material("Cardboard landing box", (0.64, 0.40, 0.20), (12, 14, 30), 0.020)
    arm_finish = material("Amber arm", (0.92, 0.48, 0.046), (12, 15, 32), 0.015)
    foam = material("Coral foam cube", (0.81, 0.055, 0.033), (21, 21, 21), 0.035)
    tape = material("Teal tape markers", (0.05, 0.41, 0.33), (17, 18, 19), 0.006)
    line_finish = material("Cream cord", (0.91, 0.83, 0.62), (27, 27, 16), 0.008)
    brass = material("Split pin", (0.48, 0.29, 0.092), (30, 30, 30), 0.004, 0.35)
    wall_height = tower - board
    offset = (tower - board) / 2
    for side in (-1, 1):
        box("Tower side", (side * offset, 0, wall_height / 2), (board, tower, wall_height), kraft, 0.04)
        box("Tower end", (0, side * offset, wall_height / 2), (tower - 2 * board, board, wall_height), kraft, 0.04)
    _panel("Drilled lid", -tower / 2, tower / 2, tower / 2, tower - board / 2, board, 0, d["pivot_hole_radius"], kraft)
    left = -d["pivot_from_end"]
    right = left + d["arm_length"]
    arm_z = tower + board / 2
    join = reach / 2
    _panel("Pivot half of arm", left, join, d["arm_width"] / 2, arm_z, board, 0, d["pivot_hole_radius"], arm_finish)
    _panel("Line half of arm", join, right, d["arm_width"] / 2, arm_z, board, reach, d["line_hole_radius"], arm_finish)
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.36, depth=0.12, location=(0, 0, tower + board + 0.06))
    bpy.context.object.name = "Split pin head"
    bpy.context.object.data.materials.append(brass)
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=32, radius=d["pivot_radius"], depth=2 * board + 0.2, location=(0, 0, tower - 0.1)
    )
    bpy.context.object.name = "Pivot shaft"
    bpy.context.object.data.materials.append(brass)
    deck = tower + board
    length, width, height, thickness = (d[key] for key in ("cab_length", "cab_width", "cab_height", "cab_board"))
    cab_x = d["cab_start"] + length / 2
    cab_card = material("Light kraft card", (0.76, 0.54, 0.31), (15, 16, 24), 0.01)
    window = material("Blue marker windows", (0.06, 0.21, 0.28), (12, 14, 14), 0.003)
    box("Folded cab roof", (cab_x, 0, deck + height - thickness / 2), (length, width, thickness), cab_card, 0.023)
    for side in (-1, 1):
        wall_y = side * (width - thickness) / 2
        wall_height = height - thickness
        box("Cab side", (cab_x, wall_y, deck + wall_height / 2), (length, thickness, wall_height), cab_card, 0.019)
        box("Window ink", (cab_x + 0.27, side * width / 2, deck + height * 0.64), (1.65, 0.012, 1.05), window, 0.005)
        box("Tape at cab foot", (cab_x, side * width / 2, deck + 0.014), (length - 0.3, 0.65, 0.028), tape, 0.006)

    top = tower - d["hanging_line"]
    box("Foam load", (reach, 0, top - d["cube"] / 2), (d["cube"],) * 3, foam, 0.15)
    box("Line attachment tape", (reach, 0, top + 0.02), (1.25, 1.65, 0.04), tape, 0.018)

    curve = bpy.data.curves.new("Lift line and grip", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = d["line_radius"]
    curve.bevel_resolution = 4
    curve.use_fill_caps = True
    spline = curve.splines.new("BEZIER")
    path = [(reach, 0, top), (reach, 0, tower), (reach, 0, tower + 0.8), (reach + 0.18, 0, tower + 2.4)]
    spline.bezier_points.add(len(path) - 1)
    for point, position in zip(spline.bezier_points, path):
        point.co = position
        point.handle_left_type = "AUTO"
        point.handle_right_type = "AUTO"
    line = bpy.data.objects.new("Suspension cord", curve)
    bpy.context.collection.objects.link(line)
    line.data.materials.append(line_finish)

    inner, h = d["box_inside"], d["box_height"]
    outer = inner + 2 * board
    offset = (inner + board) / 2
    box("Landing tray floor", (reach, 0, board / 2 + d["marker_height"]), (outer, outer, board), uncoated, 0.02)
    for side in (-1, 1):
        box("Tray end", (reach + side * offset, 0, (h + board) / 2), (board, outer, h - board), uncoated, 0.025)
        box("Tray side", (reach, side * offset, (h + board) / 2), (inner, board, h - board), uncoated, 0.025)
    mark_start = tower / 2
    mark_end = d["targets"][-1] + 1
    box(
        "Removable target line", ((mark_start + mark_end) / 2, 0, 0.015), (mark_end - mark_start, 0.9, 0.03), tape, 0.01
    )
    for x in d["targets"]:
        box("Position mark", (x, 0, 0.03), (0.16, 1.35, 0.04), line_finish, 0.008)
    surface = material("Pale clay tabletop", (0.62, 0.60, 0.55), (12, 12, 12), 0.008)
    box("Table", (0, 0, -1), (250, 250, 2), surface, 0.18)
    light((-20, -19, 34), (5, 0, 4), 13000, 21)
    light((25, 0, 27), (5, 0, 5), 5000, 22)
