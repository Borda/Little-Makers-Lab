"""Stage a toy snowplough on a paper road and check its three blade settings.

Purpose: Show a rolling donor toy with an indexed cardboard blade and a paper street taped to the floor.
Scope: Read centimetres from out/geometry.json. The car travels along positive X, with Y pointing left.
    Check tabletop clearances and initial snow placement. The scene keeps the car behind the first row
    of paper snow so the route and blade are both visible.
Usage: Run make model cardboard-snowplough or make render cardboard-snowplough at the repository root.
Outputs: Populate the shared studio and print the usable blade spans and minimum nose clearance.
Failure: Raise ValueError if the mount does not fit, the wheels cannot clear the chassis, or the blade
    cannot span the road at one of the settings.
Used by: The shared studio during local preparation of the snowplough card.
"""

from math import cos, pi, radians, sin
from random import Random

import bpy
from geometry import check_length, mesh_bounds
from mathutils import Vector
from playroom import floorboards
from studio import box, dimensions, light, material


def _disc(name, centre, radius, depth, finish, *, axle=False):
    """Make a circular wheel, hub, light or pin at its assembly position."""
    direction = (radians(90), 0, 0) if axle else (0, 0, 0)
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=radius, depth=depth, location=centre, rotation=direction)
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(finish)
    bevel = obj.modifiers.new("Soft rim", "BEVEL")
    bevel.width = min(0.055, depth / 3)
    bevel.segments = 3
    return obj


def _road(d):
    """Lay the paper street on a plank floor and check the snow placement."""
    floorboards()
    blue = material("Blue paper road", (0.36, 0.63, 0.82), (14, 14, 14), 0.006)
    length, width, _ = d["road"]
    sheet = box("Paper street", (0, 0, d["road"][2] / 2), d["road"], blue, 0)
    surface = mesh_bounds(sheet)[2][1]
    tape = material("Street masking tape", (0.89, 0.82, 0.60), (13, 13, 13), 0.010)
    for sign in (-1, 1):
        box("Tape holding street", (sign * length / 2, 0, surface + 0.005), (1, width + 1, 0.01), tape, 0)
    snow = material("White paper", (0.96, 0.96, 0.91), (9, 9, 9), 0.025)
    marker = material("Dark blue pencil", (0.025, 0.095, 0.17), (8, 8, 8), 0.008)
    for sign in (-1, 1):
        box("Road edge", (0, sign * (width / 2 - 0.04), surface), (length, 0.075, 0.002), marker, 0)
    for x in range(-8, 9, 2):
        box("Centre-line dash", (x, 0, surface), (1, 0.045, 0.002), marker, 0)

    size, spacing = d["ball_diameter"], d["ball_spacing"]
    rng = Random(21)
    row = d["row_from_start"] - length / 2
    right = -width / 2
    for y in (-spacing, 0, spacing):
        _disc("Reset dot", (row, y, surface), 0.075, 0.004, marker)
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3)
        ball = bpy.context.object
        ball.name = "Crumpled paper snow"
        ball.data.materials.append(snow)
        for vertex in ball.data.vertices:
            vertex.co *= rng.uniform(0.71, 1.13)
        ball.data.update()
        for axis, (low, high) in enumerate(mesh_bounds(ball)):
            for vertex in ball.data.vertices:
                vertex.co[axis] = size * ((vertex.co[axis] - low) / (high - low) - 0.5)
        ball.data.update()
        ball.location = (row, y, surface + size / 2)
        _, (y0, y1), (z0, z1) = mesh_bounds(ball)
        check_length("Snow on road", z0, surface)
        check_length("Snow height", z1 - z0, size)
        if y0 <= right or y1 >= width / 2:
            raise ValueError("Leave a gap between the snowballs and the verges")
        right = y1
    return row


def _car(d, nose, surface):
    """Model the flat-hood toy base and measure its rolling clearances."""
    length, width, height = d["car"]
    radius, wheel_width = d["wheel"]
    if width + 0.19 >= d["road"][1] or width / 2 - wheel_width <= 1.45:
        raise ValueError("The wheels must clear both the chassis and verges")
    if 2 * radius >= height - 1:
        raise ValueError("The wheels collide with the lower edge of the body")
    teal = material("Painted peppermint body", (0.028, 0.43, 0.35), (5, 6, 5), 0.005, 0.33)
    trim = material("Warm white paint", (0.89, 0.86, 0.64), (8, 8, 8), 0.002, 0.4)
    glass = material("Blue windscreen", (0.07, 0.17, 0.23), (4, 4, 4), 0.001, 0.21)
    rubber = material("Tyre rubber", (0.027, 0.034, 0.04), (10, 10, 10), 0.016)
    box("Chassis", (nose - length / 2, 0, surface + 1.35), (length - 0.22, 2.9, 0.73), glass, 0.18)
    body = box("Flat hood and body", (nose - length / 2, 0, surface + height - 0.5), (length, 3.58, 1), teal, 0.19)
    box("Cab", (nose - 6, 0, surface + height + 1.1), (3.4, 3.45, 2.2), teal, 0.31)
    box("Roof", (nose - 6.1, 0, surface + height + 2.16), (3.6, 3.62, 0.29), trim, 0.13)
    box("Windscreen", (nose - 4.29, 0, surface + height + 1.1), (0.07, 2.64, 1.25), glass, 0.03)
    for side in (-1, 1):
        box("Window", (nose - 5.55, side * 1.735, surface + height + 1.25), (1.66, 0.07, 0.96), glass, 0.03)
        box("Headlamp", (nose - 0.045, side * 1.36, surface + height - 0.51), (0.16, 0.51, 0.29), trim, 0.075)
        box("Door badge", (nose - 5.55, side * 1.751, surface + height + 0.45), (0.45, 0.045, 0.07), trim, 0.018)
        box("Door badge", (nose - 5.55, side * 1.755, surface + height + 0.45), (0.07, 0.045, 0.45), trim, 0.018)
        for axle in d["axles"]:
            y = side * (width - wheel_width) / 2
            wheel = _disc("Tyre", (nose + axle, y, surface + radius), radius, wheel_width, rubber, axle=True)
            check_length("Wheel on road", mesh_bounds(wheel)[2][0], surface)
            _disc("White hub", (nose + axle, side * width / 2, surface + radius), 0.55, 0.12, trim, axle=True)
            _disc(
                "Hub centre", (nose + axle, side * (width / 2 + 0.065), surface + radius), 0.2, 0.055, teal, axle=True
            )
    print(f"Wheel gap below body: {height - 1 - 2 * radius:.2f} cm")
    return body


def _plate(name, outline, base, depth, finish):
    """Raise a flat card outline to its thickness."""
    count = len(outline)
    vertices = [(x, y, z) for z in (base, base + depth) for x, y in outline]
    faces = [tuple(reversed(range(count))), tuple(range(count, 2 * count))]
    faces += [(i, (i + 1) % count, (i + 1) % count + count, i + count) for i in range(count)]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.materials.append(finish)
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    return obj


def _arm(d, nose, mount_height, swing, kraft, line):
    """Cut the arm with rounded front corners, check the swing of the folded tab and draw the setting lines."""
    arm_length, arm_width, arm_depth = d["arm"]
    overhang = d["arm_overhang"]
    overlap = arm_length - overhang
    pivot_x = nose + overhang - d["pin_inset"]
    pivot_z = mount_height + arm_depth
    # The rounded front corners let the folded tab swing past the end of the arm.
    corner = d["arm_corner"]
    outline = [(nose - overlap, arm_width / 2), (nose - overlap, -arm_width / 2)]
    for side in (-1, 1):
        centre = nose + overhang - corner, side * (arm_width / 2 - corner)
        turns = [i * pi / 16 for i in range(9)]
        for turn in turns if side < 0 else reversed(turns):
            outline.append((centre[0] + corner * sin(turn), centre[1] + side * corner * cos(turn)))
    for angle in d["angles"]:
        turn = radians(angle)
        reach = max((x - pivot_x) * cos(turn) - y * sin(turn) for x, y in outline)
        if reach >= swing:
            raise ValueError("The folded tab hits the end of the arm")
        print(f"{angle:+g}°: {swing - reach:.2f} cm between the folded tab and the arm")
    _plate("Cardboard arm", outline, mount_height, arm_depth, kraft)
    for angle in d["angles"]:
        turn = radians(angle)
        mark = box(
            "Setting line",
            (pivot_x - 1.6 * cos(turn), 1.6 * sin(turn), pivot_z + 0.001),
            (1.7, 0.06, 0.004),
            line,
            0,
        )
        mark.rotation_euler.z = -turn


def _mount(d, nose, surface):
    """Build the arm and the hinged blade, leaving only the hinge free to turn."""
    kraft = material("Arm cardboard", (0.53, 0.31, 0.14), (11, 12, 9), 0.018)
    line = material("Printed setting line", (0.20, 0.08, 0.03), (8, 8, 8), 0.004)
    arm_length, arm_width, arm_depth = d["arm"]
    tab_width, tab_length, tab_depth = d["tab"]
    flap = d["tab_flap"]
    span, height, thickness = d["blade"]
    overhang = d["arm_overhang"]
    mount_height = surface + d["car"][2]
    inset = d["pin_inset"]
    pivot_x = nose + overhang - inset
    pivot_z = mount_height + arm_depth
    blade_gap = d["blade_gap"]
    overlap = arm_length - overhang
    fold = tab_length - flap - inset
    if not (0 < inset < fold and 2 <= overlap <= 4 and pivot_z + tab_depth - surface - flap > blade_gap):
        raise ValueError("The folded tab and hood overlap do not fit")
    if pivot_z + tab_depth >= surface + blade_gap + height:
        raise ValueError("The mounting tab runs above the blade")

    amber = material("Amber blade card", (0.96, 0.38, 0.045), (11, 10, 14), 0.024)
    tape = material("Cream masking tape", (0.89, 0.82, 0.60), (13, 13, 13), 0.010)
    brass = material("Brass paper fastener", (0.65, 0.34, 0.08), (9, 9, 9), 0.001, 0.27)
    _arm(d, nose, mount_height, fold - tab_depth, kraft, line)
    for x in (nose - 3.45, nose - 0.55):
        box("Tape holding arm to hood", (x, 0, pivot_z + 0.012), (0.75, arm_width + 0.42, 0.025), tape, 0.007)
    # A thin lock strip spans both layers at the selected setting and can be peeled to rotate again.
    box("Removable locking tape", (pivot_x - 1.1, -0.8, pivot_z + tab_depth + 0.012), (1.3, 0.8, 0.025), tape, 0.007)
    _disc("Paper fastener", (pivot_x, 0, pivot_z + tab_depth + 0.05), 0.23, 0.1, brass)

    pivot = bpy.data.objects.new("Blade pivot", None)
    bpy.context.collection.objects.link(pivot)
    pivot.location = pivot_x, 0, pivot_z
    blade_x = fold + thickness / 2
    blade_z = surface + blade_gap + height / 2 - pivot_z
    blade = box("Amber card blade", (blade_x, 0, blade_z), (thickness, span, height), amber, 0.04)
    parts = [
        blade,
        box(
            "Horizontal tab", ((fold - inset) / 2, 0, tab_depth / 2), (fold + inset, tab_width, tab_depth), kraft, 0.012
        ),
        box("Tab mark", (-inset / 2 - 0.2, 0, tab_depth), (0.6, 0.06, 0.004), line, 0),
        box(
            "Tab fold taped to blade",
            (fold - tab_depth / 2, 0, tab_depth - flap / 2),
            (tab_depth, tab_width, flap),
            kraft,
            0.009,
        ),
    ]
    for part in parts:
        part.parent = pivot
    return pivot, blade


def assemble() -> None:
    """Check all settings at both ends of a straight run, then stage the toy mid-approach."""
    d = dimensions()
    surface = 0
    row = _road(d)
    length, width, _ = d["road"]
    straight, left, right = d["angles"]
    if not (straight == 0 < left < 45 and right == -left):
        raise ValueError("Use straight and mirrored moderate-angle blade settings")
    staged_nose = -length / 2 - d["arm_overhang"] + d["pin_inset"]
    body = _car(d, staged_nose, surface)
    pivot, blade = _mount(d, staged_nose, surface)
    (_, nose), _, _ = mesh_bounds(body)
    check_length("Pin over the start", pivot.location.x, -length / 2)
    for angle in (straight, right, left):
        pivot.rotation_euler.z = -radians(angle)
        bpy.context.view_layer.update()
        (rear, front), (near, far), (base, top) = mesh_bounds(blade)
        check_length("Blade gap above road", base, surface + d["blade_gap"])
        check_length("Blade height", top - base, d["blade"][1])
        if rear <= nose or near > -width / 2 or far < width / 2:
            raise ValueError("The blade hits the nose or leaves part of the road uncovered")
        if front >= row - d["ball_diameter"] / 2:
            raise ValueError("The blade starts on the snow")
        print(
            f"{angle:+g}°: {far - near:.2f} cm across the road, {rear - nose:.2f} cm clear of the nose, "
            f"{row - d['ball_diameter'] / 2 - front:.2f} cm before the snow"
        )

    target = Vector((-5, 0, 1))
    light((2, -15, 25), target, 8600, 17)
    light((-20, 15, 15), target, 2600, 16)
