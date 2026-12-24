"""Model two open water columns in a single length of flexible tubing.

Purpose: Let an illustrator check the bend, attachment and available headroom in a tabletop water level.
Scope: Read centimetres from the isolated lab's geometry file and sweep a circular bore along a U. The illustration
    assumes a constant bore, no bubbles and a level surface. It does not simulate flow, bending stiffness or adhesion.
Usage: Run make model connected-vessels or make render connected-vessels from the project root.
Outputs: Add the box, tray, taped tube and water to the shared Blender studio. Print fit measurements for each trial.
Failure: Raise ValueError before export on invalid dimensions, a blocked opening or a misplaced tube.
Used by: The shared studio during local model checks and illustrated book builds.
"""

from itertools import pairwise
from math import cos, isclose, pi, sin

import bpy
from basin import molded_basin
from liquids import clear_wall, liquid
from mathutils import Vector
from studio import box, dimensions, light, material

RING_SIDES = 32


def _sweep(name, path, radius, finish, hollow=False):
    """Sweep a circular wall or filled column, keeping both mouths of the wall open."""
    sides = RING_SIDES
    vertices = []
    for x, z, angle in path:
        for i in range(sides):
            a = 2 * pi * i / sides
            radial = radius * cos(a)
            vertices.append((x + radial * cos(angle), radius * sin(a), z - radial * sin(angle)))
    faces = []
    for start in range(0, len(vertices) - sides, sides):
        for i in range(sides):
            j = (i + 1) % sides
            faces.append((start + i, start + j, start + j + sides, start + i + sides))
    if not hollow:
        faces.extend([tuple(reversed(range(sides))), tuple(range(len(vertices) - sides, len(vertices)))])
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    for face in mesh.polygons:
        face.use_smooth = len(face.vertices) == 4
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    mesh.materials.append(finish)
    return obj


def _measure(obj):
    """Recover the centres of successive transverse rings from the source mesh."""
    vertices = obj.data.vertices
    return [((vertices[i].co + vertices[i + RING_SIDES // 2].co) / 2) for i in range(0, len(vertices), RING_SIDES)]


def _check_fit(d, tube, water, right):
    """Check length, constant fill, clear openings, attachment and tray clearance across poses."""
    wall = _measure(tube)
    wet = _measure(water)
    width, _, height = d["box"]
    outside = d["outer_radius"]
    if min(p.z for p in wall) <= outside or height < max(wall[0].z, wall[-1].z):
        raise ValueError("The tube must clear the tray and fit on the box")
    if max(abs(p.x) for p in wall) + 3 > width / 2:
        raise ValueError("Leave room to tape each end to the box")
    for a, b in ((wall[0], wet[0]), (wall[-1], wet[-1])):
        if not wall[1].z < b.z < a.z - 3 or abs(a.x - b.x) > 0.0001:
            raise ValueError("Keep the water in the straight sections below the tape")
    for label, measured, expected in (
        ("Left rim", wall[0].z, d["left"]),
        ("Right rim", wall[-1].z, right),
        ("Spacing", wall[-1].x - wall[0].x, d["spacing"]),
        ("Level difference", wet[0].z - wet[-1].z, 0),
        ("Tube", sum((a - b).length for a, b in pairwise(wall)), d["length"]),
        (
            "Water",
            sum((a - b).length for a, b in pairwise(wet)),
            d["length"] - 2 * (d["left"] - d["initial_level"]),
        ),
    ):
        # The 96 straight chords of the 8 cm semicircle shorten the arc by about 0.0011 cm.
        if not isclose(measured, expected, abs_tol=0.002):
            raise ValueError(f"{label}: measured {measured} cm, expected {expected} cm")
    print(
        f"Rims {wall[0].z:g}/{wall[-1].z:g} cm, water {wet[0].z:g} cm, tray clearance {min(p.z for p in wall) - outside:.3f} cm"
    )


def assemble() -> None:
    """Check all four rim placements and retain the starting position in the saved scene."""
    d = dimensions()
    r = d["spacing"] / 2
    outer, bore = d["outer_radius"], d["inner_radius"]
    w, depth, h = d["box"]
    tray, span = d["tray"]
    start, middle, high = d["right"]
    if not 0 < bore < outer < r or not d["left"] == start < d["challenge"] < middle < high:
        raise ValueError("Use an open bore, a broad bend and increasing heights")
    if tray <= w + 1 or span <= depth + 2 * outer + 1:
        raise ValueError("The box and tube need to fit between the tray edges")

    cardboard = material("Kraft", (0.62, 0.36, 0.16), (18, 8, 3), 0.025)
    box("Carton", (0, depth / 2 + outer, h / 2), (w, depth, h), cardboard, 0.09)
    pencil = material("Pencil line", (0.05, 0.06, 0.08), (4, 4, 4), 0)
    for x, heights in ((-r, (d["initial_level"], start)), (r, (d["initial_level"], start, middle, high))):
        box("Upright line", (x, outer, h / 2), (0.08, 0.04, h - 0.4), pencil, 0)
        for z in heights:
            if z >= h or abs(x) + d["mark"] >= w / 2:
                raise ValueError("Each mark needs to fit on the box")
            box("Height mark", (x, outer, z), (2 * d["mark"], 0.04, 0.08), pencil, 0)
    plastic = material("Molded teal plastic", (0.016, 0.37, 0.35), (4, 4, 4), 0, 0.23)
    spill_tray = molded_basin(tray, span, 0.4, 0.25, 1.1, 1.8, plastic)
    spill_tray.location = (0, depth / 2, -0.4)

    tube = material("Clear vinyl", (0.66, 0.92, 0.99), (1, 1, 1), 0, 0.14)
    clear_wall(tube)
    blue = material("Water", (0.002, 0.075, 0.51), (1, 1, 1), 0, 0.16)
    liquid(blue, (0.06, 0.32, 0.9), ripple=0)
    tape = material("Yellow tape", (1, 0.68, 0.013), (16, 16, 16), 0.005)
    for right in (high, d["challenge"], middle, start):
        # Raising one end shares the remaining length between the two straight runs.
        lift = (right - start) / 2
        tangent = start + lift - (d["length"] - pi * r) / 2
        level = d["initial_level"] + lift
        angles = [pi * i / 96 for i in range(96, -1, -1)]
        bend = [(r * cos(a), tangent - r * sin(a), a) for a in angles]
        wall = _sweep("Tube", [(-r, start, pi), *bend, (r, right, 0)], outer, tube, hollow=True)
        shell = wall.modifiers.new("Open bore", "SOLIDIFY")
        shell.thickness = outer - bore
        shell.offset = -1
        water = _sweep("Water", [(-r, level, pi), *bend, (r, level, 0)], bore, blue)
        _check_fit(d, wall, water, right)
        if right != start:
            for obj in (wall, water):
                bpy.data.objects.remove(obj, do_unlink=True)

    for x, rim in [(-r, start), (r, start)]:
        # The band follows the front half of the tube and flares onto the cardboard.
        strip = [(-3, outer), (-1.6, outer)]
        strip.extend((outer * sin(a), -outer * cos(a)) for a in (i * pi / 24 for i in range(-12, 13)))
        strip.extend([(1.6, outer), (3, outer)])
        vertices = [(x + dx, dy - 0.01, rim - z) for dx, dy in strip for z in (1, 3)]
        mesh = bpy.data.meshes.new("Tape")
        mesh.from_pydata(vertices, [], [(i, i + 1, i + 3, i + 2) for i in range(0, len(vertices) - 2, 2)])
        mesh.update()
        bpy.context.collection.objects.link(bpy.data.objects.new("Tape", mesh))
        mesh.materials.append(tape)

    surface = material("Blue tabletop", (0.075, 0.19, 0.36), (4, 4, 4), 0.005)
    box("Table", (0, 0, -1.4), (500, 500, 2), surface, 0)
    box("Backdrop", (0, 48, 40), (200, 1, 100), surface, 0)
    for pos, power, size in [((-30, -36, 48), 21500, 25), ((24, -23, 28), 7000, 18)]:
        light(pos, Vector((0, 0, 14)), power, size)
