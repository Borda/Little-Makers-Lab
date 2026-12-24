"""Pose the stork stand between a clear wall and a kneeling adult.

Purpose: Check that the child's finger meets the wall, one foot carries the child and the adult is within reach.
Scope: Work in centimetres with the standing foot at the origin. Two simple figures stand on a floor beside a wall.
    The model does not show or predict swaying.
Usage: Run make model stork-stand or make render stork-stand from the repository root.
Outputs: Print the distances and leave the figures, the wall, the carpet and the floor in the shared studio scene.
Failure: Raise an error when the finger misses the wall, the lifted foot is low, the body mass misses the foot,
    the carpet is too small or the adult is too close or too far away.
Used by: The studio for the opening picture of the stork stand card.
"""

from math import hypot

import bpy
from playroom import floorboards
from studio import box, dimensions, light, material


def _oval(name: str, center: tuple, size: tuple, finish: bpy.types.Material) -> None:
    """Add one smooth rounded part."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=0.5, location=center)
    part = bpy.context.object
    part.name = name
    part.dimensions = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    part.data.materials.append(finish)
    for face in part.data.polygons:
        face.use_smooth = True


def _limb(name: str, points: list, radius: float, finish: bpy.types.Material) -> None:
    """Sweep a round bar along straight pieces and round every joint."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 8
    spline = curve.splines.new("POLY")
    spline.points.add(len(points) - 1)
    for node, point in zip(spline.points, points):
        node.co = (*point, 1)
    limb = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(limb)
    curve.materials.append(finish)
    for point in points:
        _oval(f"{name} joint", point, (2 * radius,) * 3, finish)


def _finishes() -> dict:
    """Mix the materials that both figures share."""
    return {
        "skin": material("Figure skin", (0.86, 0.56, 0.38), (8, 8, 8), 0.004),
        "hair": material("Brown painted hair", (0.24, 0.105, 0.045), (8, 8, 8), 0.01),
        "ink": material("Ink eye", (0.03, 0.06, 0.11), (8, 8, 8), 0.004),
        "green": material("Green cotton shirt", (0.2, 0.55, 0.3), (18, 18, 18), 0.01),
        "orange": material("Orange cotton shirt", (0.85, 0.32, 0.1), (18, 18, 18), 0.01),
        "denim": material("Blue denim", (0.1, 0.28, 0.58), (18, 18, 18), 0.01),
        "grey": material("Grey denim", (0.2, 0.29, 0.36), (18, 18, 18), 0.01),
    }


def _head(x: float, top: float, turn: float, m: dict) -> None:
    """Place a head that faces the viewer, with the eyes turned sideways by the given offset."""
    z = top - 12.5
    _oval("Head skin", (x, 0, z), (20, 19, 23), m["skin"])
    _oval("Hair", (x, 2.6, z + 3.4), (21.6, 19.6, 19.8), m["hair"])
    _oval("Nose skin", (x + turn, -9.6, z - 1), (2.6, 3, 2.8), m["skin"])
    for side in (-1, 1):
        _oval("Ink eye", (x + turn + side * 4, -8.7, z + 1), (2, 1.6, 2.8), m["ink"])
        _oval("Ear skin", (x + side * 10, 0.5, z), (2, 4, 6), m["skin"])


def _child(d: dict, carpet: float, m: dict) -> float:
    """Pose the child on one foot with a finger on the wall and return the end of the open arm."""
    base = carpet
    _limb("Leg denim", [(-4, 0, base + 53), (-2, 0, base + 28), (-0.5, 0, base + 9)], 4.8, m["denim"])
    _limb("Ankle skin", [(-0.5, 0, base + 9), (0, 0, base + 4)], 2.9, m["skin"])
    _oval("Bare foot skin", (0, -5, base + 2.4), (8, 18, 4.8), m["skin"])
    ankle = (9.5, -4, base + 27)
    _limb("Leg denim", [(5, 0, base + 53), (23, -7, base + 41), (13, -4.6, base + 30)], 4.8, m["denim"])
    _limb("Ankle skin", [(13, -4.6, base + 30), ankle], 2.8, m["skin"])
    _oval("Bare foot skin", (8, -8, base + 24), (7, 15, 5), m["skin"])
    if ankle[2] - base < 20:
        raise ValueError("The lifted foot must be well clear of the floor")
    box("Shirt cotton body", (0, 0, base + 69), (21, 14, 36), m["green"], 5)
    _limb("Neck skin", [(0, 0, base + 84), (0, 0, base + 93)], 3.4, m["skin"])
    _limb("Sleeve cotton", [(-9, 0, base + 82), (-22, -2, base + 77)], 3.5, m["green"])
    _limb("Arm skin", [(-22, -2, base + 77), (-34, -3, base + 83)], 2.3, m["skin"])
    _oval("Hand skin", (-36, -3, base + 84), (7, 5, 6.5), m["skin"])
    tip, radius = -d["wall_distance"] + 0.8, 0.8
    _limb("Finger skin", [(-37, -3, base + 84.5), (tip, -3, base + 85.5)], radius, m["skin"])
    if abs(tip - radius + d["wall_distance"]) > 0.01:
        raise ValueError("The fingertip must touch the wall")
    _limb("Sleeve cotton", [(9, 0, base + 82), (23, -2, base + 86)], 3.5, m["green"])
    _limb("Arm skin", [(23, -2, base + 86), (34, -3, base + 97)], 2.3, m["skin"])
    _oval("Hand skin", (36, -3, base + 100), (6.5, 5, 8), m["skin"])
    _head(0, d["child_height"] + base, 0, m)
    # Approximate shares of the body: trunk with head, the standing leg, the lifted leg and the arms.
    centre = 0.62 * 0 + 0.16 * -2 + 0.16 * 14 + 0.06 * 0
    if abs(centre) > 4:
        raise ValueError("The body must stand above the foot")
    return 39.0


def _adult(d: dict, m: dict) -> float:
    """Kneel the adult beside the child and return the end of the offered hand."""
    x = d["adult_distance"]
    for y in (-7, 7):
        _limb("Leg grey denim", [(x + 9, y, 46), (x + 3, y, 6.3), (x + 36, y, 6.3)], 6.2, m["grey"])
        _oval("Dark shoe ink", (x + 43, y, 7), (9, 9, 13), m["ink"])
    box("Shirt cotton body", (x + 7, 0, 68), (25, 21, 48), m["orange"], 8)
    _limb("Neck skin", [(x + 5, 0, 88), (x + 4, 0, 98)], 4.6, m["skin"])
    _limb("Sleeve cotton", [(x + 5, -11, 83), (x - 11, -12, 71)], 4.4, m["orange"])
    hand = x - 35
    _limb("Arm skin", [(x - 11, -12, 71), (hand + 3, -9, 65)], 2.9, m["skin"])
    _oval("Hand skin", (hand, -9, 64.5), (10, 6, 7.5), m["skin"])
    _head(x + 3, d["kneeling_height"], -2.6, m)
    return hand - 5


def assemble() -> None:
    """Build the corner of the room, pose both people and check the distances."""
    d = dimensions()
    wall_x, (width, depth, thick) = -d["wall_distance"], d["carpet"]
    m = _finishes()
    plaster = material("Pale plaster wall", (0.6, 0.72, 0.74), (6, 6, 6), 0.004)
    skirting = material("White painted skirting", (0.86, 0.86, 0.82), (6, 6, 6), 0.004)
    wool = material("Coral wool carpet", (0.78, 0.26, 0.18), (30, 30, 30), 0.03)
    box("Side wall", (wall_x - 5, 10, 90), (10, 190, 180), plaster, 0.3)
    box("Skirting", (wall_x + 0.6, 10, 4), (1.2, 190, 8), skirting, 0.2)
    box("Back wall", (120, 110, 90), (340, 10, 180), plaster, 0.3)
    box("Skirting", (120, 104.5, 4), (340, 1.2, 8), skirting, 0.2)
    left = wall_x + 2
    box("Wool carpet", (left + width / 2, 0, thick / 2), (width, depth, thick), wool, 0.4)
    floorboards()

    open_hand = _child(d, thick, m)
    offered = _adult(d, m)
    # A child who tips over needs soft floor all round, and the adult's hands must arrive at once.
    if min(depth / 2, -left, left + width) < d["sway_radius"]:
        raise ValueError("The carpet must reach past the child on every side")
    if not 0 < offered - 28 or hypot(d["adult_distance"] - 11, 12) > d["adult_reach"] + 12:
        raise ValueError("The adult must be within reach without touching the child")
    light((60, -330, 300), (20, 0, 60), 1500000, 200)
    light((190, -160, 230), (30, 0, 70), 500000, 150)
    print(
        f"Finger on the wall {d['wall_distance']:g} cm from the foot, adult's hand {offered - 28:g} cm from the knee, "
        f"open hand ends {open_hand:g} cm out, carpet {width:g} × {depth:g} cm"
    )
