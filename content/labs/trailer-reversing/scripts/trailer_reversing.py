"""Assemble the reversing car and its single-axle cardboard trailer.

Purpose: Check the cap wheels, the straw in its chassis notches, the raised pivot and three release offsets.
Scope: Read centimetres from out/geometry.json and place a rigid toy car, coupled trailer and squared test lane.
    The model checks both offset signs and the straight start as fixed poses. It estimates the dot after the reverse
    for wheels that roll without slipping. It does not simulate friction.
Usage: Run make model trailer-reversing or make lab trailer-reversing from the repository root.
Outputs: Add the car, trailer and line to the shared studio and report the axle fit and starting geometry.
Failure: Raise ValueError if the axle cannot turn, the layers bind at the pivot, or a start pose touches the car or the ruler.
Used by: tools/studio.py during local model checks and illustrated opening builds.
"""

from math import asin, atan, cos, degrees, exp, hypot, isclose, pi, sin, tan, tau

import bpy
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material


def _tube(name, center, profile, finish, around_y=False):
    """Sweep a stepped radial profile into a sleeve, cap or solid cylinder."""
    count = 64
    points = []
    for r, height in profile:
        for index in range(count):
            turn = index * tau / count
            x, y = r * cos(turn), r * sin(turn)
            points.append((x, height, y) if around_y else (x, y, height))
    faces = [
        tuple(
            ((ring + offset) % len(profile)) * count + (index + step) % count
            for offset, step in ((0, 0), (0, 1), (1, 1), (1, 0))
        )
        for ring in range(len(profile))
        for index in range(count)
    ]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.location = center
    mesh.materials.append(finish)
    return obj


def _pivot_hole(plate, radius):
    """Cut the same vertical pivot bore through either cardboard part."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=radius, depth=2, location=(0, 0, plate.location.z))
    cutter = bpy.context.object
    opening = plate.modifiers.new("Pivot bore", "BOOLEAN")
    opening.object = cutter
    plate.modifiers.move(len(plate.modifiers) - 1, 0)
    bpy.context.view_layer.objects.active = plate
    bpy.ops.object.modifier_apply(modifier=opening.name)
    bpy.data.objects.remove(cutter, do_unlink=True)


def _deck(d: dict, z: float, finish: bpy.types.Material) -> bpy.types.Object:
    """Cut the top of the chassis with its narrow drawbar from thin card."""
    length, width, thickness = d["tongue"]
    front, back, half = -d["pivot_inset"], length - d["pivot_inset"], width / 2
    shoulder, nose = d["skirt"][0], d["drawbar_width"] / 2
    outline = [(front, -nose), (shoulder, -half), (back, -half), (back, half), (shoulder, half), (front, nose)]
    count = len(outline)
    points = [(x, y, level) for level in (-thickness / 2, thickness / 2) for x, y in outline]
    faces = [tuple(reversed(range(count))), tuple(range(count, 2 * count))]
    faces += [(i, (i + 1) % count, (i + 1) % count + count, i + count) for i in range(count)]
    mesh = bpy.data.meshes.new("Thin card chassis top")
    mesh.from_pydata(points, [], faces)
    mesh.update()
    obj = bpy.data.objects.new("Thin card chassis top", mesh)
    bpy.context.collection.objects.link(obj)
    obj.location = (0, 0, z)
    mesh.materials.append(finish)
    return obj


def _skirts(d: dict, top: float, finish: bpy.types.Material) -> None:
    """Fold both sides of the chassis down and leave a notch for the straw in each."""
    start, depth = d["skirt"]
    end = d["tongue"][0] - d["pivot_inset"]
    card, notch = d["thin_card"], d["notch"]
    for side in (-1, 1):
        y = side * (d["tongue"][1] - card) / 2
        for x0, x1 in ((start, d["axle_x"] - notch / 2), (d["axle_x"] + notch / 2, end)):
            box("Folded chassis side", ((x0 + x1) / 2, y, top - depth / 2), (x1 - x0, card, depth), finish, 0.01)


def _bed_print(d: dict, floor: float, lamp: bpy.types.Material, ink: bpy.types.Material) -> None:
    """Show the planks and tail lights printed on the outside of the cargo bed."""
    length, width, height = d["cargo_bed"]
    front = d["cargo_bed_front"]
    rear = front + length
    for level in (height / 3, 2 * height / 3):
        for side in (-1, 1):
            box("Printed plank", (front + length / 2, side * width / 2, floor + level), (length, 0.01, 0.03), ink, 0)
    for side in (-1, 1):
        box("Printed tail light", (rear, side * 1.05, floor + height / 2), (0.012, 0.5, 0.4), lamp, 0)


def _check_chassis(d: dict, base: float, plate_top: float) -> None:
    """Reject a chassis that drops the straw, touches the table or hits the car while it turns."""
    shoulder, depth = d["skirt"]
    straw_radius = d["straw"][2]
    tongue_bottom = base + d["cap"][0] + straw_radius
    half = d["tongue"][1] / 2
    overhang = d["straw"][0] / 2 - half
    if not 2 * straw_radius < d["notch"] < 2 * straw_radius + 0.15 or not 2 * straw_radius < depth:
        raise ValueError("The straw must sit fully inside both notches with little play")
    if tongue_bottom - depth < base + 0.5 or overhang <= 0.2 or d["cap_face"] - half <= overhang:
        raise ValueError("The folded sides must clear the table and the straw must keep the caps away from them")
    swept = hypot(shoulder, half)
    car_corner = hypot(-5.8 + d["car"][0] / 2 + 0.07, d["car"][1] / 2)
    plate_corner = hypot(d["pivot_inset"], d["platform"][1] / 2)
    if swept <= max(car_corner, plate_corner) or plate_top >= tongue_bottom:
        raise ValueError("The folded sides must pass the car and part B at every angle")
    hub, hub_depth = d["hub"]
    inside = d["cap"][0] - 0.16
    reach = d["skewer"][0] / 2 - d["cap_face"] - 0.11
    if hub / 2**0.5 >= inside or not hub_depth < reach < d["cap"][1] - 0.11:
        raise ValueError("The hub must fit inside the cap and the skewer must pass through it")
    print(
        f"Straw in two notches {2 * half:g} cm apart, {overhang:.2f} cm outside each. Sides {tongue_bottom - depth - base:.2f} cm above the table and {swept - car_corner:.2f} cm from the car in a full turn. Skewer {reach - hub_depth:.2f} cm past each hub."
    )


def assemble() -> None:
    """Check the hitch, cargo bed and guide ruler and show the toy at the left start."""
    d = dimensions()
    cap_radius, cap_depth = d["cap"]
    shaft_length, shaft_radius = d["skewer"]
    straw_length, straw_bore, straw_radius = d["straw"]
    tongue_length, tongue_width, tongue_thickness = d["tongue"]
    _, _, car_height = d["car"]
    toy_radius, toy_width = d["car_wheel"]
    bed_length, bed_width, bed_height = d["cargo_bed"]
    bed_front = d["cargo_bed_front"]
    card = d["thin_card"]
    teal = material("Turquoise toy paint", (0.015, 0.37, 0.40), (17, 17, 17), 0.003, 0.32)
    cream = material("Cream toy trim", (0.96, 0.87, 0.64), (17, 17, 17), 0.004, 0.35)
    glass = material("Dark toy windows", (0.028, 0.16, 0.23), (12, 12, 12), 0.003)
    rubber = material("Dark rubber", (0.038, 0.045, 0.055), (24, 24, 24), 0.005)
    cap_finish = material("Red bottle caps", (0.75, 0.068, 0.028), (20, 20, 20), 0.004)
    kraft = material("Corrugated kraft", (0.77, 0.46, 0.24), (8, 29, 22), 0.024)
    carton = material("Yellow printed card", (0.93, 0.52, 0.10), (17, 17, 17), 0.006)
    printed = material("Cream printed card", (0.93, 0.80, 0.56), (17, 17, 17), 0.006)
    plank_ink = material("Brown printed line", (0.30, 0.13, 0.03), (17, 17, 17), 0.002)
    blue = material("Blue straw", (0.04, 0.43, 0.73), (10, 10, 10), 0.004)
    wood = material("Bamboo skewer", (0.64, 0.44, 0.24), (28, 4, 14), 0.018)
    tape = material("Pale tape", (0.93, 0.78, 0.44), (25, 25, 25), 0.006)
    line = material("Blue pencil line", (0.025, 0.17, 0.30), (19, 19, 19), 0.002)
    floor = [
        material("Maple plank", (0.65 * tint, 0.40 * tint, 0.25 * tint), (0.28, 16, 7), 0.02)
        for tint in (0.94, 1.02, 0.86)
    ]
    paper = material("White paper", (0.86, 0.89, 0.90), (26, 26, 26), 0.002)
    brass = material("Brass split pin", (0.63, 0.37, 0.07), (10, 10, 10), 0.002, 0.30)

    base = 0.02
    for row in range(-4, 5):
        box("Floor plank", (0, 6 * row + 1, -0.4), (105, 5.995, 0.8), floor[row % len(floor)], 0.02)
    lane_length, lane_width, lane_start = d["lane"]
    lane_x = lane_length / 2 - lane_start
    box("Marked paper lane", (lane_x, 0, base / 2), (lane_length, lane_width, base), paper, 0.02)
    square = material("Grey grid line", (0.42, 0.55, 0.62), (19, 19, 19), 0.002)
    for x in range(1 - lane_start, lane_length - lane_start):
        box("Centimetre square", (x, 0, base + 0.001), (0.03, lane_width, 0.002), square, 0)
    for y in range(1 - lane_width // 2, lane_width // 2):
        box("Centimetre square", (lane_x, y, base + 0.001), (lane_length, 0.03, 0.002), square, 0)
    green = material("Green wooden block paint", (0.18, 0.42, 0.20), (12, 16, 16), 0.008)
    box("Green play block", (7.5, 6.7, 0.63), (2.1, 1.8, 1.26), green, 0.14).rotation_euler.z = -0.20
    box("Wooden play block", (9.5, 5.7, 0.60), (1.7, 1.7, 1.2), wood, 0.13).rotation_euler.z = 0.35
    box("Reverse line", (lane_x, 0, base + 0.002), (lane_length, 0.10, 0.004), line, 0)
    for x in (0, d["reverse_distance"]):
        box("Hitch start or finish", (x, 0, base + 0.004), (0.10, 4, 0.004), line, 0)
    for offset in d["start_offsets"]:
        box("Dot start offset", (d["dot_x"], offset, base + 0.004), (0.3, 0.3, 0.004), cap_finish, 0)

    axle_z = base + cap_radius
    tongue_bottom = axle_z + straw_radius
    car_x = -5.8
    car_deck = tongue_bottom - d["platform"][2] - 0.06
    box("Toy car chassis", (car_x, 0, car_deck - car_height / 2), d["car"], teal, 0.13)
    box("Toy underframe", (car_x, 0, axle_z * 0.63), (7.8, 3.55, 0.58), rubber, 0.14)
    bonnet = car_deck + 0.32
    box("Rounded bonnet", (-8.61, 0, bonnet), (3.15, 3.60, 0.72), teal, 0.28)
    box("Cab", (-5.85, 0, car_deck + 0.85), (3.1, 3.58, 1.75), teal, 0.37)
    box("Cab roof", (-5.85, 0, car_deck + 1.72), (3.12, 3.62, 0.28), cream, 0.13)
    windshield = box("Front windshield", (-7.37, 0, car_deck + 1.04), (0.18, 2.92, 0.77), glass, 0.075)
    windshield.rotation_euler.y = -0.14
    box("Front bumper", (-10.20, 0, car_deck - 0.19), (0.35, 3.62, 0.32), cream, 0.15)
    box("Radiator grille", (-10.16, 0, bonnet - 0.025), (0.16, 1.32, 0.39), rubber, 0.07)
    for grille_y in (-0.39, 0.0, 0.39):
        box("Grille inset", (-10.25, grille_y, bonnet - 0.025), (0.05, 0.10, 0.24), cream, 0.025)
    for side in (-1, 1):
        box("Headlamp", (-10.12, side * 1.26, bonnet + 0.04), (0.23, 0.62, 0.54), cream, 0.11)
        box("Door window", (-5.94, side * 1.77, car_deck + 1.07), (2.15, 0.10, 0.87), glass, 0.048)
        box("Door handle", (-5.05, side * 1.78, car_deck + 0.44), (0.47, 0.12, 0.13), cream, 0.055)
        box("Side stripe", (-6.10, side * 1.90, car_deck - 0.12), (4.38, 0.06, 0.14), cream, 0.027)
        box("Rear deck rail", (-2.80, side * 1.68, car_deck + 0.16), (2.75, 0.22, 0.34), teal, 0.09)
        box("Tail light", (-1.30, side * 1.35, car_deck - 0.13), (0.14, 0.44, 0.21), cap_finish, 0.06)
    for wheel_x in (car_x - 2.6, car_x + 2.75):
        for side in (-1, 1):
            y = side * (d["car"][1] + toy_width) / 2
            bpy.ops.mesh.primitive_cylinder_add(
                radius=toy_radius, depth=toy_width, location=(wheel_x, y, base + toy_radius), rotation=(pi / 2, 0, 0)
            )
            tire = bpy.context.object
            tire.name = "Toy truck tyre"
            tire.data.materials.append(rubber)
            bevel = tire.modifiers.new("Rounded tyre shoulder", "BEVEL")
            bevel.width = 0.07
            bevel.segments = 4
            center = (wheel_x, y + side * toy_width / 2, base + toy_radius)
            rim = toy_radius * 0.64
            _tube("Cream wheel hub", center, [(0, 0), (rim, 0), (rim, side * 0.04), (0, side * 0.085)], cream, True)

    ruler_length, ruler_width, ruler_thickness = d["ruler"]
    ruler_edge = d["car"][1] / 2 + toy_width + 0.03
    blue_ruler = material("Blue plastic ruler", (0.06, 0.36, 0.72), (10, 10, 10), 0.003, 0.3)
    ruler_y = ruler_edge + ruler_width / 2
    box("Guide ruler", (-ruler_length / 2, ruler_y, base + ruler_thickness / 2), d["ruler"], blue_ruler, 0.05)

    pin_bore = d["pivot_radius"]
    inset = d["pivot_inset"]
    plate_top = car_deck + d["platform"][2]
    platform = box(
        "Car hitch platform",
        (inset - d["platform"][0] / 2, 0, plate_top - d["platform"][2] / 2),
        d["platform"],
        kraft,
        0.02,
    )
    _pivot_hole(platform, pin_bore)
    box("Tape on rear deck", (-2.15, 0, plate_top + 0.012), (1, 3.15, 0.026), tape, 0.01)
    pin = d["pin_radius"]
    tongue_top = tongue_bottom + tongue_thickness
    shaft_top = tongue_top - plate_top + 0.28
    _tube(
        "Pin head and shaft",
        (0, 0, plate_top - 0.27),
        [(0, 0), (pin, 0), (pin, shaft_top), (0.31, shaft_top), (0.31, shaft_top + 0.07), (0, shaft_top + 0.07)],
        brass,
    )

    before = set(bpy.context.scene.objects)
    tongue = _deck(d, tongue_top - tongue_thickness / 2, printed)
    _skirts(d, tongue_top - tongue_thickness / 2, printed)
    _pivot_hole(tongue, pin_bore)
    bed_x = bed_front + bed_length / 2
    box("Paper cargo deck", (bed_x, 0, tongue_top + card / 2), (bed_length, bed_width, card), carton, 0.008)
    wall_z = tongue_top + card + bed_height / 2
    for side in (-1, 1):
        box(
            "Folded bed side",
            (bed_x, side * (bed_width - card) / 2, wall_z),
            (bed_length, card, bed_height),
            carton,
            0.008,
        )
        box(
            "Folded bed end",
            (bed_x + side * (bed_length - card) / 2, 0, wall_z),
            (card, bed_width, bed_height),
            carton,
            0.008,
        )
    _bed_print(d, tongue_top + card, cap_finish, plank_ink)
    _tube(
        "Red dot on the rear edge",
        (d["dot_x"], 0, tongue_top),
        [(0, 0), (0.2, 0), (0.2, 0.005), (0, 0.005)],
        cap_finish,
    )
    axle = (d["axle_x"], 0, axle_z)
    shaft = _tube(
        "Skewer axle",
        axle,
        [
            (0, -shaft_length / 2),
            (shaft_radius, -shaft_length / 2),
            (shaft_radius, shaft_length / 2),
            (0, shaft_length / 2),
        ],
        wood,
        around_y=True,
    )
    sleeve = _tube(
        "Straw sleeve",
        axle,
        [
            (straw_bore, -straw_length / 2),
            (straw_radius, -straw_length / 2),
            (straw_radius, straw_length / 2),
            (straw_bore, straw_length / 2),
        ],
        blue,
        around_y=True,
    )
    for side in (-1, 1):
        cap_inner = side * d["cap_face"]
        # The flat face with the hole points at the straw. The open rim hides the skewer end.
        profile = [
            (shaft_radius, cap_inner),
            (cap_radius, cap_inner),
            (cap_radius, cap_inner + side * cap_depth),
            (cap_radius - 0.16, cap_inner + side * cap_depth),
            (cap_radius - 0.16, cap_inner + side * 0.11),
            (shaft_radius, cap_inner + side * 0.11),
        ]
        cap = _tube("Bottle cap wheel", axle, profile, cap_finish, around_y=True)
        if not isclose(min(v.co.z + cap.location.z for v in cap.data.vertices), base, abs_tol=0.0001):
            raise ValueError("Both cap rims must meet the tabletop")
        hub, hub_depth = d["hub"]
        hub_y = cap_inner + side * (0.11 + hub_depth / 2)
        box("Card hub glued in the cap", (d["axle_x"], hub_y, axle_z), (hub, hub_depth, hub), kraft, 0.01)
    box("Tape under the straw", (d["axle_x"], 0, axle_z - straw_radius - 0.02), (1.8, 2.8, 0.03), tape, 0.01)

    bpy.context.view_layer.update()
    _check_chassis(d, base, plate_top)
    gap = d["cap_face"] - sleeve.dimensions.y / 2
    hidden = d["cap_face"] + cap_depth - shaft.dimensions.y / 2
    if not shaft_radius < straw_bore < straw_radius or gap <= 0 or not 0 < hidden < cap_depth - 0.11 or pin >= pin_bore:
        raise ValueError("Provide clearance in the sleeve and around the pin and hide the skewer ends inside the caps")
    if inset <= pin_bore or d["drawbar_width"] / 2 <= pin_bore + 0.4 or not plate_top < tongue_bottom:
        raise ValueError("The pin needs material around the pivot and space between the card layers")
    if (
        not 0.31 < bed_front < bed_front + bed_length < d["dot_x"] - 0.2 < tongue_length - inset - 0.3
        or bed_width > tongue_width
    ):
        raise ValueError(
            "The cargo bed must fit on the tongue, clear the pin head and leave the dot free on the rear edge"
        )
    for plate in (platform, tongue):
        corners = [plate.matrix_world @ vertex.co for vertex in plate.data.vertices]
        mesh_bore = min(vertex.xy.length for vertex in corners)
        if not isclose(mesh_bore, pin_bore, abs_tol=0.001):
            raise ValueError(f"{plate.name} bore measured {mesh_bore:.3f} cm")
    poses = []
    moving_parts = set(bpy.context.scene.objects) - before
    clearance = ruler_gap = float("inf")
    finishes = []
    for offset in d["start_offsets"]:
        angle = asin(offset / d["dot_x"])
        transform = Matrix.Rotation(angle, 4, "Z")
        leading_edge = min((transform @ (obj.matrix_world @ v.co)).x for obj in moving_parts for v in obj.data.vertices)
        clearance = min(clearance, leading_edge - (car_x + d["car"][0] / 2 + 0.07))
        near = [transform @ (obj.matrix_world @ v.co) for obj in moving_parts for v in obj.data.vertices]
        beside = min((point.x for point in near if point.y > ruler_edge - 0.1), default=float("inf"))
        ruler_gap = min(ruler_gap, beside)
        dot_offset = (transform @ Vector((d["dot_x"], 0, tongue_top))).y
        growth = exp(d["reverse_distance"] / d["axle_x"])
        finishes.append(f"{d['dot_x'] * sin(2 * atan(tan(angle / 2) * growth)):.1f}")
        if clearance <= 0 or ruler_gap <= 0 or not isclose(offset, dot_offset, abs_tol=0.0001):
            raise ValueError("Each start must meet its dot offset while clearing the towing car and the ruler")
        poses.append(f"{degrees(angle):.2f}°")
    for obj in moving_parts:
        obj.matrix_world = Matrix.Rotation(asin(1 / d["dot_x"]), 4, "Z") @ obj.matrix_world
    print(
        f"Cargo bed {bed_length:g} × {bed_width:g} × {bed_height:g} cm. Clearance at starts {clearance:.2f} cm to the car, {ruler_gap:.2f} cm to the ruler."
    )
    print(f"Start angles {', '.join(poses)} for a dot {d['dot_x']:g} cm behind the pin.")
    print(f"Dot offsets after a {d['reverse_distance']:g} cm reverse without slip {', '.join(finishes)} cm.")
    print(
        f"Skewer {shaft_length:g} cm in {straw_length:g} cm sleeve. Wheel end gap {gap:.2f} cm. Pin allowance {pin_bore - pin:.2f} cm. Skewer end {hidden:.2f} cm inside the cap rim."
    )
    light((-12, -16, 22), (0, 0, 1), 5200, 15)
    light((10, 13, 16), (0, 0, 1), 3300, 13)
