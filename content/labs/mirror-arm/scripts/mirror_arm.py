"""Check and render two arms on one box, joined by two closed water circuits.

Purpose: Model how pressing one syringe of a pair moves the matching joint of the other arm.
Scope: Rigid geometry and equal transferred volumes. Friction, leaks, bending card and tape need a bench trial.
Usage: Run make model mirror-arm or make render mirror-arm.
Outputs: Log the start angles, the predicted answer of arm B, the syringe settings, the saddle fit and the clearances.
Failure: Raise ValueError when a joint leaves its syringe scale or fan, or when parts would collide.
Used by: The shared Blender studio.
"""

from itertools import pairwise
from math import asin, atan2, cos, degrees, hypot, pi, radians, sin

import bpy
from basin import molded_basin
from liquids import clear_wall, liquid
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material


def _solve(d, length, wanted, low=-40.0, high=45.0):
    """Find the joint angle that gives the wanted distance between two holes."""
    rising = length(d, high) > length(d, low)
    for _ in range(60):
        middle = (low + high) / 2
        if (length(d, middle) < wanted) == rising:
            low = middle
        else:
            high = middle
    return (low + high) / 2


def _shoulder(d, angle):
    """Return the hole distance of the lower syringe for an upper arm at this angle."""
    a, (back, down) = radians(angle), d["base_pin"]
    return hypot(d["boom_pin"] * cos(a) + back, d["boom_pin"] * sin(a) + down)


def _elbow(d, angle):
    """Return the hole distance of the upper syringe for a forearm at this angle to the upper arm."""
    a = radians(angle)
    return hypot(d["boom"] - d["elbow_pin"] - d["crank"] * sin(a), d["crank"] * cos(a))


def _start(d):
    """Work out both start angles of each arm from the syringe settings, then test the recorded moves."""
    area = pi * (d["bore"] / 2) ** 2
    starts = []
    for name, length, trial in (("Shoulder", _shoulder, -d["trials"][0]), ("Elbow", _elbow, d["trials"][1])):
        a, b = (_solve(d, length, d["collapsed_pins"] + ml / area) for ml in d["start_ml"])
        starts.append((a, b))
        print(f"{name} start: A {a:+.1f} degrees, B {b:+.1f} degrees.")
        edge = degrees(asin(d["strip"] / 2 / d["fan_radius"]))
        for move in (trial / 2, trial, d["own_step"] * (1 if trial > 0 else -1)):
            pushed = (length(d, a) - length(d, a + move)) * area
            answer = _solve(d, length, length(d, b) + pushed / area)
            left, right = d["start_ml"][0] - pushed, d["start_ml"][1] + pushed
            if left <= 0 or right >= d["capacity_ml"]:
                raise ValueError("Keep both plungers on their scales during the test")
            for angle in (a, a + move, b, answer):
                if not d["fan_range"][0] < angle + edge < d["fan_range"][1]:
                    raise ValueError("The upper edge of each part must stay on its fan")
            print(f"  A {move:+.1f}, B {answer - b:+.1f} degrees. A holds {left:.1f} ml, B {right:.1f} ml.")
        spans = [length(d, q) for q in (a, b)]
        print(f"  Hole spacing {min(spans) * 10:.0f}-{max(spans) * 10:.0f} mm.")
    return starts


def _fit(d):
    """Check that each saddle holds the wings of its syringe and leaves the plunger free."""
    length, base, wall = d["saddle"]
    thick, depth, span = d["wings"]
    radius = d["bore"] / 2 + d["barrel_wall"]
    axis = d["pin_head"] + radius
    behind = length - d["saddle_front"] - d["flange"] - d["notch"] / 2
    pad = d["collapsed_pins"] - d["pad_to_hole"] - 0.16 - (length - d["saddle_front"])
    through = (span - base) / 2 - d["saddle_card"]
    checks = {
        "play of the wings in the notch": d["notch"] - thick,
        "card behind the notch": behind,
        "wing past each wall": through,
        "wall above the middle of the wings": wall - axis,
        "wings above the bottom": axis - depth / 2,
        "barrel to each wall": base / 2 - radius,
        "saddle to the pushed-in plunger": pad,
    }
    for label, gap in checks.items():
        print(f"Saddle, {label}: {gap * 10:.1f} mm.")
        if gap <= 0:
            raise ValueError(f"The saddle does not fit: {label}")


def _prism(name, outline, back, front, finish):
    """Extrude an outline given in x and z between two depths."""
    n = len(outline)
    vertices = [(x, y, z) for y in (back, front) for x, z in outline]
    faces = [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))]
    faces.extend((i, i + n, (i + 1) % n + n, (i + 1) % n) for i in range(n))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    return obj


def _tube(name, path, radius, finish):
    """Sweep a round section along a smooth path."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 4
    spline = curve.splines.new("POLY")
    spline.points.add(len(path) - 1)
    for point, position in zip(spline.points, path):
        point.co = (*position, 1)
    curve.materials.append(finish)
    bpy.context.collection.objects.link(bpy.data.objects.new(name, curve))


def _smooth(knots, count=16):
    """Run a Catmull-Rom curve through the knots."""
    points = [knots[0], *knots, knots[-1]]
    path = []
    for a, b, c, e in zip(points, points[1:], points[2:], points[3:]):
        for i in range(count):
            t = i / count
            path.append(
                ((b * 2) + (c - a) * t + (a * 2 - b * 5 + c * 4 - e) * t**2 + (b * 3 - a - c * 3 + e) * t**3) / 2
            )
    return [*path, knots[-1]]


def _hose(d, route, wanted, clear, water):
    """Adjust the slack until the hose has its cut length, then lay it."""
    low, high = 0.0, 30.0
    for _ in range(40):
        slack = (low + high) / 2
        path = _smooth(route(slack))
        length = sum((a - b).length for a, b in pairwise(path))
        if length < wanted:
            low = slack
        else:
            high = slack
    lowest = min(p.z for p in path) - d["tube_od"] / 2
    if abs(length - wanted) > 0.1 or lowest < 0:
        raise ValueError(f"The hose cannot lie loosely: {length:.1f} cm, lowest point {lowest:.1f} cm")
    print(f"Hose {length:.1f} cm, slack {slack:.1f} cm, lowest point {lowest:.1f} cm.")
    _tube("Hose", path, d["tube_od"] / 2, clear)
    _tube("Water in the hose", path, d["tube_od"] / 2 - 0.1, water)


def _round(name, start, end, radius, finish):
    """Join two points with a round part."""
    delta = end - start
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=radius, depth=delta.length, location=(start + end) / 2)
    obj = bpy.context.object
    obj.name = name
    obj.rotation_euler = delta.to_track_quat("Z", "Y").to_euler()
    obj.data.materials.append(finish)
    for face in obj.data.polygons:
        face.use_smooth = len(face.vertices) == 4


def _saddle(d, place, side, look):
    """Fold a card saddle round the barrel, let the wings through its notches and tape it.

    place moves a part from the hole of the saddle to the scene.
    """
    length, base, wall = d["saddle"]
    thin, front = d["saddle_card"], d["saddle_front"]
    depth = thin + d["pin_head"] + d["bore"] + 2 * d["barrel_wall"]
    cut = d["flange"] - d["notch"] / 2, d["flange"] + d["notch"] / 2
    parts = [("Card saddle", (length / 2 - front, side * thin / 2, 0), (length, thin, base), "strip", 0.02)]
    for a, b in ((-front, cut[0]), (cut[1], length - front)):
        for z in (-1, 1):
            spot = ((a + b) / 2, side * wall / 2, z * (base + thin) / 2)
            parts.append(("Saddle wall", spot, (b - a, wall, thin), "strip", 0.02))
    for t in (-front, 2.8):
        parts.append(("Yellow tape", (t, side * depth / 2, 0), (1.2, depth + 0.08, base + 0.3), "tape", 0.25))
    for name, spot, size, finish, bevel in parts:
        part = box(name, spot, size, look[finish], bevel)
        part.matrix_world = place @ part.matrix_world


def _syringe(d, first, last, side, ml, look):
    """Lay one syringe beside the arm.

    Side is -1 in front of the card and +1 behind it.
    """
    axis = (last - first).normalized()
    radius = d["bore"] / 2 + d["barrel_wall"]
    centre = first + Vector((0, side * (d["saddle_card"] + d["pin_head"] + radius), 0))
    level = d["zero"] + ml / (pi * (d["bore"] / 2) ** 2)
    pad = (last - first).length - d["pad_to_hole"]

    def at(t):
        return centre + axis * t

    _round("Clear barrel", at(d["barrel_base"]), at(d["flange"]), radius, look["clear"])
    _round("Clear tip", at(d["tip"]), at(d["barrel_base"]), 0.21, look["clear"])
    _round("Water in the barrel", at(d["zero"]), at(level), d["bore"] / 2, look["water"])
    _round("Rubber seal", at(level), at(level + 0.3), d["bore"] / 2 + 0.01, look["rubber"])
    _round("White plastic plunger", at(level + 0.3), at(pad), 0.3, look["white"])
    _round("White plastic pad", at(pad - 0.16), at(pad), 0.95, look["white"])
    turn = Matrix.Translation(centre) @ Matrix.Rotation(-atan2(axis.z, axis.x), 4, "Y")
    wings = box("Clear wings", (d["flange"], 0, 0), d["wings"], look["clear"], 0.05)
    wings.matrix_world = turn @ wings.matrix_world
    # The bottom of the saddle lies between the barrel and the arm. The plunger tab folds over the pad.
    _saddle(d, Matrix.Translation(first - centre) @ turn, side, look)
    thin = d["saddle_card"]
    tab = box("Card tab", (0, side * thin / 2, 0), (2.0, thin, d["strip"]), look["strip"], 0.02)
    tab.matrix_world = Matrix.Translation(last - centre) @ turn @ tab.matrix_world
    foot = box("Folded card foot", (pad + 0.1, 0, 0), (0.2, 1.5, d["strip"]), look["strip"], 0.03)
    foot.matrix_world = turn @ foot.matrix_world
    return at(d["tip"]), axis


def _strip(length, margin, half):
    """Outline a strip with round ends whose first hole is the origin."""
    ends = [(length, 1), (0, -1)]
    return [
        (x + side * margin * sin(q), -side * half * cos(q))
        for x, side in ends
        for q in (i * pi / 12 for i in range(13))
    ]


def _fan(d):
    """Outline a fan with a tail for the tape."""
    low, high = (radians(v) for v in d["fan_range"])
    r = d["fan_radius"]
    arc = [(r * cos(q), r * sin(q)) for q in (low + i * (high - low) / 40 for i in range(41))]
    return [(-1.5, -1), (0, -1), *arc, (0, 1), (-1.5, 1)]


def _face(d, look):
    """Draw the robot face and both letters on the bottom of the box."""
    height = d["box"][2]
    for x in (-2.6, 2.6):
        for radius, finish, y in ((1.35, "ink", -0.02), (1.05, "eye", -0.03), (0.5, "ink", -0.04)):
            _round("Drawn eye", Vector((x, 0.02, height - 4)), Vector((x, y, height - 4)), radius, look[finish])
    smile = [Vector((2.5 * sin(q), -0.03, height - 5.6 - 1.6 * cos(q))) for q in (i * pi / 24 for i in range(-10, 11))]
    _tube("Drawn mouth", smile, 0.14, look["ink"])
    for x, name in ((-6.6, "A"), (6.6, "B")):
        bpy.ops.object.text_add(location=(x, -0.03, height - 5.4), rotation=(pi / 2, 0, 0))
        letter = bpy.context.object
        letter.data.body, letter.data.size, letter.data.align_x = name, 3.6, "CENTER"
        letter.data.materials.append(look["ink"])


def assemble() -> None:
    """Pose both arms at the start and check the room around them."""
    d = dimensions()
    shoulder, elbow = _start(d)
    _fit(d)
    width, depth, height = d["box"]
    inset_x, inset_z = d["hinge_inset"]
    card, strip = d["card"], d["strip"]

    look = {
        "clear": material("Clear plastic barrel", (0.63, 0.90, 0.98), (1, 1, 1), 0, 0.14),
        "water": material("Water", (0.035, 0.32, 0.70), (1, 1, 1), 0, 0.19),
        "rubber": material("Dark rubber seal", (0.03, 0.034, 0.038), (2, 2, 2), 0.002),
        "white": material("White plastic plunger", (0.80, 0.84, 0.86), (1, 1, 1), 0, 0.3),
        "tape": material("Yellow masking tape", (0.98, 0.73, 0.24), (12, 12, 12), 0.002),
        "strip": material("Brown card saddle", (0.63, 0.37, 0.17), (10, 12, 12), 0.006),
        "ink": material("Dark ink", (0.02, 0.03, 0.04), (1, 1, 1), 0),
        "eye": material("White paint", (0.90, 0.90, 0.86), (12, 12, 12), 0.002),
    }
    clear_wall(look["clear"])
    liquid(look["water"], (0.48, 0.82, 0.98), ripple=0)
    board = material("Brown cardboard arm", (0.80, 0.56, 0.30), (12, 12, 12), 0.008)
    teal = material("Pale green cardboard box", (0.30, 0.62, 0.52), (5, 5, 5), 0.004)
    paper = material("White paper fan", (0.90, 0.90, 0.86), (12, 12, 12), 0.002)
    ink = look["ink"]
    brass = material("Brass split pin", (0.80, 0.52, 0.16), (1, 1, 1), 0, 0.28)

    box("Shoebox", (0, depth / 2, height / 2), d["box"], teal, 0.12)
    _face(d, look)
    tips = {}
    for name, sign, index in (("A", -1, 0), ("B", 1, 1)):
        ml = d["start_ml"][index]

        def put(spot, y=0.0, sign=sign):
            x, z = spot
            return Vector((sign * (width / 2 - inset_x + x), y, height - inset_z + z))

        def turned(points, angle, move=(0, 0)):
            q = radians(angle)
            return [(x * cos(q) - z * sin(q) + move[0], x * sin(q) + z * cos(q) + move[1]) for x, z in points]

        def plate(label, points, y0, y1, finish, sign=sign, put=put):
            outline = [(put(p).x, put(p).z) for p in points]
            return _prism(label, outline if sign > 0 else outline[::-1], y1, y0, finish)

        upper, fore = shoulder[index], elbow[index]
        joint = turned([(d["boom"], 0)], upper)[0]
        half = strip / 2
        front = -0.1 - card
        plate("Shoulder fan", turned(_fan(d), 0), -0.05, -0.02, paper)
        plate("Upper arm", turned(_strip(d["boom"], d["margin"], half), upper), front, -0.1, board)
        reach, up = d["end_link"], d["crank"] + d["margin"]
        gap, deep = d["finger_gap"][0] / 2, reach - d["finger_gap"][1]
        fingers = [(reach, -half), (reach, -gap), (deep, -gap), (deep, gap), (reach, gap), (reach, half)]
        shape = [(-half, -half), *fingers, (half, half), (half, up), (-half, up)]
        plate("Forearm", turned(shape, upper + fore, joint), -0.08, -0.08 + card, board)
        plate("Elbow fan", turned(_fan(d), upper, joint), front - 0.05, front - 0.02, paper)
        for middle, tilt, y in (((0, 0), 0, -0.052), (joint, upper, front - 0.052)):
            for mark in range(d["fan_range"][0], d["fan_range"][1] + 1, 5):
                inner = d["fan_radius"] - (1.1 if mark % 10 == 0 else 0.7)
                line = [(inner, -0.03), (d["fan_radius"], -0.03), (d["fan_radius"], 0.03), (inner, 0.03)]
                plate("Fan mark", turned(line, mark + tilt, middle), y - 0.01, y, ink)

        # The lower syringe lies in front of the box, the upper one behind the arm.
        back, down = d["base_pin"]
        low_link = turned([(d["boom_pin"], 0)], upper)[0]
        high_link = turned([(d["elbow_pin"], 0)], upper)[0]
        crank = turned([(0, d["crank"])], upper + fore, joint)[0]
        base = put((-back, -down), -d["spacer"])
        tips[name] = [
            _syringe(d, base, put(low_link, -d["spacer"]), -1, ml, look),
            _syringe(d, put(high_link, 0.4), put(crank, 0.4), 1, ml, look),
        ]
        for spot, y0, y1 in (
            ((0, 0), front - 0.12, 0.2),
            (joint, front - 0.2, 0.35),
            (low_link, front - 0.45, 0.0),
            (high_link, front - 0.12, 0.5),
        ):
            _round("Split pin", put(spot, y0), put(spot, y1), 0.42, brass)
        elbow_z = put(joint).z - strip
        tail = high_link[0] + (d["tip"]) * abs(tips[name][1][1].x)
        if tail < inset_x + 1.5 or elbow_z < 1:
            raise ValueError("Leave room for the hose beside the box and for the elbow above the table")
        print(f"Arm {name}: elbow {elbow_z:.1f} cm above the tray, hose tip {tail - inset_x:.1f} cm beside the box.")

    reach = hypot(*(a - b for a, b in zip(tips["A"][0][0].xz, tips["B"][0][0].xz)))
    print(f"Lower hose spans {reach:.1f} cm.")

    def lower(slack):
        (a, da), (b, db) = tips["A"][0], tips["B"][0]
        rest = [Vector((x, -3 - slack * k, 1)) for x, k in ((-7, 0.7), (0, 1), (7, 0.7))]
        return [a + da * 0.6, a - da * 1.6, *rest, b - db * 1.6, b + db * 0.6]

    def upper_route(slack):
        (a, da), (b, db) = tips["A"][1], tips["B"][1]
        out = max(0, slack - 6) * 0.8
        rest = [Vector((x, -4.4 - out * k, 1.1 + max(0, 6 - slack * k))) for x, k in ((-9, 0.8), (0, 1), (9, 0.8))]
        bends = [Vector((p.x, -1.2, p.z - 4.5)) for p in (a - da * 1.5, b - db * 1.5)]
        return [a + da * 0.6, a - da * 1.5, bends[0], *rest, bends[1], b - db * 1.5, b + db * 0.6]

    _hose(d, lower, d["tube_lengths"][0], look["clear"], look["water"])
    _hose(d, upper_route, d["tube_lengths"][1], look["clear"], look["water"])

    tray = material("Blue-grey molded plastic", (0.15, 0.26, 0.35), (3, 3, 3), 0, 0.23)
    tray_w, tray_d = d["tray"]
    molded_basin(tray_w, tray_d, 0.44, 0.22, 0.78, 1.8, tray).location = (0, 0, -0.44)
    table = material("Warm grey tabletop", (0.69, 0.58, 0.50), (4, 8, 4), 0.006)
    box("Table", (0, 0, -0.94), (300, 300, 1), table, 0)
    light((-24, -40, 45), (0, 0, 9), 21000, 30)
    light((35, -18, 34), (0, 0, 9), 11000, 22)
