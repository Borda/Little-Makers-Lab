"""Check a reversible felt brake and parking bay for a model toy car.

Purpose: Verify brake clearance in the flipped position and tyre contact in the engaged position.
Scope: Read centimetres from out/geometry.json. Represent a toy chassis with exposed wheels and a removable
    card strip held by masking tape. Check the ramp separately from the play area.
Usage: Run make model felt-brake or make lab felt-brake from the repository root.
Outputs: Report the pad positions, ramp fit and parking bay clearance. Show the car parked on plank flooring.
Failure: Raise ValueError when the pad misses its tyre, the flipped card interferes, or the ramp or bay is too small.
Used by: tools/studio.py during local geometry checks and illustrated opening builds.
"""

from math import asin, isclose, pi, sqrt

import bpy
from geometry import mesh_object
from studio import box, dimensions, light, material


def _slab(name: str, profile: list, width: float, floor: float, finish: bpy.types.Material) -> None:
    """Extrude one side profile of the cab across the car."""
    count = len(profile)
    vertices = [(x, side * width / 2, floor + z) for side in (-1, 1) for x, z in profile]
    faces = [tuple(range(count)), tuple(range(2 * count - 1, count - 1, -1))]
    faces += [(i, count + i, count + (i + 1) % count, (i + 1) % count) for i in range(count)]
    part = mesh_object(name, vertices, faces, finish)
    if name == "Cab":
        edge = part.modifiers.new("Rounded edges", "BEVEL")
        edge.width, edge.segments = 0.18, 4


def assemble() -> None:
    """Measure the brake states and show the engaged car inside the parking bay."""
    d = dimensions()
    body_length, body_width, body_height = d["chassis"]
    radius, tyre_width = d["wheel_diameter"] / 2, d["wheel_width"]
    pad_length, pad_width, pad_height = d["pad"]
    strip_width, strip_length, strip_height = d["strip"]
    hub_y = (body_width + tyre_width) / 2 + d["wheel_gap"]
    rear = -d["axle_spacing"] / 2
    cap_depth = 0.15
    red = material("Red toy paint", (0.72, 0.09, 0.055), (14, 14, 14), 0.003)
    cream = material("Cream paperboard and hubs", (0.91, 0.78, 0.55), (21, 21, 21), 0.005)
    tape = material("Ochre masking tape", (0.92, 0.56, 0.11), (19, 19, 19), 0.002)
    felt = material("Green felt", (0.23, 0.58, 0.1), (12, 18, 30), 0.014)
    tyre = material("Rubber tyre", (0.047, 0.051, 0.064), (22, 22, 22), 0.006)
    window = material("Toy window", (0.07, 0.29, 0.41), (4, 4, 4), 0.001)

    deck_z = 2 * radius + pad_height
    box("Toy frame", (0, 0, deck_z - body_height / 2), d["chassis"], red, 0.18)
    _slab("Cab", [(-1.9, 0), (4.1, 0), (2.4, 1.9), (-1.1, 1.9)], 4.4, deck_z, red)
    for name, x0, x1 in (("Rear side window", -0.95, 0.5), ("Front side window", 0.8, 2.75)):
        # Both windows follow the slope of the nearest pillar.
        lean0, lean1 = (0.35, 0) if x0 < 0 else (0, -0.72)
        _slab(name, [(x0, 0.7), (x1, 0.7), (x1 + lean1, 1.55), (x0 + lean0, 1.55)], 4.46, deck_z, window)
    _slab("Windscreen", [(3.45, 0.72), (3.5, 0.75), (2.76, 1.58), (2.71, 1.55)], 3.6, deck_z, window)
    brake_wheel = None
    for x in (rear, -rear):
        support_height = deck_z - body_height - radius
        box("Axle mount", (x, 0, radius + support_height / 2), (0.8, 3.8, support_height + 0.4), tyre, 0.08)
        bpy.ops.mesh.primitive_cylinder_add(
            radius=0.25, depth=2 * hub_y, location=(x, 0, radius), rotation=(pi / 2, 0, 0)
        )
        bpy.context.object.data.materials.append(cream)
        for side in (-1, 1):
            wheel_y = side * hub_y
            bpy.ops.mesh.primitive_cylinder_add(
                vertices=64, radius=radius, depth=tyre_width, location=(x, wheel_y, radius), rotation=(pi / 2, 0, 0)
            )
            wheel = bpy.context.object
            wheel.data.materials.append(tyre)
            if x == rear and side == -1:
                brake_wheel = wheel
            bpy.ops.mesh.primitive_cylinder_add(
                radius=0.82,
                depth=cap_depth,
                location=(x, wheel_y + side * tyre_width / 2, radius),
                rotation=(pi / 2, 0, 0),
            )
            bpy.context.object.data.materials.append(cream)

    # Peeling the tape lets the card flip across its long axis. Its empty face still rests on the same deck.
    strip_centre = -hub_y - pad_width / 2 + strip_length / 2
    anchor_y = strip_centre + strip_length / 2
    strip = box("Reversible brake paddle", (rear, strip_centre, deck_z + strip_height / 2), d["strip"], cream, 0.02)
    box(
        "Removable anchor tape",
        (rear, anchor_y - 0.2, deck_z + strip_height),
        (2.15, 1, 0.03),
        tape,
        0.008,
    )
    pad = box("Felt pad", (rear, -hub_y, deck_z - pad_height / 2), d["pad"], felt, 0)
    bpy.context.view_layer.update()
    if brake_wheel is None:
        raise ValueError("An exposed rear wheel is needed under the felt")
    tyre_points = [brake_wheel.matrix_world @ vertex.co for vertex in brake_wheel.data.vertices]
    tyre_top = max(vertex.z for vertex in tyre_points)
    tyre_near = max(vertex.y for vertex in tyre_points)
    pad_bottom = pad.location.z - pad.dimensions.z / 2
    clearance = pad_bottom - tyre_top
    resting_length = anchor_y + body_width / 2
    if not isclose(clearance, 0, abs_tol=0.0001) or pad_width > tyre_width or pad_length > strip_width:
        raise ValueError("The felt face should fit centred on the top of the exposed tyre")
    if not 1 <= resting_length <= body_width or tyre_near >= -body_width / 2:
        raise ValueError("Leave a taped length on the deck and side clearance for the tyre")
    # After the flip, the bottom of the card is the lowest surface above the wheel.
    gap = strip.location.z - strip.dimensions.z / 2 - tyre_top
    if gap <= 0:
        raise ValueError("The flipped brake strip must clear the tyre")
    print(
        f"Felt {pad_width:g} cm across {tyre_width:g} cm tyre: contact {abs(clearance):.2f} cm, free gap {gap:.2f} cm"
    )

    ramp_length, ramp_width, ramp_thickness = d["ramp"]
    car_width = 2 * hub_y + tyre_width + cap_depth
    rise = d["rise"]
    board = material("Kraft ramp", (0.44, 0.27, 0.14), (22, 22, 22), 0.01)
    incline = box("Ramp", (-26, 0, rise / 2 - ramp_thickness / 2), d["ramp"], board, 0)
    incline.rotation_euler.y = asin(rise / ramp_length)
    bpy.context.view_layer.update()
    corners = [incline.matrix_world @ vertex.co for vertex in incline.data.vertices]
    if ramp_width <= car_width or not isclose(max(v.z for v in corners), rise, abs_tol=0.01):
        raise ValueError("The ramp should have the stated rise and be wider than both wheels")
    incline.hide_render = True
    print(f"Ramp: {rise:g} cm rise, {ramp_width:g} cm width, {sqrt(ramp_length**2 - rise**2):.2f} cm horizontal run")

    bay_length, bay_width = d["parking_bay"]
    tape_width = 0.22
    corner_length = 1.0
    if bay_length <= body_length + tape_width or bay_width - 2 * corner_length <= car_width:
        raise ValueError("The car and its rolling lane should fit between the tape corners")
    for x_sign in (-1, 1):
        for y_sign in (-1, 1):
            x, y = x_sign * bay_length / 2, y_sign * bay_width / 2
            box(
                "Bay corner along lane",
                (x - x_sign * corner_length / 2, y, 0.009),
                (corner_length, tape_width, 0.018),
                tape,
                0.008,
            )
            # Meet the long tape at its edge so the two faces render cleanly at the joint.
            box(
                "Bay corner across lane",
                (x - x_sign * tape_width / 2, y - y_sign * (corner_length + tape_width / 2) / 2, 0.009),
                (tape_width, corner_length - tape_width / 2, 0.018),
                tape,
                0.008,
            )
    print(f"Parking bay: {bay_length:g} × {bay_width:g} cm; car: {body_length:g} × {car_width:.2f} cm")

    wood = [
        material("Honey oak", (0.55, 0.32, 0.15), (0.16, 11, 18), 0.014),
        material("Light oak", (0.62, 0.38, 0.18), (0.16, 11, 18), 0.012),
        material("Natural oak", (0.50, 0.29, 0.14), (0.16, 11, 18), 0.016),
    ]
    box("Subfloor under plank seams", (0, 0, -0.69), (110, 110, 1), wood[2], 0)
    for row in range(-4, 5):
        for plank in range(-2, 3):
            # Offset the end joints so the floor reads as individual planks in the close view.
            x = 25 * plank + 8 * (row % 2) + 3
            box("Floor plank", (x, 5 * row + 1, -0.09), (24.96, 4.96, 0.18), wood[(row + plank) % 3], 0.025)
    light((-18, -20, 33), (0, 0, 3), 6500, 17)
    light((17, 21, 22), (0, 0, 4), 4500, 18)
