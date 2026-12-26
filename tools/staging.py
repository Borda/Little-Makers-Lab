"""Stage the finished build so that it leads its picture.

Purpose: Keep the ground apart from the build in colour and let the build fill the frame.
Scope: Change only the colour of plain tables and floors and the framing of the camera. No checked part moves.
Usage: Call part_ground before the scene is dressed and tighten after it, before tools are laid beside the build.
Outputs: Recolour the ground of the active scene and return closer camera views.
Failure: Leave the scene and its views as the lab set them when a rule does not apply.
Used by: tools/studio.py for every rendered lab.
"""

import json
import re
from math import pi

import bpy
import numpy as np
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector
from studio import frame, recolour

__all__ = ["aim", "cast", "corners", "is_surface", "part_ground", "ray", "rectangle", "tighten"]

#: Object name words of wide flat things on which a tool can lie.
SURFACES = frozenset(
    [
        "floor",
        "floorboard",
        "floorboards",
        "plank",
        "planks",
        "table",
        "tabletop",
        "desk",
        "worktop",
        "countertop",
        "counter",
        "mat",
        "tablecloth",
        "runner",
        "paving",
        "edge",
    ]
)
#: Colours of a stained floor or a painted table, from which a blending build gets its new ground.
GROUNDS = (
    (0.105, 0.26, 0.39),
    (0.3, 0.44, 0.52),
    (0.16, 0.36, 0.33),
    (0.36, 0.33, 0.5),
    (0.71, 0.54, 0.34),
    (0.74, 0.7, 0.62),
)
#: Names of the plain grounds that may change their colour. Grass, sand or a tray belongs to the experiment.
PLAIN = frozenset(
    [
        "table",
        "tabletop",
        "desk",
        "desktop",
        "worktop",
        "worktable",
        "countertop",
        "counter",
        "floor",
        "subfloor",
        "bench",
        "floorboard",
        "floorboards",
    ]
)
#: Materials whose colour mostly comes from what lies behind or around them.
CLEAR = re.compile(r"glass|clear|\bpet\b|transparent|translucent|water|bubble|\bice\b|mirror|foil|steel|shadow")
#: Colour distances between a part and the ground: too close, and the least gain that justifies a new ground.
MERGES, GAIN = 23.0, 8.0
#: Smallest share of the picture at which the colour of a part matters.
VISIBLE = 0.006
#: Free border around the build and the strongest correction of the framing which a lab chose.
MARGIN, CLOSEST = 0.045, 1.4


def corners(obj: bpy.types.Object) -> list:
    return [obj.matrix_world @ Vector(corner) for corner in obj.bound_box]


def rectangle(points: list) -> tuple:
    xs, ys = [p[0] for p in points], [p[1] for p in points]
    return min(xs), min(ys), max(xs), max(ys)


def is_surface(obj: bpy.types.Object) -> bool:
    if "support" in obj:
        return True
    low_x, low_y, high_x, high_y = rectangle(corners(obj))
    words = set(re.findall(r"[a-z]+", obj.name.lower()))
    return bool(words & SURFACES) and (high_x - low_x) * (high_y - low_y) >= 400


def cast(scene, start: Vector, heading: Vector) -> tuple | None:
    """Return the first visible part along a ray, as object, point and normal."""
    depsgraph = bpy.context.evaluated_depsgraph_get()
    for _ in range(8):
        hit, point, normal, _, obj, _ = scene.ray_cast(depsgraph, start, heading)
        if not hit:
            return None
        if not obj.original.hide_render:
            return obj.original, point, normal
        start = point + heading * 0.001
    return None


def ray(scene, u: float, v: float) -> tuple:
    """Return the start and direction of the camera ray through a picture point."""
    camera = scene.camera
    right, bottom, left = camera.data.view_frame(scene=scene)[:3]
    local = Vector((left.x + (right.x - left.x) * u, bottom.y + (right.y - bottom.y) * v, right.z))
    matrix = camera.matrix_world
    if camera.data.type == "ORTHO":
        return matrix @ Vector((local.x, local.y, 0)), matrix.to_quaternion() @ Vector((0, 0, -1))
    return matrix.translation.copy(), (matrix.to_quaternion() @ local).normalized()


def aim(scene, view: dict) -> None:
    """Frame one view of the lab with the picture shape it will be rendered in."""
    scene.render.resolution_x, scene.render.resolution_y = 1440, 880
    frame(scene, **view)
    bpy.context.view_layer.update()


def _perceived(color: tuple) -> Vector:
    """Convert a linear colour to CIELAB, where equal distances look about equally different."""
    r, g, b = color[:3]
    xyz = (
        (0.4124 * r + 0.3576 * g + 0.1805 * b) / 0.9505,
        0.2126 * r + 0.7152 * g + 0.0722 * b,
        (0.0193 * r + 0.1192 * g + 0.9505 * b) / 1.089,
    )
    x, y, z = (value ** (1 / 3) if value > 0.008856 else 7.787 * value + 16 / 116 for value in xyz)
    return Vector((116 * y - 16, 500 * (x - y), 200 * (y - z)))


def _color(obj: bpy.types.Object) -> tuple | None:
    surface = obj.active_material
    return tuple(json.loads(surface["recipe"])[0]) if surface and "recipe" in surface else None


def _words(obj: bpy.types.Object) -> set:
    return set(re.findall(r"[a-z]+", obj.name.lower()))


def _is_plain(obj: bpy.types.Object) -> bool:
    words = _words(obj)
    low_x, low_y, high_x, high_y = rectangle(corners(obj))
    return bool(words & PLAIN) and "tray" not in words and (high_x - low_x) * (high_y - low_y) >= 400


def _seen(scene, across: int = 96) -> dict:
    """Return the share of the picture that every visible part takes in the current view."""
    up = round(across * scene.render.resolution_y / scene.render.resolution_x)
    shares: dict = {}
    for row in range(up):
        for column in range(across):
            hit = cast(scene, *ray(scene, (column + 0.5) / across, (row + 0.5) / up))
            if hit:
                shares[hit[0]] = shares.get(hit[0], 0) + 1 / (across * up)
    return shares


def _part_colors(shares: dict) -> list[Vector]:
    """List the colours of the opaque materials that show enough to be told from the ground."""
    totals: dict = {}
    for obj, share in shares.items():
        color = _color(obj)
        if color and not is_surface(obj) and not _is_plain(obj) and not CLEAR.search(obj.active_material.name.lower()):
            totals[color] = totals.get(color, 0) + share
    return [_perceived(color) for color, share in totals.items() if share >= VISIBLE]


def part_ground(scene: bpy.types.Scene, views: dict) -> None:
    """Give a plain table or floor another colour when a part of the build nearly matches it.

    Args:
        scene: Assembled scene before it is dressed. Only plain grounds change, and only their colour.
        views: Camera settings of the lab. The colours are compared as `lab` shows them.

    Examples:
        >>> part_ground(scene, views)  # doctest: +SKIP
    """
    # A torch, a bulb or a night scene is the subject of its lab, so its room keeps the darkness the lab gave it.
    dark = scene.world.node_tree.nodes["Background"].inputs["Strength"].default_value < 0.25
    if dark or any(obj.type == "LIGHT" and obj.data.type in {"POINT", "SPOT"} for obj in scene.objects):
        return
    size = scene.render.resolution_x, scene.render.resolution_y
    aim(scene, views["lab"])
    shares = _seen(scene)
    scene.render.resolution_x, scene.render.resolution_y = size
    # A table shown with its legs is a piece of furniture, and a top of another colour would not match them.
    legs = set().union(*(_words(obj) for obj in scene.objects if _words(obj) & {"leg", "legs"}))
    plain = [obj for obj in scene.objects if obj.type == "MESH" and _is_plain(obj)]
    plain = [obj for obj in plain if not {word.removesuffix("top") for word in _words(obj)} & legs]
    colors = {obj: color for obj in plain if (color := _color(obj))}
    grounds = [obj for obj in colors if obj in shares]
    parts = _part_colors(shares)
    if not grounds or not parts:
        return
    main = colors[max(grounds, key=lambda obj: shares[obj])]

    def nearest(ground: tuple) -> float:
        return min((part - _perceived(ground)).length for part in parts)

    now, best = nearest(main), max(GROUNDS, key=nearest)
    if now >= MERGES or nearest(best) < now + GAIN:
        return
    copies: dict = {}
    for obj, color in colors.items():
        old = obj.active_material
        if old.name not in copies:
            # The build may share the material. Boards keep their slightly different shades.
            shade = min(1.15, max(0.85, sum(color) / max(sum(main), 1e-3)))
            copies[old.name] = old.copy()
            recolour(copies[old.name], tuple(value * shade for value in best))
        obj.active_material = copies[old.name]
    print(f"GROUND nearest part was {now:.0f} apart and is {nearest(best):.0f}", flush=True)


def _outermost(obj: bpy.types.Object) -> list:
    """Return the points of a part that lie farthest out in many directions, enough to frame it exactly."""
    shape = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    if obj.type != "MESH" or not shape.data.vertices:
        return corners(obj)
    local = np.empty(3 * len(shape.data.vertices), dtype=np.float32)
    shape.data.vertices.foreach_get("co", local)
    matrix = np.array(obj.matrix_world)
    points = local.reshape(-1, 3) @ matrix[:3, :3].T + matrix[:3, 3]
    # A golden spiral spreads the directions evenly over the sphere.
    steps = np.arange(240) + 0.5
    height, turn = 1 - steps / 120, steps * pi * (1 + 5**0.5)
    across = np.sqrt(1 - height**2)
    directions = np.stack([across * np.cos(turn), across * np.sin(turn), height])
    return [Vector(point) for point in points[np.unique((points @ directions).argmax(axis=0))].tolist()]


def _frame_of(scene, points: list) -> tuple:
    seen = [world_to_camera_view(scene, scene.camera, point) for point in points]
    return min(p.x for p in seen), min(p.y for p in seen), max(p.x for p in seen), max(p.y for p in seen)


def _closer(scene, view: dict, points: list) -> dict:
    """Centre the build and enlarge it until one pair of its sides meets the free border."""
    aim(scene, view)
    first = _frame_of(scene, points)
    if min(first[:2]) < 0 or max(first[2:]) > 1:
        # The lab lets a long track, a wall or a basin run out of its picture on purpose.
        return view
    result, gained = dict(view), 1.0
    key = "lens" if "lens" in view else "scale"
    for _ in range(4):
        low_x, low_y, high_x, high_y = _frame_of(scene, points)
        turn = scene.camera.matrix_world.to_quaternion()
        corners = [turn @ corner for corner in scene.camera.data.view_frame(scene=scene)]
        right, up = corners[0] - corners[3], corners[0] - corners[1]
        reach = 1.0
        if key == "lens":
            reach = (Vector(result["target"]) - Vector(result["position"])).length / abs(
                scene.camera.data.view_frame(scene=scene)[0].z
            )
        shift = (right * ((low_x + high_x) / 2 - 0.5) + up * ((low_y + high_y) / 2 - 0.5)) * reach
        for name in ("position", "target"):
            result[name] = [a + b for a, b in zip(result[name], shift)]
        factor = min((1 - 2 * MARGIN) / max(high_x - low_x, high_y - low_y), CLOSEST / gained)
        result[key] = result[key] * factor if key == "lens" else result[key] / factor
        gained *= factor
        aim(scene, result)
    last = _frame_of(scene, points)
    fits = min(last[:2]) >= MARGIN * 0.6 and max(last[2:]) <= 1 - MARGIN * 0.6
    return result if fits and gained > 1.02 else view


def tighten(scene: bpy.types.Scene, views: dict) -> dict:
    """Return views in which the build fills the picture, never smaller than the lab showed it.

    Args:
        scene: Dressed scene. Nothing in it moves.
        views: Camera settings of the lab for `preview` and `lab`.

    Returns:
        The views with the camera moved sideways and closer. Its direction stays, so every checked angle does too.

    Examples:
        >>> tighten(scene, views)  # doctest: +SKIP
    """
    size = scene.render.resolution_x, scene.render.resolution_y
    bpy.context.view_layer.update()
    shown = [obj for obj in scene.objects if obj.type in {"MESH", "CURVE", "FONT"} and not obj.hide_render]
    points = [point for obj in shown if not is_surface(obj) for point in _outermost(obj)]
    closer = {name: _closer(scene, view, points) for name, view in views.items()} if points else views
    scene.render.resolution_x, scene.render.resolution_y = size
    return closer
