"""Model the torch, the teddy by the wall and the two foil cards of the light spot game.

Purpose: Check that the smooth card can send the torchlight to the teddy and to both measured heights.
Scope: Blender assembles a table by a pale wall, a taped torch, a seated teddy, a smooth foil card and a crumpled
    foil card. The law of reflection is applied to the middle ray only. Brightness and the width of the patch need
    a physical trial. The scene uses centimetres throughout.
Usage: Run make model dancing-light-spot or make render dancing-light-spot from the repository root.
Outputs: Populate the shared studio with the parts before the torch is switched on.
Failure: A spot that misses the wall or the teddy, foil too small for its card or a loose contact stops the model.
Used by: The local studio workflow for the dancing-light-spot lab's illustrated opening.
"""

from math import atan, cos, hypot, isclose, pi, radians, sin
from random import Random

import bpy
from mathutils import Vector
from studio import box, dimensions, material


def _spot(d: dict, lean: float, turn: float, distance: float) -> tuple[float, float]:
    """Reflect the middle ray of the torch and return where it meets the wall, along the wall and above the table."""
    normal = Vector((-cos(lean) * cos(turn), cos(lean) * sin(turn), sin(lean)))
    ray = Vector((1, 0, 0)).reflect(normal)
    if ray.y <= 0:
        raise ValueError("The reflected light must travel towards the wall, away from the child")
    return d["card_x"] + ray.x / ray.y * distance, d["torch_radius"] + ray.z / ray.y * distance


def _check_light(d: dict) -> None:
    """Check the teddy, the two mug settings and the greater distance."""
    wall, quarter = d["wall_distance"], pi / 4
    chest = d["teddy_height"] / 2
    reached = [
        (lean, turn)
        for lean in range(21)
        for turn in range(30, 61)
        if hypot(
            _spot(d, radians(lean), radians(turn), wall)[0] - d["teddy_x"],
            _spot(d, radians(lean), radians(turn), wall)[1] - chest,
        )
        < 2
    ]
    if not reached:
        raise ValueError("No easy tilt sends the spot to the teddy")
    heights = []
    for gap in d["foot_gaps"]:
        if hypot(gap, d["mug_height"]) > d["card"]:
            raise ValueError("The card must reach the rim of the mug")
        heights.append(_spot(d, atan(gap / d["mug_height"]), quarter, wall)[1])
    if heights[1] - heights[0] < 10:
        raise ValueError("The two mug settings must move the spot by at least 10 cm")
    far = _spot(d, atan(d["foot_gaps"][1] / d["mug_height"]), quarter, wall + d["far_shift"])[1]
    if far > d["wall_height"] or far - heights[1] < 5:
        raise ValueError("The farther spot must stay on the wall and differ from the nearer one")
    print(
        f"Spot reaches the teddy at lean and turn {reached[0]}. Mug settings {heights[0]:.1f} and {heights[1]:.1f} cm"
    )
    print(f"From {wall + d['far_shift']} cm the spot stands {far:.1f} cm high")


def _round(name: str, centre: tuple, radii: tuple, finish: bpy.types.Material) -> None:
    """Shape one soft ellipsoid of the teddy."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, location=centre)
    part = bpy.context.object
    part.name = name
    part.scale = radii
    part.data.materials.append(finish)
    bpy.ops.object.shade_smooth()


def _teddy(x: float, y: float, height: float) -> None:
    """Seat a soft bear on the table with its back at the wall, facing the child."""
    fur = material("Cinnamon fleece", (0.55, 0.23, 0.07), (45, 45, 45), 0.12, 0.9)
    cream = material("Oatmeal plush", (0.95, 0.72, 0.42), (34, 34, 34), 0.08)
    thread = material("Dark embroidery", (0.02, 0.012, 0.01), (11, 11, 11), 0.01, finish="fabric")
    s = height / 10
    back = y - 2.3 * s
    parts: list[tuple[str, tuple[float, float, float], tuple[float, float, float], bpy.types.Material]] = [
        ("Body", (0, 0, 2.5), (2.2, 2.0, 2.5), fur),
        ("Belly", (0, -1.55, 2.5), (1.5, 0.55, 1.65), cream),
        ("Head", (0, 0, 6.6), (2.8, 2.3, 2.4), fur),
        ("Muzzle", (0, -2.05, 6.1), (1.3, 0.9, 1.0), cream),
        ("Nose", (0, -2.9, 6.4), (0.5, 0.3, 0.35), thread),
    ]
    for side in (-1, 1):
        parts += [
            ("Ear", (side * 2.1, 0, 8.7), (1.15, 0.7, 1.3), fur),
            ("Ear lining", (side * 2.1, -0.45, 8.7), (0.75, 0.35, 0.85), cream),
            ("Eye", (side * 1.05, -2.05, 7.2), (0.24, 0.2, 0.28), thread),
            ("Arm", (side * 2.3, -0.4, 3.1), (0.95, 0.95, 1.6), fur),
            ("Foot", (side * 1.35, -1.8, 1), (1.2, 1.9, 1), fur),
            ("Paw", (side * 1.35, -3.55, 1), (0.75, 0.22, 0.7), cream),
        ]
    for name, (px, py, pz), radii, finish in parts:
        _round(name, (x + s * px, back + s * py, s * pz), tuple(s * r for r in radii), finish)


def _tube(name: str, x: float, length: float, radii: tuple, z: float, finish: bpy.types.Material) -> None:
    """Turn one section of the torch around its level axis, from the tail towards the lens."""
    bpy.ops.mesh.primitive_cone_add(
        vertices=96, radius1=radii[0], radius2=radii[1], depth=length, location=(x + length / 2, 0, z)
    )
    part = bpy.context.object
    part.name = name
    part.rotation_euler.y = pi / 2
    part.data.materials.append(finish)
    bevel = part.modifiers.new("Moulded edge", "BEVEL")
    bevel.width, bevel.segments = 0.12, 3
    for face in part.data.polygons:
        face.use_smooth = len(face.vertices) == 4


def _torch(d: dict) -> None:
    """Lay the torch along the wall and hold its body with two strips of tape."""
    radius, length = d["torch_radius"], d["torch_length"]
    tail = d["card_x"] - d["torch_to_card"] - length
    yellow = material("Yellow plastic casing", (0.9, 0.5, 0.05), (6, 6, 6), 0.002)
    teal = material("Teal plastic casing", (0.03, 0.4, 0.36), (6, 6, 6), 0.002)
    body = 0.72 * radius
    _tube("Torch body", tail, 0.62 * length, (body, body), radius, yellow)
    _tube("Torch neck", tail + 0.62 * length, 0.16 * length, (body, radius), radius, teal)
    _tube("Torch head", tail + 0.78 * length, 0.2 * length, (radius, radius), radius, teal)
    glass = material("Pale lens", (0.8, 0.86, 0.88), (5, 5, 5), 0, 0.2, finish="plastic")
    _tube("Torch lens", tail + 0.98 * length, 0.02 * length, (0.85 * radius, 0.85 * radius), radius, glass)
    red = material("Red plastic switch", (0.7, 0.06, 0.03), (6, 6, 6), 0.002)
    box("Switch", (tail + 0.36 * length, 0, radius + body), (2.2, 0.9, 0.5), red, 0.2)
    tape = material("Cream masking tape", (0.9, 0.78, 0.5), (22, 22, 22), 0.004)
    # The strip runs from the table over the body and back to the table.
    x, reach, rim = tail + 0.13 * length, 4.6, body + 0.04
    top = [(-reach, 0.03), (-rim - 0.6, 0.03), (-rim, radius)]
    top += [(-rim * cos(a * pi / 16), radius + rim * sin(a * pi / 16)) for a in range(1, 16)]
    top += [(rim, radius), (rim + 0.6, 0.03), (reach, 0.03)]
    mesh = bpy.data.meshes.new("Tape strip")
    points = [(x + side, y, z) for y, z in top for side in (-0.9, 0.9)]
    mesh.from_pydata(points, [], [(i, i + 1, i + 3, i + 2) for i in range(0, len(points) - 2, 2)])
    strip = bpy.data.objects.new("Tape strip", mesh)
    bpy.context.collection.objects.link(strip)
    mesh.materials.append(tape)
    lens = tail + length
    if not isclose(d["card_x"] - lens, d["torch_to_card"], abs_tol=1e-6) or tail < -d["table_length"] / 2:
        raise ValueError("The torch must lie on the table at its distance from the card")


def _foil_card(name: str, centre: tuple, turn: float, d: dict, *, crumpled: bool) -> None:
    """Lay a wrapped card on the table with the shiny side up."""
    size, base = d["card"], d["card_thickness"]
    foil = d["crumpled_foil"] if crumpled else d["foil"]
    if (foil - size) / 2 < 3:
        raise ValueError(f"{name}: the foil needs at least 3 cm to fold behind the card")
    silver = material(f"{name} foil", (0.78, 0.81, 0.84), (5, 5, 5), 0, 0.3 if crumpled else 0.2, finish="metal")
    rng = Random(7)
    count = 15 if crumpled else 1
    step = (size + 0.1) / count
    grid = []
    for row in range(count + 1):
        for column in range(count + 1):
            rim = row in (0, count) or column in (0, count)
            jitter = 0 if rim or not crumpled else 0.3 * step
            lift = rng.uniform(0, 0.12 if rim else 0.6) if crumpled else 0
            grid.append(
                (
                    column * step - count * step / 2 + rng.uniform(-1, 1) * jitter,
                    row * step - count * step / 2 + rng.uniform(-1, 1) * jitter,
                    base + 0.06 + lift,
                )
            )
    faces = []
    for row in range(count):
        for column in range(count):
            a = row * (count + 1) + column
            b, c, e = a + 1, a + count + 2, a + count + 1
            faces += [(a, b, c), (a, c, e)] if (row + column) % 2 else [(a, b, e), (b, c, e)]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(grid, [], faces)
    mesh.materials.append(silver)
    sheet = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(sheet)
    core = box(f"{name} edge", (0, 0, base / 2 + 0.03), (size + 0.1, size + 0.1, base + 0.06), silver, 0.05)
    for part in (sheet, core):
        part.rotation_euler.z = turn
        part.location.x += centre[0]
        part.location.y += centre[1]


def assemble() -> None:
    """Check the light path and every contact, then set the table before the torch is switched on."""
    d = dimensions()
    _check_light(d)
    wall = d["wall_distance"]
    if d["teddy_height"] > d["wall_height"] or d["card"] < 2 * d["torch_radius"] + 2:
        raise ValueError("The card must catch the whole lens and the teddy must fit below the top of the wall")
    paint = material("Pale painted plaster", (0.82, 0.8, 0.72), (3, 3, 3), 0.004, finish="paper")
    box("House wall", (0, wall + 1, d["wall_height"] / 2 + 10), (200, 2, d["wall_height"] + 60), paint, 0)
    top = material("Light maple table", (0.7, 0.5, 0.3), (0.2, 9, 6), 0.006)
    box("Table", (0, wall - 45, -1), (d["table_length"], 90, 2), top, 0.2)
    _teddy(d["teddy_x"], wall, d["teddy_height"])
    _torch(d)
    _foil_card("Smooth card", (6, -13), 0.12, d, crumpled=False)
    _foil_card("Crumpled card", (24, -13), -0.15, d, crumpled=True)
