"""Model the cardboard chassis on a level test lane.

Purpose: Check the wheel contacts and clearances of two fixed axles with matching or unequal rear wheels.
Scope: Static wheel contacts, dimensions in centimetres.
Usage: Run make model box-chassis.
Outputs: Blender scene and geometric values for each wheel setting.
Failure: Raise if a wheel, straw or box does not fit or a wheel misses its expected height above the floor.
Used by: The model and render workflow for the lab.
"""

from math import atan, cos, pi, sin

import bpy
from geometry import check_length, flat_disc, mesh_extent, plan_stroke
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material


def _axial(
    name: str, loc: tuple, radius: float, length: float, roll: float, finish: bpy.types.Material
) -> bpy.types.Object:
    """Place a wheel, sleeve or axle parallel to its working axle line."""
    part = flat_disc(name, loc, radius, length, finish)
    part.rotation_euler.x = pi / 2 + roll
    return part


def _check_fit(d: dict) -> None:
    """Reject sizes that jam a wheel, a straw or the box."""
    length, width, _ = d["box"]
    gap = (d["track"] - d["wheel_thickness"] - d["sleeve_length"]) / 2
    check_length("Gap between wheel and straw", gap, 0.3)
    if not 0 < d["small_radius"] < d["wheel_radius"]:
        raise ValueError("Supply both a large and a slightly smaller rear wheel")
    if not width < d["sleeve_length"] < d["axle_length"]:
        raise ValueError("Wheels must clear the box")
    if not d["axle_radius"] < d["straw_inner"] < d["straw_radius"]:
        raise ValueError("The axle must turn freely inside the straw")
    if not 2 * d["wheel_radius"] < d["axle_separation"] < length:
        raise ValueError("The axle spacing must leave clear space between wheels")


def _poses(d: dict, left: float, right: float) -> tuple[float, float, float, float]:
    """Return the roll, both axle heights and the front wheel clearance for one pair of rear wheels."""
    big, track = d["wheel_radius"], d["track"]
    roll = atan((right - left) / track)
    rear = (left + right) / 2 * cos(roll)
    # The front axle shares the roll of the body, so its lower wheel alone touches the floor.
    front = big * cos(roll) + track / 2 * abs(sin(roll))
    return roll, rear, front, track * abs(sin(roll))


def assemble() -> None:
    """Check all three rear wheel sets and render the small wheel on the left."""
    d = dimensions()
    _check_fit(d)
    length, width, height = d["box"]
    track, big, small = d["track"], d["wheel_radius"], d["small_radius"]
    axle_x = d["axle_separation"] / 2
    for name, left, right in (("matching", big, big), ("small left", small, big), ("small right", big, small)):
        roll, _, _, lift = _poses(d, left, right)
        turns = f"{track * (left + right) / 2 / abs(right - left):.0f} cm" if left != right else "straight"
        print(f"Rear {name}: roll {roll * 180 / pi:+.2f} deg, front lift {lift * 10:.1f} mm, ideal rear arc {turns}")
    print(f"One turn: large {2 * pi * big:.2f} cm, small {2 * pi * small:.2f} cm")

    # Local +y is the left side of a car that travels along +x.
    roll, rear, front, lift = _poses(d, small, big)
    kraft = material("Kraft cardboard chassis", (0.50, 0.30, 0.13), (6, 14, 14), 0.014)
    blue = material("Blue cardboard wheels", (0.036, 0.28, 0.63), (9, 9, 22), 0.009)
    red = material("Red cardboard wheel", (0.70, 0.09, 0.05), (9, 9, 22), 0.009)
    tape = material("Yellow tape", (0.83, 0.57, 0.035), (12, 12, 12), 0.003)
    wood = material("Bamboo axles", (0.65, 0.43, 0.22), (21, 1, 21), 0.005)
    green = material("Teal paper straw", (0.05, 0.43, 0.40), (9, 9, 9), 0.006)
    brass = material("Brass coin", (0.75, 0.50, 0.12), (9, 9, 9), 0.002)
    ink = material("Teal pencil arrow", (0.02, 0.16, 0.15), (9, 9, 9), 0)
    lowest = []
    # The positive model rotation about x lifts +y, while the small left wheel lowers it.
    tilt = -roll
    for x, axle_height, sides in ((-axle_x, rear, (big, small)), (axle_x, front, (big, big))):
        _axial("Skewer axle", (x, 0, axle_height), d["axle_radius"], d["axle_length"], tilt, wood)
        _axial("Straw bearing", (x, 0, axle_height), d["straw_radius"], d["sleeve_length"], tilt, green)
        for side, radius in zip((-1, 1), sides, strict=True):
            y = side * track / 2
            centre = (x, y * cos(tilt), axle_height + y * sin(tilt))
            wheel = _axial("Card wheel", centre, radius, d["wheel_thickness"], tilt, red if radius == small else blue)
            lowest.append(mesh_extent(wheel, 2)[0] + d["wheel_thickness"] / 2 * abs(sin(tilt)))
            y = side * (track / 2 + d["wheel_thickness"] / 2 + 0.25)
            _axial("Tape collar", (x, y * cos(tilt), axle_height + y * sin(tilt)), 0.32, 0.5, tilt, tape)
    for measured, expected in zip(lowest, (0, 0, lift, 0), strict=True):
        if abs(measured - expected) > 0.005:
            raise ValueError(f"Wheel height {measured:.3f} cm, expected {expected:.3f} cm")

    body = [box("Box chassis", (0, 0, d["straw_radius"] + height / 2), (length, width, height), kraft, 0.025)]
    lid = d["straw_radius"] + height
    stack = d["coins_per_stack"] * d["coin_thickness"]
    for side in (-1, 1):
        for i in range(d["coins_per_stack"]):
            level = lid + (i + 0.5) * d["coin_thickness"]
            place = (-axle_x, side * d["coin_offset"], level)
            body.append(flat_disc("Brass coin", place, d["coin_radius"], d["coin_thickness"] * 0.94, brass))
        body.append(box("Tape tail", (-axle_x, side * 3.0, lid + 0.02), (0.9, 1.0, 0.03), tape, 0))
        body.append(box("Tape edge", (-axle_x, side * 2.5, lid + stack / 2), (0.9, 0.03, stack + 0.04), tape, 0))
    body.append(box("Tape over coins", (-axle_x, 0, lid + stack + 0.015), (0.9, 5.0, 0.03), tape, 0))
    body.append(box("Nose line", (length / 2 + 0.006, 0, d["straw_radius"] + height / 2), (0.02, 0.12, height), ink, 0))
    for name, place, size, turn in (
        ("Arrow shaft", (4, 0, lid + 0.01), (4, 0.16, 0.02), 0),
        ("Arrow left", (5.3, 0.62, lid + 0.01), (1.9, 0.16, 0.02), -pi / 4),
        ("Arrow right", (5.3, -0.62, lid + 0.01), (1.9, 0.16, 0.02), pi / 4),
    ):
        mark = box(name, place, size, ink, 0)
        mark.rotation_euler.z = turn
        body.append(mark)
    # Place the rigid body on both axle centres.
    pitch = atan((front - rear) / d["axle_separation"])
    pose = (
        Matrix.Translation((0, 0, (front + rear) / 2)) @ Matrix.Rotation(-pitch, 4, "Y") @ Matrix.Rotation(tilt, 4, "X")
    )
    bpy.context.view_layer.update()
    for part in body:
        part.matrix_world = pose @ part.matrix_world

    floor = material("Pale wood floor", (0.62, 0.55, 0.44), (2, 12, 12), 0.004)
    box("Floor", (0, 0, -1), (100, 84, 2), floor, 0.08)
    plan_stroke("Lane centre", (-40, 0), (40, 0), 0.012, tape, width=0.9)
    for position, power in [((-20, 14, 31), 4800), ((15, -17, 26), 2400)]:
        light(position, Vector((0, 0, 3)), power, 22)
