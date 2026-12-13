"""Stage a toy snowplough on a paper road and check its three blade settings.

Purpose: Show a rolling donor toy with an indexed cardboard blade and a temporary indoor test road.
Scope: Read centimetres from out/geometry.json. The car travels along positive X, with Y pointing left.
    Check tabletop clearances and initial snow placement. The scene keeps the car behind the first row
    of paper snow so the route and blade are both visible.
Usage: Run make model cardboard-snowplough or make render cardboard-snowplough at the repository root.
Outputs: Populate the shared studio and print the usable blade spans and minimum nose clearance.
Failure: Raise ValueError if the mount does not fit, the wheels cannot clear the chassis, or the blade
    cannot span the road at one of the settings.
Used by: The shared studio during local preparation of the snowplough card.
"""

from math import isclose, radians
from random import Random

import bpy
from mathutils import Vector
from playroom import floorboards
from studio import box, dimensions, light, material


def _bounds(obj):
    """Measure world extents of the evaluated model, including modifiers."""
    part = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    points = [part.matrix_world @ vertex.co for vertex in part.data.vertices]
    return [(min(axis), max(axis)) for axis in zip(*points)]


def _check(label, measured, expected):
    """Allow Blender single-precision rounding in centimetres."""
    if not isclose(measured, expected, abs_tol=0.00001):
        raise ValueError(f"{label}: measured {measured:g} cm, expected {expected:g} cm")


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
    """Set up a blue paper road on a warm plank floor and check the snow placement."""
    floorboards()
    blue = material("Blue paper road", (0.21, 0.49, 0.71), (14, 14, 14), 0.006)
    paper_thickness = d["sheet"][2]
    # The paper has space behind the start for the full car and room at both sides for ploughed snow.
    sheet = box("Test sheet", (-4, 8.2, paper_thickness / 2), d["sheet"], blue, 0)
    surface = _bounds(sheet)[2][1]
    snow = material("White paper", (0.96, 0.96, 0.91), (9, 9, 9), 0.025)
    marker = material("Dark blue pencil", (0.025, 0.095, 0.17), (8, 8, 8), 0.008)
    length, width = d["road"]
    for sign in (-1, 1):
        box("Road edge", (0, sign * width / 2, surface), (length, 0.075, 0.002), marker, 0)
        box("End line", (sign * length / 2, 0, surface), (0.075, width, 0.002), marker, 0)
    for x in range(-8, 9, 2):
        box("Centre-line dash", (x, 0, surface), (1, 0.045, 0.002), marker, 0)

    size, spacing = d["ball_diameter"], d["ball_spacing"]
    rng = Random(21)
    right = -width / 2
    for y in (-spacing, 0, spacing):
        _disc("Reset dot", (0, y, surface), 0.075, 0.004, marker)
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3)
        ball = bpy.context.object
        ball.name = "Crumpled paper snow"
        ball.data.materials.append(snow)
        for vertex in ball.data.vertices:
            vertex.co *= rng.uniform(0.71, 1.13)
        ball.data.update()
        for axis, (low, high) in enumerate(_bounds(ball)):
            for vertex in ball.data.vertices:
                vertex.co[axis] = size * ((vertex.co[axis] - low) / (high - low) - 0.5)
        ball.data.update()
        ball.location = (0, y, surface + size / 2)
        _, (y0, y1), (z0, z1) = _bounds(ball)
        _check("Snow on road", z0, surface)
        _check("Snow height", z1 - z0, size)
        if y0 <= right or y1 >= width / 2:
            raise ValueError("Leave a gap between the snowballs and the verges")
        right = y1
    return sheet, surface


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
            _check("Wheel on road", _bounds(wheel)[2][0], surface)
            _disc("White hub", (nose + axle, side * width / 2, surface + radius), 0.55, 0.12, trim, axle=True)
            _disc(
                "Hub centre", (nose + axle, side * (width / 2 + 0.065), surface + radius), 0.2, 0.055, teal, axle=True
            )
    print(f"Wheel gap below body: {height - 1 - 2 * radius:.2f} cm")
    return body


def _mount(d, nose, surface):
    """Build the arm and the hinged blade, leaving only the hinge free to turn."""
    arm_length, arm_width, arm_depth = d["arm"]
    tab_width, tab_leg, tab_depth = d["tab"]
    span, height, thickness = d["blade"]
    overhang = d["arm_overhang"]
    mount_height = surface + d["car"][2]
    inset = d["pin_inset"]
    pivot_x = nose + overhang - inset
    pivot_z = mount_height + arm_depth
    blade_gap = d["blade_gap"]
    overlap = arm_length - overhang
    if not (0 < inset < tab_leg and 2 <= overlap <= 4 and pivot_z - surface - tab_leg > blade_gap):
        raise ValueError("The folded tab and hood overlap do not fit")
    if pivot_z + tab_depth >= surface + blade_gap + height:
        raise ValueError("The mounting tab runs above the blade")

    kraft = material("Arm cardboard", (0.53, 0.31, 0.14), (11, 12, 9), 0.018)
    amber = material("Amber blade card", (0.96, 0.38, 0.045), (11, 10, 14), 0.024)
    blue = material("Painted blade stripe", (0.04, 0.21, 0.29), (10, 10, 10), 0.010)
    tape = material("Cream masking tape", (0.89, 0.82, 0.60), (13, 13, 13), 0.010)
    brass = material("Brass paper fastener", (0.65, 0.34, 0.08), (9, 9, 9), 0.001, 0.27)
    box("Cardboard arm", (nose + overhang - arm_length / 2, 0, mount_height + arm_depth / 2), d["arm"], kraft, 0.025)
    for x in (nose - 3.45, nose - 0.55):
        box("Tape holding arm to hood", (x, 0, pivot_z + 0.012), (0.75, arm_width + 0.42, 0.025), tape, 0.007)
    # A thin lock strip spans both layers at the selected setting and can be peeled to rotate again.
    box("Removable locking tape", (pivot_x - 0.8, 0.73, pivot_z + tab_depth + 0.012), (0.91, 1.92, 0.025), tape, 0.007)
    _disc("Paper fastener", (pivot_x, 0, pivot_z + tab_depth + 0.05), 0.23, 0.1, brass)

    pivot = bpy.data.objects.new("Blade pivot", None)
    bpy.context.collection.objects.link(pivot)
    pivot.location = pivot_x, 0, pivot_z
    fold = tab_leg - inset
    blade_x = fold + thickness / 2
    blade_z = surface + blade_gap + height / 2 - pivot_z
    blade = box("Amber card blade", (blade_x, 0, blade_z), (thickness, span, height), amber, 0.04)
    parts = [
        blade,
        box("Horizontal tab", (tab_leg / 2 - inset, 0, tab_depth / 2), (tab_leg, tab_width, tab_depth), kraft, 0.012),
        box(
            "Tab fold taped to blade",
            (fold - tab_depth / 2, 0, -tab_leg / 2),
            (tab_depth, tab_width, tab_leg),
            tape,
            0.009,
        ),
        box(
            "Painted blade stripe", (blade_x + thickness / 2, 0, blade_z + 1.3), (0.021, span - 0.4, 0.51), blue, 0.008
        ),
    ]
    for part in parts:
        part.parent = pivot
    for size in ((0.022, 0.65, 0.085), (0.022, 0.085, 0.65)):
        badge = box("White blade badge", (blade_x + thickness / 2, 0, blade_z), size, tape, 0.007)
        badge.parent = pivot
    return pivot, blade


def assemble() -> None:
    """Check all settings at both ends of a straight run, then stage the toy mid-approach."""
    d = dimensions()
    sheet, surface = _road(d)
    (sheet_start, sheet_end), (sheet_right, sheet_left), _ = _bounds(sheet)
    length, width = d["road"]
    straight, left, right = d["angles"]
    if not (straight == 0 < left < 45 and right == -left):
        raise ValueError("Use straight and mirrored moderate-angle blade settings")
    staged_nose = -10.3
    body = _car(d, staged_nose, surface)
    pivot, blade = _mount(d, staged_nose, surface)
    (tail, nose), _, _ = _bounds(body)
    for angle in (straight, right, left):
        pivot.rotation_euler.z = -radians(angle)
        bpy.context.view_layer.update()
        (rear, front), (near, far), (base, top) = _bounds(blade)
        _check("Blade gap above road", base, surface + d["blade_gap"])
        _check("Blade height", top - base, d["blade"][1])
        if rear <= nose or near > -width / 2 or far < width / 2:
            raise ValueError("The blade hits the nose or leaves part of the road uncovered")
        if near < sheet_right or far > sheet_left:
            raise ValueError("The blade hangs over the test sheet")
        if tail - length / 2 - pivot.location.x < sheet_start or front + length / 2 - pivot.location.x > sheet_end:
            raise ValueError("The car or blade runs off the sheet")
        if front - length / 2 - pivot.location.x >= -d["ball_diameter"] / 2:
            raise ValueError("The blade starts on the snow")
        print(f"{angle:+g}°: {far - near:.2f} cm across the road, {rear - nose:.2f} cm clear of the nose")

    target = Vector((-5, 0, 1))
    light((2, -15, 25), target, 8600, 17)
    light((-20, 15, 15), target, 2600, 16)
