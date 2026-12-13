"""Model the hanger, taped cup bridles and household reference masses.

Purpose: Check the equal suspension arms and clearance for level and tilted poses.
Scope: Build a symmetric hanger and two identical cups from geometry in centimetres. The mass
    arrangement shows how to place the objects. The scene does not calculate their mass, needle
    sensitivity, hinge friction or tape strength, so it cannot predict the child's pencil count.
Usage: Run make model hanger-balance or make lab hanger-balance from the repository root.
Outputs: Add the hook, beam, bridles, cups, reference objects, support and lighting to the studio.
Failure: Raise ValueError when suspension geometry is unequal or allowed poses lose clearance.
Used by: The shared Blender studio for model checks and the chapter and lab opening views.
"""

from math import cos, isclose, pi, radians, sin, sqrt

import bpy
from mathutils import Vector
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


def assemble() -> None:
    """Leave a level scale with an eraser and coloured pencils in the studio scene."""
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
    _rod("Hook", hook, 0.34, plastic)
    rack = material("Enamel rack", (0.72, 0.83, 0.86), (4, 4, 4), 0.004)
    _rod("Drying rail", [(0, -26, top - 0.87), (0, 34, top - 0.87)], 0.48, rack)

    paper = material("Oat paper", (0.86, 0.61, 0.34), (11, 11, 11), 0.018)
    tape = material("Masking tape", (1.0, 0.8, 0.28), (12, 12, 12), 0.005)
    cord = material("Green twine", (0.045, 0.29, 0.17), (13, 13, 13), 0.038)
    rim = d["cup_rim"] / 2
    end = rim - 0.09
    # Reserve 1.5 cm at each end for the portions pinned against the cup by tape.
    rise = sqrt((d["bridle"] / 2 - 1.5) ** 2 - end**2)
    base = notch - rise - d["cup_height"] + 0.45
    cups = []
    for x in (-arm, arm):
        cups.append(_cup("Paper cup", d, x, base, paper))
        end_z = base + d["cup_height"] - 0.45
        _rod("Cup bridle", [(x - end, 0, end_z), (x, 0, notch), (x + end, 0, end_z)], 0.067, cord)
        for side in (-1, 1):
            box("Tape tab", (x + side * end, 0, end_z - 0.67), (0.12, 1.4, 1.55), tape, 0.03)
        box("Notch tape", (x, 0, notch + 0.16), (0.72, 0.94, 0.19), tape, 0.05)
    eraser = material("Coral eraser", (0.81, 0.11, 0.15), (9, 9, 9), 0.008)
    box("Eraser", (-arm, -0.5, base + 0.8), (3.3, 2.3, 1.32), eraser, 0.16)
    for x, y, color in [(0, 0, (0.85, 0.2, 0.03)), (-0.75, -0.45, (0.1, 0.35, 0.79)), (0.72, 0.25, (0.42, 0.08, 0.56))]:
        pencil = material("Coloured lacquer", color, (15, 15, 4), 0.014)
        _rod(
            "Coloured pencil", [(arm + x, y, base + 0.14), (arm + x, y, base + 0.14 + d["pencil_length"])], 0.31, pencil
        )

    bpy.context.view_layer.update()
    _check_fit(d, cups, hanger, [silhouette[3], silhouette[7]])
    floor = material("Pale sage floor", (0.56, 0.69, 0.60), (9, 9, 9), 0.006)
    box("Floor", (0, 0, -0.75), (170, 170, 1.5), floor, 0.1)
    light((-29, -23, 58), (0, 0, 23), 23000, 25)
    light((22, 7, 42), (0, 0, 24), 12500, 28)
