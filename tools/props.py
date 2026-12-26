"""Lay a few of the lab's own tools beside the build.

A tool appears only where the table has room: whole in both views, never on the build and never in front of it. The
camera never steps back for a tool, so the build stays as large as it is.

Examples:
    >>> lay_out(scene, views, ["pencil", "scissors"], "paper-windsock")  # doctest: +SKIP
"""

import re
from math import atan2, cos, pi, sin, tau
from random import Random
from typing import NamedTuple

import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Matrix, Vector
from staging import aim, cast, corners, is_surface, ray, rectangle
from studio import box, material

__all__ = ["lay_out"]

#: Length, width and height of every tool in centimetres, lying along its own x axis.
SIZES = {
    "pencil": (18.0, 0.8, 0.8),
    "ruler": (21.0, 3.0, 0.3),
    "scissors": (15.5, 7.0, 0.7),
    "tape": (9.0, 9.0, 2.8),
    "string": (6.4, 6.4, 5.6),
    "towel": (14.0, 10.0, 2.2),
}
#: Object name words which show that the build already contains such a thing.
MODELLED = {
    "pencil": {"pencil", "pencils"},
    "ruler": {"ruler", "rulers"},
    "scissors": {"scissors"},
    "tape": {"tape"},
    "string": {"string", "thread", "yarn", "cord", "twine"},
    "towel": {"towel", "cloth"},
}
MOST = 3


class Spot(NamedTuple):
    """One accepted place for a tool."""

    kind: str
    place: Vector
    turn: float
    ground: tuple
    screens: tuple


def _overlap(one: tuple, other: tuple, gap: float) -> bool:
    return one[0] < other[2] + gap and other[0] < one[2] + gap and one[1] < other[3] + gap and other[1] < one[3] + gap


def _grid(rectangle: tuple, across: int, up: int) -> list:
    low_x, low_y, high_x, high_y = rectangle
    return [
        (low_x + (high_x - low_x) * i / (across - 1), low_y + (high_y - low_y) * j / (up - 1))
        for i in range(across)
        for j in range(up)
    ]


def _rests(scene, ground: tuple, ceiling: float, across: int = 9, up: int = 7) -> float | None:
    """Return the height under a footprint when bare surface lies under all of it."""
    heights = []
    for x, y in _grid(ground, across, up):
        found = cast(scene, Vector((x, y, ceiling)), Vector((0, 0, -1)))
        if not found or not is_surface(found[0]) or found[2].z < 0.9:
            return None
        heights.append(found[1].z)
    return max(heights) if max(heights) - min(heights) < 0.4 else None


def _clear(scene, screen: tuple) -> bool:
    """Say whether only bare surface shows where a tool would be drawn, with a small margin."""
    low_x, low_y, high_x, high_y = screen
    for u, v in _grid((low_x - 0.012, low_y - 0.012, high_x + 0.012, high_y + 0.012), 13, 9):
        found = cast(scene, *ray(scene, u, v))
        if not found or not is_surface(found[0]):
            return False
    return True


def _screen(scene, points: list) -> tuple:
    return rectangle([world_to_camera_view(scene, scene.camera, point) for point in points])


def _under_tape(scene, screen: tuple) -> bool:
    """Say whether a tool reaches under the strip of tape that crosses a corner of the printed photo."""
    # The strip covers a triangle whose legs measure 8% of the picture width on both sides of the corner.
    height = scene.render.resolution_y / scene.render.resolution_x
    beside = min(screen[0], 1 - screen[2])
    above = min(screen[1], 1 - screen[3]) * height
    return beside + above < 0.08


def _outline(kind: str, place: Vector, turn: float) -> list:
    length, width, height = SIZES[kind]
    turned = Matrix.Rotation(turn, 3, "Z")
    return [
        place + turned @ Vector((x * length / 2, y * width / 2, z))
        for x in (-1, 1)
        for y in (-1, 1)
        for z in (0, height)
    ]


def _fits(scene, views: dict, ceiling: float, taken: list, kind: str, place: Vector, turn: float) -> Spot | None:
    """Accept a spot only when the tool rests freely on bare surface and shows whole in both pictures."""
    ground = rectangle(_outline(kind, place, turn))
    if any(_overlap(ground, spot.ground, 1.0) for spot in taken):
        return None
    height = _rests(scene, ground, ceiling)
    if height is None:
        return None
    place = Vector((place.x, place.y, height))
    points = _outline(kind, place, turn)
    screens = []
    for index, name in enumerate(("preview", "lab")):
        aim(scene, views[name])
        seen = _screen(scene, points)
        whole = seen[0] > 0.025 and seen[1] > 0.035 and seen[2] < 0.975 and seen[3] < 0.965
        # A small tool cannot be named at a glance and reads as a stray stick.
        if not whole or _under_tape(scene, seen) or max(seen[2] - seen[0], seen[3] - seen[1]) < 0.1:
            return None
        if any(_overlap(seen, spot.screens[index], 0.012) for spot in taken) or not _clear(scene, seen):
            return None
        screens.append(seen)
    # A string or wire slips between the points of the quick check, so probe an accepted place every 3 mm.
    across, up = (max(9, round((ground[axis + 2] - ground[axis]) / 0.3)) for axis in (0, 1))
    if _rests(scene, ground, ceiling, across, up) is None:
        return None
    return Spot(kind, place, turn, ground, tuple(screens))


def _candidates(scene) -> list:
    """List bare surface points seen in the lower part of the current view."""
    found = []
    for u, v in _grid((0.08, 0.07, 0.92, 0.57), 15, 10):
        hit = cast(scene, *ray(scene, u, v))
        if hit and is_surface(hit[0]):
            found.append((hit[1], (u, v)))
    return found


def _plan(scene, views: dict, parts: list, kinds: list, chance: Random) -> list:
    """Place tools one by one, each as close to the build as it fits."""
    ceiling = max(p.z for part in parts for p in corners(part)) + 2
    aim(scene, views["lab"])
    right = scene.camera.matrix_world.to_quaternion() @ Vector((1, 0, 0))
    heading = atan2(right.y, right.x)
    build = _screen(scene, [p for part in parts for p in corners(part)])

    def distance(candidate: tuple) -> float:
        u, v = candidate[1]
        return max(build[0] - u, 0, u - build[2]) + max(build[1] - v, 0, v - build[3])

    spots = sorted(_candidates(scene), key=distance)
    taken: list = []
    for kind in kinds:
        turns = [heading + angle for angle in chance.sample((0.12, -0.25, 0.5, -0.55, pi / 2 - 0.2), 5)]
        found = None
        for place, _ in spots:
            aim(scene, views["lab"])
            found = next((s for t in turns if (s := _fits(scene, views, ceiling, taken, kind, place, t))), None)
            if found:
                taken.append(found)
                break
        if len(taken) == MOST:
            break
    return taken


def _tube(
    name: str,
    start: float,
    end: float,
    radius: float,
    surface,
    *,
    tip: float | None = None,
    sides: int = 32,
    axis: float | None = None,
):
    """Lay a cylinder or cone along the x axis, resting on the table unless its axis height is given."""
    bpy.ops.mesh.primitive_cone_add(
        vertices=sides,
        radius1=radius,
        radius2=radius if tip is None else tip,
        depth=end - start,
        location=((start + end) / 2, 0, radius if axis is None else axis),
        rotation=(0, pi / 2, 0),
    )
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(surface)
    return obj


def _ring(name: str, major: float, minor: float, place: tuple, surface, tilt: tuple = (0, 0, 0)):
    bpy.ops.mesh.primitive_torus_add(
        major_radius=major, minor_radius=minor, location=place, rotation=tilt, major_segments=64, minor_segments=16
    )
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(surface)
    bpy.ops.object.shade_smooth()
    return obj


def _shade(name: str, color: tuple, finish: str, relief: float = 0.004, roughness: float | None = None):
    return material(name, color, (5, 5, 5), relief, roughness, finish=finish)


def _pencil() -> list:
    paint = _shade("Supply pencil paint", (0.85, 0.42, 0.01), "plastic")
    wood = _shade("Supply pencil wood", (0.62, 0.38, 0.18), "wood")
    lead = _shade("Supply lead", (0.02, 0.02, 0.025), "ink")
    band = _shade("Supply band", (0.6, 0.62, 0.65), "metal")
    eraser = _shade("Supply eraser", (0.75, 0.22, 0.2), "rubber")
    # Every piece shares one axis, so the lead continues the wooden cone.
    axis = 0.42
    return [
        _tube("Supply pencil", -7.4, 6.2, 0.4, paint, sides=6, axis=axis),
        _tube("Supply pencil wood", 6.2, 8.2, 0.4, wood, tip=0.11, axis=axis),
        _tube("Supply pencil lead", 8.2, 9.0, 0.11, lead, tip=0.0, axis=axis),
        _tube("Supply pencil band", -8.2, -7.4, 0.42, band, axis=axis),
        _tube("Supply eraser", -9.0, -8.2, 0.4, eraser, axis=axis),
    ]


def _ruler() -> list:
    wood = _shade("Supply ruler wood", (0.72, 0.48, 0.22), "wood")
    ink = _shade("Supply ruler ink", (0.015, 0.012, 0.01), "ink")
    objects = [box("Supply ruler", (0, 0, 0.14), (21, 3, 0.28), wood, 0.06)]
    for step in range(21):
        long = 1.1 if step % 5 == 0 else 0.6
        objects.append(box("Supply tick", (step - 10, 1.45 - long / 2, 0.285), (0.07, long, 0.012), ink, 0))
    return objects


def _scissors() -> list:
    steel = _shade("Supply scissor steel", (0.6, 0.62, 0.65), "metal", 0, 0.22)
    grip = _shade("Supply scissor handle", (0.6, 0.035, 0.03), "plastic")
    objects = []
    for sign in (-1, 1):
        for name, centre, size, turn in (
            ("Supply blade", (3.0, sign * 0.3, 0.3 + sign * 0.06), (9.4, 0.62, 0.14), -sign * 0.07),
            ("Supply shank", (-2.6, sign * 0.9, 0.3), (3.0, 0.6, 0.3), -sign * 0.33),
        ):
            part = box(name, centre, size, steel if name == "Supply blade" else grip, 0.06)
            part.rotation_euler.z = turn
            objects.append(part)
        objects.append(_ring("Supply finger ring", 1.45, 0.38, (-5.4, sign * 1.95, 0.38), grip))
    objects.append(_tube("Supply rivet", -0.4, 0.4, 0.4, steel))
    objects[-1].rotation_euler = (0, 0, 0)
    objects[-1].location = (0, 0, 0.3)
    objects[-1].scale.z = 0.45
    return objects


def _sleeve(name: str, inner: float, outer: float, height: float, surface):
    """Stand a flat-sided ring on the table, such as a roll of tape."""
    profile = ((inner, 0), (outer, 0), (outer, height), (inner, height))
    count, sides = 72, len(profile)
    points = [(r * cos(tau * i / count), r * sin(tau * i / count), z) for i in range(count) for r, z in profile]
    faces = [
        (
            i * sides + k,
            ((i + 1) % count) * sides + k,
            ((i + 1) % count) * sides + (k + 1) % sides,
            i * sides + (k + 1) % sides,
        )
        for i in range(count)
        for k in range(sides)
    ]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.materials.append(surface)
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.scene.collection.objects.link(obj)
    bevel = obj.modifiers.new("Edges", "BEVEL")
    bevel.width, bevel.segments = 0.15, 3
    return obj


def _tape() -> list:
    paper = _shade("Supply masking tape", (0.74, 0.52, 0.2), "tape", 0.002)
    face = _shade("Supply tape side", (0.6, 0.42, 0.18), "paper", 0.006)
    core = _shade("Supply tape core", (0.33, 0.2, 0.09), "cardboard")
    return [
        _sleeve("Supply tape roll", 2.7, 4.5, 2.4, paper),
        _sleeve("Supply tape edge", 2.7, 4.42, 2.45, face),
        _sleeve("Supply tape core", 2.3, 2.75, 2.65, core),
    ]


def _string() -> list:
    yarn = _shade("Supply ball of string", (0.55, 0.42, 0.22), "string", 0.02)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=2.5, location=(0, 0, 2.7), segments=48, ring_count=24)
    ball = bpy.context.object
    ball.name = "Supply string ball"
    ball.data.materials.append(yarn)
    bpy.ops.object.shade_smooth()
    chance = Random(3)
    wraps = []
    # Bundles of close parallel turns read as wound string. Single loops read as rubber bands.
    for _ in range(9):
        tilt = (chance.uniform(-1.4, 1.4), chance.uniform(-1.4, 1.4), 0)
        axis = Matrix.Rotation(tilt[1], 3, "Y") @ Matrix.Rotation(tilt[0], 3, "X") @ Vector((0, 0, 1))
        for step in range(-3, 4):
            offset = step * 0.24
            place = Vector((0, 0, 2.7)) + axis * offset
            wraps.append(_ring("Supply string wrap", (2.56**2 - offset**2) ** 0.5, 0.11, place, yarn, tilt))
    curve = bpy.data.curves.new("Supply string end", "CURVE")
    curve.dimensions, curve.bevel_depth, curve.use_fill_caps = "3D", 0.13, True
    spline = curve.splines.new("BEZIER")
    spline.bezier_points.add(3)
    for point, value in zip(
        spline.bezier_points, ((1.6, -1.6, 1.2), (2.6, -2.4, 0.13), (3.0, -0.2, 0.13), (3.2, 1.8, 0.13))
    ):
        point.co = value
        point.handle_left_type = point.handle_right_type = "AUTO"
    end = bpy.data.objects.new("Supply string end", curve)
    end.data.materials.append(yarn)
    bpy.context.scene.collection.objects.link(end)
    return [ball, *wraps, end]


def _towel() -> list:
    cloth = _shade("Supply towel fabric", (0.6, 0.2, 0.09), "fabric", 0.08)
    stripe = _shade("Supply towel stripe fabric", (0.8, 0.74, 0.6), "fabric", 0.08)
    return [
        box("Supply towel", (0, 0, 0.55), (14, 10, 1.1), cloth, 0.5),
        box("Supply towel fold", (0, 0, 1.62), (13.6, 9.7, 1.05), cloth, 0.5),
        box("Supply towel stripe", (-4.6, 0, 2.15), (0.8, 9.3, 0.08), stripe, 0.03),
    ]


MAKERS = {
    "pencil": _pencil,
    "ruler": _ruler,
    "scissors": _scissors,
    "tape": _tape,
    "string": _string,
    "towel": _towel,
}


def _build(spot: Spot) -> None:
    objects = MAKERS[spot.kind]()
    bpy.context.view_layer.update()
    move = Matrix.Translation(spot.place) @ Matrix.Rotation(spot.turn, 4, "Z")
    for obj in objects:
        obj.matrix_world = move @ obj.matrix_world
        obj["prop"] = True


def _missing(parts: list, kinds: list) -> list:
    """Drop tools which the build already shows, ignoring marks drawn with them."""
    words = set()
    for part in parts:
        found = set(re.findall(r"[a-z]+", part.name.lower()))
        if not found & {"mark", "marks", "line", "lines"}:
            words |= found
    return [kind for kind in kinds if not words & MODELLED[kind]]


def lay_out(scene: bpy.types.Scene, views: dict, kinds: list, slug: str) -> None:
    """Set the lab's own tools on the table.

    Args:
        scene: Dressed scene. Nothing already in it moves.
        views: Camera settings of the lab for `preview` and `lab`.
        kinds: Names from `SIZES` taken from the lab's supply list.
        slug: Lab identifier, which seeds the choice and the angle of every tool.

    Examples:
        >>> lay_out(scene, views, ["ruler"], "ruler-seesaw")  # doctest: +SKIP
    """
    bpy.context.view_layer.update()
    size = scene.render.resolution_x, scene.render.resolution_y
    parts = [
        obj
        for obj in scene.objects
        if obj.type in {"MESH", "CURVE", "FONT"} and not obj.hide_render and not is_surface(obj)
    ]
    # A torch or a bulb is the subject of its lab, so nothing else may catch its light.
    dark = any(obj.type == "LIGHT" and obj.data.type in {"POINT", "SPOT"} for obj in scene.objects)
    wanted = _missing(parts, kinds) if parts and not dark else []
    # The seed varies which tools appear from lab to lab.
    wanted = Random(slug).sample(wanted, len(wanted))
    spots = _plan(scene, views, parts, wanted, Random(slug)) if wanted else []
    under = [cast(scene, spot.place + Vector((0, 0, 0.5)), Vector((0, 0, -1))) for spot in spots]
    for spot in spots:
        _build(spot)
    bpy.context.view_layer.update()
    scene.render.resolution_x, scene.render.resolution_y = size
    placed = [f"{spot.kind} on {found[0].name}" for spot, found in zip(spots, under, strict=True) if found]
    print(f"SUPPLIES {slug}: listed {kinds}, placed {placed}", flush=True)
