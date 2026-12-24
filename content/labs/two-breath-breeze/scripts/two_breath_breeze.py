"""Hold a cardboard roll between a child's chin and palm to set the distance for two breaths.

Purpose: Check that the roll touches the chin and the palm and leaves the mouth free.
Scope: Work in centimetres with the front of the chin at the origin. A simple head, two arms and a hollow roll show
    the moment before the first breath. The model does not show or predict air or warmth.
Usage: Run make model two-breath-breeze or make render two-breath-breeze from the repository root.
Outputs: Print the measured contacts and leave the child, the roll and the backdrop in the shared studio scene.
Failure: Raise an error when a contact is open, the roll covers the lips, the palm is too small or the two mouth
    openings are too alike.
Used by: The studio for the opening picture of the breath card.
"""

from math import cos, isclose, sin, tau

import bpy
from studio import box, dimensions, light, material

LIPS = 3.7


def _oval(name: str, center: tuple, size: tuple, finish: bpy.types.Material) -> bpy.types.Object:
    """Add one smooth rounded part of the given full size."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=0.5, location=center)
    part = bpy.context.object
    part.name = name
    part.dimensions = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    part.data.materials.append(finish)
    for face in part.data.polygons:
        face.use_smooth = True
    return part


def _limb(name: str, points: list, radius: float, finish: bpy.types.Material) -> None:
    """Sweep a round bar along the points and round every joint."""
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


def _roll(d: dict, finish: bpy.types.Material) -> bpy.types.Object:
    """Build the hollow roll along the x axis with its first end at the chin."""
    outer = d["roll_diameter"] / 2
    inner, n = outer - d["roll_wall"], 96
    rings = [(0, outer), (d["roll_length"], outer), (d["roll_length"], inner), (0, inner)]
    points = [(x, r * cos(i * tau / n), r * sin(i * tau / n)) for x, r in rings for i in range(n)]
    faces = [
        (k * n + i, k * n + (i + 1) % n, (k + 1) % 4 * n + (i + 1) % n, (k + 1) % 4 * n + i)
        for k in range(4)
        for i in range(n)
    ]
    mesh = bpy.data.meshes.new("Cardboard roll")
    mesh.from_pydata(points, [], faces)
    mesh.update()
    for face in mesh.polygons:
        face.use_smooth = True
    roll = bpy.data.objects.new("Cardboard roll", mesh)
    bpy.context.collection.objects.link(roll)
    mesh.materials.append(finish)
    edge = roll.modifiers.new("Sharp rims", "EDGE_SPLIT")
    edge.split_angle = 0.8
    return roll


def _blend(parts: list, reach: float) -> bpy.types.Object:
    """Melt the parts into one soft face and move its chin, within the reach of the roll, to the origin."""
    bpy.ops.object.select_all(action="DESELECT")
    for part in parts:
        part.select_set(True)
    bpy.context.view_layer.objects.active = parts[0]
    bpy.ops.object.join()
    face = bpy.context.object
    remesh = face.modifiers.new("One skin", "REMESH")
    remesh.mode, remesh.voxel_size, remesh.use_smooth_shade = "VOXEL", 0.25, True
    soften = face.modifiers.new("Soft seams", "SMOOTH")
    soften.factor, soften.iterations = 0.5, 60
    for modifier in (remesh.name, soften.name):
        bpy.ops.object.modifier_apply(modifier=modifier)
    bpy.context.view_layer.update()
    points = [face.matrix_world @ v.co for v in face.data.vertices]
    front = max(p.x for p in points if abs(p.y) <= reach and abs(p.z) <= reach)
    face.location.x -= front
    return face


def _head(d: dict, m: dict) -> bpy.types.Object:
    """Place a head in profile that looks along the x axis and return the blended face."""
    parts = [
        _oval("Chin skin", (-3, 0, 0), (6, 7.4, 5.8), m["skin"]),
        _oval("Jaw skin", (-6.2, 0, 2.4), (11.8, 11.6, 9.8), m["skin"]),
        _oval("Head skin", (-8, 0, 9.4), (17, d["head_width"], 19), m["skin"]),
    ]
    face = _blend(parts, d["roll_diameter"] / 2)
    _oval("Hair", (-9.6, 0, 12.2), (18.6, d["head_width"] + 1.4, 17), m["hair"])
    _oval("Nose skin", (0.7, 0, 7.6), (3, 2.6, 2.6), m["skin"])
    for height in (LIPS - 0.42, LIPS + 0.42):
        _oval("Closed lip", (-0.75, 0, height), (1.7, 3.8, 0.95), m["lip"])
    for side in (-1, 1):
        _oval("Ink eye", (-1.5, side * 4.3, 10.6), (1.5, 1.4, 2.4), m["ink"])
        _oval("Ear skin", (-9, side * 7.7, 8), (3.6, 1.8, 5), m["skin"])
    _limb("Neck skin", [(-9.5, 0, 0), (-10, 0, -8)], 3.9, m["skin"])
    _oval("Green cotton shirt", (-10.5, 0, -19), (22, 34, 25), m["green"])
    return face


def _hand(d: dict, m: dict) -> bpy.types.Object:
    """Hold the open palm against the far end of the roll, thumb towards the viewer, and return the palm."""
    x, long = d["roll_length"], d["hand_length"]
    thick, tall = 2.2, long * 0.58
    palm = box("Palm skin", (x + thick / 2, 0, 0.6), (thick, long * 0.5, tall), m["skin"], 0.9)
    top = 0.6 + tall / 2
    for i, reach in enumerate((0.9, 1.0, 0.94, 0.76)):
        y = -2.4 + i * 1.6
        length = long * 0.44 * reach
        _limb(
            "Finger skin",
            [(x + 1.2, y, top - 1), (x + 1.1, y, top + length * 0.5), (x + 0.6, y, top + length)],
            0.76,
            m["skin"],
        )
    _limb("Thumb skin", [(x + 1.2, -2.6, -1.4), (x + 0.9, -4.4, 0.8), (x + 0.5, -4.9, 2.9)], 0.86, m["skin"])
    _limb("Arm skin", [(x + 1.3, 0, -2.4), (x + 2.2, -0.4, -7)], 1.9, m["skin"])
    _limb("Sleeve cotton", [(x + 2.3, -0.4, -7.6), (x + 2.6, -2, -15), (-6, -14, -20)], 2.9, m["green"])
    return palm


def _helper(d: dict, m: dict) -> None:
    """Grip the middle of the roll from below with the other hand."""
    x, r = d["roll_length"] / 2, d["roll_diameter"] / 2
    _oval("Palm skin", (x, 0, -r - 1.2), (6.6, 5, 2.4), m["skin"])
    for i in range(4):
        side = x - 2.4 + i * 1.6
        _limb(
            "Finger skin", [(side, 1.4, -3.1), (side, 2.8, -1.6), (side, 3.05, 0.4), (side, 1.9, 2.5)], 0.75, m["skin"]
        )
    _limb("Thumb skin", [(x, -1.8, -3), (x + 0.2, -3, -0.9), (x + 0.4, -2.6, 1.7)], 0.85, m["skin"])
    _limb("Arm skin", [(x, 0, -r - 1.8), (x - 0.4, -0.6, -8)], 1.8, m["skin"])
    _limb("Sleeve cotton", [(x - 0.4, -0.6, -8.4), (x - 1, -3, -16), (-6, -14, -21)], 2.7, m["green"])


def assemble() -> None:
    """Pose the child with the roll and check both contacts, the free mouth and the two openings."""
    d = dimensions()
    m = {
        "skin": material("Figure skin", (0.86, 0.56, 0.38), (8, 8, 8), 0.004),
        "lip": material("Lip skin", (0.72, 0.3, 0.24), (8, 8, 8), 0.004),
        "hair": material("Brown painted hair", (0.24, 0.105, 0.045), (8, 8, 8), 0.01),
        "ink": material("Ink eye", (0.03, 0.06, 0.11), (8, 8, 8), 0.004),
        "green": material("Green cotton shirt", (0.2, 0.55, 0.3), (18, 18, 18), 0.01),
    }
    chin, palm = _head(d, m), _hand(d, m)
    _helper(d, m)
    roll = _roll(d, material("Kraft cardboard", (0.62, 0.40, 0.2), (3, 14, 14), 0.01))
    box("Backdrop", (0, 32, 0), (220, 2, 160), material("Pale plaster wall", (0.6, 0.72, 0.74), (6, 6, 6), 0.004), 0)

    bpy.context.view_layer.update()
    reach = d["roll_diameter"] / 2
    points = [[o.matrix_world @ v.co for v in o.data.vertices] for o in (chin, roll, palm)]
    points[0] = [p for p in points[0] if abs(p.z) <= reach and abs(p.y) <= reach]
    spans = [[p.x for p in part] for part in points]
    gaps = (min(spans[1]) - max(spans[0]), min(spans[2]) - max(spans[1]))
    if not all(isclose(gap, 0, abs_tol=0.02) for gap in gaps):
        raise ValueError(f"The roll must touch the chin and the palm, gaps {gaps}")
    if d["roll_diameter"] / 2 > LIPS - 0.9:
        raise ValueError("The roll must leave the lips free")
    if d["hand_length"] * 0.5 < d["roll_diameter"] or 0.6 + d["hand_length"] * 0.29 < LIPS:
        raise ValueError("The palm must cover the end of the roll and reach up to the mouth")
    if d["hippo_opening"] < 3 * d["fish_opening"]:
        raise ValueError("The two mouths must differ clearly")
    light((40, -90, 70), (4, 0, 2), 90000, 60)
    light((-60, -60, 30), (0, 0, 2), 25000, 50)
    print(
        f"Chin to palm {min(spans[2]) - max(spans[0]):.2f} cm, both roll contacts closed, lips {LIPS - 2.2:g} cm above"
    )
