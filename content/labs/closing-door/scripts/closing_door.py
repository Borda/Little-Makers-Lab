"""Build the box model of a house front with a sliding door closed by a pouch of coins.

Purpose: Model a card door in folded card rails, the plan with its doorway, a
    roof and a hanging pouch so an illustrator can show the complete mechanism.
Scope: Dimensions are in centimetres. The house front lies flat on the lid. A
    fixed marker pen redirects the cord. Fit checks cover the start and closed
    positions, the room under the rails and the ideal cord path. Friction and
    the number of coins require a physical trial.
Usage: Run make model closing-door or make lab closing-door at the repository root.
Outputs: Add the box, house front, door and cord to the shared Blender scene and
    report the travel, side clearance, cover and remaining drop above the table.
Failure: Raise ValueError if the door misses the doorway, a rail or stop is out
    of place, the load does not fit, or the pouch meets the box or table too soon.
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
    left, right, front, back = outline
    west, east, south, north = hole
    for x1, x2, y1, y2 in (
        (left, west, front, back),
        (east, right, front, back),
        (west, east, front, south),
        (west, east, north, back),
    ):
        box(name, ((x1 + x2) / 2, (y1 + y2) / 2, z), (x2 - x1, y2 - y1, thickness), finish, 0)


def _rod(name, center, length, diameter, finish):
    """Lay one round rod across the box."""
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=48, radius=diameter / 2, depth=length, location=center, rotation=(pi / 2, 0, 0)
    )
    rod = bpy.context.object
    rod.name = name
    rod.data.materials.append(finish)
    for face in rod.data.polygons:
        face.use_smooth = len(face.vertices) == 4


def _cord(start, y, guide, radius, angle, pouch_top, finish):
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
        vertex.co = (x, y, z, 1)
    line = bpy.data.objects.new(curve.name, curve)
    bpy.context.collection.objects.link(line)
    line.data.materials.append(finish)


def _rails(d, left, front, base, finish):
    """Fold two card strips so that their upper halves reach over the edges of the door.

    Return the free height between both halves.
    """
    length, width, thick = d["rail"]
    half, gap = width / 2, 0.16
    for side, edge in ((1, front), (-1, front + d["plan"][1])):
        x, y = left + length / 2, edge + side * half / 2
        box("Turquoise card rail", (x, y, base + thick / 2), (length, half, thick), finish, 0)
        box("Turquoise card rail lip", (x, y, base + 1.5 * thick + gap), (length, half, thick), finish, 0)
        fold = (x, edge + side * thick / 2, base + thick + gap / 2)
        box("Turquoise card rail fold", fold, (length, thick, gap + 2 * thick), finish, 0)
    return gap


def _front(d, back, height, roof_finish, pencil, glass):
    """Glue the folded roof to the lid and draw three windows below it."""
    span, rise, glued, slant = d["roof"]
    low, top, thick = back - glued, back - glued + rise, 0.06
    outline = [(-span / 2, low), (span / 2, low), (span / 2 - slant, top), (slant - span / 2, top)]
    corners = [(x, y, z) for z in (height, height + thick) for x, y in outline]
    faces = [(3, 2, 1, 0), (4, 5, 6, 7), *((i, (i + 1) % 4, (i + 1) % 4 + 4, i + 4) for i in range(4))]
    mesh = bpy.data.meshes.new("Red card roof")
    mesh.from_pydata(corners, [], faces)
    roof = bpy.data.objects.new(mesh.name, mesh)
    bpy.context.collection.objects.link(roof)
    roof.data.materials.append(roof_finish)
    y = low - 1.95
    for x in (-8, -1, 6):
        box("Window", (x, y, height + 0.004), (3, 2.9, 0.008), glass, 0)
        for shift in (-1.5, 0, 1.5):
            box("Pencil line", (x + shift, y, height + 0.01), (0.09, 2.99, 0.01), pencil, 0)
            box("Pencil line", (x, y + shift * 0.967, height + 0.01), (3.09, 0.09, 0.01), pencil, 0)
    return low, y - 1.45


def _pouch(d, x, y, top, finish, tape):
    """Fold the paper pouch open at the top behind the taped end of the cord."""
    depth, width, height = d["pouch"]
    wall = 0.05
    for side in (-1, 1):
        box("Paper pouch", (x + side * depth / 2, y, top - height / 2), (wall, width, height), finish, 0.01)
        box(
            "Pouch side tape",
            (x, y + side * width / 2, top - height / 2 - 0.2),
            (depth, 0.06, height - 0.6),
            tape,
            0.01,
        )
    box("Pouch fold", (x, y, top - height), (depth + wall, width, wall), finish, 0.01)


def assemble() -> None:
    """Assemble the house at the start line and verify both positions and cord travel."""
    d = dimensions()
    width, length, height = d["box"]
    board = d["card"]
    hx, _, hz = d["door"]
    guide_x, radius, guide_length = d["marker"]
    guide_z = height + radius
    paper = 0.02
    base = height + paper
    plan_x, plan_y = d["plan"]
    left, front = d["plan_offset"] - width / 2, -length / 2
    middle = front + plan_y / 2
    hole_x, hole_y = d["doorway"]
    west = left + d["doorway_start"]
    hole = (west, west + hole_x, middle - hole_y / 2, middle + hole_y / 2)
    open_x = left + d["start_line"] + hx / 2
    closed_x = left + d["stop_line"] - hx / 2
    floor = base + d["rail"][2]
    kraft = material("Reclaimed kraft board", (0.50, 0.32, 0.17), (8, 13, 18), 0.021)
    white = material("White paper", (0.86, 0.87, 0.85), (12, 12, 12), 0.006)
    glass = material("Pale blue paper", (0.55, 0.74, 0.86), (12, 12, 12), 0.006)
    teal = material("Turquoise card", (0.05, 0.50, 0.47), (10, 10, 10), 0.008)
    red = material("Red card roof", (0.66, 0.10, 0.065), (12, 12, 12), 0.01)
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
    _sheet("Lid", (-width / 2, width / 2, front, -front), hole, height - board / 2, board, kraft)
    _sheet("Paper plan", (left, left + plan_x, front, front + plan_y), hole, height + paper / 2, paper, white)
    box("Start line", (left + d["start_line"], middle, base + 0.003), (0.08, plan_y - 2.6, 0.006), dark, 0)
    rail_gap = _rails(d, left, front, base, teal)
    eaves, sill = _front(d, length / 2, height, red, dark, glass)
    stop_x, stop_y = d["stop"]
    inner = plan_y / 2 - d["rail"][1] / 2
    for side in (-1, 1):
        place = (left + d["stop_line"] + stop_x / 2, middle + side * (inner - stop_y / 2), base + board / 2)
        box("Card stop", place, (stop_x, stop_y, board), kraft, 0.01)
    hatch = box("Sliding door", (open_x, middle, floor + hz / 2), d["door"], orange, 0.01)
    coin_size, coin_height = d["coin"]
    for side in (-1, 1):
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=64,
            radius=coin_size / 2,
            depth=coin_height,
            location=(open_x - hx / 2 + 1.2, middle + side * 1.12, floor + hz + coin_height / 2),
        )
        bpy.context.object.name = "Coin on the door"
        bpy.context.object.data.materials.append(brass)
    guide_y = front + 0.5 + guide_length / 2
    _rod("Fixed round marker guide", (guide_x, guide_y, guide_z), guide_length, 2 * radius, marker)
    for side in (-1, 1):
        y = guide_y + side * (guide_length / 2 - 1.1)
        _rod("Tape around marker end", (guide_x, y, guide_z), 1.2, 2 * radius + 0.05, tape)
        box("Tape on lid", (guide_x - radius - 0.75, y, height + 0.02), (1.7, 1.2, 0.04), tape, 0.01)

    # Check that the closed door covers the doorway and runs freely under both rails.
    bpy.context.view_layer.update()
    w, door_width, thickness = hatch.dimensions
    clearance = (plan_y - door_width) / 2
    overlap = d["rail"][1] / 2 - clearance
    open_gap = hole[0] - (open_x + w / 2)
    cover = min(closed_x + w / 2 - hole[1], hole[0] - (closed_x - w / 2), (door_width - hole_y) / 2 - clearance)
    if open_gap <= 0 or clearance <= 0 or cover <= 0:
        raise ValueError("The doorway must be clear at the start and covered at the stops")
    if overlap <= clearance or rail_gap < 2 * thickness or board <= d["rail"][2] + thickness:
        raise ValueError("The rails must hold the door loosely and the stops must be thicker than the door")
    if inner - stop_y < 0.5 or hole[2] - front < d["rail"][1] / 2 or sill <= front + plan_y:
        raise ValueError("Keep the cord path, the doorway and the wall below the windows clear")
    if guide_y + guide_length / 2 > eaves:
        raise ValueError("The roof must not lie on the marker")
    if 2 * coin_size > hx or coin_size + clearance > door_width / 2 - overlap or d["coins"] != [0, 2, 4]:
        raise ValueError("Two pairs of coins must fit on the door, clear of the rails")

    # The free cord runs from the edge of the door over the marker to the top of the pouch.
    anchor_z = floor + thickness
    cord_length, taped = d["cord"]
    angle, open_span = _span(open_x + w / 2, anchor_z, guide_x, guide_z, radius)
    _, closed_span = _span(closed_x + w / 2, anchor_z, guide_x, guide_z, radius)
    fall = open_span - closed_span
    pouch_top = guide_z - (cord_length - d["knot"] - 2 * taped - open_span)
    pouch_x = guide_x + radius + d["pouch"][0] / 2
    drop_left = pouch_top - fall - d["pouch"][2]
    if drop_left <= 0 or guide_x + radius <= width / 2 or pouch_top >= guide_z - radius:
        raise ValueError("Leave room for the pouch to fall freely throughout each trial")
    _pouch(d, pouch_x, middle, pouch_top, blue, tape)
    _cord((open_x + w / 2, anchor_z), middle, (guide_x, guide_z), radius, angle, pouch_top - taped, dark)
    box("Tape on cord", (open_x + w / 2 - taped / 2, middle, anchor_z + 0.03), (taped, 1.5, 0.05), tape, 0.01)
    print(f"Door slides {closed_x - open_x:.2f} cm; side clearance {clearance:.2f} cm; open gap {open_gap:.2f} cm")
    print(f"Rails reach {overlap:.2f} cm over the door with {rail_gap - thickness:.2f} cm of free height")
    print(f"Closed door covers at least {cover:.2f} cm around the doorway")
    print(f"Pouch starts at {pouch_top:.2f} cm, drops {fall:.2f} cm and stops {drop_left:.2f} cm above the table")
    table = material("Pale blue table", (0.42, 0.56, 0.64), (8, 5, 7), 0.021)
    box("Table", (0, 0, -0.5), (140, 140, 1), table, 0.08)
    light((-16, -18, 28), (0, 0, 7), 5200, 21)
    light((22, 10, 24), (0, 0, 7), 3800, 19)
