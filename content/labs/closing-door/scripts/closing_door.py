"""Build the box model of a sliding door closed by a pouch of coins.

Purpose: Model a card door, the paper plan with its opening, straw guides and a
    hanging pouch so an illustrator can show the complete mechanism.
Scope: Dimensions are in centimetres. A fixed marker pen redirects the cord.
    Fit checks cover the start and closed positions and the ideal cord path.
    Friction and the number of coins require a physical trial.
Usage: Run make model closing-door or make lab closing-door at the repository root.
Outputs: Add the box, door and cord assembly to the shared Blender scene and
    report the travel, side clearance, cover and remaining drop above the table.
Failure: Raise ValueError if the door misses the opening, the guides obstruct
    travel, the load does not fit, or the pouch meets the box or table too soon.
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


def _sheet(name, outline, hole, z, thickness, finish):
    """Build a flat sheet from four strips that meet at the corners of the opening."""
    left, right, width = outline
    hole_width, hole_length = hole
    end_length = (width - hole_length) / 2
    for start, end in ((left, -hole_width / 2), (hole_width / 2, right)):
        box(name, ((start + end) / 2, 0, z), (end - start, width, thickness), finish, 0)
    for side in (-1, 1):
        box(name, (0, side * (hole_length + end_length) / 2, z), (hole_width, end_length, thickness), finish, 0)


def _straw(name, center, length, diameter, finish, *, across=False):
    """Lay one straw along the box, or across it for a stop."""
    turn = (pi / 2, 0, 0) if across else (0, pi / 2, 0)
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=diameter / 2, depth=length, location=center, rotation=turn)
    straw = bpy.context.object
    straw.name = name
    straw.data.materials.append(finish)
    for face in straw.data.polygons:
        face.use_smooth = len(face.vertices) == 4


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


def _guides(d, base, finish, tape):
    """Tape two long straws along the plan and two short ones as stops."""
    width = d["box"][0]
    length, diameter = d["straw"]
    stop_length = d["stop"][0]
    z = base + diameter / 2
    rail_y = d["plan"][1] / 2 - diameter / 2
    stop_x = d["stop_line"] - width / 2 + diameter / 2
    for side in (-1, 1):
        _straw("Turquoise paper straw", (length / 2 - width / 2, side * rail_y, z), length, diameter, finish)
        _straw("Straw stop", (stop_x, side * d["stop_offset"], z), stop_length, diameter, finish, across=True)
        for x in (-8.2, 0.8):
            box("Tape beside straw", (x, side * (rail_y + 0.5), base + 0.12), (2.6, 0.9, 0.24), tape, 0.02)


def _pouch(d, x, top, finish, tape):
    """Fold the paper pouch open at the top behind the taped end of the cord."""
    depth, width, height = d["pouch"]
    wall = 0.05
    for side in (-1, 1):
        box("Paper pouch", (x + side * depth / 2, 0, top - height / 2), (wall, width, height), finish, 0.01)
        box("Pouch side tape", (x, side * width / 2, top - height / 2 - 0.2), (depth, 0.06, height - 0.6), tape, 0.01)
    box("Pouch fold", (x, 0, top - height), (depth + wall, width, wall), finish, 0.01)


def assemble() -> None:
    """Assemble the door at the start line and verify both positions and cord travel."""
    d = dimensions()
    width, length, height = d["box"]
    board = d["card"]
    hx, hy, hz = d["hatch"]
    hole_x, hole_y = d["window"]
    guide_x, radius, guide_length = d["marker"]
    guide_z = height + radius
    paper = 0.02
    base = height + paper
    open_x = d["start_line"] + hx / 2 - width / 2
    closed_x = d["stop_line"] - hx / 2 - width / 2
    kraft = material("Reclaimed kraft board", (0.50, 0.32, 0.17), (8, 13, 18), 0.021)
    white = material("White paper", (0.86, 0.87, 0.85), (12, 12, 12), 0.006)
    straw = material("Turquoise paper straw", (0.05, 0.50, 0.47), (10, 10, 10), 0.008)
    orange = material("Orange card door", (0.88, 0.28, 0.085), (15, 18, 19), 0.017)
    blue = material("Blue paper pouch", (0.30, 0.55, 0.82), (15, 15, 18), 0.008)
    dark = material("Dark cotton cord", (0.025, 0.036, 0.057), (34, 34, 31), 0.009)
    marker = material("Green marker pen", (0.04, 0.40, 0.29), (10, 10, 10), 0.008, 0.38)
    tape = material("Masking tape", (0.92, 0.68, 0.22), (15, 15, 21), 0.012)
    brass = material("Brass coin", (0.80, 0.55, 0.18), (10, 10, 10), 0.006, 0.3)
    box("Box floor", (0, 0, board / 2), (width, length, board), kraft, 0.06)
    for side in (-1, 1):
        box("Box ends", (side * (width - board) / 2, 0, height / 2), (board, length, height), kraft, 0.045)
        box("Box walls", (0, side * (length - board) / 2, height / 2), (width - 2 * board, board, height), kraft, 0.045)
    _sheet("Lid", (-width / 2, width / 2, length), d["window"], height - board / 2, board, kraft)
    plan_x, plan_y = d["plan"]
    _sheet("Paper plan", (-width / 2, plan_x - width / 2, plan_y), d["window"], height + paper / 2, paper, white)
    box("Start line", (d["start_line"] - width / 2, 0, base + 0.003), (0.08, 6.4, 0.006), dark, 0)
    _guides(d, base, straw, tape)
    hatch = box("Sliding door", (open_x, 0, base + hz / 2), d["hatch"], orange, 0.01)
    coin_size, coin_height = d["coin"]
    for side in (-1, 1):
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=64,
            radius=coin_size / 2,
            depth=coin_height,
            location=(open_x - hx / 2 + 1.4, side * 1.4, base + hz + coin_height / 2),
        )
        bpy.context.object.name = "Coin on the door"
        bpy.context.object.data.materials.append(brass)
    _straw("Fixed round marker guide", (guide_x, 0, guide_z), guide_length, 2 * radius, marker, across=True)
    for side in (-1, 1):
        y = side * (guide_length / 2 - 1.1)
        _straw("Tape around marker end", (guide_x, y, guide_z), 1.2, 2 * radius + 0.05, tape, across=True)
        box("Tape on lid", (guide_x - radius - 0.75, y, height + 0.02), (1.7, 1.2, 0.04), tape, 0.01)

    # Check that the closed door covers the opening and leaves a straight travel path.
    bpy.context.view_layer.update()
    w, door_width, thickness_hatch = hatch.dimensions
    diameter = d["straw"][1]
    clearance = plan_y / 2 - diameter - door_width / 2
    open_gap = -hole_x / 2 - (open_x + w / 2)
    cover = min(closed_x + w / 2 - hole_x / 2, -hole_x / 2 - (closed_x - w / 2), (hy - hole_y) / 2 - clearance)
    if open_gap <= 0 or clearance <= 0 or cover <= 0:
        raise ValueError("The opening must be clear at the start and covered at the stops")
    if d["stop_offset"] - d["stop"][0] / 2 <= 0.3 or d["stop_offset"] + d["stop"][0] / 2 > hy / 2:
        raise ValueError("The stops must meet the door and keep the cord path clear")
    if 3 * coin_size > hx or 2 * coin_size > hy or d["coins"] != [0, 2, 4]:
        raise ValueError("Three pairs of coins must fit on the door")

    # The free cord runs from the edge of the door over the marker to the top of the pouch.
    anchor_z = base + thickness_hatch
    cord_length, taped = d["cord"]
    angle, open_span = _span(open_x + w / 2, anchor_z, guide_x, guide_z, radius)
    _, closed_span = _span(closed_x + w / 2, anchor_z, guide_x, guide_z, radius)
    fall = open_span - closed_span
    pouch_top = guide_z - (cord_length - 2 * taped - open_span)
    pouch_x = guide_x + radius + d["pouch"][0] / 2
    drop_left = pouch_top - fall - d["pouch"][2]
    if drop_left <= 0 or guide_x + radius <= width / 2 or pouch_top >= guide_z - radius:
        raise ValueError("Leave room for the pouch to fall freely throughout each trial")
    _pouch(d, pouch_x, pouch_top, blue, tape)
    _cord((open_x + w / 2, anchor_z), (guide_x, guide_z), radius, angle, pouch_top - taped, dark)
    box("Tape on cord", (open_x + w / 2 - taped / 2, 0, anchor_z + 0.03), (taped, 1.5, 0.05), tape, 0.01)
    print(f"Door slides {closed_x - open_x:.2f} cm; side clearance {clearance:.2f} cm; open gap {open_gap:.2f} cm")
    print(f"Closed door covers at least {cover:.2f} cm around the opening")
    print(f"Pouch starts at {pouch_top:.2f} cm, drops {fall:.2f} cm and stops {drop_left:.2f} cm above the table")
    table = material("Pale blue table", (0.42, 0.56, 0.64), (8, 5, 7), 0.021)
    box("Table", (0, 0, -0.5), (140, 140, 1), table, 0.08)
    light((-16, -18, 28), (0, 0, 7), 5200, 21)
    light((22, 10, 24), (0, 0, 7), 3800, 19)
