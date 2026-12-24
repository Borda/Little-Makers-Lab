"""Lean a baking tray on a wall above a towel with two toys and a spray bottle.

Purpose: Check the lean, the contacts, the spray distance and the room for separate mist patches on each half.
Scope: Work in centimetres from the prepared geometry. Spray, clinging and running drops are not simulated.
Usage: Run make model window-drop-race or make render window-drop-race from the repository root.
Outputs: Print measurements and leave the dry tray, towel, toys, bottle, table and wall in the shared studio.
Failure: Raise ValueError for a floating tray, a short towel, overlapping patches or toys that are too small.
Used by: The studio for the opening of the card and the chapter preview.
"""

from math import cos, pi, radians, sin

import bpy
from geometry import check_length, mesh_bounds, smooth_cylinder
from mathutils import Matrix
from studio import box, dimensions, light, material


def _ball(name: str, place: tuple, size: tuple, finish: bpy.types.Material) -> bpy.types.Object:
    """Add a smooth ellipsoid with the given half axes."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=1, location=place)
    ball = bpy.context.object
    ball.name = name
    ball.scale = size
    ball.data.materials.append(finish)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    for face in ball.data.polygons:
        face.use_smooth = True
    return ball


def _tray(d: dict) -> float:
    """Build the tray upright, lean it back on its lower edge and return the place of the wall."""
    width, height, rim = d["tray_width"], d["tray_height"], d["tray_rim"]
    dark = material("Dark enamel", (0.10, 0.16, 0.22), (5, 5, 5), 0.002)
    parts = [box("Tray floor", (0, 0.15, height / 2), (width, 0.3, height), dark, 0.12)]
    for side in (-1, 1):
        parts.append(
            box("Tray side", (side * (width - 0.4) / 2, -rim / 2 + 0.15, height / 2), (0.4, rim, height), dark, 0.18)
        )
        z = height / 2 + side * (height - 0.4) / 2
        parts.append(box("Tray end", (0, -rim / 2 + 0.15, z), (width, rim, 0.4), dark, 0.18))
    lean = radians(d["lean_degrees"])
    pose = Matrix.Rotation(-lean, 4, "X")
    for part in parts:
        part.matrix_world = pose @ part.matrix_world
    bpy.context.view_layer.update()
    lowest = min((part.matrix_world @ v.co).z for part in parts for v in part.data.vertices)
    for part in parts:
        part.matrix_world = Matrix.Translation((0, 0, -lowest)) @ part.matrix_world
    bpy.context.view_layer.update()
    corners = [part.matrix_world @ v.co for part in parts for v in part.data.vertices]
    check_length("Lower edge above the towel", min(p.z for p in corners), 0)
    wall = max(p.y for p in corners)
    if max(p.z for p in corners if p.y > wall - 0.5) < height * cos(lean) - 1:
        raise ValueError("The tray must touch the wall with its upper edge")
    return wall


def _bear(x: float, y: float, height: float) -> list[bpy.types.Object]:
    """Seat a plastic bear that faces the viewer."""
    fur = material("Brown plastic toy", (0.55, 0.28, 0.12), (6, 6, 6), 0.004)
    cream = material("Cream plastic toy", (0.92, 0.80, 0.60), (6, 6, 6), 0.003)
    black = material("Black plastic beads", (0.02, 0.025, 0.03), (6, 6, 6), 0.001)
    k = height / 8
    shapes = [
        ("Body", (0, 0, 2.2), (2, 1.7, 2.2), fur),
        ("Belly", (0, -0.75, 2.1), (1.3, 1.1, 1.5), cream),
        ("Head", (0, -0.1, 5.4), (2, 1.75, 1.8), fur),
        ("Muzzle", (0, -1.5, 5.0), (0.85, 0.7, 0.65), cream),
        ("Nose", (0, -2.1, 5.25), (0.32, 0.22, 0.22), black),
        *[("Ear", (s * 1.45, 0, 7.15), (0.85, 0.5, 0.85), fur) for s in (-1, 1)],
        *[("Eye", (s * 0.72, -1.58, 5.85), (0.2, 0.16, 0.22), black) for s in (-1, 1)],
        *[("Arm", (s * 1.95, -0.6, 3), (0.65, 0.75, 1.3), fur) for s in (-1, 1)],
        *[("Leg", (s * 1.35, -1.7, 0.85), (0.85, 1.3, 0.85), fur) for s in (-1, 1)],
    ]
    return [
        _ball(f"Bear {n}", (x + a * k, y + b * k, c * k), tuple(v * k for v in size), m)
        for n, (a, b, c), size, m in shapes
    ]


def _car(x: float, y: float) -> list[bpy.types.Object]:
    """Park a toy car sideways in front of the tray, on four wheels."""
    red = material("Red plastic toy", (0.75, 0.07, 0.05), (6, 6, 6), 0.003)
    pane = material("Pale blue plastic toy", (0.62, 0.80, 0.90), (6, 6, 6), 0.002)
    tyre = material("Dark rubber", (0.05, 0.06, 0.08), (8, 8, 8), 0.004)
    hub = material("White plastic toy", (0.88, 0.90, 0.92), (6, 6, 6), 0.002)
    parts = [
        box("Car body", (x, y, 2), (8, 3.6, 2), red, 0.55),
        box("Car cabin", (x + 0.3, y, 3.6), (4.6, 3.2, 2), red, 0.6),
        box("Side windows", (x + 0.3, y, 3.6), (3.7, 3.26, 1.1), pane, 0.12),
        box("Front windows", (x + 0.3, y, 3.6), (4.66, 2.5, 1.1), pane, 0.12),
    ]
    for dx in (-2.4, 2.4):
        for side in (-1, 1):
            for name, radius, depth, finish in (("Tyre", 1.1, 0.8, tyre), ("Hub", 0.5, 0.9, hub)):
                wheel = smooth_cylinder(name, (0, 0, 0), radius, depth, finish, sides=48)
                wheel.matrix_world = Matrix.Translation((x + dx, y + side * 1.6, 1.1)) @ Matrix.Rotation(pi / 2, 4, "X")
                parts.append(wheel)
    return parts


def _sprayer(d: dict, x: float, y: float) -> None:
    """Stand the bottle on the table with its nozzle towards the tray."""
    radius, tall, top = d["bottle_diameter"] / 2, d["bottle_height"], d["sprayer_height"]
    table = -d["towel_thickness"]
    clear = material("Pale blue plastic bottle", (0.50, 0.74, 0.90), (6, 6, 6), 0.002)
    coral = material("Coral plastic", (0.88, 0.24, 0.16), (6, 6, 6), 0.002)
    cream = material("Cream plastic", (0.95, 0.85, 0.60), (6, 6, 6), 0.002)
    smooth_cylinder("Bottle", (x, y, table + tall / 2 - 1), radius, tall - 2, clear, sides=96)
    _ball("Bottle shoulder", (x, y, table + tall - 2), (radius, radius, 2.2), clear)
    smooth_cylinder("Bottle collar", (x, y, table + tall + 0.6), 1.9, 2, coral, sides=48)
    smooth_cylinder("Spray neck", (x, y, table + tall + 2.4), 1.4, 2.6, coral, sides=48)
    box("Spray head", (x, y + 1.6, table + top - 1.2), (2.4, 8, 2.4), coral, 0.7)
    box("Nozzle", (x, y + 6, table + top - 1.2), (1.5, 1.4, 1.5), cream, 0.2)
    trigger = box("Trigger", (x, y + 3.5, table + top - 4), (1.2, 0.8, 4.4), coral, 0.35)
    trigger.rotation_euler.x = 0.3


def _check_plan(d: dict) -> None:
    """Compare the mist patches, the halves of the tray, the towel and the toys."""
    half, patch = d["tray_width"] / 2, d["patch_diameter"]
    if patch > half - 2 * d["tray_rim"]:
        raise ValueError("One mist patch must fit on its own half of the tray")
    if 4 * pi * (patch / 2) ** 2 > half * d["tray_height"]:
        raise ValueError("One half needs room for four separate patches")
    if d["toy_height"] + patch + 2 * d["tray_rim"] > d["tray_height"] * cos(radians(d["lean_degrees"])):
        raise ValueError("The patch must stay above the toy")
    if d["towel_front"] != d["spray_distance"]:
        raise ValueError("The edge of the towel must show the spray distance")
    if d["challenge_distance"] < 2 * d["spray_distance"]:
        raise ValueError("The challenge must at least double the distance")
    if d["towel_width"] < d["tray_width"] + 5:
        raise ValueError("The towel must reach past both sides of the tray")
    if d["toy_height"] < d["child_mouth"] + 2:
        raise ValueError("The toys must be too large for a child's mouth")


def assemble() -> None:
    """Place the wall, table, towel, tray, toys and bottle and check the contacts."""
    d = dimensions()
    _check_plan(d)
    wall = _tray(d)
    thick = d["towel_thickness"]
    depth = d["towel_front"] + wall - 0.4
    towel = material("Turquoise cotton towel", (0.16, 0.56, 0.52), (22, 22, 22), 0.03)
    stripe = material("White cotton", (0.92, 0.94, 0.94), (22, 22, 22), 0.02)
    centre = -d["towel_front"] + depth / 2
    for layer in (0, 1):
        place = (0, centre, -thick * (0.25 + 0.5 * layer))
        box("Folded towel", place, (d["towel_width"], depth, thick / 2), towel, thick * 0.22)
    for y in (-15, -17):
        box("Woven band", (0, y, 0.01), (d["towel_width"] - 0.6, 0.6, 0.04), stripe, 0.01)

    left, right = d["toy_places"]
    bear = _bear(left, -d["toy_front"], d["toy_height"])
    car = _car(right, -d["toy_front"])
    bpy.context.view_layer.update()
    for name, parts in (("Bear", bear), ("Car", car)):
        low = min((part.matrix_world @ v.co).z for part in parts for v in part.data.vertices)
        if abs(low) > 0.05:
            raise ValueError(f"{name} must stand on the towel, gap {low:.2f} cm")
    tall = max(mesh_bounds(part)[2][1] for part in bear)
    check_length("Bear height", tall, d["toy_height"])
    _sprayer(d, 17, -d["towel_front"] - 9)

    cloth = material("Pale blue cotton cloth", (0.45, 0.66, 0.84), (26, 26, 26), 0.02)
    for layer in range(3):
        box("Folded cloth", (44, -24, -thick + 0.2 + 0.4 * layer), (15, 12, 0.4), cloth, 0.16)
    box(
        "Table",
        (0, wall - 100, -thick - 1),
        (320, 200, 2),
        material("Pale maple table", (0.76, 0.62, 0.43), (0.2, 9, 6), 0.008),
        0.1,
    )
    box(
        "Wall", (0, wall + 1, 60), (320, 2, 160), material("Pale plaster wall", (0.80, 0.86, 0.88), (3, 3, 3), 0.004), 0
    )
    light((-60, -70, 90), (0, -5, 10), 48000, 40)
    light((60, -80, 60), (0, -5, 10), 16000, 50)
    lean = d["tray_height"] * sin(radians(d["lean_degrees"]))
    print(
        f"Tray {d['tray_width']} x {d['tray_height']} cm leans {d['lean_degrees']} degrees, top {lean:.1f} cm back, "
        f"wall at {wall:.1f} cm. Towel reaches {d['towel_front']} cm forward, patch {d['patch_diameter']} cm on a half of "
        f"{d['tray_width'] / 2:g} cm, toys {d['toy_height']} cm"
    )
