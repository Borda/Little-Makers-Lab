"""Build the shoebox crane with its load box and measure the string paths for a fixed rise.

Purpose: Give the illustrator the reference assembly and confirm the two lengths a child will compare.
Scope: Read centimetres and grams from the studio geometry. Check the fit of the drilled cardboard, the pencil and
    the empty spool, the room around the arm and the balance of the tower. Compare taut vertical string paths with
    an ideal centred spool. Grip, friction and the strength of the card are not modelled.
Usage: Run make model movable-pulley or make lab movable-pulley from the repository root.
Outputs: Add the crane, the raised load box, worktop and lights to the scene used for the lab and chapter.
Failure: Raise ValueError when a part does not fit, the string is too short or the loaded tower would tip.
Used by: tools/studio.py during preparation of the block and tackle lab.
"""

from math import cos, isclose, pi, sin

import bpy
from studio import box, dimensions, light, material


def _axle_wall(x, d, z, kraft):
    """Shape a rectangle with a through-hole around the pencil."""
    height = d["box_height"]
    half_width = d["box_size"] / 2
    radius = d["hole_diameter"] / 2
    count = 64
    corners = []
    for side in (-1, 1):
        for rim in (False, True):
            for i in range(count):
                y_dir, z_dir = cos(2 * pi * i / count), sin(2 * pi * i / count)
                z_edge = height - z if z_dir > 0 else z - d["board"]
                edge = min(half_width / max(abs(y_dir), 1e-8), z_edge / max(abs(z_dir), 1e-8))
                r = edge if rim else radius
                corners.append((x + side * d["board"] / 2, r * y_dir, z + r * z_dir))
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
    mesh = bpy.data.meshes.new("Side wall")
    mesh.from_pydata(corners, [], faces)
    wall = bpy.data.objects.new("Drilled cardboard", mesh)
    bpy.context.collection.objects.link(wall)
    wall.data.materials.append(kraft)


def _spool(d, z, finish):
    """Revolve the curved cord seat, rims and continuous axle bore."""
    half = d["spool_width"] / 2
    flange, bore, hub, rim = d["flange"], d["spool_bore"], d["spool_hub"], d["spool_radius"]
    profile = [
        (-half, bore),
        (-half, rim),
        (-half + flange, rim),
        (-half + flange, hub),
        (half - flange, hub),
        (half - flange, rim),
        (half, rim),
        (half, bore),
    ]
    n = 64
    vertices = [
        (x, radius * cos(2 * pi * i / n), z + radius * sin(2 * pi * i / n)) for x, radius in profile for i in range(n)
    ]
    faces = []
    for ring in range(len(profile)):
        start = ring * n
        next_start = (ring + 1) % len(profile) * n
        for i in range(n):
            j = (i + 1) % n
            faces.append((start + i, start + j, next_start + j, next_start + i))
    mesh = bpy.data.meshes.new("Hollow spool")
    mesh.from_pydata(vertices, [], faces)
    spool = bpy.data.objects.new("Wooden spool", mesh)
    bpy.context.collection.objects.link(spool)
    spool.data.materials.append(finish)
    bevel = spool.modifiers.new("Soft rim", "BEVEL")
    bevel.width = 0.045
    bevel.segments = 4


def _check_fit(d, axle_z):
    """Check that the pencil and the spool turn and the string stays between the rims."""
    cord_radius = d["string_diameter"] / 2
    axle_radius = d["axle_diameter"] / 2
    wheel_clearance = (d["box_size"] - d["spool_width"]) / 2 - d["board"]
    hole_clearance = d["hole_diameter"] / 2 - axle_radius
    bore_clearance = d["spool_bore"] - axle_radius
    if min(wheel_clearance, hole_clearance, bore_clearance) <= 0 or d["axle_length"] <= d["box_size"]:
        raise ValueError("The axle must span both walls and the spool must spin freely")
    radius = d["spool_hub"] + cord_radius
    if (
        d["spool_radius"] + cord_radius >= min(axle_z - d["board"], d["box_size"] / 2 - d["board"])
        or radius + cord_radius >= d["spool_radius"]
        or d["axle_inset"] <= d["hole_diameter"] / 2
        or d["spool_width"] - 2 * d["flange"] <= 2 * cord_radius
    ):
        raise ValueError("The cord needs space inside the box and between the spool flanges")
    print(
        f"Radial clearances: card {hole_clearance:.3f} cm, bore {bore_clearance:.2f} cm, "
        f"axial spool clearance {wheel_clearance:.2f} cm per side"
    )
    return radius


def _check_pulls(d, axle_z, radius):
    """Compare the travel of the hand in both setups while the arm holds the fixed end."""
    grip, arm = d["grip_height"], d["tower"][2] + d["board"]
    wrap = pi * radius
    start_direct = grip - axle_z - radius
    start_pulley = arm - axle_z + wrap + grip - axle_z
    spare = d["string"] - start_pulley
    if spare < 8:
        raise ValueError(f"Only {spare:.1f} cm of string is left for the clip and the hand")
    for up in (0, d["rise"] / 2, d["rise"]):
        z = axle_z + up
        direct_grip = z + radius + start_direct
        moving_grip = z + start_pulley - (arm - z) - wrap
        if not (isclose(direct_grip - grip, up, abs_tol=1e-8) and isclose(moving_grip - grip, 2 * up, abs_tol=1e-8)):
            raise ValueError("Unexpected grip travel")
        print(f"Box rise {up:g} cm, tied pull {direct_grip - grip:.2f} cm, pulley pull {moving_grip - grip:.2f} cm")
    room = d["tower"][2] - (grip + 2 * d["highest_rise"])
    if room < 3:
        raise ValueError(f"The hand comes within {room:.1f} cm of the arm")
    print(f"String spare {spare:.2f} cm, hand stays {room:.2f} cm below the arm at the highest lift")


def _check_tower(d, radius):
    """Check the room beside the tower and the balance with a full load box on the arm."""
    lever = d["overhang"] - d["slit"]
    side = lever + radius
    gap = side - d["box_size"] / 2
    free = 2 * radius - d["slit"]
    if gap < 0.5 or free < 0.5:
        raise ValueError(f"Too little room: box to tower {gap:.2f} cm, arm to moving string {free:.2f} cm")
    # The arm carries half of the load. The hand carries the other half.
    turning = d["load_mass"] / 2 * lever
    half = d["tower"][1] / 2
    with_bottle = (d["bottle_mass"] + d["tower_mass"]) * half
    empty = d["tower_mass"] * half
    if with_bottle < 3 * turning:
        raise ValueError("The loaded crane needs more ballast")
    print(
        f"Box {gap:.2f} cm from the tower, arm {free:.2f} cm from the moving string. "
        f"Balance about the edge below the arm: load {turning:.0f} g cm, tower with bottle {with_bottle:.0f} g cm, "
        f"without bottle {empty:.0f} g cm"
    )
    return side


def _cord(name, points, radius, finish):
    """Run a round string or wire through the points."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 4
    curve.use_fill_caps = True
    spline = curve.splines.new("POLY")
    spline.points.add(len(points) - 1)
    for point, position in zip(spline.points, points):
        point.co = (*position, 1)
    cord = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(cord)
    curve.materials.append(finish)


def _load_box(d, axle_z, kraft):
    """Fit the pencil and the spool into the open box standing on the table."""
    size, height, board = d["box_size"], d["box_height"], d["board"]
    wood = material("Pale beech", (0.87, 0.71, 0.40), (1, 18, 18), 0.018)
    lacquer = material("Jade lacquer", (0.015, 0.34, 0.28), (14, 14, 14), 0.003, 0.33)
    box("Box bottom", (0, 0, board / 2), (size, size, board), kraft, 0.035)
    for side in (-1, 1):
        offset = side * (size - board) / 2
        box("Card wall", (0, offset, (height + board) / 2), (size - 2 * board, board, height - board), kraft, 0.035)
        _axle_wall(offset, d, axle_z, kraft)
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=48,
        radius=d["axle_diameter"] / 2,
        depth=d["axle_length"],
        location=(0, 0, axle_z),
        rotation=(0, pi / 2, 0),
    )
    bpy.context.object.name = "Blunt pencil"
    bpy.context.object.data.materials.append(lacquer)
    _spool(d, axle_z, wood)


def _tower(d, near):
    """Stand the shoebox on a short wall with its opening away from the child and the bottle inside."""
    depth, width, high = d["tower"]
    board = d["board"]
    front = d["arm_width"] / 2
    middle = near + width / 2
    kraft = material("Pale cardboard", (0.80, 0.60, 0.36), (8, 18, 30), 0.017)
    box("Tower front", (front - board / 2, middle, high / 2), (board, width, high), kraft, 0.04)
    for y in (near + board / 2, near + width - board / 2):
        box("Tower side", (front - depth / 2, y, high / 2), (depth, board, high), kraft, 0.04)
    for z in (board / 2, high - board / 2):
        box("Tower end", (front - depth / 2, middle, z), (depth, width, board), kraft, 0.04)
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=48,
        radius=d["bottle_diameter"] / 2,
        depth=d["bottle_height"],
        location=(front - depth / 2, middle, board + d["bottle_height"] / 2),
    )
    bpy.context.object.name = "Full bottle"
    bpy.context.object.data.materials.append(material("Bottle plastic", (0.3, 0.6, 0.75), (8, 8, 8), 0.003))
    ink = material("Pencil ink", (0.05, 0.09, 0.14), (8, 8, 8), 0.001)
    pane = material("Sky paper", (0.35, 0.66, 0.80), (8, 8, 8), 0.002)
    window = (front + 0.02, middle + 2.5, high - 7)
    box("Window frame", window, (0.03, 7.4, 6.4), ink, 0.01)
    for y in (-1.8, 1.8):
        box("Window pane", (window[0] + 0.02, window[1] + y, window[2]), (0.03, 3.2, 5.8), pane, 0.01)
    white = material("White ruler plastic", (0.88, 0.90, 0.88), (8, 8, 8), 0.002)
    tape = material("Yellow tape", (0.98, 0.62, 0.06), (8, 8, 8), 0.004)
    box("Ruler", (front + 0.12, near + 1.4, 15), (0.2, 2.6, 30), white, 0.04)
    for mark in range(1, 30):
        long = 1.3 if mark % 5 == 0 else 0.7
        box("Ruler tick", (front + 0.23, near + 0.15 + long / 2, mark), (0.02, long, 0.09), ink, 0.005)
    box("Floor strip", (front + 0.25, near + 0.6, d["rise"]), (0.04, 3.4, 0.7), tape, 0.01)
    for z in (1.6, 27.5):
        box("Ruler tape", (front + 0.25, near + 1.4, z), (0.04, 5, 1.2), tape, 0.01)


def _arm(d, near, kraft):
    """Lay the rim of the lid along the top with its slit over the load box."""
    board, wide, long = d["board"], d["arm_width"], d["arm_length"]
    base = d["tower"][2] + board / 2
    tip = near - d["overhang"]
    slit = d["slit_width"]
    box("Arm base", (0, tip + (d["slit"] + long) / 2, base), (wide, long - d["slit"], board), kraft, 0.03)
    half = (wide - slit) / 2
    for side in (-1, 1):
        centre = (side * (slit + half) / 2, tip + d["slit"] / 2, base)
        box("Arm tip", centre, (half, d["slit"], board), kraft, 0.03)
    back = -wide / 2 + board / 2
    top = base + board / 2
    box("Arm rim", (back, tip + long / 2, top + d["arm_rim"] / 2), (board, long, d["arm_rim"]), kraft, 0.03)
    ink = material("Pencil ink", (0.05, 0.09, 0.14), (8, 8, 8), 0.001)
    bays = 10
    pitch = (long - 1) / bays
    points = [
        (back + board / 2 + 0.02, tip + 0.5 + i * pitch, top + (0.3 if i % 2 else d["arm_rim"] - 0.3))
        for i in range(bays + 1)
    ]
    _cord("Drawn braces", points, 0.07, ink)
    tape = material("Yellow tape", (0.98, 0.62, 0.06), (8, 8, 8), 0.004)
    for y in (near + 2, near + d["tower"][1] - 2):
        box("Arm tape", (0.2, y, top + 0.02), (wide - 0.4, 2, 0.04), tape, 0.01)
        box("Arm tape", (wide / 2 + 0.03, y, top - 1.3), (0.04, 2, 2.6), tape, 0.01)
    return top


def assemble() -> None:
    """Show the crane with the load box raised a little on two strands."""
    d = dimensions()
    axle_z = d["box_height"] - d["axle_inset"]
    radius = _check_fit(d, axle_z)
    _check_pulls(d, axle_z, radius)
    side = _check_tower(d, radius)
    kraft = material("Warm cardboard", (0.66, 0.41, 0.20), (8, 18, 30), 0.017)
    _load_box(d, axle_z, kraft)
    up = d["shown_rise"]
    for part in list(bpy.context.scene.objects):
        if part.type == "MESH":
            part.location.z += up
    _tower(d, side)
    top = _arm(d, side, kraft)
    coral = material("Coral cotton", (0.75, 0.055, 0.028), (30, 30, 24), 0.007)
    z = axle_z + up
    arc = [(0, radius * cos(pi * i / 64), z - radius * sin(pi * i / 64)) for i in range(65)]
    # The hand is left out, so the pulled strand runs on out of the picture.
    _cord("Lifting string", [(0, radius, top + 0.1), *arc, (0, -radius, 60)], d["string_diameter"] / 2, coral)
    steel = material("Steel paper clip", (0.5, 0.54, 0.58), (10, 10, 10), 0.004)
    clip = [(-1.4, 0.35), (1.2, 0.35), (1.5, 0), (1.2, -0.35), (-1.1, -0.35), (-1.35, -0.1), (-1.1, 0.15), (0.8, 0.15)]
    _cord("Paper clip", [(x, radius + y, top + 0.12) for x, y in clip], 0.06, steel)
    surface = material("Blue tabletop", (0.28, 0.52, 0.69), (8, 8, 8), 0.007)
    box("Table", (0, 0, -1), (240, 240, 2), surface, 0.2)
    light((34, -24, 48), (0, 8, 14), 21000, 20)
    light((26, 40, 40), (0, 8, 14), 9000, 26)
