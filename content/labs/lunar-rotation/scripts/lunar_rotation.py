"""Build the chair, floor marks and closed door for the walking model of lunar rotation.

Purpose: Check the evenly spaced walking stations against the chair footprint and a fixed direction towards the door wall.
Scope: Read centimetres from out/geometry.json and place a household chair inside a circular route. The checked headings
    are ideal inward directions. The scene gives no information about walking speed, balance or the actual floor.
Usage: Run make model lunar-rotation or make render lunar-rotation from the repository root.
Outputs: Populate the Blender scene for the opening illustration and report distances and headings at the trial stops.
Failure: Raise ValueError if the chair cannot fit, a mark crosses an obstacle or the stations do not give one full turn.
Used by: tools/studio.py from the isolated lab directory prepared by tools/build.py.
"""

from math import degrees, hypot, isclose

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _chair(d):
    """Build a wooden classroom chair, with its back towards the door."""
    wood = material("Honey birch", (0.50, 0.26, 0.085), (15, 15, 0.2), 0.013)
    paint = material("Jade painted seat", (0.022, 0.37, 0.31), (6, 6, 6), 0.016)
    w, depth, seat, back, leg = (
        d[key] for key in ("chair_width", "chair_depth", "seat_height", "back_height", "leg_width")
    )
    top = box("Chair seat", (0, 0, seat - 1.1), (w, depth, 2.2), paint, 0.9)
    feet = []
    for side in (-1, 1):
        for end in (-1, 1):
            x = side * (w / 2 - leg)
            y = end * (depth / 2 - leg)
            h = back - 2.4 if end == 1 else seat - 2.2
            feet.append(box("Chair leg and upright", (x, y, h / 2), (leg, leg, h), wood, 0.48))
        box("Side stretcher", (side * (w / 2 - leg), 0, 17), (leg - 0.6, depth - 2 * leg, 2.3), wood, 0.35)
    box("Front apron", (0, -depth / 2 + leg, seat - 4.2), (w - leg, 2.3, 5), wood, 0.4)
    for z, h in [(back - 5.2, 10.4), (back - 17.4, 4)]:
        box("Chair back", (0, depth / 2 - leg, z), (w - 0.8, 2.4, h), paint, 0.84)
    return top, feet


def _room(d):
    """Put the stationary landmark behind the far mark and light the walking area."""
    floor = material("Warm maple floor", (0.53, 0.33, 0.16), (0.26, 7, 0.25), 0.017)
    wall = material("Pale blue wall", (0.48, 0.63, 0.70), (6, 6, 6), 0.007)
    door = material("Slate blue door", (0.16, 0.27, 0.43), (17, 0.29, 0.13), 0.015)
    rail = material("Ivory trim", (0.85, 0.81, 0.68), (11, 11, 11), 0.007)
    knob = material("Brass knob", (0.82, 0.52, 0.13), (11, 11, 11), 0.003, 0.27)
    y, width = d["door_distance"], d["door_width"]
    box("Room floor", (0, 0, -1), (356, 308, 2), floor, 0.15)
    box("Door wall", (0, y + 2.5, 120), (356, 4, 240), wall, 0.12)
    box("Skirting", (0, y + 0.28, 4), (356, 1.4, 8), rail, 0.3)
    leaf = box("Closed blue door", (0, y - 0.4, 100), (width, 2.0, 200), door, 0.34)
    for side in (-1, 1):
        box("Vertical trim", (side * (width + 4.6) / 2, y - 0.8, 101), (4.6, 2, 202), rail, 0.39)
    box("Upper trim", (0, y - 0.8, 202), (width + 9.2, 2, 4.6), rail, 0.39)
    for z in (51, 147):
        box("Inset door panel", (0, y - 1.46, z), (width - 16, 0.16, 82), door, 0.06)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=2.2, location=(width * 0.36, y - 3.4, 98))
    handle = bpy.context.object
    handle.name = "Door knob"
    handle.data.materials.append(knob)
    for face in handle.data.polygons:
        face.use_smooth = True
    target = Vector((0, 0, 16))
    light((-58, -45, 136), target, 75000, 98)
    light((108, 25, 106), target, 29000, 75)
    return leaf


def assemble() -> None:
    """Check the four marks and the inward heading through a complete lap."""
    d = dimensions()
    seat, feet = _chair(d)
    door = _room(d)
    tape = material("Golden floor tape", (0.95, 0.71, 0.12), (10, 10, 10), 0.004)
    radius = d["orbit_radius"]
    markers = [
        box(f"Floor mark {name}", (x, y, 0.025), (width, depth, 0.05), tape, 0.025)
        for name, x, y, width, depth in [
            ("A", 0, -radius, d["marker_width"], d["marker_depth"]),
            ("B", radius, 0, d["marker_depth"], d["marker_width"]),
            ("C", 0, radius, d["marker_width"], d["marker_depth"]),
            ("D", -radius, 0, d["marker_depth"], d["marker_width"]),
        ]
    ]
    bpy.context.view_layer.update()
    if any(
        not isclose(min((leg.matrix_world @ v.co).z for v in leg.data.vertices), 0, abs_tol=0.00001) for leg in feet
    ):
        raise ValueError("The four legs must sit on the floor")
    footprint = max(hypot(v.x, v.y) for v in (seat.matrix_world @ corner.co for corner in seat.data.vertices))
    wall_y = min((door.matrix_world @ corner.co).y for corner in door.data.vertices)
    inner_marker = radius - d["marker_depth"] / 2
    outside_marker = radius + d["marker_depth"] / 2
    if inner_marker - footprint <= 30 or wall_y - outside_marker <= 30:
        raise ValueError("Keep the mark centres at least 30 cm clear of chair and door geometry")
    print(f"Chair footprint radius {footprint:.2f} cm; mark edges clear chair by {inner_marker - footprint:.2f} cm")
    print(f"Far mark edge clears the closed door by {wall_y - outside_marker:.2f} cm")
    headings = []
    for mark in markers:
        position = mark.location.to_2d()
        if not isclose(position.length, radius, abs_tol=0.00001):
            raise ValueError("Each tape mark must be the same distance from the chair")
        headings.append(-position.normalized())
    reference = Vector((0, 1))
    turned = 0.0
    for name, earlier, heading in zip(("B", "C", "D", "A"), headings, headings[1:] + headings[:1], strict=True):
        increment = degrees(earlier.angle_signed(heading))
        if not isclose(increment, -90, abs_tol=0.00001):
            raise ValueError("A quarter orbit must give a quarter turn in the same direction")
        turned -= increment
        relative = degrees(heading.angle(reference))
        print(f"{name}: accumulated turn {turned:.0f}°, orientation {relative:.0f}° from door-wall normal")
    if not isclose(turned, 360, abs_tol=0.00005):
        raise ValueError("The full orbit must produce one full turn")
