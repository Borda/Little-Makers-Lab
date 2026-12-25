"""Build the milk carton periscope and send light through its real openings.

Purpose: Check that the box hides the arrow from a fixed eye position and that two mirrors show the whole arrow card.
Scope: Read centimetres from out/geometry.json and model the carton, paper strips, mirror plates, arrow card, wall and
    box. Rays start at the eye, bounce off the modelled mirrors and must pass every modelled window. A prototype is
    needed to check how well a child seats the plates and how clearly foil shows the arrow.
Usage: Run make model box-periscope or make render box-periscope at the repository root.
Outputs: Add the table scene and report the fit of the plates, the light path and the box clearances.
Failure: Raise ValueError if a part does not fit, a ray misses or the three views would not differ.
Used by: tools/studio.py in an isolated copy of the lab.
"""

from itertools import product
from math import hypot, radians, sqrt

import bpy
from mathutils import Vector
from mathutils.geometry import tessellate_polygon
from studio import box, dimensions, light, material

SLOPE = Vector((1, 0, 1)) / sqrt(2)
SHELL = 0.06


def _sheet(name: str, outline: list, holes: list, place, thickness: float, look) -> bpy.types.Object:
    """Cut openings into a flat sheet and stand it in the scene."""
    rings = [[Vector((u, v, 0)) for u, v in ring] for ring in (outline, *holes)]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata([place(p.x, p.y) for ring in rings for p in ring], [], tessellate_polygon(rings))
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    mesh.materials.append(look)
    solid = obj.modifiers.new("Thickness", "SOLIDIFY")
    solid.thickness, solid.offset = thickness, 0
    return obj


def _rectangle(x: float, z: float, width: float, height: float) -> list:
    """List the corners of an upright rectangle around its centre."""
    return [(x + i * width / 2, z + j * height / 2) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]


def _slit(z: float, d: dict) -> list:
    """List the corners of a slit that rises at 45 degrees from the eye side to the arrow side."""
    along, across = d["slit_length"] / 2 / sqrt(2), d["slit_width"] / 2 / sqrt(2)
    return [(i * along - j * across, z + i * along + j * across) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]


def _carton(d: dict, levels: tuple, skin, paper) -> None:
    """Stand up the closed carton and wrap one paper strip round its foot and one round its head."""
    half, height, cell = d["carton_width"] / 2, d["carton_height"], d["carton_width"]
    low, high = levels
    peak = height + d["roof_height"]
    gable = [(-half, 0), (half, 0), (half, height), (0, peak), (-half, height)]
    slits = [_slit(low, d), _slit(high, d)]
    for side in (-1, 1):
        _sheet("Carton side", gable, slits, lambda x, z, s=side: (x, s * half, z), SHELL, skin)
        for z in levels:
            face = _rectangle(0, z, cell, cell)
            _sheet("Strip on side", face, [_slit(z, d)], lambda x, y, s=side: (x, s * (half + 0.05), y), 0.03, paper)
        roof = _rectangle(0, 0, cell, hypot(half, d["roof_height"]))
        _sheet(
            "Carton roof",
            roof,
            [],
            lambda y, t, s=side: (
                s * half * (0.5 - t / hypot(half, d["roof_height"])),
                y,
                height + d["roof_height"] * (0.5 + t / hypot(half, d["roof_height"])),
            ),
            SHELL,
            skin,
        )
    for side, z in ((-1, low), (1, high)):
        window = _rectangle(0, z, d["window"], d["window"])
        wall = _rectangle(0, height / 2, cell, height)
        _sheet("Carton wall", wall, [window], lambda y, v, s=side: (s * half, y, v), SHELL, skin)
        face = _rectangle(0, z, cell, cell)
        _sheet("Strip with window", face, [window], lambda y, v, s=side: (s * (half + 0.05), y, v), 0.03, paper)
    # Milk cartons are white inside, so the mirrors show pale walls.
    inside = material("White lining cardboard", (0.85, 0.87, 0.86), (7, 7, 7), 0.002)
    for side in (-1, 1):
        wall = _rectangle(0, height / 2, cell - 0.2, height - 0.2)
        _sheet("Lining on side", wall, slits, lambda x, z, s=side: (x, s * (half - 0.05), z), 0.02, inside)
        window = _rectangle(0, low if side < 0 else high, d["window"], d["window"])
        _sheet("Lining on wall", wall, [window], lambda y, z, s=side: (s * (half - 0.05), y, z), 0.02, inside)
    box("Carton base", (0, 0, SHELL / 2), (cell, cell, SHELL), skin, 0.01)
    box("Carton ridge", (0, 0, peak + d["roof_ridge"] / 2), (0.16, cell, d["roof_ridge"]), skin, 0.02)
    tape = material("Ochre paper tape", (0.91, 0.53, 0.08), (19, 19, 19), 0.015)
    box(
        "Tape on ridge",
        (0, 0, peak + d["roof_ridge"] / 2 + 0.15),
        (0.24, cell - 1.6, d["roof_ridge"] - 0.24),
        tape,
        0.02,
    )


def _plate(name: str, z: float, facing: Vector, d: dict, looks: tuple) -> tuple[Vector, Vector]:
    """Seat a mirror plate in both slits and tape its ends to the walls."""
    card, glass, tape = looks
    tilt, stack = -radians(d["tilt"]), d["plate_thickness"] + d["mirror_thickness"]
    centre = Vector((0, 0, z))

    def strip(label: str, offset: Vector, size: tuple, look) -> None:
        part = box(label, centre + offset, size, look, 0.01)
        part.rotation_euler.y = tilt

    back, front = facing * (d["plate_thickness"] - stack) / 2, facing * (stack - d["mirror_thickness"]) / 2
    strip(f"{name} plate", back, (d["plate_length"], d["plate_width"], d["plate_thickness"]), card)
    strip(f"{name} mirror", front, (d["plate_length"], d["mirror_width"] - 0.2, d["mirror_thickness"]), glass)
    wall, reach = d["carton_width"] / 2 + 0.09, (d["plate_width"] - d["carton_width"]) / 2
    # The strip lies on top of the plate and turns up the wall, whichever way the mirror faces.
    upward = facing if facing.z > 0 else -facing
    card_face = back + upward * d["plate_thickness"] / 2
    for side in (-1, 1):
        end = Vector((0, side * (wall + reach / 2 - 0.05), 0))
        strip("Tape on plate end", end + card_face + upward * 0.02, (4.4, reach - 0.1, 0.04), tape)
        strip("Tape on carton", Vector((0, side * wall, 0)) + upward * 0.95, (4.4, 0.04, 1.3), tape)
    return centre + facing * stack / 2, facing


def _aim(eye: Vector, target: Vector, mirrors: list) -> Vector:
    """Fold the target back over both mirrors, so a straight line from the eye finds it."""
    for point, normal in reversed(mirrors):
        target = target - 2 * (target - point).dot(normal) * normal
    return (target - eye).normalized()


def _trace(eye: Vector, heading: Vector, mirrors: list) -> list:
    """Follow one ray through the modelled parts and return the name and place of every hit."""
    graph = bpy.context.evaluated_depsgraph_get()
    hits, start = [], eye
    for bounce in range(3):
        found, place, _, _, part, _ = bpy.context.scene.ray_cast(graph, start, heading)
        hits.append((part.name if found else "nothing", place))
        if bounce == 2 or not found or "mirror" not in part.name:
            break
        heading = heading.reflect(mirrors[bounce][1])
        start = place + heading * 0.001
    return hits


def _card_points(d: dict) -> list:
    """List the centre and the corners of the arrow card."""
    half = d["message_side"] / 2 - 0.05
    spots = [(0, 0), *product((-half, half), repeat=2)]
    return [Vector((d["message_x"] - 0.12, y, d["message_z"] + z)) for y, z in spots]


def _sees_card(eye: Vector, mirrors: list, d: dict) -> bool:
    """Tell whether every checked point of the card reaches the eye over both mirrors."""
    wanted = ("Lower mirror", "Upper mirror", "Arrow")
    for point in _card_points(d):
        hits = _trace(eye, _aim(eye, point, mirrors), mirrors)
        if len(hits) != 3 or not all(name.startswith(key) for (name, _), key in zip(hits, wanted, strict=True)):
            return False
    return True


def _check_fit(d: dict, levels: tuple) -> None:
    """Prove that the plates pass the slits and that enough carton stays around every opening."""
    stack = d["plate_thickness"] + d["mirror_thickness"]
    loose = d["slit_width"] - stack, d["slit_length"] - d["plate_length"]
    if min(loose) < 0.1:
        raise ValueError("The plate with its mirror must slide through both slits")
    reach = (d["plate_width"] - d["carton_width"]) / 2
    if reach < 1:
        raise ValueError("The plate must rest on both carton walls and leave room for tape")
    corner = d["carton_width"] / 2 - max(x for x, _ in _slit(0, d))
    if corner < 0.6 or (d["carton_width"] - d["window"]) / 2 < 0.9:
        raise ValueError("Leave a stiff corner beside each opening")
    if levels[1] - levels[0] < d["carton_width"]:
        raise ValueError("The two strips must not overlap")
    print(f"Plate in slit: {loose[0]:.2f} cm spare thickness, {loose[1]:.2f} cm spare length")
    print(f"Plate rests on both walls and sticks out {reach:.2f} cm on each side")
    print(
        f"Carton left beside a slit: {corner:.2f} cm, beside a window: {(d['carton_width'] - d['window']) / 2:.2f} cm"
    )
    margins = (d["foil_length"] - d["mirror_width"]) / 2, (d["foil_width"] - d["plate_length"]) / 2
    if min(margins) < 1:
        raise ValueError("Leave at least 1 cm of foil on each edge for fastening")
    print(f"Foil margins before folding: {margins[0]:.2f} and {margins[1]:.2f} cm")


def _check_views(d: dict, eye: Vector, mirrors: list, obstacle: bpy.types.Object) -> None:
    """Compare the view past the box, through the mirrors and with paper over the roof."""
    middle, height = obstacle.location.z, d["obstacle_height"]
    for tall in (d["obstacle_lowest"], d["obstacle_highest"]):
        obstacle.scale.z, obstacle.location.z = tall / height, tall / 2
        bpy.context.view_layer.update()
        if not _sees_card(eye, mirrors, d):
            raise ValueError(f"The periscope must show the whole card over a box {tall} cm tall")
    obstacle.scale.z, obstacle.location.z = 1, middle
    bpy.context.view_layer.update()
    print(f"All 5 checked rays reach the card over boxes {d['obstacle_lowest']} and {d['obstacle_highest']} cm tall")
    path = _trace(eye, _aim(eye, _card_points(d)[0], mirrors), mirrors)
    turns = [place for _, place in path]
    print(
        f"Centre ray turns at heights {turns[0].z:.2f} and {turns[1].z:.2f} cm, {turns[1].z - turns[0].z:.2f} cm apart"
    )
    seen = [z / 10 for z in range(5, 70) if _sees_card(Vector((eye.x, 0, z / 10)), mirrors, d)]
    if len(seen) < 5:
        raise ValueError("The eye needs some freedom to move")
    print(f"The whole card stays in view with the eye {seen[0]:.1f} to {seen[-1]:.1f} cm above the table")

    # Without the periscope, the lowest allowed box must still hide the top edge of the card.
    near = d["obstacle_x"] - d["obstacle_depth"] / 2
    top = d["message_z"] + d["message_side"] / 2
    direct = eye.z + (top - eye.z) * (near - eye.x) / (d["message_x"] - eye.x)
    if direct >= d["obstacle_lowest"]:
        raise ValueError("The box must hide the whole arrow card from the unaided eye")
    print(f"Lowest box is {d['obstacle_lowest'] - direct:.2f} cm above the highest direct sight line")


def _check_cap(d: dict, eye: Vector, mirrors: list, paper) -> None:
    """Hang the folded paper over the roof ridge and prove that it stops every ray."""
    half, height = d["carton_width"] / 2, d["carton_height"]
    over = hypot(half, d["roof_height"] + d["roof_ridge"])
    drop = d["hood_length"] / 2 - over
    need = (d["carton_width"] + d["window"]) / 2
    if drop < need + 1 or height - drop < need + 1 or d["hood_width"] < d["window"] + 2:
        raise ValueError("The paper must close the upper window and leave the lower one open")
    flaps = [
        box("Paper cap", (s * (half + 0.15), 0, height - drop / 2), (0.03, d["hood_width"], drop), paper, 0)
        for s in (-1, 1)
    ]
    bpy.context.view_layer.update()
    for point in _card_points(d):
        if _trace(eye, _aim(eye, point, mirrors), mirrors)[-1][0].split(".")[0] != "Paper cap":
            raise ValueError("The paper cap must stop the light from the arrow")
    for flap in flaps:
        bpy.data.objects.remove(flap)
    bpy.context.view_layer.update()
    print(f"Paper cap hangs {drop:.2f} cm below the roof fold and closes a window that ends {need:.2f} cm below it")


def _surroundings(d: dict) -> bpy.types.Object:
    """Add the hiding box, the arrow on its wall and the table."""
    carton = material("Light cardboard", (0.74, 0.5, 0.27), (7, 42, 42), 0.03)
    tape = material("Ochre paper tape", (0.91, 0.53, 0.08), (19, 19, 19), 0.015)
    size = (d["obstacle_depth"], 14, d["obstacle_height"])
    obstacle = box("Opaque box", (d["obstacle_x"], 0, size[2] / 2), size, carton, 0.18)
    box("Tape on box", (d["obstacle_x"], 0, size[2]), (size[0], 1.6, 0.04), tape, 0.01)
    cream = material("White paper", (0.94, 0.93, 0.88), (24, 24, 24), 0.008)
    ink = material("Dark ink", (0.012, 0.05, 0.09), (22, 22, 22), 0.003)
    plaster = material("Green plaster", (0.36, 0.47, 0.33), (3, 3, 3), 0.004)
    wall, middle = d["message_x"], d["message_z"]
    box("Wall behind arrow", (wall + 1, 30, 45), (2, 260, 95), plaster, 0.02)
    box("Arrow card", (wall - 0.04, 0, middle), (0.08, d["message_side"], d["message_side"]), cream, 0.01)
    box("Arrow shaft", (wall - 0.1, 1.3, middle), (0.03, 3, 1.6), ink, 0.003)
    mesh = bpy.data.meshes.new("Arrow head")
    face = wall - 0.115
    mesh.from_pydata([(face, 0, middle + 2.4), (face, -2.9, middle), (face, 0, middle - 2.4)], [], [(0, 1, 2)])
    tip = bpy.data.objects.new("Arrow head", mesh)
    bpy.context.collection.objects.link(tip)
    mesh.materials.append(ink)
    top = material("Pale tabletop", (0.55, 0.62, 0.6), (5, 18, 8), 0.021)
    box("Table", (wall - 125, 0, -0.7), (250, 250, 1.4), top, 0.14)
    return obstacle


def assemble() -> None:
    """Check the view without the device, with both mirrors and with the top covered."""
    d = dimensions()
    half = d["carton_width"] / 2
    levels = half, d["carton_height"] - half
    _check_fit(d, levels)
    skin = material("Blue milk cardboard", (0.05, 0.2, 0.62), (7, 7, 7), 0.004)
    paper = material("White paper", (0.94, 0.93, 0.88), (24, 24, 24), 0.008)
    _carton(d, levels, skin, paper)
    kraft = material("Brown cardboard", (0.65, 0.35, 0.133), (7, 42, 42), 0.035)
    tape = material("Ochre paper tape", (0.91, 0.53, 0.08), (19, 19, 19), 0.015)
    glass = material("Acrylic mirror", (0.64, 0.8, 0.88), (14, 14, 14), 0, 0.12)
    glass.node_tree.nodes.get("Principled BSDF").inputs["Metallic"].default_value = 1
    away = Vector((-SLOPE.z, 0, SLOPE.x))
    mirrors = [
        _plate("Lower", levels[0], away, d, (kraft, glass, tape)),
        _plate("Upper", levels[1], -away, d, (kraft, glass, tape)),
    ]
    obstacle = _surroundings(d)
    if abs(d["obstacle_x"] - d["obstacle_depth"] / 2 - half) > 1e-6:
        raise ValueError("The periscope must stand against the box")
    bpy.context.view_layer.update()
    eye = Vector((d["eye_x"], 0, levels[0]))
    _check_views(d, eye, mirrors, obstacle)
    _check_cap(d, eye, mirrors, paper)
    light((-30, -36, 56), (8, 0, 9), 5600, 30)
    light((-24, 46, 58), (12, 0, 11), 2600, 26)
