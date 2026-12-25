"""Build the cardboard off-road buggy and compare its static contacts.

Purpose: Check the three turning shafts, the four cap contact points and the position of a low block.
Scope: Read centimetres from out/geometry.json and model the axle bearings, swing pivot, folded cab and deck.
    The fixed pose represents temporary tape restraint with both rear wheels seated, as in the other poses.
Usage: Run make model rocking-axle or make render rocking-axle from the repository root.
Outputs: Log sleeve clearances and measured wheel heights. Show the assembled buggy on level boards with the block still ahead of one wheel.
Failure: Raise ValueError if a moving part does not fit, or if a rigid pose disagrees with its expected contacts.
Used by: tools/studio.py during local model generation and illustrated publication builds.
"""

from math import asin, cos, degrees, isclose, pi, sin, sqrt, tau

import bpy
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material


def _lathe(name, profile, center, finish, *, turn=0.0, count=64):
    """Revolve a closed (along, radius) outline around the x axis, then turn it about the vertical axis."""
    points = [
        (along, radius * sin(tau * i / count), radius * cos(tau * i / count))
        for along, radius in profile
        for i in range(count)
    ]
    bands = len(profile)
    faces = [
        (
            j * count + i,
            j * count + (i + 1) % count,
            ((j + 1) % bands) * count + (i + 1) % count,
            ((j + 1) % bands) * count + i,
        )
        for j in range(bands)
        for i in range(count)
    ]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.update()
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    part.location = center
    part.rotation_euler.z = turn
    mesh.materials.append(finish)
    for polygon in mesh.polygons:
        band = polygon.index // count
        polygon.use_smooth = profile[band][1] == profile[(band + 1) % bands][1]
    return part


def _sleeve(length, center, outer, inner, finish, *, turn=0.0):
    """Make the open straw with a measurable inner bore."""
    half = length / 2
    profile = [(-half, outer), (half, outer), (half, inner), (-half, inner)]
    return _lathe("Straw sleeve", profile, center, finish, turn=turn)


def _wheel(d, x, side, z, finish):
    """Place an open bottle cap with its flat base towards the deck."""
    radius, wall, depth = d["wheel_radius"], d["cap_wall"], d["cap_depth"]
    hole = d["pin_radius"]
    profile = [(0, hole), (0, radius), (depth, radius), (depth, radius - wall), (wall, radius - wall), (wall, hole)]
    face = d["axle_sleeve_length"] / 2 + d["wheel_gap"]
    return _lathe("Cap wheel", profile, (x, side * face, z), finish, turn=side * pi / 2, count=96)


def _shaft(name, center, radius, length, angle, finish):
    """Place a smooth wooden rod or the tape stop on the selected axis."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=radius, depth=length, location=center, rotation=angle)
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(finish)
    for polygon in obj.data.polygons:
        polygon.use_smooth = len(polygon.vertices) == 4
    return obj


def _cab(d, deck_top, paint, slate):
    """Fold a three-panel strip and add the drawn windscreen."""
    width, roof, height, windshield = d["cab"]
    rear = -4
    front = rear + roof + sqrt(windshield**2 - height**2)
    if front >= d["deck"][0] / 2 or width >= d["deck"][1]:
        raise ValueError("The folded cab must fit on the deck")
    slant = asin(height / windshield)
    parts = [
        box("Cab rear fold", (rear, 0, deck_top + height / 2), (0.12, width, height), paint, 0.025),
        box("Cab roof", (rear + roof / 2, 0, deck_top + height), (roof, width, 0.12), paint, 0.025),
        box(
            "Cab windshield fold",
            ((rear + roof + front) / 2, 0, deck_top + height / 2),
            (windshield, width, 0.12),
            paint,
            0.025,
        ),
    ]
    parts[-1].rotation_euler.y = slant
    # Draw on the strip before folding. Raise the coloured faces just enough to read as paint.
    window = box(
        "Drawn windscreen",
        ((rear + roof + front) / 2 + 0.045, 0, deck_top + height / 2 + 0.055),
        (windshield - 0.54, width - 0.44, 0.018),
        slate,
        0.009,
    )
    window.rotation_euler.y = slant
    parts.append(window)
    return parts


def _pose(base, pivot_z, bump, half_track, *, free):
    """Fit the rear and front cap vertices to the surface heights for one pose."""
    rear, front = base[:2], base[2:]
    pitch_min, pitch_max = -0.3, 0.1
    for _ in range(30):
        pitch = (pitch_min + pitch_max) / 2
        # Both rollers have the same envelope. Their transverse separation gives their height difference.
        roll = -asin(bump / (2 * half_track * cos(pitch))) if free else 0
        body = Matrix.Rotation(pitch, 4, "Y")
        pivot = Matrix.Translation(Vector((0, 0, pivot_z)))
        axle = pivot @ Matrix.Rotation(roll, 4, "X") @ pivot.inverted()
        rear_offset = min((body @ v).z for v in rear[0])
        high = min((body @ axle @ v).z for v in front[0]) - rear_offset
        if high > bump:
            pitch_min = pitch
        else:
            pitch_max = pitch
    body = Matrix.Translation(Vector((0, 0, -rear_offset))) @ body
    axle = body @ axle
    contacts = [
        min((transform @ v for v in vertices), key=lambda v: v.z)
        for transform, collection in ((body, rear), (axle, front))
        for vertices in collection
    ]
    return body, axle, contacts


def _check_conversion(d):
    """Check the old car with its fixed rear bearings and only the front lowered relative to the deck."""
    car = d["reuse"]
    length, width, board = car["deck"]
    x = length / 2 - car["inset"]
    radius = car["wheel_diameter"] / 2
    shaft_end = car["axle_length"] / 2
    face = shaft_end - 2 * board
    track = (shaft_end + face) / 2
    gap = face - d["axle_sleeve_length"] / 2
    rear_end = car["rear_axle_length"] / 2
    rear_face = rear_end - car["rear_wheel_width"]
    if min(gap, rear_face - width / 2) <= 0 or face <= width / 2 or not 0 < car["axle_diameter"] < car["straw_inner"]:
        raise ValueError("The original shafts and double cardboard wheels must turn freely")

    # Use the deck underside as zero. The rear straws still touch it directly.
    outer = d["straw_outer"]
    pivot_z = -d["straw_spacer"] - outer
    _, brace_width, brace_height = d["wheel_brace"]
    front_z = pivot_z - d["pin_radius"] - brace_height - outer
    wheels = [
        [
            Vector((axle_x + radius * cos(a), side * y, axle_z + radius * sin(a)))
            for y in faces
            for a in (tau * i / 96 for i in range(96))
        ]
        for axle_x, axle_z, faces in ((-x, -outer, (rear_face, rear_end)), (x, front_z, (face, shaft_end)))
        for side in (-1, 1)
    ]
    block_length, block_width, height = d["bump"]
    print(f"Conversion: shaft-to-shaft offset {x * 2:g} cm along deck, wheel-to-straw gap {gap:.2f} cm")
    for bump, free in ((0, True), (height / 2, True), (height, True), (height, False)):
        body, axle, contacts = _pose(wheels, pivot_z, bump, track, free=free)
        expected = (0, 0, bump, 0 if free else bump)
        if any(not isclose(v.z, h, abs_tol=0.0001) for v, h in zip(contacts, expected)):
            raise ValueError(f"Unexpected converted car contacts {contacts}")
        if abs(contacts[2].x - x) >= block_length / 2 or abs(contacts[2].y + track) >= block_width / 2:
            raise ValueError("The converted car must reach the top of the block")
        # Project the deck corners onto the tilted shaft to bound clearance on either side.
        swing = body.inverted() @ axle
        roll = abs(asin(swing[2][1]))
        clearance = face - (width / 2 * cos(roll) + (board - pivot_z) * sin(roll))
        brace_gap = -pivot_z + d["pin_radius"] * cos(roll) - brace_width / 2 * sin(roll)
        straw_gap = -pivot_z + (pivot_z - front_z) * cos(roll) - width / 2 * sin(roll) - outer
        if min(clearance, brace_gap, straw_gap) <= 0:
            raise ValueError("The converted front wheels, brace and straw must clear the deck")
        print(
            f"Conversion {bump:g} cm {'free' if free else 'locked'}: pitch {degrees(asin(body[2][0])):.2f}°, "
            f"roll {degrees(roll):.2f}°, wheel/deck clearance ≥ {clearance:.2f} cm, brace gap {brace_gap:.2f} cm, "
            f"wheel heights {', '.join(f'{v.z:.2f}' for v in contacts)} cm"
        )


def assemble() -> None:
    """Check level, free and fixed poses and show the free axle crossing the block."""
    d = dimensions()
    _check_conversion(d)
    cardboard = material("Natural cardboard", (0.50, 0.28, 0.12), (5, 8, 28), 0.045)
    caps = material("Teal plastic caps", (0.02, 0.30, 0.28), (12, 12, 15), 0.008, 0.39)
    blue = material("Blue straw", (0.035, 0.35, 0.63), (15, 15, 16), 0.007)
    wood = material("Bare wood skewer", (0.92, 0.61, 0.13), (0.8, 7, 7), 0.02)
    coral = material("Orange obstacle", (0.94, 0.22, 0.045), (9, 15, 12), 0.018)
    amber = material("Marigold painted paper", (0.95, 0.46, 0.035), (9, 15, 12), 0.013)
    slate = material("Slate pencil windscreen", (0.035, 0.12, 0.18), (8, 10, 4), 0.012)
    white = material("Cream paper tape", (0.96, 0.86, 0.62), (9, 12, 9), 0.018)
    floor = [
        material(f"Pale wood {tone:g}", (0.75 * tone, 0.60 * tone, 0.43 * tone), (0.25, 12, 18), 0.013)
        for tone in (0.91, 1, 1.07)
    ]
    radius, depth = d["wheel_radius"], d["cap_depth"]
    brace_length, brace_width, brace_height = d["wheel_brace"]
    front_x = d["wheelbase"] / 2
    pin_radius, outer, inner = d["pin_radius"], d["straw_outer"], d["straw_inner"]
    brace_top = radius + outer + brace_height
    pin_z = brace_top + pin_radius
    deck_base = pin_z + outer + d["straw_spacer"]
    deck_top = deck_base + d["deck"][2]
    body = [box("Cardboard deck", (0, 0, (deck_top + deck_base) / 2), d["deck"], cardboard, 0.03)]
    body.extend(_cab(d, deck_top, amber, slate))
    # Four stacked strips stand in for the pin, straw and pad at the front.
    rear_z = deck_base - d["rear_layers"] * brace_height - outer
    for layer in range(d["rear_layers"]):
        at = (-front_x, 0, deck_base - (layer + 0.5) * brace_height)
        body.append(box("Cardboard rear strip", at, d["wheel_brace"], cardboard, 0.02))
    start, end = d["sleeve"]
    shell = _sleeve(end - start, ((start + end) / 2, 0, pin_z), outer, inner, blue)
    pad_center = ((start + end) / 2, 0, deck_base - d["straw_spacer"] / 2)
    pad = box("Cardboard pad", pad_center, (end - start, 1, d["straw_spacer"]), cardboard, 0.02)
    body.extend([shell, pad])
    lo, hi = d["pin"]
    pin = _shaft("Wooden pivot pin", ((lo + hi) / 2, 0, pin_z), pin_radius, hi - lo, (0, pi / 2, 0), wood)
    stop_lo, stop_hi = d["stop"]
    collar = _shaft("Tape stop", ((stop_lo + stop_hi) / 2, 0, pin_z), outer, stop_hi - stop_lo, (0, pi / 2, 0), white)
    brace = box("Cardboard front strip", (front_x, 0, brace_top - brace_height / 2), d["wheel_brace"], cardboard, 0.02)
    front = [pin, collar, brace]
    wheels = []
    half_sleeve = d["axle_sleeve_length"] / 2
    wheel_gap = d["wheel_gap"]
    track = half_sleeve + wheel_gap + depth / 2
    for x, z, pieces in ((-front_x, rear_z, body), (front_x, radius, front)):
        pieces.append(_sleeve(2 * half_sleeve, (x, 0, z), outer, inner, blue, turn=pi / 2))
        pieces.append(_shaft("Wheel shaft", (x, 0, z), pin_radius, d["axle_length"], (pi / 2, 0, 0), wood))
        for side in (-1, 1):
            wheel = _wheel(d, x, side, z, caps)
            pieces.append(wheel)
            wheels.append(wheel)

    bpy.context.view_layer.update()
    vertices = [[wheel.matrix_world @ vertex.co for vertex in wheel.data.vertices] for wheel in wheels]
    shaft_end = d["axle_length"] / 2
    for points in vertices:
        face, rim = min(abs(v.y) for v in points), max(abs(v.y) for v in points)
        if not isclose(face - half_sleeve, wheel_gap, abs_tol=0.0001) or not face + d["cap_wall"] < shaft_end < rim:
            raise ValueError("Each cap must clear its straw, grip the shaft and hide the shaft end")
    sleeve_vertices = [shell.matrix_world @ vertex.co for vertex in shell.data.vertices]
    bore = min((v - Vector((v.x, 0, pin_z))).length for v in sleeve_vertices)
    pin_span = [pin.matrix_world @ vertex.co for vertex in pin.data.vertices]
    pin_reach = max((v - Vector((v.x, 0, pin_z))).length for v in pin_span)
    if not 0 < pin_reach < bore or not lo <= stop_lo < stop_hi < start < end < front_x - brace_length / 2 < hi:
        raise ValueError("Keep the tape stop, the short straw and the front strip in order along the pin")
    if hi > front_x + brace_length / 2 or collar.dimensions.y / 2 <= bore:
        raise ValueError("The strip must carry the pin and the tape stop must be wider than the straw bore")
    slide = (start - stop_hi) + (front_x - brace_length / 2 - end)
    print(f"Wheel shafts {d['axle_length']:g} cm; wheel-to-straw gap {wheel_gap:.2f} cm; pin end play {slide:.2f} cm")
    obstacle = d["bump"][2]
    targets = [
        (obstacle, False, [0, 0, obstacle, obstacle]),
        (obstacle, True, [0, 0, obstacle, 0]),
        (0, True, [0, 0, 0, 0]),
    ]
    for bump, free, expected in targets:
        body_pose, axle_pose, contact = _pose(vertices, pin_z, bump, track, free=free)
        if any(not isclose(v.z, h, abs_tol=0.0001) for v, h in zip(contact, expected)):
            raise ValueError(f"Unexpected contact heights {contact}")
        heights = ", ".join(f"{v.z:.2f}" for v in contact)
        print(f"Block {bump:g} cm, {'free' if free else 'locked'}: wheel heights {heights} cm")
        if bump and (abs(contact[2].y + track) >= d["bump"][1] / 2 or abs(contact[2].x - front_x) >= d["bump"][0] / 2):
            raise ValueError("The raised front wheel must land within the block")
        swing = body_pose.inverted() @ axle_pose
        strip = [swing @ brace.matrix_world @ vertex.co for vertex in brace.data.vertices]
        clearance = deck_base - max(v.z for v in strip)
        side_gap = min(abs((swing @ vertex).y) for wheel in vertices[2:] for vertex in wheel) - d["deck"][1] / 2
        if clearance <= 0 or side_gap <= 0:
            raise ValueError("The rocking front assembly must clear the deck")
        print(f"  Strip clears the deck by {clearance:.2f} cm, front caps clear its sides by {side_gap:.2f} cm")
    # The strip corner reaches the deck at this roll, which limits the height a free axle can follow.
    limit = next(
        a / 1000
        for a in range(1, 800)
        if brace_width / 2 * sin(a / 1000) >= deck_base - pin_z + pin_radius * cos(a / 1000)
    )
    print(f"Free axle reaches its stop at {degrees(limit):.1f}°, or a step of about {2 * track * sin(limit):.1f} cm")
    # Show the level pose before the bump, so the opening picture leaves the prediction open.
    for group, pose in ((body, body_pose), (front, axle_pose)):
        for obj in group:
            obj.matrix_world = pose @ obj.matrix_world
    block_x = front_x + radius + d["bump_ahead"] + d["bump"][0] / 2
    box("One-centimetre block", (block_x, -track, obstacle / 2), d["bump"], coral, 0.04)
    # Narrow seams and staggered ends suggest a pale indoor wood floor without obscuring the supports.
    for row in range(-5, 6):
        for plank in range(-2, 3):
            center = plank * 28 + (row % 3) * 9
            box("Floorboard", (center, row * 6.5 + 2, -0.34), (27.95, 6.45, 0.68), floor[(row + plank) % 3], 0.018)
    for at, power, size in [((-11, -11, 18), 3400, 16), ((12, 10, 14), 2100, 17)]:
        light(at, (0, 0, 1.8), power, size)
