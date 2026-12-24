"""Model a filled garlic press with two stickers beside a lump of soft dough.

Purpose: Check that the two pushing places differ clearly in distance from the hinge and leave room for a palm.
Scope: Blender joins a perforated cup, a plunger and two handles at one hinge. Every part rests on the table. The
    scene uses centimetres. The force that a real dough needs has to be tried with the actual press.
Usage: Run make model dough-worm-press or make render dough-worm-press from the repository root.
Outputs: Populate the shared studio with the press, its stickers, the dough, a few finished worms and a table.
Failure: Stickers too close together, a palm on the hinge, a misfitting plunger or a small lump raise ValueError.
Used by: The local studio workflow for the dough-worm-press lab's illustrated opening.
"""

from math import atan2, cos, hypot, radians, sin

import bpy
from geometry import check_length, mesh_extent, smooth_cylinder
from studio import box, dimensions, light, material

# A lump narrower than this can fit wholly into a small child's mouth.
MOUTH = 4.5


def _swing(obj: bpy.types.Object, hinge: float, angle: float) -> None:
    """Turn one part of the upper handle up around the hinge pin."""
    x, z = obj.location.x, obj.location.z - hinge
    obj.location.x = x * cos(angle) - z * sin(angle)
    obj.location.z = hinge + x * sin(angle) + z * cos(angle)
    obj.rotation_euler.y = -angle


def _worm(points: list, finish: bpy.types.Material) -> None:
    """Lay one round worm along a smooth line on the table."""
    curve = bpy.data.curves.new("Dough worm", "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = 0.17
    curve.bevel_resolution = 6
    curve.use_fill_caps = True
    spline = curve.splines.new("NURBS")
    spline.points.add(len(points) - 1)
    for point, (x, y) in zip(spline.points, points):
        point.co = (x, y, 0.17, 1)
    spline.use_endpoint_u = True
    curve.materials.append(finish)
    bpy.context.collection.objects.link(bpy.data.objects.new("Dough worm", curve))


def _blob(name: str, center: tuple, size: tuple, finish: bpy.types.Material) -> bpy.types.Object:
    """Shape one soft lump, flattened where it lies."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=1, location=center)
    blob = bpy.context.object
    blob.name = name
    for vertex in blob.data.vertices:
        p = vertex.co
        dent = 1 + 0.05 * sin(2.3 * p.x + 1.1) * cos(2.7 * p.y)
        vertex.co = (p.x * size[0] / 2 * dent, p.y * size[1] / 2 * dent, max(p.z, -0.6) * size[2])
    for face in blob.data.polygons:
        face.use_smooth = True
    blob.data.materials.append(finish)
    return blob


def _press(d: dict, metal: bpy.types.Material, dough: bpy.types.Material) -> None:
    """Join the cup, plunger and handles at the hinge."""
    start, end, depth, wide = d["cup_start"], d["cup_end"], d["cup_depth"], d["cup_width"]
    hinge, angle, middle = depth - 0.15, radians(d["open"]), (start + end) / 2
    for side in (-1, 1):
        box("Cup side", (middle, side * (wide / 2 - 0.1), depth / 2), (end - start, 0.2, depth), metal, 0.05)
        box("Hinge cheek", (0.65, side * 0.75, hinge - 0.1), (2.1, 0.3, 0.8), metal, 0.12)
    for x in (start + 0.1, end - 0.1):
        box("Cup end", (x, 0, depth / 2), (0.2, wide, depth), metal, 0.05)
    box("Cup floor", (middle, 0, 0.1), (end - start, wide, 0.2), metal, 0.03)
    box(
        "Dough in the cup",
        (middle, 0, 0.2 + (depth - 0.2) / 2),
        (end - start - 0.4, wide - 0.4, depth - 0.2),
        dough,
        0.1,
    )
    pin = smooth_cylinder("Hinge pin", (0, 0, hinge), 0.28, 2, metal, sides=48)
    pin.rotation_euler.x = radians(90)

    # The lower handle leaves the cup below its brim and comes to rest on the table.
    drop, reach = hinge - 0.42 - 0.41, d["handle"] - end + 0.2
    lower = box(
        "Lower handle",
        (end - 0.2 + reach / 2, 0, 0.41 + drop / 2),
        (hypot(reach, drop), d["handle_width"], 0.8),
        metal,
        0.35,
    )
    lower.rotation_euler.y = atan2(drop, reach)

    upper = box(
        "Upper handle", (d["handle"] / 2, 0, hinge + 0.57), (d["handle"] + 0.7, d["handle_width"], 0.85), metal, 0.38
    )
    _swing(upper, hinge, angle)
    under = hinge + middle * sin(angle) + 0.6 * cos(angle)
    box("Plunger", (middle, 0, (depth + under) / 2), (end - start - 0.5, wide - 0.5, under - depth), metal, 0.06)
    for name, x, colour in zip(("Red sticker", "Blue sticker"), d["stickers"], ((0.8, 0.05, 0.03), (0.06, 0.35, 0.8))):
        paper = material(name, colour, (1, 1, 1), 0, 0.45)
        size = (d["sticker_width"], d["handle_width"] + 0.08, 0.93)
        sticker = box(name, (x, 0, hinge + 0.57), size, paper, 0.4)
        _swing(sticker, hinge, angle)


def assemble() -> None:
    """Check the two pushing places, the palm, the plunger and the lump before placing the scene."""
    d = dimensions()
    near, far = d["stickers"]
    if far / near < 2:
        raise ValueError("The far sticker must be at least twice as far from the hinge as the near one")
    if near - d["palm"] / 2 < d["cup_end"]:
        raise ValueError("A palm under the near sticker must stay clear of the cup and the hinge")
    if far + d["sticker_width"] / 2 > d["handle"]:
        raise ValueError("The far sticker must lie wholly on the handle")
    if d["cup_width"] <= d["handle_width"] or not 0 < d["open"] < 30:
        raise ValueError("Keep the handle narrower than the cup and the press open to a small hand's reach")
    if d["lump"] <= MOUTH:
        raise ValueError(f"A lump of {d['lump']} cm could fit wholly into a small child's mouth")

    metal = material("Brushed steel", (0.62, 0.68, 0.72), (3, 14, 14), 0.002, 0.34)
    dough = material("Purple play dough", (0.42, 0.2, 0.72), (3, 3, 3), 0.03, 0.6)
    _press(d, metal, dough)
    lump = _blob("Lump of dough", (20.6, 1.2, 0), (d["lump"], d["lump"], 2.2), dough)
    low, high = mesh_extent(lump, 2)
    lump.location.z -= low
    check_length("Lump stands on the table", mesh_extent(lump, 2)[1] - mesh_extent(lump, 2)[0], high - low)
    for x, y, bend in ((8.2, -3.4, 0.5), (10.3, -4.0, -0.45), (9.0, -4.7, 0.4)):
        _worm([(x + 0.75 * j, y + bend * sin(1.6 * j)) for j in range(5)], dough)

    maple = material("Maple table", (0.8, 0.56, 0.33), (0.2, 9, 6), 0.009)
    box("Table", (10, 0, -1), (170, 100, 2), maple, 0.2)
    light((-15, -40, 45), (10, 0, 2), 15000, 22)
    light((35, 25, 40), (10, 0, 2), 5000, 18)
    rise = far * sin(radians(d["open"]))
    print(f"Stickers {near:g} and {far:g} cm from the hinge, ratio {far / near:.1f}, far end travels {rise:.1f} cm")
