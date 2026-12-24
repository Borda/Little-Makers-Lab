"""Model a child with flat fingers on the throat behind a table with two toy animals.

Purpose: Show the finished setup and check that the fingers lie lightly on the front of the child's own throat.
Scope: Read centimetres from dimensions.yaml. A painted figure stands for the child and faces the positive x axis.
    The scene checks placement only. It does not show or predict the tremble.
Usage: Run make model humming-throat or make render humming-throat from the repository root.
Outputs: Add the figure, a table, a toy bee, a toy snake, a floor and lighting to the shared studio.
Failure: Raise ValueError when a fingertip presses into the neck or hangs clear of it, the fingers do not fit between
    chin and collar, the toys do not fit on the table or the table touches the child.
Used by: The local studio workflow for the humming-throat opening.
"""

from math import hypot

import bpy
from playroom import floorboards
from studio import box, dimensions, light, material


def _oval(name: str, center: tuple, size: tuple, finish: bpy.types.Material) -> bpy.types.Object:
    """Add one smooth rounded part."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=0.5, location=center)
    part = bpy.context.object
    part.name = name
    part.dimensions = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    part.data.materials.append(finish)
    for face in part.data.polygons:
        face.use_smooth = True
    return part


def _limb(name: str, points: list, radius: float, finish: bpy.types.Material) -> None:
    """Sweep a round bar through the points and round both ends."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 8
    spline = curve.splines.new("BEZIER")
    spline.bezier_points.add(len(points) - 1)
    for node, point in zip(spline.bezier_points, points):
        node.co = point
        node.handle_left_type = node.handle_right_type = "AUTO"
    limb = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(limb)
    curve.materials.append(finish)
    for point in (points[0], points[-1]):
        _oval(f"{name} end", point, (2 * radius,) * 3, finish)


def _hand(d: dict, skin: bpy.types.Material) -> None:
    """Lay flat fingers across the front of the throat and check the light touch."""
    ear, neck, r = d["ear_height"], d["neck_radius"], d["finger_radius"]
    top = ear - 12.6
    heights = [top - 2.05 * r * n for n in range(d["fingers"])]
    chin, collar = ear - 10.5, ear - 19.5
    if heights[0] + r > chin or heights[-1] - r < collar:
        raise ValueError("The fingers must fit between the chin and the collar")
    reach = neck + r
    for n, z in enumerate(heights):
        tip = (0.96 * reach, 0.28 * reach * (1, 1.3, 1, 0.8)[n % 4], z)
        gap = hypot(tip[0], tip[1]) - reach
        if not -0.1 <= gap <= 0.2:
            raise ValueError("Each fingertip must touch the throat without pressing into it")
        _limb("Hand skin finger", [(7.6, -7.6, z - 1.2), (6.3, -3.6, z - 0.3), tip], r, skin)
    middle = sum(heights) / len(heights)
    _oval("Hand skin palm", (8.4, -9.6, middle - 1.6), (4.2, 6.6, 7), skin)
    _limb("Hand skin thumb", [(8.2, -10.4, middle), (8.8, -9.0, middle + 2.4), (8.4, -6.8, middle + 3.8)], 0.9, skin)


def _child(d: dict) -> None:
    """Assemble the child with the toes at x = 11.5."""
    ear = d["ear_height"]
    skin = material("Figure skin", (0.86, 0.56, 0.38), (8, 8, 8), 0.004)
    hair = material("Brown painted hair", (0.24, 0.105, 0.045), (8, 8, 8), 0.01)
    shirt = material("Teal cotton shirt", (0.05, 0.42, 0.38), (18, 18, 18), 0.01)
    denim = material("Blue denim", (0.13, 0.27, 0.52), (18, 18, 18), 0.01)
    dark = material("Dark rubber shoe", (0.03, 0.06, 0.11), (8, 8, 8), 0.004)

    _oval("Head skin", (0, 0, ear + 1), (20, 17, 23), skin)
    _oval("Hair", (-2.2, 0, ear + 4.6), (20.4, 18.2, 20), hair)
    _oval("Nose skin", (10, 0, ear - 0.8), (3, 2.6, 3), skin)
    _limb("Dark painted mouth", [(8.0, -2, ear - 5.3), (8.6, 0, ear - 5.5), (8.0, 2, ear - 5.3)], 0.28, dark)
    for side in (-1, 1):
        _oval("Ink eye", (8.9, side * 3.7, ear + 1.6), (1.6, 1.9, 2.6), dark)
        _oval("Ear skin", (0, side * 8.9, ear), (4.2, 1.8, 6.4), skin)
        _limb("Leg denim", [(0, side * 5.4, 52), (0.6, side * 5.4, 28), (0, side * 5.4, 6)], 4.7, denim)
        _oval("Shoe rubber", (3, side * 5.4, 3.4), (17, 7.6, 6.8), dark)
    _limb("Neck skin", [(0, 0, ear - 23), (0, 0, ear - 15), (0, 0, ear - 7)], d["neck_radius"], skin)
    _oval("Shirt cotton shoulders", (-1.2, 0, ear - 25.4), (13.5, 28, 12), shirt)
    box("Shirt cotton body", (-0.4, 0, 63), (13.5, 22, 34), shirt, 5)
    _limb("Sleeve cotton", [(-1, -11, ear - 24.5), (3, -18, ear - 35), (8.2, -12.4, ear - 21.5)], 2.8, shirt)
    _limb("Sleeve cotton", [(-1, 11, ear - 24.5), (-2, 15, ear - 36), (3, 14, ear - 47)], 2.8, shirt)
    _oval("Hand skin", (4, 14, ear - 51), (4.5, 4, 7), skin)
    _hand(d, skin)


def _bee(x: float, y: float, top: float, size: float) -> None:
    """Stand a toy bee on the table with its head towards positive x."""
    yellow = material("Yellow wool felt", (0.95, 0.62, 0.08), (24, 24, 24), 0.01)
    black = material("Dark wool felt", (0.05, 0.06, 0.09), (24, 24, 24), 0.01)
    white = material("White wool felt", (0.86, 0.9, 0.93), (24, 24, 24), 0.01)
    belly = 0.62 * size
    middle = top + belly / 2
    _oval("Toy bee felt body", (x, y, middle), (size, belly, belly), yellow)
    for shift, girth in ((-0.2, 0.97), (0.12, 1.02)):
        _oval("Toy bee felt stripe", (x + shift * size, y, middle), (0.24 * size, girth * belly, girth * belly), black)
    for side in (-1, 1):
        wing = _oval("Toy bee felt wing", (x - 1, y + side * 2.8, middle + 0.62 * belly), (4.6, 1, 6.6), white)
        wing.rotation_euler = (side * -0.45, -0.3, 0)
        _oval("Toy bee felt eye", (x + 0.41 * size, y + side * 1.9, middle + 1), (1, 1, 1.4), black)
        feeler = [(x + 0.32 * size, y + side * 1.3, middle + 3), (x + 0.42 * size, y + side * 1.8, middle + 5.6)]
        _limb("Toy bee felt feeler", feeler, 0.25, black)


def _snake(start: float, y: float, top: float, size: float) -> float:
    """Lay a toy snake on the table with a raised head and return the tip of its tongue."""
    green = material("Green wool felt", (0.2, 0.55, 0.25), (24, 24, 24), 0.01)
    red = material("Red wool felt", (0.75, 0.1, 0.08), (24, 24, 24), 0.01)
    black = material("Dark wool felt", (0.05, 0.06, 0.09), (24, 24, 24), 0.01)
    r, neck = 1.7, start + 1.5 * size
    body = [
        (start + r, y + 3, top + r),
        (start + 0.45 * size, y - 3, top + r),
        (start + 0.85 * size, y + 2.5, top + r),
        (start + 1.25 * size, y - 2, top + r),
        (neck, y, top + 5.5),
        (neck + 1, y, top + 10),
    ]
    _limb("Toy snake felt body", body, r, green)
    _oval("Toy snake felt head", (neck + 2, y, top + 11.4), (6.4, 4.4, 4), green)
    for side in (-1, 1):
        _oval("Toy snake felt eye", (neck + 3.3, y + side * 1.6, top + 12.6), (0.9, 0.9, 1.1), black)
    _limb("Toy snake felt tongue", [(neck + 4.8, y, top + 11.2), (neck + 7.6, y, top + 11.4)], 0.22, red)
    return neck + 7.8


def assemble() -> None:
    """Place the child, the table and the toys and check their distances."""
    d = dimensions()
    if not 2 <= d["fingers"] <= 4 or d["neck_radius"] <= 2 * d["finger_radius"]:
        raise ValueError("Give a real neck and two to four flat fingers")
    if d["table_gap"] <= 0:
        raise ValueError("The table must stand clear of the child")
    _child(d)
    top, width, depth, size = d["table_height"], d["table_width"], d["table_depth"], d["toy_length"]
    edge = 11.5 + d["table_gap"]
    maple = material("Maple wood", (0.74, 0.5, 0.28), (0.3, 9, 9), 0.008)
    box("Maple wood top", (edge + width / 2, 0, top - 1.5), (width, depth, 3), maple, 0.4)
    for x in (edge + 5, edge + width - 5):
        for y in (-depth / 2 + 5, depth / 2 - 5):
            box("Maple wood leg", (x, y, (top - 3) / 2), (4.5, 4.5, top - 3), maple, 0.3)
    plaster = material("Pale plaster wall", (0.6, 0.72, 0.74), (6, 6, 6), 0.004)
    box("Back wall", (-60, 110, 90), (560, 10, 180), plaster, 0.3)
    start = edge + 9
    _bee(start + size / 2, -4, top, size)
    if _snake(start + size + 6, -4, top, size) >= edge + width:
        raise ValueError("Both toys must fit on the table")
    floorboards()
    light((60, -230, 240), (30, 0, 85), 800000, 160)
    light((-150, -120, 200), (0, 0, 90), 300000, 130)
    print(f"{d['fingers']} flat fingers touch the throat below the chin, table {d['table_gap']:g} cm from the toes")
