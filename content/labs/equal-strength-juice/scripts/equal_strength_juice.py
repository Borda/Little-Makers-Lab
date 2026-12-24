"""Stand three glasses of water in front of a folded paper tent with a syrup bottle and a tablespoon.

Purpose: Check that the three recipes fit one kind of glass, that the water alone is deep enough to see from the side,
    that the syrup shares of the first two recipes match and differ from the third, and that the tablespoon holds 15 ml.
Scope: Work in centimetres and millilitres from the prepared geometry. The view freezes the start, with only the water
    poured. It does not model how syrup mixes, how a liquid looks from the side or how sweet each mixture tastes.
Usage: Run make model equal-strength-juice or make render equal-strength-juice from the project root.
Outputs: Print fill depths, syrup shares, label clearance and spoon volume. Add the glasses, tent, bottle and spoon to the studio.
Failure: Reject a glass that overflows or is too shallow to read, unequal syrup shares, a tent too small for its labels,
    a spoon bowl that misses 15 ml or that is too wide for a glass, and parts that overlap.
Used by: The studio for the juice card and the chapter preview.
"""

from math import asin, cos, isclose, pi, radians, sin, tan, tau

import bpy
from geometry import beveled_cylinder, evaluated_box_bounds, mesh_object
from playroom import kitchen_table
from studio import box, dimensions, light, material


def _glass(x, d, shell):
    """Build one open drinking glass from rings, with a solid base and a clear mouth."""
    radius, wall, height, base = d["cup_radius"], d["cup_wall"], d["cup_height"], d["cup_base"]
    count = 96
    rings = [(radius + wall, 0), (radius + wall, height), (radius, height), (radius, base)]
    vertices = [(r * cos(tau * i / count), r * sin(tau * i / count), z) for r, z in rings for i in range(count)]
    faces = [tuple(reversed(range(count))), tuple(range(3 * count, 4 * count))]
    for start in range(0, 3 * count, count):
        for i in range(count):
            a, b = start + i, start + (i + 1) % count
            faces.append((a, b, b + count, a + count))
    glass = mesh_object("Drinking glass", vertices, faces, shell)
    glass.location.x = x
    for face in glass.data.polygons:
        face.use_smooth = abs(face.normal.z) < 0.01
    return glass


def _liquid(name, x, d, spoons, colour):
    """Fill a glass with a whole number of spoons and return the depth in centimetres."""
    ml = spoons * d["spoon_ml"]
    depth = ml / (pi * d["cup_radius"] ** 2)
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=96, radius=d["cup_radius"] - 0.02, depth=depth, location=(x, 0, d["cup_base"] + depth / 2)
    )
    fill = bpy.context.object
    fill.name = name
    fill.data.materials.append(colour)
    for face in fill.data.polygons:
        face.use_smooth = abs(face.normal.z) < 0.01
    return depth


def _glasses(d):
    """Set the three glasses with the water poured and check every recipe against the glass."""
    shell = material("Clear glass", (0.92, 0.97, 0.99), (1, 1, 1), 0, 0.08)
    shader = shell.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Transmission Weight"].default_value = 1
    shader.inputs["IOR"].default_value = 1.47
    water = material("Tap water", (0.45, 0.75, 0.95), (1, 1, 1), 0, 0.12)
    water.node_tree.nodes.get("Principled BSDF").inputs["Transmission Weight"].default_value = 0.15
    inner = 2 * d["cup_radius"]
    outer = inner + 2 * d["cup_wall"]
    if d["spacing"] <= outer:
        raise ValueError("The glasses must stand apart")
    xs = []
    for index, (syrup, spoons) in enumerate(zip(d["syrup"], d["water"])):
        x = (index - 1) * d["spacing"]
        xs.append(x)
        _glass(x, d, shell)
        start = _liquid(f"Water {spoons}", x, d, spoons, water)
        total = (syrup + spoons) * d["spoon_ml"]
        full = total / (pi * d["cup_radius"] ** 2)
        room = d["cup_height"] - d["cup_base"] - full
        if start < d["min_depth"] or room < d["min_headroom"]:
            raise ValueError(f"Recipe {syrup} + {spoons} needs a deeper start or a taller glass")
        share = syrup / (syrup + spoons)
        print(
            f"Recipe {syrup} + {spoons}: water {spoons * d['spoon_ml']:g} ml at {start:.2f} cm, "
            f"total {total:g} ml at {full:.2f} cm, {room:.2f} cm to the rim, syrup share {syrup}/{syrup + spoons} = {share:.3f}"
        )
    shares = [s / (s + w) for s, w in zip(d["syrup"], d["water"])]
    if not isclose(shares[0], shares[1]) or isclose(shares[0], shares[2]):
        raise ValueError("The first two recipes must share one syrup fraction and the third must differ")
    if d["water"][1] != 2 * d["water"][0] or d["syrup"][1] != 2 * d["syrup"][0]:
        raise ValueError("The second recipe must be the first one doubled")
    return xs, outer


def _tent(d, xs, outer):
    """Fold the A4 sheet into a tent behind the glasses and write the three recipes above them."""
    width, length, thick = d["paper"]
    theta = radians(d["tilt"])
    span = xs[-1] - xs[0] + outer
    if span > width:
        raise ValueError("The three glasses must fit in front of the sheet")
    y0 = outer / 2 + d["paper_gap"]
    sheet = material("White card", (0.93, 0.92, 0.89), (18, 18, 18), 0.01)
    front = box(
        "Tent front", (0, y0 + length / 2 * sin(theta), length / 2 * cos(theta)), (width, thick, length), sheet, 0.01
    )
    front.rotation_euler = (-theta, 0, 0)
    back = box(
        "Tent back", (0, y0 + 1.5 * length * sin(theta), length / 2 * cos(theta)), (width, thick, length), sheet, 0.01
    )
    back.rotation_euler = (theta, 0, 0)
    top = length * cos(theta)
    ink = material("Graphite", (0.046, 0.045, 0.064), (9, 9, 9), 0.002)
    for x, syrup, spoons in zip(xs, d["syrup"], d["water"]):
        z = d["label_z"]
        y = y0 + z * tan(theta) - 0.04 * cos(theta)
        bpy.ops.object.text_add(location=(x, y, z + 0.04 * sin(theta)), rotation=(radians(90) - theta, 0, 0))
        label = bpy.context.object
        label.name = f"Recipe {syrup} + {spoons}"
        label.data.body = f"{syrup} + {spoons}"
        label.data.align_x = "CENTER"
        label.data.align_y = "CENTER"
        label.data.size = d["label_size"]
        label.data.materials.append(ink)
        bpy.context.view_layer.update()
        (a, b), _, (low, high) = evaluated_box_bounds(label)
        if low <= d["cup_height"] + 0.3 or high >= top - 0.4 or a < -width / 2 or b > width / 2:
            raise ValueError("A recipe label must sit on the sheet above its glass")
        if not abs((a + b) / 2 - x) < 0.3:
            raise ValueError("A recipe label must stand over its glass")
        print(
            f"Label {label.data.body}: {a:.1f} to {b:.1f} cm across, {low:.1f} to {high:.1f} cm high, top edge of sheet {top:.1f} cm"
        )
    print(f"Tent: {width:g} cm wide, {top:.1f} cm high, glasses span {span:.1f} cm")
    return y0 + 2 * length * sin(theta)


def _triangles(faces):
    """Split every face into triangles that keep its winding."""
    for f in faces:
        for k in range(1, len(f) - 1):
            yield f[0], f[k], f[k + 1]


def _tetra(v0, v1, v2):
    """Return the signed volume between a triangle and the origin, which lies on the open rim plane."""
    cross = (v1[1] * v2[2] - v1[2] * v2[1], v1[2] * v2[0] - v1[0] * v2[2], v1[0] * v2[1] - v1[1] * v2[0])
    return (v0[0] * cross[0] + v0[1] * cross[1] + v0[2] * cross[2]) / 6


def _bottle(d, xs, outer):
    """Stand the syrup bottle to the right of the glasses."""
    x, y = d["bottle_x"], d["bottle_y"]
    r, h = d["bottle_radius"], d["bottle_height"]
    if x - r <= xs[-1] + outer / 2 + 0.5:
        raise ValueError("The bottle must stand clear of the last glass")
    glass = material("Syrup", (0.5, 0.02, 0.03), (1, 1, 1), 0, 0.15)
    glass.node_tree.nodes.get("Principled BSDF").inputs["Transmission Weight"].default_value = 0.25
    beveled_cylinder("Syrup bottle", (x, y, h / 2), r, h, glass)
    beveled_cylinder("Bottle neck", (x, y, h + d["neck_height"] / 2), d["neck_radius"], d["neck_height"], glass)
    cap = material("White cap", (0.9, 0.9, 0.88), (6, 6, 6), 0.003, 0.4)
    beveled_cylinder(
        "Bottle cap", (x, y, h + d["neck_height"] + d["cap_height"] / 2), d["cap_radius"], d["cap_height"], cap
    )
    paper = material("Bottle label", (0.96, 0.93, 0.8), (14, 14, 14), 0.004)
    box("Label", (x, y - r - 0.01, h * 0.45), (2 * r * 0.8, 0.04, h * 0.45), paper, 0.01)


def _spoon(d, x, y):
    """Lay a tablespoon on the table and check that its bowl holds one spoon of liquid."""
    a, b, c = d["bowl"]
    count, rings = 48, 24
    vertices = [(0.0, 0.0, -c)]
    for k in range(1, rings + 1):
        t = (pi / 2) * k / rings
        vertices += [
            (a * sin(t) * cos(tau * i / count), b * sin(t) * sin(tau * i / count), -c * cos(t)) for i in range(count)
        ]
    faces = [(0, 1 + (i + 1) % count, 1 + i) for i in range(count)]
    for k in range(rings - 1):
        for i in range(count):
            p, q = 1 + k * count + i, 1 + k * count + (i + 1) % count
            faces.append((p, q, q + count, p + count))
    steel = material("Steel", (0.7, 0.72, 0.74), (3, 3, 3), 0.002, 0.25)
    steel.node_tree.nodes.get("Principled BSDF").inputs["Metallic"].default_value = 0.85
    bowl = mesh_object("Spoon bowl", vertices, faces, steel)
    solid = bowl.modifiers.new("Wall", "SOLIDIFY")
    solid.thickness = 0.08
    volume = abs(sum(_tetra(vertices[tri[0]], vertices[tri[1]], vertices[tri[2]]) for tri in _triangles(faces)))
    if not isclose(volume, d["spoon_ml"], abs_tol=0.3):
        raise ValueError(f"The spoon bowl holds {volume:.2f} ml, not {d['spoon_ml']:g} ml")
    if 2 * b >= 2 * d["cup_radius"] - 1:
        raise ValueError("The spoon bowl must fit in a glass")
    length, width, thick = d["handle"]
    bowl.location = (x, y, c + 0.1)
    slope = asin((c - thick) / length)
    handle = box(
        "Spoon handle",
        (x + a - 0.2 + length / 2 * cos(slope), y, (c + thick) / 2 + 0.1),
        (length, width, thick),
        steel,
        0.1,
    )
    handle.rotation_euler = (0, slope, 0)
    print(f"Spoon bowl {2 * a:.1f} × {2 * b:.1f} cm, {c:.2f} cm deep, holds {volume:.2f} ml")


def assemble() -> None:
    """Pour the water, fold the tent, set the bottle and the spoon, then light the table."""
    d = dimensions()
    xs, outer = _glasses(d)
    _tent(d, xs, outer)
    _bottle(d, xs, outer)
    _spoon(d, -7.5, -9.5)
    table = material("Pale maple", (0.75, 0.58, 0.40), (0.4, 9, 8), 0.009)
    kitchen_table(d["table"][0], d["table"][1], table)
    light((-18, -22, 30), (2, 0, 4), 9000, 18)
    light((20, -8, 24), (2, 0, 4), 5000, 14)
