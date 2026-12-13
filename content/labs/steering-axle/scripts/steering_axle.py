"""Model the car and check its two steering settings.

Purpose: Ensure the same assembled axle fits both lines on the printed chassis.
Scope: Use centimetres from the isolated geometry file. Revolve open cap, straw and cup profiles.
    Show the cup beside the car for the opening photograph. Only the trial diagram shows starting distance.
    Check rigid fits at the ends of the adjustment. Neither wheel slip nor travel is simulated.
Usage: Run make model steering-axle or make render steering-axle in the project root.
Outputs: Add the car, cup, worktop and lamps to the studio scene and print measured gaps.
Failure: Raise ValueError on an invalid fit before the studio saves the model.
Used by: The lab builder through tools/studio.py in Blender.
"""

from math import atan2, cos, isclose, pi, sin, tau

import bpy
from mathutils import Vector
from playroom import floorboards
from studio import box, dimensions, light, material


def _revolve(name, profile, finish, centre, angle, *, upright=False):
    """Sweep a closed axial section around the local y axis, or z for the paper cup."""
    vertices, faces = [], []
    count = 96
    for i in range(count):
        theta = i * tau / count
        for j, (length, radius) in enumerate(profile):
            vertices.append((radius * cos(theta), length, radius * sin(theta)))
            a, b = i * len(profile), (i + 1) % count * len(profile)
            k = (j + 1) % len(profile)
            faces.append((a + j, b + j, b + k, a + k))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    part.data.materials.append(finish)
    part.location = centre
    part.rotation_euler = (pi / 2 if upright else 0, 0, angle)
    return part


def _tape(centre, angle, side, radius, finish):
    """Drape each strip under the straw with both ends touching the cardboard."""
    path = [(-1.1, radius), (-0.65, radius)]
    path.extend((radius * sin(i * pi / 16), -radius * cos(i * pi / 16)) for i in range(-8, 9))
    path.extend([(0.65, radius), (1.1, radius)])
    mesh = bpy.data.meshes.new("Masking tape")
    mesh.from_pydata(
        [(x, side * 0.9 + shift, z) for x, z in path for shift in (-0.4, 0.4)],
        [],
        [(i, i + 1, i + 3, i + 2) for i in range(0, 2 * len(path) - 2, 2)],
    )
    obj = bpy.data.objects.new("Masking tape", mesh)
    bpy.context.collection.objects.link(obj)
    obj.location = centre
    obj.rotation_euler.z = angle
    obj.data.materials.append(finish)
    obj.modifiers.new("Tape thickness", "SOLIDIFY").thickness = 0.012
    return obj


def _verify(d, chassis, parts, centre, angle, depth):
    """Project actual mesh vertices onto the axle and measure contacts in world space."""
    bpy.context.view_layer.update()
    axis = Vector((-sin(angle), cos(angle), 0))

    def check(label, actual, expected):
        """Account for single-precision mesh coordinates in centimetres."""
        if not isclose(actual, expected, abs_tol=0.00001):
            raise ValueError(f"{label}: measured {actual:g} cm, expected {expected:g} cm")

    def points(obj):
        """Read the mesh after positioning it on the car."""
        return [obj.matrix_world @ v.co for v in obj.data.vertices]

    def profile(obj):
        """Return longitudinal stops and the smallest radius around the intended pivot line."""
        offsets = [p - Vector(centre) for p in points(obj)]
        lengths = [p.dot(axis) for p in offsets]
        return min(lengths), max(lengths), min(p.cross(axis).length for p in offsets)

    sleeve, shaft, left, right, *strips = parts
    start, end, bore = profile(sleeve)
    low, high, radius = profile(shaft)
    base = min(v.z for v in points(chassis))
    edge = max(v.y for v in points(chassis))
    check("Sleeve centre", (start + end) / 2, 0)
    check("Sleeve length", end - start, d["sleeve"])
    check("Shaft length", high - low, d["axle"])
    check("Sleeve contact", max(v.z for v in points(sleeve)), base)
    check("Pivot inset", max(v.x for v in points(chassis)) - abs(sleeve.location.x), d["inset"])
    check("Steering offset", edge * abs(axis.x / axis.y), d["offset"] if angle else 0)
    if bore <= radius:
        raise ValueError("The skewer must turn inside the straw")
    for strip in strips:
        check("Tape reaches board", max(v.z for v in points(strip)), base)
        if any(abs(v.y) > edge or abs(v.x) > d["length"] / 2 for v in points(strip)):
            raise ValueError("Tape runs past the board")
    for side, cap in [(-1, left), (1, right)]:
        first, last, hole = profile(cap)
        check("Skewer grip", hole, radius)
        check("Ground contact", min(v.z for v in points(cap)), 0)
        gap = start - last if side < 0 else first - end
        check("Wheel gap", gap, d["gap"])
        recess = low - first if side < 0 else last - high
        clearance = min(side * v.y for v in points(cap)) - edge
        if gap <= 0 or clearance <= 0 or not 0 < recess < depth - d["wall"]:
            raise ValueError("A cap rubs the board, misses the shaft or exposes its tip")
        print(
            f"Axle x={centre[0]:g}, side={side}: gap {gap:.2f}, recess {recess:.2f}, board clearance {clearance:.3f} cm"
        )


def _fit_axles(d, chassis, wheel, depth, finishes, *, illustrated):
    """Check the fixed rear and both front positions, retaining only the displayed assembly."""
    wood, teal, red, gold = finishes
    sleeve, shaft = d["outside"] / 2, d["shaft"] / 2
    x = d["length"] / 2 - d["inset"]
    half, bore = d["sleeve"] / 2, d["bore"] / 2
    lip, wall = half + d["gap"], d["wall"]
    turned = atan2(2 * d["offset"], d["width"])
    # The underside drawing flips about the long edge when the wheels touch the floor.
    for position, angle in [(-x, 0), (x, 0), (x, turned)]:
        centre = (position, 0, wheel)
        tube = [(-half, bore), (half, bore), (half, sleeve), (-half, sleeve)]
        parts = [_revolve("Straw", tube, teal, centre, angle)]
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=64, radius=shaft, depth=d["axle"], location=centre, rotation=(pi / 2, 0, angle)
        )
        rod = bpy.context.object
        rod.name = "Skewer"
        rod.data.materials.append(wood)
        parts.append(rod)
        section = [(0, shaft), (wall, shaft), (wall, wheel - wall), (depth, wheel - wall), (depth, wheel), (0, wheel)]
        for side in (-1, 1):
            shape = [(side * (lip + y), r) for y, r in section[::side]]
            parts.append(_revolve("Cap", shape, red, centre, angle))
        parts.extend(_tape(centre, angle, side, sleeve, gold) for side in (-1, 1))
        _verify(d, chassis, parts, centre, angle, depth)
        if not illustrated or (position == x and not angle):
            for part in parts:
                bpy.data.objects.remove(part, do_unlink=True)


def assemble() -> None:
    """Check both steering lines across the cap sizes and leave the example car on the floor."""
    d = dimensions()
    kraft = material("Box card", (0.73, 0.42, 0.18), (18, 18, 20), 0.028)
    wood = material("Bamboo", (0.8, 0.53, 0.24), (15, 2, 15), 0.012)
    teal = material("Turquoise straw", (0.012, 0.6, 0.58), (5, 5, 5), 0.005)
    red = material("Vermilion cap", (0.98, 0.075, 0.014), (30, 30, 30), 0.007, 0.37)
    gold = material("Masking tape", (0.99, 0.64, 0.12), (15, 15, 15), 0.014)
    ink = material("Graphite", (0.065, 0.043, 0.036), (14, 14, 14), 0.01)
    finishes = (wood, teal, red, gold)
    thickness = d["thickness"]
    for diameter, depth, illustrated in (
        (d["cap_diameter_min"], d["cap_depth_min"], False),
        (d["cap_diameter_max"], d["cap_depth_min"], False),
        (d["cap_diameter_max"], d["cap_depth_max"], False),
        (d["wheel"], d["depth"], True),
    ):
        wheel = diameter / 2
        top = wheel + d["outside"] / 2 + thickness
        chassis = box("Cardboard", (0, 0, top - thickness / 2), (d["length"], d["width"], thickness), kraft, 0.02)
        print(f"Caps: {diameter:g} cm across, {depth:g} cm deep")
        _fit_axles(d, chassis, wheel, depth, finishes, illustrated=illustrated)
        if not illustrated:
            bpy.data.objects.remove(chassis, do_unlink=True)

    box("Arrow", (-0.5, 0, top), (5, 0.15, 0.01), ink, 0)
    for side in (-1, 1):
        box("Point", (1.36, side * 0.64, top), (1.95, 0.15, 0.01), ink, 0).rotation_euler.z = -side * pi / 4

    paper = material("Cream paper", (0.99, 0.92, 0.74), (20, 20, 20), 0.012)
    r, h = d["cup_diameter"] / 2, d["cup_height"]
    profile = [
        (0, 0),
        (0.1, 0),
        (0.1, r - 0.85),
        (h, r - 0.06),
        (h, r + 0.1),
        (h - 0.16, r + 0.1),
        (h - 0.16, r),
        (0, r - 0.8),
    ]
    _revolve("Empty paper cup", profile, paper, (10, 4, 0), 0, upright=True)
    floorboards(cool=True)
    for pos, power, size in [((-15, -12, 24), 8200, 16), ((17, 15, 20), 6100, 20)]:
        light(pos, Vector((0, 0, 2)), power, size)
