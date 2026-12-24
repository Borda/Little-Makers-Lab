"""Model a listening child with cupped hands behind both ears and a phone on a table.

Purpose: Show the finished setup and check that the cupped hands are a much larger catcher than the ear.
Scope: Read centimetres from dimensions.yaml. A painted figure stands for the child, faces the phone along the
    positive x axis and cups both hands behind the ears. The scene checks placement only, never loudness.
Usage: Run make model rabbit-ears or make render rabbit-ears from the repository root.
Outputs: Add the figure, the table, two books, the leaning phone, a floor and lighting to the shared studio.
Failure: Raise ValueError when a hand touches or covers the ear, the cup is too small in either position, the
    distance is wrong or the phone does not rest on the books.
Used by: The local studio workflow for the rabbit-ears opening.
"""

from math import cos, isclose, radians, sin, tan

import bpy
from mathutils import Matrix, Vector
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


def _limb(name: str, points: list, radius: float, finish: bpy.types.Material) -> bpy.types.Object:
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
    return limb


def _hand(d: dict, side: int, skin: bpy.types.Material) -> list[Vector]:
    """Cup one hand behind an ear with the opening towards the phone and return the outline of the cup."""
    ear, tall, wide = d["ear_height"], d["cup_height"], d["cup_width"]
    low, high = ear - 0.42 * tall, ear + 0.58 * tall
    inner = 9.4
    _oval("Hand skin palm", (-4.9, side * (inner + wide / 2 - 0.4), ear - 2), (2.8, wide + 0.6, 0.6 * tall), skin)
    for finger in range(4):
        y = side * (inner + finger * (wide - 1.7) / 3)
        top = high - (0, 0, 0.5, 1.6)[finger]
        _limb(
            "Hand skin finger",
            [(-5, y, ear), (-5.3, y, ear + 4), (-3.8, y, top - 1.8), (-1.0, y, top - 0.85)],
            0.85,
            skin,
        )
    _limb(
        "Hand skin thumb",
        [(-4.6, side * inner, ear - 4), (-2.6, side * inner, low + 1.2), (0, side * inner, low + 0.95)],
        0.95,
        skin,
    )
    return [Vector((0, side * inner, low)), Vector((0, side * (inner + wide), high))]


def _child(d: dict) -> None:
    """Assemble the listener with toes at x = 11.5 and check both positions of the hands."""
    ear = d["ear_height"]
    skin = material("Figure skin", (0.86, 0.56, 0.38), (8, 8, 8), 0.004)
    hair = material("Brown painted hair", (0.24, 0.105, 0.045), (8, 8, 8), 0.01)
    shirt = material("Teal cotton shirt", (0.05, 0.42, 0.38), (18, 18, 18), 0.01)
    denim = material("Blue denim", (0.13, 0.27, 0.52), (18, 18, 18), 0.01)
    dark = material("Dark rubber shoe", (0.03, 0.06, 0.11), (8, 8, 8), 0.004)

    _oval("Head skin", (0, 0, ear + 1), (20, 17, 23), skin)
    _oval("Hair", (-2.2, 0, ear + 4.6), (20.4, 18.2, 20), hair)
    _oval("Nose skin", (10, 0, ear - 0.8), (3, 2.6, 3), skin)
    for side in (-1, 1):
        _oval("Ink eye", (8.9, side * 3.7, ear + 1.6), (1.6, 1.9, 2.6), dark)
        _oval("Ear skin", (0, side * 8.9, ear), (4.2, 1.8, d["ear_length"]), skin)
        shoulder, elbow, wrist = (-1, side * 10, ear - 18.5), (-12, side * 25, ear - 24), (-5.4, side * 12.6, ear - 7)
        _limb("Sleeve cotton", [shoulder, elbow, wrist], 2.9, shirt)
        _limb("Leg denim", [(0, side * 5.4, 52), (0.6, side * 5.4, 28), (0, side * 5.4, 6)], 4.7, denim)
        _oval("Shoe rubber", (3, side * 5.4, 3.4), (17, 7.6, 6.8), dark)
        low, high = _hand(d, side, skin)
        if min(abs(low.y), abs(high.y)) <= 8.9:
            raise ValueError("A hand must stay beside the head and never press on the ear")
        # The same hand mirrored in front of the ear faces backwards, so one check of the opening serves both.
        cup = abs(high.y - low.y) * (high.z - low.z)
        if cup < 4 * 4.2 * d["ear_length"] * 0.785:
            raise ValueError("The cupped hand must open at least four times as wide as the ear")
        if not low.z < ear - d["ear_length"] / 2 < ear + d["ear_length"] / 2 < high.z:
            raise ValueError("The cup must reach above and below the ear")
    _limb("Neck skin", [(-0.8, 0, ear - 20), (-0.6, 0, ear - 14), (0, 0, ear - 7)], 3.5, skin)
    _oval("Shirt cotton shoulders", (-0.8, 0, ear - 21), (13.5, 27, 13), shirt)
    box("Shirt cotton body", (0, 0, 66), (14.5, 22, 37), shirt, 5)
    print(
        f"Cup {d['cup_height']:g} × {d['cup_width']:g} cm around an ear {d['ear_length']:g} cm long, clear on both sides"
    )


def _phone(d: dict, edge: float) -> None:
    """Lean the phone on two books, turned halfway between the child and the viewer."""
    top, length, lean = d["table_height"], d["phone_length"], radians(d["phone_lean"])
    red = material("Red book cloth", (0.62, 0.11, 0.07), (18, 18, 18), 0.006)
    blue = material("Blue book cloth", (0.07, 0.22, 0.5), (18, 18, 18), 0.006)
    pages = material("Cream paper pages", (0.93, 0.88, 0.74), (1, 1, 40), 0.004)
    case = material("Dark plastic phone case", (0.04, 0.07, 0.11), (8, 8, 8), 0.002)
    screen = material("Pale blue plastic screen", (0.42, 0.72, 0.9), (8, 8, 8), 0)
    thick, stack = 4.2, 8.4
    parts = []
    for level, finish in enumerate((blue, red)):
        z = top + thick * (level + 0.5)
        parts += [
            box("Book paper pages", (8.2, 0.4, z), (15, 21.4, thick - 0.8), pages, 0.05),
            box("Book cloth cover", (8, 0, z - thick / 2 + 0.25), (16, 22, 0.5), finish, 0.1),
            box("Book cloth cover", (8, 0, z + thick / 2 - 0.25), (16, 22, 0.5), finish, 0.1),
            box("Book cloth spine", (0.25, 0, z), (0.5, 22, thick), finish, 0.1),
        ]
    # The back of the phone passes through the top front edge of the books and its lower edge stands on the table.
    foot = -stack * tan(lean)
    for name, depth, size, finish in (
        ("Plastic phone case", -0.45, (0.9, 7.6, length), case),
        ("Plastic phone screen", -0.93, (0.08, 6.8, length - 1.6), screen),
    ):
        part = box(name, (depth, 0, length / 2), size, finish, 0.03)
        part.matrix_world = (
            Matrix.Translation((foot, 0, top + 0.9 * sin(lean))) @ Matrix.Rotation(lean, 4, "Y") @ part.matrix_world
        )
        parts.append(part)
    if length * cos(lean) <= stack or not 10 <= d["phone_lean"] <= 30:
        raise ValueError("The phone must reach over the books and lean back safely")
    place = Matrix.Translation((edge + 22, 0, 0)) @ Matrix.Rotation(radians(42), 4, "Z")
    for part in parts:
        part.matrix_world = place @ part.matrix_world


def assemble() -> None:
    """Place the listener and the table and check their distance."""
    d = dimensions()
    _child(d)
    toes, edge = 11.5, 11.5 + d["toe_gap"]
    top, width = d["table_height"], d["table_width"]
    maple = material("Maple wood", (0.74, 0.5, 0.28), (0.3, 9, 9), 0.008)
    slab = box("Maple wood top", (edge + width / 2, 0, top - 1.5), (width, 50, 3), maple, 0.4)
    for x in (edge + 5, edge + width - 5):
        for y in (-20, 20):
            box("Maple wood leg", (x, y, (top - 3) / 2), (4.5, 4.5, top - 3), maple, 0.3)
    _phone(d, edge)
    bpy.context.view_layer.update()
    near = min((slab.matrix_world @ Vector(corner)).x for corner in slab.bound_box)
    if not isclose(near - toes, d["toe_gap"], abs_tol=0.01):
        raise ValueError("The toes must be three big steps from the table")
    floorboards()
    light((40, -210, 260), (80, 0, 55), 900000, 170)
    light((-150, -120, 200), (0, 0, 80), 350000, 130)
    print(f"Toes to table {near - toes:g} cm, ears {d['ear_height']:g} cm and table {top:g} cm above the floor")
