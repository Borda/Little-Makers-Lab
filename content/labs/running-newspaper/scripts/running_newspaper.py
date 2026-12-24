"""Pose a child at the start with a newspaper sheet pressed to the tummy.

Purpose: Check that the sheet suits the smallest child and that the track leaves room to run and to stop.
Scope: Work in centimetres from the prepared geometry. The child is a simple painted figure 105 cm tall who stands
    still with both palms on the sheet. Air, running and the slide of the paper are not simulated.
Usage: Run make model running-newspaper or make render running-newspaper from the project root.
Outputs: Print measurements and leave the child, the sheet, the book and the floor in the shared studio.
Failure: Raise ValueError for a sheet near the face or knees, a missing contact, a book in the way or a short track.
Used by: The studio for the opening of the card and the chapter preview.
"""

from math import cos, pi, sin

import bpy
from geometry import mesh_bounds
from mathutils import Matrix, Vector
from playroom import floorboards
from studio import box, dimensions, light, material


def _oval(name: str, center: tuple, size: tuple, surface: bpy.types.Material) -> bpy.types.Object:
    """Make a smooth rounded part with the given outer size."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=0.5, location=center)
    part = bpy.context.object
    part.name = name
    part.dimensions = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    part.data.materials.append(surface)
    bpy.ops.object.shade_smooth()
    return part


def _limb(name: str, start: tuple, end: tuple, radius: float, surface: bpy.types.Material) -> None:
    """Join two points with a round limb that has rounded ends."""
    a, b = Vector(start), Vector(end)
    bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=radius, depth=(b - a).length, location=(a + b) / 2)
    limb = bpy.context.object
    limb.name = name
    limb.rotation_euler = (b - a).to_track_quat("Z", "Y").to_euler()
    limb.data.materials.append(surface)
    bpy.ops.object.shade_smooth_by_angle()
    for point in (start, end):
        _oval(f"{name} joint", point, (2 * radius,) * 3, surface)


def _torso(d: dict, surface: bpy.types.Material) -> bpy.types.Object:
    """Raise an upright oval trunk whose front line stands at half the torso depth."""
    low, high = d["knee_height"] + 17, d["shoulder_height"]
    bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=0.5, depth=high - low, location=(0, 0, (low + high) / 2))
    trunk = bpy.context.object
    trunk.name = "Cotton shirt"
    trunk.scale = (d["torso_depth"], d["torso_width"], 1)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    trunk.data.materials.append(surface)
    edge = trunk.modifiers.new("Soft edges", "BEVEL")
    edge.width, edge.segments = 2.5, 6
    bpy.ops.object.shade_smooth_by_angle()
    return trunk


def _front(d: dict, y: float) -> float:
    """Give the depth of the sheet at the distance y from its middle line: round the tummy, then straight wings."""
    a, b = d["torso_depth"] / 2, d["torso_width"] / 2
    edge = 0.72 * b
    x = a * (1 - (min(abs(y), edge) / b) ** 2) ** 0.5
    return x - 0.35 * max(0.0, abs(y) - edge)


def _strip(name: str, d: dict, area: tuple, surface: bpy.types.Material, lift: float) -> bpy.types.Object:
    """Lay one curved patch on the tummy; area is left, right, bottom and top on the sheet."""
    left, right, bottom, top = area
    n = 80
    rows = [(left + (right - left) * i / n, z) for z in (bottom, top) for i in range(n + 1)]
    points = [(_front(d, y) + lift, y, z) for y, z in rows]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], [(i, i + 1, i + n + 2, i + n + 1) for i in range(n)])
    mesh.update()
    for face in mesh.polygons:
        face.use_smooth = True
    patch = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(patch)
    mesh.materials.append(surface)
    return patch


def _newspaper(d: dict) -> bpy.types.Object:
    """Hang the sheet sideways in front of the tummy and print a headline, a picture and columns on it."""
    page = material("Newsprint paper", (0.86, 0.83, 0.74), (6, 6, 6), 0.004)
    ink = material("Dark print on paper", (0.09, 0.12, 0.15), (6, 6, 6), 0)
    grey = material("Grey print on paper", (0.42, 0.45, 0.47), (6, 6, 6), 0)
    wide, top = d["paper_width"] / 2, d["paper_top"]
    low = top - d["paper_height"]
    gap = d["paper_thickness"]
    sheet = _strip("Newspaper sheet", d, (-wide, wide, low, top), page, gap)
    _strip("Headline", d, (-wide + 3, wide - 3, top - 5, top - 2.4), ink, gap + 0.06)
    _strip("Picture", d, (-wide + 3, -2, top - 18, top - 7), grey, gap + 0.06)
    for i in range(9):
        z = top - 8 - 2.2 * i
        _strip("Printed line", d, (1.5, wide - 3, z - 0.4, z + 0.4), grey, gap + 0.06)
        if z < top - 20:
            _strip("Printed line", d, (-wide + 3, -2, z - 0.4, z + 0.4), grey, gap + 0.06)
    return sheet


def _child(d: dict) -> tuple[bpy.types.Object, list[bpy.types.Object], bpy.types.Object]:
    """Assemble the figure facing along x and return the trunk, both palms and the head."""
    skin = material("Peach painted skin", (0.83, 0.52, 0.36), (4, 4, 4), 0.004)
    shirt = material("Green cotton shirt", (0.12, 0.5, 0.27), (12, 12, 12), 0.02)
    jeans = material("Blue cotton trousers", (0.07, 0.27, 0.55), (12, 12, 12), 0.02)
    shoe = material("Violet rubber shoe", (0.36, 0.2, 0.62), (8, 8, 8), 0.01)
    hair = material("Brown painted hair", (0.16, 0.065, 0.03), (5, 5, 20), 0.03)
    dark = material("Dark painted eye", (0.02, 0.03, 0.05), (5, 5, 5), 0)
    trunk = _torso(d, shirt)
    top = d["child_height"]
    neck = d["shoulder_height"]
    _limb("Neck", (0, 0, neck - 2), (0, 0, neck + 7), 3.4, skin)
    head = _oval("Head", (0.5, 0, top - 10.5), (19, 18.5, 21), skin)
    _oval("Hair", (-1.7, 0, top - 8.2), (19.4, 20.4, 18.4), hair)
    for side in (-1, 1):
        _oval("Ear", (0.5, side * 9.3, top - 11), (3, 2.4, 4.4), skin)
        _oval("Eye", (9.4, side * 3.5, top - 10), (1.3, 1.9, 2.5), dark)
        _limb("Leg", (0, side * 5.6, 46), (0, side * 6.2, 7), 4.6, jeans)
        _oval("Shoe", (3, side * 6.4, 4), (19, 8.6, 8), shoe)
    for i in range(9):
        t = -0.6 + 1.2 * i / 8
        _oval("Smile", (9.1 - 0.7 * abs(t), 3.6 * sin(t), top - 13.6 - 1.6 * cos(t)), (0.7, 0.8, 0.7), dark)
    palms = []
    for side in (-1, 1):
        hold = side * 8
        face = _front(d, hold) + d["paper_thickness"]
        shoulder, elbow = (0, side * 13, neck - 6), (5, side * 22, neck - 20)
        wrist = (face + 2.2, side * 12, d["paper_top"] - 14.5)
        _limb("Sleeve", shoulder, elbow, 3.5, shirt)
        _limb("Forearm", elbow, wrist, 2.4, skin)
        palms.append(_oval("Palm", (face + 1.35, hold, d["paper_top"] - 14), (2.7, 8.4, 7), skin))
        for i in range(4):
            z = d["paper_top"] - 11.4 - 1.7 * i
            tip = side * 1.6
            _limb("Finger", (face + 1.4, side * 5.5, z), (_front(d, tip) + 0.95, tip, z), 0.85, skin)
    return trunk, palms, head


def _book(d: dict) -> bpy.types.Object:
    """Lay the book with the result page beside the start."""
    cover = material("Red book cover", (0.62, 0.1, 0.06), (8, 8, 8), 0.01)
    white = material("White paper", (0.93, 0.93, 0.9), (8, 8, 8), 0.003)
    line = material("Grey print on paper", (0.3, 0.38, 0.44), (6, 6, 6), 0)
    wide, deep, high = d["book"]
    x, y = d["book_place"]
    book = box("Book", (x, y, high / 2), (wide, deep, high), cover, 0.4)
    box("Page", (x, y, high + 0.03), (wide - 3, deep - 1.5, 0.06), white, 0)
    for i in range(3):
        box("Table line", (x + 5 - 5 * i, y, high + 0.08), (0.35, deep - 7, 0.05), line, 0)
    return book


def _check(d: dict, sheet: bpy.types.Object, parts: tuple, book: bpy.types.Object) -> None:
    """Compare the sheet with the body and the track with the run."""
    trunk, palms, head = parts
    (_, front), (left, right), (low, high) = mesh_bounds(sheet)
    trunk_front = mesh_bounds(trunk)[0][1]
    chin = mesh_bounds(head)[2][0]
    if high > d["shoulder_height"] or chin - high < 5:
        raise ValueError("The sheet must end at the shoulders, well below the chin")
    if low - d["knee_height"] < 15:
        raise ValueError("The sheet must stay clear of the lifted knees")
    if not d["torso_width"] < right - left < 2 * d["torso_width"]:
        raise ValueError("The sheet must cover the tummy without wrapping round the back")
    if abs(front - trunk_front - d["paper_thickness"]) > 0.02:
        raise ValueError("The sheet must touch the shirt")
    for palm in palms:
        (near, _), (inner, outer), (bottom, top) = mesh_bounds(palm)
        gap = near - _front(d, (inner + outer) / 2)
        if not 0 <= gap < 0.2 or bottom < low or top > high:
            raise ValueError("Both palms must lie on the sheet")
    if mesh_bounds(book)[0][0] < 25 or abs(d["book_place"][1]) < d["torso_width"] / 2:
        raise ValueError("The book must lie beside the running child")
    track, free = d["track_steps"] * d["adult_step"], d["stop_steps"] * d["adult_step"]
    let_go = d["steps_with_hands"] * d["child_step"]
    if track - let_go < 400 or free < 200:
        raise ValueError("Leave 4 m to run without hands and 2 m to stop")
    print(
        f"Sheet {right - left:.0f} × {high - low:.0f} cm, edge {low:.0f}–{high:.0f} cm above the floor, chin {chin:.0f} cm"
    )
    print(f"Track {track} cm, arms open after {let_go} cm, {track - let_go} cm without hands, {free} cm free behind")


def assemble() -> None:
    """Build the start of the run and check it."""
    d = dimensions()
    parts = _child(d)
    sheet = _newspaper(d)
    book = _book(d)
    bpy.context.view_layer.update()
    _check(d, sheet, parts, book)
    # Turn the child a little towards the reader so that the whole sheet can be seen.
    turn = Matrix.Rotation(-pi / 3.6, 4, "Z")
    for item in list(bpy.context.scene.objects):
        if item.type == "MESH" and item.name.split(".")[0] not in ("Book", "Page", "Table line"):
            item.matrix_world = turn @ item.matrix_world
    floorboards(0)
    light((260, -420, 330), (0, 0, 55), 2_600_000, 220)
    light((-300, -260, 260), (0, 0, 55), 1_000_000, 260)
