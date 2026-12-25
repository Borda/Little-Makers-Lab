"""Build the card cabin with its folded hanger and check the same run at three slopes.

Purpose: Let editors match the model to the card net, the hanger strip and the tabletop test.
Scope: Dimensions in centimetres come from out/geometry.json. The line between the adult
    grips is straight. The model checks the wrap of the hanger, symmetry, the balance on the
    straw and geometric clearance for the cabin and the quick flat cabin. It does not simulate
    friction, hand motion, sag, glue strength or acceleration.
Usage: Run make model cable-car or make render cable-car from the repository root.
Outputs: Add the cabin on its hanger, middle run, table and lighting to the shared studio scene.
Failure: Raise ValueError if dimensions cannot reproduce the fits required by the instructions.
Used by: tools/studio.py during model preparation and illustrated publication builds.
"""

from itertools import pairwise
from math import acos, asin, cos, hypot, isclose, sin, sqrt, tan, tau

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _straw(d):
    """Make an open-ended tube with separate inner and outer walls along the string."""
    half = d["straw_length"] / 2
    inner, outer = d["straw_bore"] / 2, d["straw_diameter"] / 2
    if not 0 < d["string_diameter"] / 2 < inner < outer:
        raise ValueError("The string needs room inside the straw and a positive wall thickness")
    profile = [(-half, inner), (-half, outer), (half, outer), (half, inner)]
    vertices = []
    faces = []
    for i in range(64):
        angle = tau * i / 64
        for j, (x, radius) in enumerate(profile):
            vertices.append((x, radius * sin(angle), radius * cos(angle)))
            a, b = 4 * i + j, 4 * i + (j + 1) % 4
            faces.append((a, b, (b + 4) % 256, (a + 4) % 256))
    mesh = bpy.data.meshes.new("Open straw")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    straw = bpy.data.objects.new("Straw", mesh)
    bpy.context.collection.objects.link(straw)
    straw.data.materials.append(material("Teal straw", (0.008, 0.39, 0.39), (10, 10, 10), 0.004))
    # The straw hangs on the top of the string, leaving room below it.
    straw.location.z = d["string_diameter"] / 2 - inner
    return straw


def _solid(name, outline, shift, surface, parent):
    """Give a flat outline the thickness of its card or tape by shifting a copy of it."""
    n = len(outline)
    points = [Vector(p) for p in outline]
    vertices = points + [p + Vector(shift) for p in points]
    faces = [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))]
    faces += [(i, i + n, (i + 1) % n + n, (i + 1) % n) for i in range(n)]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    part.data.materials.append(surface)
    part.parent = parent
    return part


def _wrap_drop(d):
    """Find how far below the centre of the straw the two arms of the hanger meet."""
    radius = (d["straw_diameter"] + d["card_thickness"]) / 2
    low, high = radius, d["hanger_wrap"]
    for _ in range(60):
        drop = (low + high) / 2
        length = radius * (tau - 2 * acos(radius / drop)) + 2 * sqrt(drop**2 - radius**2)
        low, high = (drop, high) if length < d["hanger_wrap"] else (low, drop)
    return radius, drop


def _hanger(d, straw):
    """Wrap one strip over the straw, join its arms and spread its feet on the roof.

    Returns:
        The parts, the height of the roof and the area and middle height of the strip.
    """
    radius, drop = _wrap_drop(d)
    card = d["card_thickness"]
    roof = -drop - d["hanger_arm"]
    blue = material("Printed blue cereal card", (0.035, 0.25, 0.50), (18, 18, 18), 0.004, 0.45)
    meet = tau / 2 - acos(radius / drop)
    curve = [(radius * sin(meet * i / 24), radius * cos(meet * i / 24)) for i in range(-24, 25)]
    # The strip narrows evenly from its feet to the start of the wrap.
    wide, narrow = d["hanger_width"] / 2, d["hanger_top"] / 2
    rows = [(-d["hanger_foot"], roof, wide), (-card / 2, roof, wide), (-card / 2, -drop, narrow)]
    profile = [*rows, *((y, z, narrow) for y, z in curve), *((-y, z, w) for y, z, w in reversed(rows))]
    mesh = bpy.data.meshes.new("Hanger")
    mesh.from_pydata(
        [(side * w, y, z) for y, z, w in profile for side in (-1, 1)],
        [],
        [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(profile) - 1)],
    )
    mesh.update()
    strip = bpy.data.objects.new("Hanger of cereal card", mesh)
    bpy.context.collection.objects.link(strip)
    strip.data.materials.append(blue)
    strip.parent = straw
    thick = strip.modifiers.new("Card", "SOLIDIFY")
    thick.thickness = card
    thick.offset = 0
    area = moment = 0.0
    for (y0, z0, w0), (y1, z1, w1) in pairwise(profile):
        piece = hypot(y1 - y0, z1 - z0) * (w0 + w1)
        area += piece
        moment += piece * (z0 + z1) / 2
    if 2 * d["hanger_foot"] > d["cabin_depth"] or d["hanger_width"] > d["roof_width"]:
        raise ValueError("Both feet of the hanger must rest on the roof")
    return roof - card / 2, area, moment


def _passengers(d, straw, roof):
    """Glue a printed side with three pencil portraits on both long walls."""
    red = material("Red printed paper", (0.80, 0.075, 0.04), (21, 21, 21), 0.006)
    cream = material("Yellow printed paper", (0.95, 0.52, 0.05), (21, 21, 21), 0.006)
    white = material("White paper windows", (0.94, 0.94, 0.94), (11, 11, 11), 0.006)
    ink = material("Indigo pencil", (0.022, 0.036, 0.073), (13, 13, 13), 0.004)
    flare = (d["floor_width"] - d["roof_width"]) / 2 / d["cabin_height"]
    half = lambda depth: d["roof_width"] / 2 + flare * depth - 0.25
    colours = [
        ((0.75, 0.42, 0.19), (0.08, 0.33, 0.22)),
        ((0.37, 0.17, 0.085), (0.24, 0.11, 0.44)),
        ((0.91, 0.61, 0.40), (0.08, 0.39, 0.56)),
    ]
    pencils = [
        [material(f"Portrait {i} {j}", rgb, (12, 12, 12), 0.003) for j, rgb in enumerate(c)]
        for i, c in enumerate(colours)
    ]
    for side in (-1, 1):
        y = side * d["cabin_depth"] / 2

        def band(name, top, bottom, surface, lift, y=y, side=side):
            corners = [(-half(top), top), (half(top), top), (half(bottom), bottom), (-half(bottom), bottom)]
            _solid(name, [(x, y + side * lift, roof - z) for x, z in corners], (0, side * 0.01, 0), surface, straw)

        band("Printed side", 0.2, 3.8, red, 0.001)
        band("Printed stripe", 3.05, 3.35, cream, 0.006)
        for i, (skin, shirt) in enumerate(pencils):
            x = (i - 1) * 1.9
            pane = box("White window", (x, y + side * 0.012, roof - 1.65), (1.6, 0.012, 2.1), white, 0.005)
            pane.parent = straw
            for name, dx, z, w, h, colour in (
                ("Shoulders", 0, -2.42, 1.0, 0.5, shirt),
                ("Face", 0, -1.82, 0.7, 0.8, skin),
                ("Hair", 0, -1.48, 0.72, 0.24, ink),
                ("Left eye", -0.14, -1.80, 0.08, 0.10, ink),
                ("Right eye", 0.14, -1.80, 0.08, 0.10, ink),
                ("Smile", 0, -2.02, 0.2, 0.06, ink),
            ):
                mark = box(name, (x + dx, y + side * 0.021, roof + z), (w, 0.008, h), colour, 0)
                mark.parent = straw


def _cabin(d, straw, tape):
    """Fold the net below the hanger, close its joints and weigh all card areas."""
    roof, area, moment = _hanger(d, straw)
    card = d["card_thickness"]
    top, bottom = d["roof_width"] / 2, d["floor_width"] / 2
    deep, floor = d["cabin_depth"] / 2, roof - d["cabin_height"]
    grey = material("Grey cereal card", (0.42, 0.36, 0.29), (17, 17, 17), 0.010)
    front = [(-top, -deep, roof), (top, -deep, roof), (bottom, -deep, floor), (-bottom, -deep, floor)]
    back = [(x, -y, z) for x, y, z in front]
    right = [(top, -deep, roof), (top, deep, roof), (bottom, deep, floor), (bottom, -deep, floor)]
    left = [(-x, y, z) for x, y, z in right]
    slab = lambda half, z: [(-half, -deep, z), (half, -deep, z), (half, deep, z), (-half, deep, z)]
    walls = [
        ("Front wall", front, (0, card, 0)),
        ("Back wall", back, (0, -card, 0)),
        ("Right end", right, (-card, 0, 0)),
        ("Left end", left, (card, 0, 0)),
        ("Roof", slab(top, roof), (0, 0, -card)),
        ("Floor", slab(bottom, floor), (0, 0, card)),
    ]
    panels = [_solid(name, outline, shift, grey, straw) for name, outline, shift in walls]
    slope = hypot(bottom - top, d["cabin_height"])
    share = (top + 2 * bottom) / (top + bottom) / 3
    height = d["cabin_height"]
    for size, z in (
        (4 * top * deep, roof),
        (4 * bottom * deep, floor),
        (2 * (top + bottom) * height, roof - share * height),
        (4 * deep * slope, roof - height / 2),
    ):
        area += size
        moment += size * z
    # Every part is symmetric about the straw, so only the depth of the balance point can differ.
    balance = -moment / area
    steepest = asin((max(d["starts"]) - d["finish"]) / (d["string_length"] - 2 * d["grip"]))
    reach = balance * tan(steepest)
    if reach >= d["straw_length"] / 2:
        raise ValueError("On the steepest line the weight must pull between the two ends of the straw")
    print(
        f"Roof {-roof:.2f} cm and floor {-floor:.2f} cm below the straw centre, sloping edge {slope:.2f} cm, "
        f"balance point {balance:.2f} cm deep, {reach:.2f} cm from the middle on the steepest line"
    )
    _passengers(d, straw, roof)

    # Tape covers the four upright corners, and the free edges of the floor.
    for x, y in ((sx, sy) for sx in (-1, 1) for sy in (-1, 1)):
        wall = [(x * (top - 0.02), roof - 0.06), (x * (bottom - 0.02), floor + 0.05)]
        strip = [
            (wall[0][0], wall[0][1]),
            wall[1],
            (wall[1][0] - x * 0.22, wall[1][1]),
            (wall[0][0] - x * 0.22, wall[0][1]),
        ]
        _solid("Corner tape", [(a, y * (deep + 0.002), z) for a, z in strip], (0, y * 0.008, 0), tape, straw)
        ends = [
            (a, z, y * (deep - inset))
            for (a, z), inset in zip((*wall, *reversed(wall)), (0, 0, 0.35, 0.35), strict=True)
        ]
        _solid("Corner tape", [(a + x * 0.025, b, z) for a, z, b in ends], (x * 0.008, 0, 0), tape, straw)
    return panels


def _check_fit(d, line, markers, cord, straw, panels):
    """Measure the bore, both end stops and the table gap for the cabin and the flat paper."""
    span = d["string_length"] - 2 * d["grip"]
    low, middle, high = d["starts"]
    if not d["finish"] < low < middle < high < d["finish"] + span:
        raise ValueError("Each start must be higher than the finish and reachable on the same line")
    straw_length = d["straw_length"]
    if not 0 < d["floor_width"] < straw_length < span:
        raise ValueError("The cabin must sit inside the straw ends and fit between the hands")
    overhang = (straw_length - d["floor_width"]) / 2
    bpy.context.view_layer.update()
    string_radius = max(v.co.x for v in cord.data.vertices)
    bore = min(hypot(v.co.y, v.co.z) for v in straw.data.vertices)
    gap = 2 * (bore - string_radius)
    if gap <= 0 or not isclose(straw.location.z + bore, string_radius, abs_tol=1e-5):
        raise ValueError("The string must touch the top of the bore without binding")

    for start in (low, high, middle):
        line.location.z = (start + d["finish"]) / 2
        line.rotation_euler.y = asin((start - d["finish"]) / span)
        # With straight translation, every corner is lowest at the finish.
        for side, marker, height in zip((-1, 1), markers, (start, d["finish"]), strict=True):
            straw.location.x = side * (span - d["straw_length"]) / 2
            bpy.context.view_layer.update()
            grip = marker.matrix_world @ Vector((-side * marker.dimensions.x / 2, 0, -marker.location.z))
            end = straw.matrix_world @ Vector((side * max(v.co.x for v in straw.data.vertices), 0, -straw.location.z))
            if (end - grip).length > 1e-4 or not isclose(grip.z, height, abs_tol=1e-4):
                raise ValueError("The end of the sleeve must reach the station at its specified height")
        cabin_gap = min((panel.matrix_world @ v.co).z for panel in panels for v in panel.data.vertices)
        # The quick route hangs the long paper edge along the back of the straw as before.
        flat_corner = Vector((straw_length / 2, d["straw_diameter"] / 2, -d["flat_height"]))
        flat_gap = (straw.matrix_world @ flat_corner).z
        if min(cabin_gap, flat_gap) <= 0:
            raise ValueError("A cabin touches the table")
        print(
            f"Start {start} cm: travel {2 * straw.location.x:g} cm, bore gap {gap:.2f} cm, "
            f"cabin gap {cabin_gap:.2f} cm, flat gap {flat_gap:.2f} cm, straw beyond the floor {overhang:g} cm"
        )
    straw.location.x = 0


def assemble() -> None:
    """Keep the middle slope on display after checking both ends of each run."""
    d = dimensions()
    line = bpy.data.objects.new("Stations", None)
    bpy.context.collection.objects.link(line)
    braid = material("Braided cord", (0.046, 0.025, 0.015), (20, 20, 11), 0.024)
    tape = material("Gold tape", (1, 0.6, 0.016), (20, 20, 20), 0.004, 0.31)
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=d["string_diameter"] / 2, depth=d["string_length"])
    cord = bpy.context.object
    cord.name = "Cord"
    cord.rotation_euler.y = tau / 4
    cord.data.materials.append(braid)
    cord.parent = line
    markers = []
    for side in (-1, 1):
        x = side * (d["string_length"] / 2 - d["grip"] + 0.8)
        marker = box("Grip flag", (x, 0, -0.88), (1.6, 0.24, 2), tape, 0.02)
        marker.parent = line
        markers.append(marker)
    straw = _straw(d)
    straw.parent = line
    panels = _cabin(d, straw, tape)
    _check_fit(d, line, markers, cord, straw, panels)
    table = material("Cool slate", (0.31, 0.5, 0.62), (9, 9, 9), 0.015)
    box("Table", (0, 0, -1), (250, 400, 2), table, 0)
    light((-18, -22, 38), (0, 0, 11), 13000, 20)
    light((20, 6, 28), (0, 0, 11), 7500, 16)
