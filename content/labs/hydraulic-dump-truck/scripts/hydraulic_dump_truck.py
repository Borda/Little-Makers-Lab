"""Check the dump truck at every dose of water and render it at a middle dose.

Purpose: Measure how far three equal doses of water tilt the empty bed, with B at both distances from the hinge.
Scope: Read centimetres and millilitres from dimensions.yaml. Treat both bores as equal and the water as incompressible.
    The folded hinge turns about the lower rear edge of the bed. Air, stretch of the tube, friction, a twisted bed,
    wear of the fold and a gap under the bed need a bench trial.
Usage: Run make model hydraulic-dump-truck or make render hydraulic-dump-truck from the project root.
Outputs: Log each angle, the gain of each dose and the clearances. Assemble one Blender scene.
Failure: Raise ValueError when water, travel, contact, clearance, the holder or the length of the tube fails.
Used by: The shared Blender studio for model checks and illustrated editions.
"""

from itertools import pairwise
from math import atan2, cos, degrees, hypot, isclose, pi, sin, tau

import bpy
from basin import molded_basin
from liquids import clear_wall, liquid
from mathutils import Vector
from studio import box, dimensions, light, material

GAP = 0.1


def _cylinder(name, start, end, radius, finish):
    """Join two points with a round part."""
    delta = Vector(end) - Vector(start)
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=48, radius=radius, depth=delta.length, location=Vector(start) + delta / 2
    )
    obj = bpy.context.object
    obj.name = name
    obj.rotation_euler = delta.to_track_quat("Z", "Y").to_euler()
    obj.data.materials.append(finish)
    for face in obj.data.polygons:
        face.use_smooth = len(face.vertices) == 4


def _tilt(d, mount, dose):
    """Return the angle of the bed resting on the rim of the pad that is nearer to the hinge."""
    lift = dose / (pi * (d["bore"] / 2) ** 2)
    return atan2(lift, mount - d["pad"][0])


def _barrel(place, d, finish):
    """Build the open bore, the stepped tip and the wall as one ring mesh."""
    r, wall, tip = d["bore"] / 2, d["barrel_wall"], d["tip_od"] / 2
    base, zero, top = d["barrel_base"], d["barrel_zero"], d["barrel_top"]
    rings = [(tip, 0), (tip, base), (r + wall, base), (r + wall, top), (r, top), (r, zero), (tip - 0.07, zero)]
    rings.append((tip - 0.07, 0))
    n = 64
    points = [place(q * cos(i * tau / n), q * sin(i * tau / n), z) for q, z in rings for i in range(n)]
    faces = []
    for start in range(0, len(points), n):
        for i in range(n):
            a, b = start + i, start + (i + 1) % n
            faces.append((a, b, (b + n) % len(points), (a + n) % len(points)))
    mesh = bpy.data.meshes.new("Open syringe barrel")
    mesh.from_pydata(points, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    for face in mesh.polygons:
        face.use_smooth = True
    bpy.context.collection.objects.link(bpy.data.objects.new("Syringe barrel", mesh))


def _syringe(name, place, d, ml, looks):
    """Fill one syringe to its mark.

    `place` turns its own axis into the scene.
    """
    clear, water, plastic, rubber, ink = looks
    r, zero, top, wall = d["bore"] / 2, d["barrel_zero"], d["barrel_top"], d["barrel_wall"]
    level = zero + ml / (pi * r**2)
    pad = level + d["shaft"]

    def block(label, centre, size, finish):
        centre, corner = Vector(place(*centre)), Vector(place(*size)) - Vector(place(0, 0, 0))
        box(f"{name} {label}", tuple(centre), tuple(abs(v) for v in corner), finish, 0.02)

    _barrel(place, d, clear)
    _cylinder(f"{name} water in the tip", place(0, 0, 0), place(0, 0, zero), d["tip_od"] / 2 - 0.08, water)
    if ml:
        _cylinder(f"{name} water", place(0, 0, zero), place(0, 0, level), r - 0.015, water)
    _cylinder(f"{name} seal", place(0, 0, level), place(0, 0, level + 0.28), r, rubber)
    block("plunger", (0, 0, (level + 0.28 + pad) / 2), (0.5, 0.5, pad - level - 0.28), plastic)
    _cylinder(f"{name} pad", place(0, 0, pad), place(0, 0, pad + d["pad"][1]), d["pad"][0], plastic)
    block("wings", (0, 0, top), (d["wings"][0], 2 * (r + wall), d["wings"][1]), clear)
    for mark in range(1, d["capacity_ml"] + 1):
        width = 0.7 if mark % 5 == 0 else 0.42
        block("mark", (0, -r - wall, zero + mark / (pi * r**2)), (width, 0.02, 0.035), ink)


def _holder(d, mount, top, card, tape, taped):
    """Fold one arm of the double holder into an open channel beside the box."""
    _, side, front, flap, tall, thick = d["holder"]
    x, wall, z = -_length(d) / 2 + mount, -d["box"][1] / 2, top - tall / 2
    outer = front / 2 + thick
    for turn in (-1, 1):
        box("Holder side", (x + turn * (outer - thick / 2), wall - side / 2, z), (thick, side, tall), card, 0)
        box("Holder flap", (x + turn * (outer + flap / 2), wall - thick / 2, z), (flap, thick, tall), card, 0)
    box("Holder front", (x, wall - side - thick / 2, z), (2 * outer, thick, tall), card, 0)
    if taped:
        box("Tape on the flap", (x - outer - flap, wall - thick - 0.015, z), (2 * flap, 0.03, tall - 0.4), tape, 0)


def _hose(d, start, end, clear, water):
    """Run the tube down from B, away from the wheels, round one loop on the tray and into A."""
    bend, floor, turn = 2.0, d["tube_od"] / 2, 1.5
    bx, by, bz = start
    ax, ay, az = end
    quarter = [i * pi / 40 for i in range(21)]
    drop = [(bx, by, bz)]
    drop += [(bx, by - bend + bend * cos(a), floor + bend - bend * sin(a)) for a in quarter]
    drop += [(bx - turn + turn * cos(a), by - bend - turn * sin(a), floor) for a in quarter]
    low = by - bend - turn
    half = (low - ay) / 2
    fixed = bz - floor - bend + pi * (bend + turn) / 2 + pi * half
    left = (bx - turn + ax - (d["tube_length"] - fixed)) / 2
    loop = [(left - half * sin(a), low - half + half * cos(a), floor) for a in (i * pi / 60 for i in range(61))]
    path = [*drop, *loop, (ax - 4, ay, floor), (ax - 1.5, ay, az), (ax, ay, az)]
    length = sum((Vector(a) - Vector(b)).length for a, b in pairwise(path))
    if (
        not isclose(length, d["tube_length"], abs_tol=0.2)
        or left - half - floor < -d["tray"][0] / 2
        or left > bx - turn
    ):
        raise ValueError(f"The tube of {length:.2f} cm must reach both tips in one loop on the tray")
    for name, radius, finish in (("Clear tube", d["tube_od"] / 2, clear), ("Water in tube", d["tube_id"] / 2, water)):
        curve = bpy.data.curves.new(name, "CURVE")
        curve.dimensions = "3D"
        curve.bevel_depth = radius
        curve.bevel_resolution = 5
        route = curve.splines.new("POLY")
        route.points.add(len(path) - 1)
        for point, position in zip(route.points, path):
            point.co = (*position, 1)
        curve.materials.append(finish)
        bpy.context.collection.objects.link(bpy.data.objects.new(name, curve))
    print(f"Tube {length:.2f} cm with one loop of radius {half:.2f} cm on the tray.")


def _length(d):
    """Return the length of the box with the carton in front."""
    return d["box"][0] + d["cab"][0]


def _check_body(d, side, tip):
    """Check the holder, the wheels and the swing of the bed past the carton and the scale."""
    length, width, height = d["box"]
    long, wide, rim, _ = d["bed"]
    field, deep, front, flap, tall, thick = d["holder"]
    barrel = d["bore"] / 2 + d["barrel_wall"]
    top = tip + d["barrel_top"] - d["wings"][1] / 2
    ledge = (d["wings"][0] - front) / 2
    if 2 * barrel >= front or side - width / 2 + barrel >= deep or min(ledge, d["wings"][0] / 2 - barrel) < 0.2:
        raise ValueError("B must fit the holder and its wings must rest on both sides of it")
    if top >= height or top - tall <= tip + d["barrel_base"]:
        raise ValueError("The holder must stay below the bed and above the wet joint")
    arm = front / 2 + thick
    if not isclose(d["mount"] + arm + field, d["challenge_mount"] - arm, abs_tol=1e-6):
        raise ValueError("One glued field must put both arms at their distances from the hinge")
    if d["mount"] - arm - 2 * flap <= 0 or d["challenge_mount"] + arm + 2 * flap >= length:
        raise ValueError("The tape on both flaps must fit on the box")
    reach = hypot(long, rim)
    if wide - d["overhang"] >= width or reach >= length:
        raise ValueError("The bed must clear the scale and the carton")
    radius = d["cap"][0]
    rear, nose = d["cap_places"]
    if rear <= radius or nose - radius <= length or nose + radius >= _length(d) or 2 * radius >= top - tall:
        raise ValueError("Two caps must fit on the box below the holder and two on the carton")
    print(
        f"Wings rest {ledge:.2f} cm on each side of the holder, its top edge {height - top:.2f} cm below the bed. "
        f"Holder ends {top - tall - tip:.2f} cm above the tip. Bed clears the carton by {length - reach:.2f} cm."
    )
    return top


def _check(d):
    """Compare all doses at both distances and every clearance along the way."""
    _, width, height = d["box"]
    wide = d["bed"][1]
    radius, across, above, _, _ = d["scale"]
    side = width / 2 + d["pad"][0] + GAP
    tip = height - d["barrel_zero"] - d["shaft"] - d["pad"][1]
    if max(d["doses_ml"]) >= d["start_ml"] or d["barrel_zero"] + d["capacity_ml"] / (pi * d["bore"] ** 2 / 4) > 7.25:
        raise ValueError("A must hold every dose and both seals must stay in their barrels")
    if side + d["pad"][0] >= width / 2 + d["overhang"] or tip < 2 + d["tube_od"]:
        raise ValueError("The bed must cover the pad and the tube needs room to bend below B")
    top = _check_body(d, side, tip)
    for mount in (d["mount"], d["challenge_mount"]):
        angles = [0, *(_tilt(d, mount, dose) for dose in d["doses_ml"])]
        for dose, before, angle in zip(d["doses_ml"], angles, angles[1:], strict=False):
            if radius * sin(angle) > above or radius >= across:
                raise ValueError("The scale must show every angle")
            contact = (mount - d["pad"][0]) / cos(angle)
            print(
                f"B {mount} cm, {dose} ml moved: tilt {degrees(angle):.1f}°, this dose adds "
                f"{degrees(angle - before):.1f}°, contact {contact:.2f} cm from the hinge."
            )
    print(
        f"Tip of B {tip:.2f} cm above the tray, pad covered with {d['overhang'] + width / 2 - side - d['pad'][0]:.2f} cm "
        f"to spare, bed clears the scale by {width - wide + d['overhang']:.2f} cm."
    )
    return -side, tip, top


def _bed(d, angle, brown, inside, tape):
    """Tilt the low box about its lower rear edge and hang its folded wall on the box."""
    width, height = d["box"][1:]
    long, wide, rim, thick = d["bed"]
    hinge = -_length(d) / 2
    middle = -width / 2 - d["overhang"] + wide / 2

    def panel(name, along, across, over, size, finish):
        x = hinge + along * cos(angle) - over * sin(angle)
        z = height + along * sin(angle) + over * cos(angle)
        box(name, (x, across, z), size, finish, 0).rotation_euler.y = -angle

    panel("Bed floor", long / 2, middle, thick / 2, (long, wide, thick), inside)
    for turn in (-1, 1):
        panel("Bed side", long / 2, middle + turn * (wide - thick) / 2, rim / 2, (long, thick, rim), brown)
    panel("Bed front", long - thick / 2, middle, rim / 2, (thick, wide - 2 * thick, rim), brown)
    box("Folded wall", (hinge - thick / 2, middle, height - rim / 2), (thick, wide, rim), brown, 0)
    box("Tape on the wall", (hinge - thick - 0.015, 0, height - rim), (0.03, width, 1.2), tape, 0)


def _cab(d, carton, paper, glass, dark, lamp):
    """Stand the drink carton in front of the box with its printed windows and lamps."""
    length, wide, tall = d["cab"]
    nose = _length(d) / 2
    big, small, high = d["windows"]
    z = tall - 1.6 - high / 2
    box("Drink carton", (nose - length / 2, 0, tall / 2), d["cab"], carton, 0.12)
    box("Window strip front", (nose + 0.015, 0, z), (0.03, big, high), paper, 0)
    box("Windscreen", (nose + 0.035, 0, z), (0.02, big - 1.2, high - 1), glass, 0)
    for turn in (-1, 1):
        y = turn * (wide / 2 + 0.015)
        box("Window strip side", (nose - small / 2, y, z), (small, 0.03, high), paper, 0)
        box("Side window", (nose - small / 2, y + turn * 0.02, z), (small - 1, 0.02, high - 1), glass, 0)
    across, low = d["lamps"]
    box("Lamp strip", (nose + 0.015, 0, 5.4), (0.03, across, low), paper, 0)
    box("Grille", (nose + 0.035, 0, 5.4), (0.02, 4.2, low - 0.5), dark, 0)
    for turn in (-1, 1):
        y = turn * (across / 2 - 1)
        _cylinder("Lamp", (nose + 0.03, y, 5.4), (nose + 0.05, y, 5.4), 0.55, lamp)


def _truck(d, angle, top):
    """Assemble the box, the carton, the bed, the wheels, the holder and the upright scale."""
    length, width, height = d["box"]
    hinge = -_length(d) / 2
    teal = material("Teal cardboard box", (0.11, 0.40, 0.33), (5, 5, 5), 0.004)
    brown = material("Brown carton", (0.72, 0.47, 0.24), (13, 7, 3), 0.004)
    inside = material("Pale inside of the carton", (0.84, 0.66, 0.42), (13, 7, 3), 0.004)
    red = material("Red drink carton", (0.72, 0.13, 0.08), (5, 5, 5), 0, 0.35)
    glass = material("Pale blue printed window", (0.45, 0.72, 0.86), (4, 4, 4), 0)
    tape = material("Yellow plastic tape", (0.98, 0.73, 0.24), (2, 2, 2), 0, 0.3)
    caps = material("Blue bottle cap plastic", (0.06, 0.25, 0.62), (1, 1, 1), 0, 0.3)
    paper = material("White printed card", (0.93, 0.93, 0.90), (6, 6, 6), 0.001)
    ink = material("Black ink", (0.02, 0.03, 0.04), (1, 1, 1), 0)
    lamp = material("Yellow printed lamp", (0.98, 0.80, 0.20), (1, 1, 1), 0)

    box("Box", (hinge + length / 2, 0, height / 2), d["box"], teal, 0.08)
    _bed(d, angle, brown, inside, tape)
    _cab(d, red, paper, glass, ink, lamp)
    for turn in (-1, 1):
        for start, size, half in ((hinge, length, width / 2), (hinge + length, d["cab"][0], d["cab"][1] / 2)):
            place = (start + size / 2, turn * (half + 0.015), d["splash"] / 2)
            box("Tape round the lower edge", place, (size, 0.03, d["splash"]), tape, 0)
    radius, deep = d["cap"]
    for place, half in zip(d["cap_places"], (width / 2, d["cab"][1] / 2), strict=True):
        for turn in (-1, 1):
            start = (hinge + place, turn * half, radius)
            _cylinder("Bottle cap wheel", start, (start[0], turn * (half + deep), start[2]), radius, caps)
            rim = turn * (half + deep)
            _cylinder(
                "Cap hollow", (start[0], rim, radius), (start[0], rim + turn * 0.02, radius), radius * 0.78, paper
            )
    _holder(d, d["mount"], top, paper, tape, True)
    _holder(d, d["challenge_mount"], top, paper, tape, False)
    arm = d["holder"][2] / 2 + d["holder"][5]
    field, tall = d["holder"][0], d["holder"][4]
    middle = hinge + d["mount"] + arm + field / 2
    box("Glued field", (middle, -width / 2 - 0.05, top - tall / 2), (field, 0.1, tall), paper, 0)

    radius, across, above, flap, card = d["scale"]
    face = width / 2 + 0.02
    size = (across, card, above + flap)
    box("Scale", (hinge + across / 2, face + card / 2, height + (above - flap) / 2), size, paper, 0)
    for mark in range(0, 46, 5):
        a, size = mark * pi / 180, 1.4 if mark % 10 == 0 else 0.9
        reach = radius - size / 2
        place = (hinge + reach * cos(a), face - 0.01, height + reach * sin(a))
        box("Scale mark", place, (size, 0.02, 0.09), ink, 0).rotation_euler.y = -a


def assemble() -> None:
    """Check every dose, then show the truck with B lifting the bed."""
    d = dimensions()
    side, tip, top = _check(d)
    _truck(d, _tilt(d, d["mount"], d["shown_ml"]), top)
    x = -_length(d) / 2 + d["mount"]

    clear = material("Clear syringe plastic", (0.63, 0.90, 0.98), (1, 1, 1), 0, 0.14)
    clear_wall(clear)
    water = material("Water", (0.035, 0.32, 0.70), (1, 1, 1), 0, 0.19)
    liquid(water, (0.48, 0.82, 0.98), ripple=0)
    looks = (
        clear,
        water,
        material("White plunger plastic", (0.80, 0.84, 0.86), (1, 1, 1), 0, 0.3),
        material("Dark rubber seal", (0.03, 0.034, 0.038), (2, 2, 2), 0.002),
        material("Graduation ink", (0.022, 0.032, 0.038), (1, 1, 1), 0),
    )
    _syringe("B", lambda u, v, w: (x + u, side + v, tip + w), d, d["shown_ml"], looks)
    outer = d["bore"] / 2 + d["barrel_wall"]
    ax, ay, az = 0, -13, outer + 0.05
    _syringe("A", lambda u, v, w: (ax + w, ay - u, az - v), d, d["start_ml"] - d["shown_ml"], looks)
    into = d["tip_insertion"]
    _hose(d, (x, side, tip + into), (ax + into, ay, az), clear, water)

    tray = material("Blue-grey molded plastic", (0.15, 0.26, 0.35), (3, 3, 3), 0, 0.23)
    length, width = d["tray"]
    basin = molded_basin(length, width, 0.44, 0.22, 0.78, 1.8, tray)
    basin.location = (0, -3.5, -0.44)
    table = material("Warm grey tabletop", (0.69, 0.58, 0.50), (4, 8, 4), 0.006)
    box("Table", (0, 0, -0.94), (300, 300, 1), table, 0)
    light((-20, -32, 39), (0, 0, 9), 13000, 25)
    light((25, -10, 31), (0, 0, 9), 7100, 19)
