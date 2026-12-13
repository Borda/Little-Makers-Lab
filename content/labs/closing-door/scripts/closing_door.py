"""Build the shoebox model of a gravity-driven sliding hatch.

Purpose: Model a lightweight hatch, open window, guide rails and a hanging coin
    pouch so an illustrator can show the complete mechanism at tabletop scale.
Scope: Dimensions are in centimetres. A fixed circular guide redirects the
    cord. Fit checks cover the endpoints and ideal cord geometry throughout
    the slide. Friction, inertia and closure times require a physical trial.
Usage: Run make model closing-door or make lab closing-door at the repository root.
Outputs: Add the box, hatch and cord assembly to the shared Blender scene and
    report the travel, guide clearances and remaining drop above the cloth.
Failure: Raise ValueError if the hatch misses the opening, the guides obstruct
    travel, or the pouch meets the box or cloth too soon.
Used by: tools/studio.py for standalone and collected edition assets.
"""

from math import asin, atan2, cos, pi, sin, sqrt

import bpy
from studio import box, dimensions, light, material


def _span(x, z, guide_x, guide_z, radius):
    """Return the cord's upper tangent angle and its length to the vertical strand."""
    dx, dz = x - guide_x, z - guide_z
    reach = sqrt(dx * dx + dz * dz)
    angle = pi / 2 + atan2(-dz, -dx) + asin(radius / reach)
    return angle, sqrt(reach * reach - radius * radius) + radius * angle


def _lid(d, finish):
    """Build the lid from four strips meeting at the window corners."""
    width, length, height = d["box"]
    thickness = d["card"]
    hole_width, hole_length = d["window"]
    z = height - thickness / 2
    side_width = (width - hole_width) / 2
    end_length = (length - hole_length) / 2
    for side in (-1, 1):
        box("Lid sides", (side * (hole_width + side_width) / 2, 0, z), (side_width, length, thickness), finish, 0)
        box("Lid ends", (0, side * (hole_length + end_length) / 2, z), (hole_width, end_length, thickness), finish, 0)


def _cord(start, guide, radius, angle, pouch_top, finish):
    """Draw the taut cord over the guide and down to the pouch."""
    gx, gz = guide
    points = [start]
    points.extend((gx + radius * cos(a), gz + radius * sin(a)) for a in (angle * j / 24 for j in range(24, -1, -1)))
    points.append((gx + radius, pouch_top))
    curve = bpy.data.curves.new("Cord over the marker", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = 0.055
    curve.bevel_resolution = 4
    path = curve.splines.new("POLY")
    path.points.add(len(points) - 1)
    for vertex, (x, z) in zip(path.points, points, strict=True):
        vertex.co = (x, 0, z, 1)
    line = bpy.data.objects.new(curve.name, curve)
    bpy.context.collection.objects.link(line)
    line.data.materials.append(finish)


def assemble() -> None:
    """Assemble the open hatch and verify both positions and cord travel."""
    d = dimensions()
    width, length, height = d["box"]
    board = d["card"]
    hx, hy, hz = d["hatch"]
    hole_x, hole_y = d["window"]
    guide_x, radius, guide_length = d["marker"]
    guide_z = height + radius
    open_x = d["start_x"]
    kraft = material("Reclaimed kraft board", (0.50, 0.32, 0.17), (8, 13, 18), 0.021)
    cut = material("Cut cardboard rails", (0.77, 0.60, 0.36), (11, 12, 14), 0.028)
    orange = material("Orange card hatch", (0.88, 0.28, 0.085), (15, 18, 19), 0.017)
    dark = material("Dark cotton cord", (0.025, 0.036, 0.057), (34, 34, 31), 0.009)
    marker = material("Green marker pen", (0.04, 0.40, 0.29), (10, 10, 10), 0.008, 0.38)
    tape = material("Masking tape", (0.92, 0.68, 0.22), (15, 15, 21), 0.012)
    pad = material("Blue cotton cloth", (0.29, 0.52, 0.76), (35, 38, 22), 0.025)
    box("Box floor", (0, 0, board / 2), (width, length, board), kraft, 0.06)
    for side in (-1, 1):
        box("Box ends", (side * (width - board) / 2, 0, height / 2), (board, length, height), kraft, 0.045)
        box("Box walls", (0, side * (length - board) / 2, height / 2), (width - 2 * board, board, height), kraft, 0.045)
    _lid(d, kraft)
    rail_x, rail_y, rail_z = d["rail"]
    stop_x, stop_y, stop_z = d["stop"]
    stop_center = (hx + stop_x) / 2
    for side in (-1, 1):
        box(
            "Hatch rail", (-width / 2 + rail_x / 2, side * d["rail_offset"], height + rail_z / 2), d["rail"], cut, 0.035
        )
        box("Hatch stop", (stop_center, side * d["stop_offset"], height + stop_z / 2), d["stop"], cut, 0.035)
        box(
            "Tape around marker end",
            (guide_x - 0.64, side * (guide_length / 2 - 0.7), height + 0.13),
            (1.45, 1.45, 0.26),
            tape,
            0.025,
        )
    hatch = box("Sliding hatch", (open_x, 0, height + hz / 2), d["hatch"], orange, 0.04)
    box("Open-position mark", (open_x - hx / 2, -2.91, height + 0.004), (0.085, 0.42, 0.008), dark, 0)
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=64, radius=radius, depth=guide_length, location=(guide_x, 0, guide_z), rotation=(pi / 2, 0, 0)
    )
    pen = bpy.context.object
    pen.name = "Fixed round marker guide"
    pen.data.materials.append(marker)
    for face in pen.data.polygons:
        face.use_smooth = len(face.vertices) == 4

    # Check that the closed hatch covers the aperture and leaves a straight travel path.
    bpy.context.view_layer.update()
    w, length_hatch, thickness_hatch = hatch.dimensions
    rail_clearance = d["rail_offset"] - rail_y / 2 - length_hatch / 2
    open_gap = -hole_x / 2 - (open_x + w / 2)
    if open_gap <= 0 or open_x - w / 2 < -width / 2 or rail_clearance <= 0 or hx <= hole_x or hy <= hole_y:
        raise ValueError("The opening must be clear when open and covered at the stops")
    if stop_center - stop_x / 2 != hx / 2 or not 0 < d["stop_offset"] - stop_y / 2 < hy / 2:
        raise ValueError("The stops must meet the hatch and keep the cord path clear")

    # The change in the upper cord span is the descent of the pouch.
    anchor = open_x + w / 2, height + thickness_hatch
    angle, open_span = _span(*anchor, guide_x, guide_z, radius)
    _, closed_span = _span(w / 2, anchor[1], guide_x, guide_z, radius)
    fall = open_span - closed_span
    pouch_top = d["pouch_top_open"]
    pouch_x, pouch_y, pouch_h = d["pouch"]
    pad_h = d["pad"][2]
    floor_clearance = pouch_top - fall - pouch_h - pad_h
    wall_clearance = guide_x + radius - pouch_x / 2 - width / 2
    if floor_clearance <= 0 or wall_clearance <= 0 or d["coins"] != [2, 4, 6]:
        raise ValueError("Leave room for the loaded pouch to fall freely throughout each trial")
    weight_x = guide_x + radius
    box("Cloth beneath weight", (width / 2 + d["pad"][0] / 2, 0, pad_h / 2), d["pad"], pad, 0.08)
    box("Folded coin pouch", (weight_x, 0, pouch_top - pouch_h / 2), d["pouch"], cut, 0.21)
    box("Pouch seal", (weight_x - pouch_x / 2, 0, pouch_top - 0.60), (0.04, pouch_y - 0.22, 0.55), tape, 0.015)
    _cord(anchor, (guide_x, guide_z), radius, angle, pouch_top, dark)
    print(f"Hatch stroke {-open_x:.2f} cm; per-side rail clearance {rail_clearance:.2f} cm; open gap {open_gap:.2f} cm")
    print(
        f"Pouch drops {fall:.2f} cm; clearance above cloth {floor_clearance:.2f} cm and at box side {wall_clearance:.2f} cm"
    )
    table = material("Matte slate blue table", (0.06, 0.19, 0.29), (8, 5, 7), 0.021)
    box("Table", (0, 0, -0.5), (140, 140, 1), table, 0.08)
    light((-16, -18, 28), (0, 0, 7), 5200, 21)
    light((22, 10, 24), (0, 0, 7), 3800, 19)
