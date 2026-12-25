"""Model the hanger, cups on knotted string handles and household reference masses.

Purpose: Check the equal suspension arms, the string handles and the clearance for level and tilted poses.
Scope: Build a symmetric hanger and two identical cups from geometry in centimetres. The mass
    arrangement leaves the eraser side down and gives no answer to the question on the card. The scene does not calculate their mass, needle
    sensitivity, hinge friction, knot or tape strength, so it cannot predict the child's pencil count.
Usage: Run make model hanger-balance or make lab hanger-balance from the repository root.
Outputs: Add the hook, beam, bridles, cups, reference objects, support and lighting to the studio.
Failure: Raise ValueError when suspension geometry is unequal or allowed poses lose clearance.
Used by: The shared Blender studio for model checks and the chapter and lab opening views.
"""

from math import atan2, cos, isclose, pi, radians, sin, sqrt

import bpy
from liquids import clear_wall
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material


def _rod(name, points, radius, finish):
    """Make a continuous round hanger, support or cord on a polyline."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 4
    curve.use_fill_caps = True
    spline = curve.splines.new("POLY")
    spline.points.add(len(points) - 1)
    for point, position in zip(spline.points, points):
        point.co = (*position, 1)
    obj = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(obj)
    curve.materials.append(finish)
    return obj


def _cup(name, d, x, base_z, finish):
    """Build matching tapered cups with an open rim and visible interior."""
    rim, base, height = d["cup_rim"] / 2, d["cup_base"] / 2, d["cup_height"]
    profile = [(base, 0), (rim, height), (rim - 0.09, height), (base - 0.09, 0.14)]
    count = 64
    verts = [(r * cos(2 * pi * i / count), r * sin(2 * pi * i / count), z) for r, z in profile for i in range(count)]
    faces = [list(reversed(range(count))), list(range(3 * count, 4 * count))]
    for ring in range(0, 3 * count, count):
        for i in range(count):
            a, b = ring + i, ring + (i + 1) % count
            faces.append([a, b, b + count, a + count])
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(verts, [], faces)
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    mesh.materials.append(finish)
    obj.location = (x, 0, base_z)
    return obj


def _check_fit(d, cups, hanger, points):
    """Measure equal cord spacing, cup rims and clearance as the beam tips."""
    graph = bpy.context.evaluated_depsgraph_get()
    notches = [hanger.matrix_world @ Vector(pos) for pos in points]
    if not isclose(notches[0].x + notches[1].x, 0, abs_tol=0.001):
        raise ValueError("Notches must be symmetric about the hook")
    rims = []
    bases = []
    for cup in cups:
        obj = cup.evaluated_get(graph)
        corners = [obj.matrix_world @ Vector(corner) for corner in obj.bound_box]
        bases.append(min(point.z for point in corners))
        rims.append(max(point.z for point in corners))
    if not isclose(rims[0], rims[1], abs_tol=0.001):
        raise ValueError("Level setup needs identical cup rim heights")
    for degrees in (-d["test_tilt_degrees"], 0, d["test_tilt_degrees"]):
        angle = radians(degrees)
        # Each cup stays vertical while its notch rotates about the hook.
        clearances = [
            base + (notch.z - d["pivot"]) * (cos(angle) - 1) - notch.x * sin(angle)
            for notch, base in zip(notches, bases)
        ]
        if min(clearances) <= 0 or d["arm"] * cos(angle) <= d["cup_rim"] / 2:
            raise ValueError("Cups touch the floor or each other")
        print(
            f"Beam {degrees:+g} degrees: {notches[1].x - notches[0].x:g} cm notch spacing, floor clearance {min(clearances):.2f} cm"
        )


def _handle(d, bend):
    """Check the holes, knots and string of one cup and return the hole radius and the drop from notch to hole."""
    rim, slope = d["cup_rim"] / 2, (d["cup_rim"] - d["cup_base"]) / 2 / d["cup_height"]
    if d["knot"] < 1.5 * d["hole"]:
        raise ValueError("The knot must be at least one and a half times as wide as the hole")
    hole = rim - slope * d["hole_drop"]
    free = d["string"] / 2 - d["string_end"]
    # About 0.6 cm of each half bends over the arm.
    drop = sqrt((free - 0.6) ** 2 - (hole - bend) ** 2)
    gap = rim - 0.09 - (hole - (hole - bend) * d["hole_drop"] / drop)
    if gap < 0.1:
        raise ValueError("The string must pass inside the rim without bending over it")
    print(f"Handle: {2 * free:g} cm between knots, {drop:.1f} cm from notch to holes, {gap:.2f} cm clear of the rim")
    return hole, drop


def _tip(d, frame, sides):
    """Turn the hanger about the rail and carry each upright cup with its notch."""
    turn = Matrix.Rotation(-radians(d["test_tilt_degrees"]), 4, "Y")
    pivot = Matrix.Translation((0, 0, d["pivot"]))
    pose = pivot @ turn @ pivot.inverted()
    for obj in frame:
        obj.matrix_world = pose @ obj.matrix_world
    for x, parts in zip((-d["arm"], d["arm"]), sides, strict=True):
        notch = Vector((x, 0, d["pivot"] - d["drop"]))
        shift = pose @ notch - notch
        for obj in parts:
            obj.matrix_world = Matrix.Translation(shift) @ obj.matrix_world


def assemble() -> None:
    """Check the level scale, then leave it tipped by the eraser with one pencil on the other side."""
    d = dimensions()
    arm, side, top = d["arm"], d["hanger_width"] / 2, d["pivot"]
    notch = top - d["drop"]
    plastic = material("Ink blue hanger", (0.024, 0.14, 0.35), (9, 9, 9), 0.004)
    silhouette = [
        (-side, 0, notch - 1.8),
        (-side, 0, notch + 0.65),
        (-arm - 0.55, 0, notch + 0.8),
        (-arm, 0, notch),
        (-arm + 0.55, 0, notch + 1.25),
        (0, 0, top - 4.7),
        (arm - 0.55, 0, notch + 1.25),
        (arm, 0, notch),
        (arm + 0.55, 0, notch + 0.8),
        (side, 0, notch + 0.65),
        (side, 0, notch - 1.8),
        (-side, 0, notch - 1.8),
    ]
    hanger = _rod("Notched hanger", silhouette, 0.43, plastic)
    hook = [(0.0, 0, top - 4.7), (-2.3, 0, top - 2.5)]
    hook.extend((2.3 * cos(pi * (1 - i / 19)), 0, top - 2.5 + 2.3 * sin(pi * (1 - i / 19))) for i in range(20))
    hook_wire = _rod("Hook", hook, 0.34, plastic)
    rack = material("Enamel rack", (0.36, 0.47, 0.52), (4, 4, 4), 0.004)
    _rod("Drying rail", [(0, -26, top - 0.87), (0, 34, top - 0.87)], 0.48, rack)

    clear = material("Clear plastic", (0.9, 0.95, 1.0), (11, 11, 11), 0.0)
    clear_wall(clear)
    edge = material("Blue cup rim", (0.16, 0.42, 0.72), (11, 11, 11), 0.0)
    tape = material("Masking tape", (1.0, 0.8, 0.28), (12, 12, 12), 0.005)
    cord = material("Green twine", (0.045, 0.29, 0.17), (13, 13, 13), 0.038)
    rim = d["cup_rim"] / 2
    bend = 0.55
    end, rise = _handle(d, bend)
    base = notch - rise - d["cup_height"] + d["hole_drop"]
    cups, sides = [], []
    for x in (-arm, arm):
        before = set(bpy.data.objects)
        cups.append(_cup("Paper cup", d, x, base, clear))
        ring = [(x + rim * cos(pi * i / 24), rim * sin(pi * i / 24), base + d["cup_height"]) for i in range(49)]
        _rod("Cup rim", ring, 0.11, edge)
        end_z = base + d["cup_height"] - d["hole_drop"]
        # The handle straddles the arm, then turns the free cup a little toward the reader.
        fx, fy = -end * sin(radians(35)), -end * cos(radians(35))
        over = [(x, -bend, notch + 0.1), (x, 0, notch + 0.52), (x, bend, notch + 0.1)]
        _rod("Cup handle", [(x + fx, fy, end_z), *over, (x - fx, -fy, end_z)], 0.12, cord)
        for sign in (-1, 1):
            spot = (x - sign * fx * 1.03, -sign * fy * 1.03, end_z)
            tab = box("Tape tab", spot, (1.4, 0.12, 1.5), tape, 0.03)
            tab.rotation_euler.z = atan2(fy, fx) + pi / 2
            out = [
                (x - sign * fx * k, -sign * fy * k, end_z - low)
                for k, low in ((1, 0), (1.14, 0), (1.3, 0.7), (1.26, 1.9))
            ]
            _rod("String end", out, 0.12, cord)
            bpy.ops.mesh.primitive_uv_sphere_add(radius=d["knot"] / 2, location=out[1])
            bpy.context.object.name = "Double knot"
            bpy.context.object.data.materials.append(cord)
        box("Notch tape", (x, 0, notch + 0.58), (1.1, 1.3, 0.12), tape, 0.05)
        sides.append(set(bpy.data.objects) - before)
    eraser = material("Coral eraser", (0.81, 0.11, 0.15), (9, 9, 9), 0.008)
    sides[0].add(box("Eraser", (-arm, -0.3, base + 0.98), (3.3, 2.1, 1.6), eraser, 0.16))
    # A short pencil leans from the base to the far side of the rim.
    foot, lean = Vector((arm - 1.3, 0, base + 0.5)), radians(14)
    tip = Vector((sin(lean), 0, cos(lean)))
    length = d["pencil_length"]
    lacquer = material("Red lacquer", (0.75, 0.06, 0.04), (15, 15, 4), 0.014)
    wood = material("Pencil wood", (0.86, 0.66, 0.42), (15, 15, 4), 0.014)
    sides[1].add(_rod("Pencil", [foot, foot + tip * (length - 1.5)], 0.37, lacquer))
    bpy.ops.mesh.primitive_cone_add(radius1=0.37, radius2=0.06, depth=1.5, location=foot + tip * (length - 0.75))
    point = bpy.context.object
    point.rotation_euler.y = lean
    point.data.materials.append(wood)
    sides[1].add(point)

    bpy.context.view_layer.update()
    _check_fit(d, cups, hanger, [silhouette[3], silhouette[7]])
    _tip(d, [hanger, hook_wire], sides)
    floor = material("Pale sage floor", (0.56, 0.69, 0.60), (9, 9, 9), 0.006)
    box("Floor", (0, 0, -0.75), (170, 170, 1.5), floor, 0.1)
    light((-29, -23, 58), (0, 0, 23), 23000, 25)
    light((22, 7, 42), (0, 0, 24), 12500, 28)
