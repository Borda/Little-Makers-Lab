"""Build the ready-made electric car and check its placement on a metre course.

Purpose: Give the lab opening a recognisable small motorised classroom car with closed housing, switch and wheels.
Scope: Dimensions are in centimetres. The test marks are one metre apart. Inspect the same static car at the two
    endpoints. Motor behaviour, traction, reaction time and driving speed remain outside the scope of the model.
Usage: Run make model electric-car or make render electric-car from the repository root.
Outputs: Populate the Blender studio and print the verified course length, endpoint alignment and wheel clearances.
Failure: Raise an error if wheels contact the shell or miss the floor or if the nose misses a timing line.
Used by: The lab builder via tools/studio.py.
"""

from math import isclose, pi

import bpy
from mathutils import Vector
from playroom import floorboards
from studio import box, dimensions, light, material


def _cylinder(name, location, radius, width, finish):
    """Make a wheel part or axle with its length across the car."""
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=64, radius=radius, depth=width, location=location, rotation=(pi / 2, 0, 0)
    )
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(finish)
    for face in obj.data.polygons:
        face.use_smooth = len(face.vertices) == 4
    return obj


def _bounds(obj):
    """Measure world-space limits from an object's bounding mesh."""
    points = [obj.matrix_world @ Vector(vertex) for vertex in obj.bound_box]
    return tuple((min(axis), max(axis)) for axis in zip(*points))


def _build_car(d, center):
    """Make the closed motor car and its four independently checked wheels."""
    length, _, thickness = d["body"]
    clearance = d["chassis_clearance"]
    radius, tyre_width = d["wheel_radius"], d["wheel_width"]
    axle_span, wheelbase = d["wheel_center_span"], d["wheelbase"]
    ocean = material("Ocean blue plastic", (0.008, 0.39, 0.65), (8, 8, 8), 0.009)
    amber = material("Orange molded shell", (0.93, 0.22, 0.035), (9, 9, 9), 0.007)
    grip = material("Rubber tyre", (0.036, 0.055, 0.07), (16, 16, 16), 0.014)
    silver = material("Pale hub plastic", (0.73, 0.80, 0.84), (9, 9, 9), 0.003)
    car = [box("Chassis", (center, 0, clearance + thickness / 2), d["body"], ocean, 0.31)]
    car.append(box("Motor cover", (center - 1.3, 0, 4.53), (12.35, 7.65, 2.35), amber, 0.52))
    car.append(box("Sealed cover line", (center - 2.2, 0, 5.55), (7.5, 6.35, 0.38), ocean, 0.18))
    car.append(box("Inset switch", (center - 4.15, 0, 5.82), (1.7, 1.2, 0.29), grip, 0.09))
    car.append(box("Switch slider", (center - 4.36, 0, 6.00), (0.75, 0.78, 0.18), silver, 0.06))
    for sign in (-1, 1):
        car.append(
            box("Front reflector", (center + length / 2 - 0.23, sign * 2.85, 3.38), (0.42, 1.5, 0.33), silver, 0.11)
        )

    wheels = []
    for axle in (center - wheelbase / 2, center + wheelbase / 2):
        car.append(_cylinder("Axle", (axle, 0, radius), 0.27, axle_span, silver))
        for side in (-1, 1):
            y = side * axle_span / 2
            wheel = _cylinder("Tyre", (axle, y, radius), radius, tyre_width, grip)
            wheels.append(wheel)
            car.append(wheel)
            car.append(_cylinder("Blue rim", (axle, y + side * tyre_width / 2, radius), radius * 0.73, 0.13, ocean))
            car.append(
                _cylinder("Hub cap", (axle, y + side * (tyre_width / 2 + 0.08), radius), radius * 0.48, 0.14, silver)
            )
    return car, wheels


def assemble() -> None:
    """Check clearance and identical nose crossings at the two tape lines."""
    d = dimensions()
    length, width, _ = d["body"]
    travel, marker_width = d["travel"], d["mark_width"]
    start, finish = -travel / 2, travel / 2
    ivory = material("Matte neutral tape", (0.91, 0.87, 0.72), (8, 8, 18), 0.012)
    green = material("Muted green tape", (0.07, 0.30, 0.30), (8, 8, 18), 0.012)
    navy = material("Finish squares", (0.051, 0.16, 0.20), (8, 8, 18), 0.012)
    floorboards()
    first = box("Start tape", (start, 0, 0.008), (3, marker_width, 0.016), green, 0.006)
    second = box("Finish tape", (finish, 0, 0.008), (5, marker_width, 0.016), ivory, 0.006)
    for row in range(2):
        for column in range(7):
            if (row + column) % 2:
                box(
                    "Finish square",
                    (finish + (row - 0.5) * 2.5, -marker_width / 2 + 2 + 4 * column, 0.020),
                    (2.5, 4, 0.008),
                    navy,
                    0.002,
                )

    car, wheels = _build_car(d, start - length / 2)
    gap = (d["wheel_center_span"] - d["wheel_width"] - width) / 2
    if gap <= 0 or d["wheelbase"] + 2 * d["wheel_radius"] > length:
        raise ValueError("The four tyres must fit within the car length and clear the shell")

    def check_pose(marker):
        """Measure the car at one identical nose-to-line crossing."""
        bpy.context.view_layer.update()
        marker_x = sum(_bounds(marker)[0]) / 2
        nose = max(_bounds(part)[0][1] for part in car)
        if not isclose(nose, marker_x, abs_tol=0.00001):
            raise ValueError("Align the nose with the centre of the track mark")
        for wheel in wheels:
            _, (near, far), (bottom, _) = _bounds(wheel)
            clearance = min(abs(near), abs(far)) - width / 2
            if not (
                isclose(bottom, 0, abs_tol=0.00001) and clearance > 0 and max(abs(near), abs(far)) < marker_width / 2
            ):
                raise ValueError("Tyres must touch the floor, clear the body and fit between the tape ends")
        return marker_x

    start_x = check_pose(first)
    for part in car:
        part.location.x += travel
    finish_x = check_pose(second)
    if not isclose(finish_x - start_x, travel, abs_tol=0.00001):
        raise ValueError("The verified crossings must be a metre apart")
    for part in car:
        part.location.x -= travel
    print(f"Three runs share a {finish_x - start_x:.2f} cm course, nose aligned and tyre clearance {gap:.2f} cm")

    light((-72, -39, 45), (-47, 0, 2), 17000, 38)
    light((17, 26, 40), (16, 0, 2), 11500, 44)
