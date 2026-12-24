"""Assemble a cardboard track and verify both positions of its hinged switch.

Purpose: Give the illustrator a centimetre-scale view of how one movable flap splits a marble track into two paths.
Scope: Read dimensions from out/geometry.json. Position both folded rails, the divider, the switch, the supports,
    receiving tubs and one waiting marble in the shared Blender studio. Check static fit in both switch positions.
Usage: Run make model marble-diverter or make render marble-diverter at the repository root.
Outputs: Leave the first switch position in the saved studio scene and print the measurements used for the lab stamp.
Failure: Raise an error before publishing the scene when a piece no longer fits or a branch cannot be selected.
Used by: The standalone lab build and chapter artwork workflow for the Automation and logic chapter.
"""

from math import asin, atan, isclose, pi

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _bounds(obj, frame=None):
    """Measure the evaluated mesh corners in the chosen measurement frame."""
    graph = bpy.context.evaluated_depsgraph_get()
    evaluated = obj.evaluated_get(graph)
    matrix = evaluated.matrix_world
    if frame is not None:
        matrix = frame.matrix_world.inverted() @ matrix
    corners = [matrix @ Vector(corner) for corner in evaluated.bound_box]
    return [(min(axis), max(axis)) for axis in zip(*corners)]


def _check(label, measured, expected):
    """Reject incorrect fits while allowing Blender's mesh precision."""
    if not isclose(measured, expected, abs_tol=0.00005):
        raise ValueError(f"{label}: measured {measured:.4f} cm, expected {expected:.4f} cm")


def _receivers(d, colours):
    """Build two touching tapered tubs with open rectangular mouths."""
    wall = d["cup_wall"]
    half_x = d["cup_width"] / 2
    half_y = d["cup_depth"] / 2
    height = d["cup_height"]
    profiles = [
        (half_x - 0.6, half_y - 0.6, 0),
        (half_x + wall, half_y + wall, height),
        (half_x, half_y, height),
        (half_x - 0.6 - wall, half_y - 0.6 - wall, wall),
    ]
    vertices = [(i * x, j * y, z) for x, y, z in profiles for i, j in [(-1, -1), (1, -1), (1, 1), (-1, 1)]]
    faces = [(3, 2, 1, 0), (12, 13, 14, 15)]
    for ring in range(0, 12, 4):
        for corner in range(4):
            current = ring + corner
            next_corner = ring + (corner + 1) % 4
            faces.append((current, next_corner, next_corner + 4, current + 4))
    mesh = bpy.data.meshes.new("Tub with an open mouth")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    receivers = []
    for side, label, colour in zip((-1, 1), "AB", colours):
        tub = bpy.data.objects.new(f"Tub {label}", mesh.copy())
        bpy.context.collection.objects.link(tub)
        tub.location = (side * (half_x + wall), d["cup_centre_y"], 0)
        tub.data.materials.append(colour)
        rim = tub.modifiers.new("Soft moulded edges", "BEVEL")
        rim.width = wall / 5
        rim.segments = 3
        receivers.append(tub)
    return receivers


def assemble() -> None:
    """Set both switch states against the same ramp and verify their usable exits."""
    d = dimensions()
    cardboard = material("Corrugated cardboard", (0.50, 0.31, 0.16), (36, 36, 10), 0.008)
    golden = material("Golden cardstock", (0.95, 0.56, 0.13), (28, 28, 28), 0.004)
    violet = material("Violet cardstock", (0.40, 0.21, 0.56), (25, 25, 25), 0.004)
    red = material("Coral switch flap", (0.93, 0.19, 0.09), (30, 30, 30), 0.004)
    tape = material("Cream masking tape", (0.96, 0.82, 0.53), (40, 40, 40), 0.003)
    sea = material("Sea green plastic", (0.055, 0.54, 0.48), (9, 9, 9), 0.008, 0.34)
    blue = material("Periwinkle plastic", (0.21, 0.32, 0.75), (9, 9, 9), 0.008, 0.36)
    dark = material("Pencil mark", (0.08, 0.13, 0.17), (28, 28, 28), 0.004)
    glass = material("Blue glass marble", (0.02, 0.27, 0.62), (4, 17, 7), 0.004, 0.19)

    green = material("Green book cloth", (0.16, 0.45, 0.29), (28, 28, 28), 0.004)
    white = material("White marker", (0.93, 0.95, 0.94), (28, 28, 28), 0.004)

    width = d["board"]
    half = width / 2
    thickness = d["board_thickness"]
    gap = d["lane_width"] / 2
    rail_height = d["rail_height"]
    card = d["card_thickness"]
    pivot_y = -half + d["divider_length"] + card
    radius = d["marble_diameter"] / 2
    box_front = d["box_front_y"]
    book_front = d["book_front_y"]
    angle = atan(d["book_height"] / (book_front - box_front))
    exit_height = d["cup_height"] + d["exit_height_above_cups"]

    ramp = bpy.data.objects.new("Ramp plane", None)
    bpy.context.collection.objects.link(ramp)
    ramp.rotation_euler.x = angle
    ramp.location.z = exit_height - (ramp.rotation_euler.to_matrix() @ Vector((0, -half, 0))).z

    def on_ramp(name, centre, size, colour, bevel=0):
        """Place a part relative to the deck surface before inclining it."""
        obj = box(name, centre, size, colour, bevel)
        obj.parent = ramp
        return obj

    on_ramp("Cardboard deck", (0, 0, -thickness / 2), (width, width, thickness), cardboard, 0.045)
    rails = []
    for side in (-1, 1):
        x = side * (gap + card / 2)
        rails.append(on_ramp("Folded side rail", (x, 0, rail_height / 2), (card, width, rail_height), golden))
        on_ramp("Outward fold", (side * (gap + rail_height / 2), 0, card / 2), (rail_height, width, card), golden)
        for y in (-2.5, 6):
            on_ramp("Tape across rail foot", (side * (gap + rail_height), y, card + 0.017), (1.3, 2, 0.034), tape, 0.01)
    divider_length = d["divider_length"]
    divider_y = -half + divider_length / 2
    divider = on_ramp("Fixed divider", (0, divider_y, rail_height / 2), (card, divider_length, rail_height), violet)
    on_ramp("Divider fold", (rail_height / 2, divider_y, card / 2), (rail_height, divider_length, card), violet)
    flap_length = d["flap_length"]
    # The loose end meets each rail. Leave a card's thickness at the hinge so the corners can swing.
    switch_angle = asin((gap - card / 2) / flap_length)
    start_y = half - d["start_from_high_edge"]
    on_ramp("Start mark", (0, start_y + 0.2, 0.004), (1.55, 0.09, 0.008), dark)

    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=radius, location=(0, start_y, radius))
    marble = bpy.context.object
    marble.name = "Glass marble"
    marble.parent = ramp
    marble.data.materials.append(glass)
    for face in marble.data.polygons:
        face.use_smooth = True

    # The plane touches the first uphill edge of each flat support. Nothing props up the exit above the tubs.
    orientation = ramp.rotation_euler.to_matrix()
    normal = orientation @ Vector((0, 0, 1))
    uphill = orientation @ Vector((0, 1, 0))
    board_top = ramp.location.z
    box_top = board_top + (uphill.z * box_front - thickness) / normal.z
    box_depth = d["box_depth"]
    support = box(
        "Shoebox", (0, box_front + box_depth / 2, box_top / 2), (d["box_width"], box_depth, box_top), cardboard, 0
    )
    book_depth = box_front + box_depth - book_front
    book_y = book_front + book_depth / 2
    book_top = box_top + d["book_height"]
    for z in (box_top + 0.06, book_top - 0.06):
        cover = box("Book cover", (0, book_y, z), (19, book_depth, 0.12), green, 0)
    book_thickness = d["book_height"] - 0.24
    box("Book page block", (0, book_y, (box_top + book_top) / 2), (18.7, book_depth - 0.32, book_thickness), tape, 0.04)
    receivers = _receivers(d, (sea, blue))

    bpy.context.view_layer.update()
    left, right = (_bounds(rail, ramp)[0] for rail in rails)
    _check("Space between folded rails", right[0] - left[1], d["lane_width"])
    _check("Marble diameter", _bounds(marble, ramp)[0][1] - _bounds(marble, ramp)[0][0], 2 * radius)
    _check("Marble contact", _bounds(marble, ramp)[2][0], 0)
    for prop in (support, cover):
        _, (front, _), (_, top) = _bounds(prop)
        contact = ramp.matrix_world.inverted() @ Vector((0, front, top))
        _check(f"{prop.name} meets the underside", contact.z, -thickness)
        if abs(contact.y) >= half:
            raise ValueError(f"{prop.name} misses the board")
    divider_x = _bounds(divider, ramp)[0]
    # A full marble can cross the exit plane anywhere between these lateral limits.
    exit_lanes = [(left[1] + radius, divider_x[0] - radius), (divider_x[1] + radius, right[0] - radius)]
    for tub, (lane_min, lane_max) in zip(receivers, exit_lanes):
        (x_min, x_max), (y_min, y_max), (_, rim) = _bounds(tub)
        x_clearance = min(lane_min - x_min, x_max - lane_max) - d["cup_wall"] - radius
        y_exit = (orientation @ Vector((0, -half, 0))).y
        if min(x_clearance, y_exit - y_min - d["cup_wall"] - radius, y_max - y_exit - d["cup_wall"] - radius) < 0:
            raise ValueError(f"{tub.name} does not cover its exit with enough space for the marble")
        if y_max > box_front:
            raise ValueError(f"{tub.name} runs into the support box")
        _check(f"{tub.name} drop", exit_height - rim, d["exit_height_above_cups"])

    if pivot_y + flap_length + radius >= start_y:
        raise ValueError("The flap pointing at the start touches the waiting marble")
    for side in (1, -1):
        direction = Vector((side * (gap - card / 2), 0, 0))
        direction.y = (flap_length**2 - direction.x**2) ** 0.5
        hinge = Vector((0, pivot_y, rail_height / 2))
        flap = on_ramp("Movable flap", hinge + direction / 2, (card, flap_length, rail_height), red)
        flap.rotation_euler.z = -side * switch_angle
        bpy.context.view_layer.update()
        flap_x, flap_y, _ = _bounds(flap, ramp)
        closure = right[0] - flap_x[1] if side > 0 else flap_x[0] - left[1]
        if not 0 <= closure <= card or flap_y[0] <= _bounds(divider, ramp)[1][1]:
            raise ValueError("Flap fails to reach a rail or overlaps the fixed divider")
        open_width = flap_x[0] - left[1] if side > 0 else right[0] - flap_x[1]
        if open_width < 2 * radius or flap_y[1] + radius >= start_y:
            raise ValueError("The marble cannot clear the switch from the start mark")
        print(
            f"Switch reaches {'right' if side > 0 else 'left'} rail within {closure:.3f} cm; open side {open_width:.2f} cm"
        )
        if side > 0:
            bpy.data.objects.remove(flap, do_unlink=True)
    on_ramp("Tape hinge", (0, pivot_y - card / 2, rail_height - 0.16), (card + 0.14, 0.66, 0.29), tape, 0.015)
    print(f"Marble fits both {exit_lanes[0][1] - exit_lanes[0][0]:.2f} cm exit centre ranges; tub rims 1 cm below deck")

    # Letters lean with the tapered front walls.
    taper = 0.6 / d["cup_height"]
    front_y = d["cup_centre_y"] - d["cup_depth"] / 2 + 0.6 - taper * 3.6 - d["cup_wall"]
    for side, letter in zip((-1, 1), "AB"):
        bpy.ops.object.text_add(
            location=(side * (d["cup_width"] / 2 + d["cup_wall"]), front_y - 0.03, 3.6),
            rotation=(pi / 2 + atan(taper), 0, 0),
        )
        sign = bpy.context.object
        sign.name = f"Letter {letter}"
        sign.data.body = letter
        sign.data.size = 4.6
        sign.data.offset = 0.06
        sign.data.extrude = 0.01
        sign.data.align_x = "CENTER"
        sign.data.align_y = "CENTER"
        sign.data.materials.append(white)

    # Tape over both edges keeps the track from sliding off its box.
    for side in (-1, 1):
        on_ramp("Tape on the track", (side * (half - 0.45), -6.6, 0.02), (0.9, 1.8, 0.04), tape, 0.01)
        on_ramp("Tape over the edge", (side * (half + 0.02), -6.6, -thickness / 2), (0.04, 1.8, thickness), tape, 0.01)
        box("Tape on the box", (side * (half + 0.45), -6.45, box_top + 0.02), (0.9, 1.8, 0.04), tape, 0.01)

    # The checks above use the start mark. In the picture the marble waits on the level table.
    marble.parent = None
    marble.location = (*d["marble_rest"], radius)

    surface = material("Pale mist tabletop", (0.61, 0.73, 0.77), (12, 12, 12), 0.012, 0.74)
    box("Table", (0, 0, -1), (150, 150, 2), surface, 0.24)
    for position, power, size in [((-26, -25, 42), 17300, 25), ((29, 9, 33), 7600, 21)]:
        light(position, (0, 0, 6), power, size)
