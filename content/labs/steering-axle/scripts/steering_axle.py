"""Model the go-kart and check its two steering settings.

Purpose: Ensure the same front beam meets both marks on the printed chassis with the nose and backrest folded.
Scope: Use centimetres from the isolated geometry file. Fold the body from one net, double the beams and revolve open cap,
    straw and cup profiles. Show the cup beside the car for the opening photograph. Only the trial diagram shows
    starting distance. Check rigid fits at the ends of the adjustment. Neither wheel slip, play around the pin
    nor travel is simulated.
Usage: Run make model steering-axle or make render steering-axle in the project root.
Outputs: Add the car, cup, floor and lamps to the studio scene and print measured gaps.
Failure: Raise ValueError on an invalid fit before the studio saves the model.
Used by: The lab builder through tools/studio.py in Blender.
"""

from math import atan2, cos, hypot, isclose, pi, sin, tau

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


def _mesh(name, points, faces, finish, thickness=0.0):
    """Join measured corners into one part and give thin sheets their thickness."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.update()
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    part.data.materials.append(finish)
    if thickness:
        part.modifiers.new("Sheet", "SOLIDIFY").thickness = thickness
    return part


def _slab(name, outline, low, high, finish):
    """Extrude a side view from one y position to another."""
    n = len(outline)
    points = [(x, y, z) for y in (low, high) for x, z in outline]
    faces = [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))]
    faces += [(i, i + n, (i + 1) % n + n, (i + 1) % n) for i in range(n)]
    return _mesh(name, points, faces, finish)


def _ribbon(name, outline, low, high, finish):
    """Fold a strip of thin card along a side view."""
    points = [(x, y, z) for x, z in outline for y in (low, high)]
    return _mesh(name, points, [(i, i + 1, i + 3, i + 2) for i in range(0, len(points) - 2, 2)], finish, 0.05)


def _tape(centre, angle, side, radius, finish):
    """Wrap each strip under the straw and up both edges of the beam."""
    path = [(-1.01, radius + 0.06), (-1.01, radius), (-0.65, radius)]
    path.extend((radius * sin(i * pi / 16), -radius * cos(i * pi / 16)) for i in range(-8, 9))
    path.extend([(0.65, radius), (1.01, radius), (1.01, radius + 0.06)])
    points = [(x, side * 3 + shift, z) for x, z in path for shift in (-0.5, 0.5)]
    faces = [(i, i + 1, i + 3, i + 2) for i in range(0, 2 * len(path) - 2, 2)]
    obj = _mesh("Masking tape", points, faces, finish, 0.012)
    obj.location = centre
    obj.rotation_euler.z = angle
    return obj


def _lock(d, x, angle, side, base, finish):
    """Hold the front beam to a rail beside its centre line.

    The strip leaves the marks in view.
    """
    along, across = Vector((-sin(angle), cos(angle), 0)), Vector((cos(angle), sin(angle), 0))
    edge, points = side * d["width"] / 2, []
    for shift in (0.08 * side, 1.0 * side):
        start = Vector((x, 0, base + 0.02)) + across * shift
        foot = start + along * ((edge - start.y) / along.y)
        foot.y += side * 0.02
        points += [start + along * side * 3.9, foot, foot + Vector((0, 0, 1))]
    return _mesh("Locking tape", points, [(0, 1, 4, 3), (1, 2, 5, 4)], finish, 0.012)


def _verify(d, chassis, beam, parts, centre, angle, depth):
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
    deck = min(v.z for v in points(chassis))
    base = min(v.z for v in points(beam))
    edge = max(v.y for v in points(chassis))
    check("Sleeve centre", (start + end) / 2, 0)
    check("Sleeve length", end - start, d["sleeve"])
    check("Shaft length", high - low, d["axle"])
    check("Beam contact", max(v.z for v in points(beam)), deck)
    check("Straw as long as beam", max((v - Vector(centre)).dot(axis) for v in points(beam)), end)
    check("Sleeve contact", max(v.z for v in points(sleeve)), base)
    check("Pivot inset", max(v.x for v in points(chassis)) - abs(sleeve.location.x), d["inset"])
    check("Steering offset", edge * abs(axis.x / axis.y), d["offset"] if angle else 0)
    if bore <= radius:
        raise ValueError("The skewer must turn inside the straw")
    for strip in strips:
        reach = max(v.z for v in points(strip))
        if not base < reach < deck or any(abs((v - Vector(centre)).dot(axis)) > end for v in points(strip)):
            raise ValueError("Tape misses the edges of the beam")
    if max(abs(v.x) for v in points(beam)) > d["length"] / 2:
        raise ValueError("The turned beam sticks out past the deck")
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


def _fit_axles(d, chassis, base, depth, finishes, *, illustrated):
    """Check the fixed rear and both front positions, retaining only the displayed assembly."""
    wood, teal, red, gold, kraft, paper, ink = finishes
    wheel = base - d["beam_layers"] * d["thickness"] - d["outside"] / 2
    sleeve, shaft = d["outside"] / 2, d["shaft"] / 2
    x = d["length"] / 2 - d["inset"]
    half, bore = d["sleeve"] / 2, d["bore"] / 2
    lip, wall = half + d["gap"], d["wall"]
    turned = atan2(2 * d["offset"], d["width"])
    for position, angle in [(-x, 0), (x, 0), (x, turned)]:
        centre = (position, 0, wheel)
        height = d["beam_layers"] * d["thickness"]
        beam = box("Beam", (position, 0, base - height / 2), (d["beam"], d["sleeve"], height), kraft, 0.02)
        beam.rotation_euler.z = angle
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
        _verify(d, chassis, beam, parts, centre, angle, depth)
        parts.append(beam)
        sheet = box("Paper on the beam", (position, 0, base), (d["beam"], d["sleeve"], 0.01), paper, 0)
        line = box("Centre line", (position, 0, base + 0.006), (0.08, d["sleeve"], 0.01), ink, 0)
        sheet.rotation_euler.z = line.rotation_euler.z = angle
        parts += [sheet, line]
        if position == x:
            parts += [_lock(d, position, angle, side, base, gold) for side in (-1, 1)]
        if not illustrated or (position == x and not angle):
            for part in parts:
                bpy.data.objects.remove(part, do_unlink=True)


def _fit_body(d, base, finishes):
    """Fold the rails, nose and backrest of the single net and keep them off the steering marks."""
    kraft, paper, teal, ink, violet, gold = finishes
    end, edge, card = d["length"] / 2, d["width"] / 2, d["thickness"]
    start, top, front = d["nose_start"], d["rail"], d["rail_front"]
    pivot, slope = end - d["inset"], (top - front) / (end - start)
    outline = [(x, base + z) for x, z in ((-end, 0), (end, 0), (end, front), (start, top), (-end, top))]
    for side in (-1, 1):
        _slab("Rail", outline, side * (edge - card), side * edge, kraft)
        _slab("Printed paper", outline, side * edge, side * (edge + 0.01), paper)
        # The left end of the front beam moves back and the right end moves forward.
        for x, finish in ((-pivot, ink), (pivot, ink), (pivot - side * d["offset"], violet)):
            box("Mark", (x, side * (edge + 0.012), base + 0.35), (0.08, 0.012, 0.7), finish, 0)
    if not isclose(hypot(end - start, top - front), d["nose_top"], abs_tol=0.01):
        raise ValueError("The nose does not reach from the front fold to its end on the rails")
    if start + d["nose_tape"] > pivot - d["offset"] - d["beam"] / 2:
        raise ValueError("The tape on the nose covers the place of the steering tape")
    lift = base + top + card
    _ribbon("Nose", [(start, lift), (end, base + front + card), (end, base)], -edge, edge, teal)
    low, high = start + 0.05, start + d["nose_tape"]
    for side in (-1, 1):
        near, far = side * (edge + 0.03), side * (edge - 1.2)
        points = []
        for x in (low, high):
            z = lift + 0.08 - (x - start) * slope
            points += [(x, far, z), (x, near, z), (x, near, z - 1.6)]
        _mesh("Nose tape", points, [(0, 1, 4, 3), (1, 2, 5, 4)], gold, 0.012)
        rear = [(-end - 0.08, side * 0.8), (-end - 0.08, near), (-end + 1.4, near)]
        points = [(x, y, base + z) for x, y in rear for z in (0.8, 1.7)]
        _mesh("Backrest tape", points, [(0, 1, 3, 2), (2, 3, 5, 4)], gold, 0.012)
    disc = bpy.ops.mesh.primitive_cylinder_add
    disc(vertices=64, radius=0.95, depth=0.01, location=(4.9, 0, lift + 0.08 - 2.4 * slope))
    bpy.context.object.name = "Number circle"
    bpy.context.object.rotation_euler.y = atan2(top - front, end - start)
    bpy.context.object.data.materials.append(paper)

    half = d["back_top"] / 2
    rim = [(-edge, 0), (edge, 0), (edge, top), (half, d["back"]), (-half, d["back"]), (-edge, top)]
    _mesh("Backrest", [(-end, y, base + z) for y, z in rim], [tuple(range(6))], kraft, 0.05)
    disc(vertices=48, radius=0.4, depth=0.08, location=(pivot, 0, base + card + 0.04))
    bpy.context.object.name = "Split pin head"
    bpy.context.object.data.materials.append(gold)
    legs = d["pin"] - 2 * card
    if not 0.6 < legs < d["sleeve"] / 2:
        raise ValueError("The legs of the pin do not open inside the folded beam")
    print(f"Body: cockpit {start + end:.2f} cm, pin legs {legs:.2f} cm inside the beam")


def assemble() -> None:
    """Check both steering marks across the cap sizes and leave the example car on the floor."""
    d = dimensions()
    kraft = material("Inside of a cereal box", (0.62, 0.5, 0.36), (18, 18, 20), 0.028)
    wood = material("Bamboo", (0.8, 0.53, 0.24), (15, 2, 15), 0.012)
    teal = material("Turquoise straw", (0.012, 0.6, 0.58), (5, 5, 5), 0.005)
    red = material("Vermilion cap", (0.98, 0.075, 0.014), (30, 30, 30), 0.007, 0.37)
    gold = material("Masking tape", (0.99, 0.64, 0.12), (15, 15, 15), 0.014)
    ink = material("Graphite", (0.065, 0.043, 0.036), (14, 14, 14), 0.01)
    violet = material("Violet ink", (0.1, 0.04, 0.3), (14, 14, 14), 0.01)
    paper = material("Cream paper", (0.99, 0.92, 0.74), (20, 20, 20), 0.012)
    blue = material("Paper coloured turquoise", (0.02, 0.5, 0.56), (20, 20, 20), 0.012)
    finishes = (wood, teal, red, gold, kraft, paper, ink)
    thickness = d["thickness"]
    for diameter, depth, illustrated in (
        (d["cap_diameter_min"], d["cap_depth_min"], False),
        (d["cap_diameter_max"], d["cap_depth_min"], False),
        (d["cap_diameter_max"], d["cap_depth_max"], False),
        (d["wheel"], d["depth"], True),
    ):
        base = diameter / 2 + d["outside"] / 2 + d["beam_layers"] * thickness
        chassis = box("Cardboard", (0, 0, base + thickness / 2), (d["length"], d["width"], thickness), kraft, 0.02)
        print(f"Caps: {diameter:g} cm across, {depth:g} cm deep")
        _fit_axles(d, chassis, base, depth, finishes, illustrated=illustrated)
        if not illustrated:
            bpy.data.objects.remove(chassis, do_unlink=True)

    _fit_body(d, base, (kraft, paper, blue, ink, violet, gold))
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
    _revolve("Empty paper cup", profile, paper, (12.4, 6, 0), 0, upright=True)
    floorboards(cool=True)
    for pos, power, size in [((-15, -12, 24), 8200, 16), ((17, 15, 20), 6100, 20)]:
        light(pos, Vector((0, 0, 2)), power, size)
