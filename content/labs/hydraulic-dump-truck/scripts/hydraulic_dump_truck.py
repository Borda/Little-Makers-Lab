"""Check the dump truck at every dose of water and render it at a middle dose.

Purpose: Measure how far three equal doses of water tilt the empty bed, with B at both distances from the hinge.
Scope: Read centimetres and millilitres from dimensions.yaml. Treat both bores as equal and the water as incompressible.
    Air, stretch of the tube, friction, a twisted bed and a gap under the bed need a bench trial.
Usage: Run make model hydraulic-dump-truck or make render hydraulic-dump-truck from the project root.
Outputs: Log each angle, the gain of each dose and the clearances. Assemble one Blender scene.
Failure: Raise ValueError when water, travel, contact, clearance or the length of the tube fails.
Used by: The shared Blender studio for model checks and illustrated editions.
"""

from itertools import pairwise
from math import asin, atan2, cos, degrees, isclose, pi, radians, sin, tau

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
    block("wings", (0, 0, top), (2.5, 2 * (r + wall), 0.2), clear)
    for mark in range(1, d["capacity_ml"] + 1):
        width = 0.7 if mark % 5 == 0 else 0.42
        block("mark", (0, -r - wall, zero + mark / (pi * r**2)), (width, 0.02, 0.035), ink)


def _tape(x, y, z, radius, wall, finish):
    """Follow the near half of B with one strip and rest both ends on the box."""
    wrap = [(x - 1.6, wall), (x - radius - 0.1, wall)]
    wrap += [(x + radius * sin(a), y - radius * cos(a)) for a in (i * pi / 24 for i in range(-12, 13))]
    wrap += [(x + radius + 0.1, wall), (x + 1.6, wall)]
    points = [(px, py, z + side) for px, py in wrap for side in (-0.39, 0.39)]
    faces = [(i, i + 2, i + 3, i + 1) for i in range(0, len(points) - 2, 2)]
    mesh = bpy.data.meshes.new("Tape strip")
    mesh.from_pydata(points, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    bpy.context.collection.objects.link(bpy.data.objects.new("Tape strip", mesh))


def _hose(d, start, end, clear, water):
    """Run the tube down from B, round one loop on the tray and into A."""
    bend, floor = 2.0, d["tube_od"] / 2
    bx, by, bz = start
    ax, ay, az = end
    drop = [(bx, by, bz)]
    drop += [(bx - bend + bend * cos(a), by, floor + bend - bend * sin(a)) for a in (i * pi / 40 for i in range(21))]
    half = (by - ay) / 2
    fixed = bz - floor - bend + pi * bend / 2 + pi * half
    left = (bx - bend + ax - (d["tube_length"] - fixed)) / 2
    loop = [(left - half * sin(a), by - half + half * cos(a), floor) for a in (i * pi / 60 for i in range(61))]
    path = [*drop, *loop, (ax - 4, ay, floor), (ax - 1.5, ay, az), (ax, ay, az)]
    length = sum((Vector(a) - Vector(b)).length for a, b in pairwise(path))
    if (
        not isclose(length, d["tube_length"], abs_tol=0.2)
        or left - half - floor < -d["tray"][0] / 2
        or left > bx - bend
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


def _check(d):
    """Compare all doses at both distances and every clearance along the way."""
    length, width, height = d["box"]
    long, wide, thick = d["bed"]
    radius, _, above, _, _ = d["scale"]
    side = width / 2 + d["pad"][0] + GAP
    tip = height - d["barrel_zero"] - d["shaft"] - d["pad"][1]
    if max(d["doses_ml"]) >= d["start_ml"] or d["barrel_zero"] + d["capacity_ml"] / (pi * d["bore"] ** 2 / 4) > 7.25:
        raise ValueError("A must hold every dose and both seals must stay in their barrels")
    if side + d["pad"][0] >= width / 2 + d["overhang"] or tip < 2 + d["tube_od"]:
        raise ValueError("The bed must cover the pad and the tube needs room to bend below B")
    if wide - d["overhang"] >= width or d["cab_gap"] <= (long**2 + thick**2) ** 0.5 - long:
        raise ValueError("The bed must clear the scale and the cab")
    if long + d["cab_gap"] + d["cab"][0] > length:
        raise ValueError("The cab must stand on the box")
    rear, front = d["cap_places"]
    for mount in (d["mount"], d["challenge_mount"]):
        if not rear + d["cap_radius"] < mount - 1.6 or not mount + 1.6 < front - d["cap_radius"]:
            raise ValueError("Tape round B must miss both caps")
        angles = [0, *(_tilt(d, mount, dose) for dose in d["doses_ml"])]
        for dose, before, angle in zip(d["doses_ml"], angles, angles[1:], strict=False):
            read = angle - asin(thick * (1 - cos(angle)) / radius)
            if radius * sin(angle) + thick > above or abs(read - angle) > radians(0.5):
                raise ValueError("The scale must show every angle to half a degree")
            contact = (mount - d["pad"][0]) / cos(angle)
            print(
                f"B {mount} cm, {dose} ml moved: tilt {degrees(angle):.1f}°, this dose adds {degrees(angle - before):.1f}°, "
                f"scale shows {degrees(read):.1f}°, contact {contact:.2f} cm from the hinge."
            )
    print(
        f"Tip of B {tip:.2f} cm above the tray, pad covered with {d['overhang'] + width / 2 - side - d['pad'][0]:.2f} cm "
        f"to spare, bed clears the scale by {width - wide + d['overhang']:.2f} cm."
    )
    return -side, tip


def _truck(d, angle):
    """Assemble the box, bed, cab, caps and the upright scale."""
    length, width, height = d["box"]
    long, wide, thick = d["bed"]
    hinge = -length / 2
    teal = material("Teal cardboard box", (0.11, 0.40, 0.33), (5, 5, 5), 0.004)
    brown = material("Brown corrugated card", (0.72, 0.47, 0.24), (13, 7, 3), 0.006)
    red = material("Red cardboard cab", (0.72, 0.13, 0.08), (5, 5, 5), 0.004)
    glass = material("Pale blue paper window", (0.62, 0.84, 0.92), (4, 4, 4), 0.002)
    tape = material("Yellow masking tape", (0.98, 0.73, 0.24), (12, 12, 12), 0.002)
    caps = material("Blue bottle cap plastic", (0.06, 0.25, 0.62), (1, 1, 1), 0, 0.3)
    paper = material("White paper scale", (0.93, 0.93, 0.90), (6, 6, 6), 0.001)
    ink = material("Black ink", (0.02, 0.03, 0.04), (1, 1, 1), 0)

    box("Box", (0, 0, height / 2), d["box"], teal, 0.1)
    centre_y = -width / 2 - d["overhang"] + wide / 2

    def on_bed(along, over):
        return hinge + along * cos(angle) - over * sin(angle), height + along * sin(angle) + over * cos(angle)

    x, z = on_bed(long / 2, thick / 2)
    box("Bed", (x, centre_y, z), d["bed"], brown, 0.03).rotation_euler.y = -angle
    x, z = on_bed(1, thick + 0.015)
    box("Hinge tape on the bed", (x, 0, z), (2, 6.2, 0.03), tape, 0).rotation_euler.y = -angle
    box("Hinge tape on the box", (hinge - 0.015, 0, height - 1), (0.03, 6.2, 2), tape, 0)
    cab_x = hinge + long + d["cab_gap"] + d["cab"][0] / 2
    box("Cab", (cab_x, 0, height + d["cab"][2] / 2), d["cab"], red, 0.08)
    box("Side window", (cab_x + 0.5, -d["cab"][1] / 2 - 0.02, height + 3), (2.6, 0.04, 2), glass, 0.01)
    for place in d["cap_places"]:
        for y in (-1, 1):
            start = (hinge + place, y * width / 2, d["cap_radius"])
            _cylinder("Bottle cap wheel", start, (start[0], y * (width / 2 + 1.1), start[2]), d["cap_radius"], caps)

    radius, across, above, flap, card = d["scale"]
    zero, face = height + thick, width / 2
    middle = (hinge + across / 2, face + card / 2 + 0.02, zero + (above - flap) / 2)
    box("Scale card", middle, (across, card, above + flap), brown, 0.02)
    box("Scale paper", (middle[0], face + 0.01, middle[2]), (across, 0.02, above + flap), paper, 0)
    for mark in range(0, 46, 5):
        a, size = radians(mark), 1.4 if mark % 10 == 0 else 0.9
        reach = radius - size / 2
        tick = box(
            "Scale mark", (hinge + reach * cos(a), face - 0.005, zero + reach * sin(a)), (size, 0.02, 0.09), ink, 0
        )
        tick.rotation_euler.y = -a
    return tape


def assemble() -> None:
    """Check every dose, then show the truck with B lifting the bed."""
    d = dimensions()
    side, tip = _check(d)
    angle = _tilt(d, d["mount"], d["shown_ml"])
    tape = _truck(d, angle)
    x = -d["box"][0] / 2 + d["mount"]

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
    for z in (5.6, 10.3):
        _tape(x, side, z, outer + 0.015, -d["box"][1] / 2 - 0.015, tape)
    ax, ay, az = x, -10.6, outer + 0.05
    _syringe("A", lambda u, v, w: (ax + w, ay - u, az - v), d, d["start_ml"] - d["shown_ml"], looks)
    into = d["tip_insertion"]
    _hose(d, (x, side, tip + into), (ax + into, ay, az), clear, water)

    tray = material("Blue-grey molded plastic", (0.15, 0.26, 0.35), (3, 3, 3), 0, 0.23)
    length, width = d["tray"]
    basin = molded_basin(length, width, 0.44, 0.22, 0.78, 1.8, tray)
    basin.location = (0, -2.5, -0.44)
    table = material("Warm grey tabletop", (0.69, 0.58, 0.50), (4, 8, 4), 0.006)
    box("Table", (0, 0, -0.94), (300, 300, 1), table, 0)
    light((-20, -32, 39), (0, 0, 9), 13000, 25)
    light((25, -10, 31), (0, 0, 9), 7100, 19)
