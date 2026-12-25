"""Model two open water columns in a single length of flexible tubing.

Purpose: Let an illustrator check the bend, the sliding holder and the available headroom in a tabletop water level.
Scope: Read centimetres from the isolated lab's geometry file and sweep a circular bore along a U. The illustration
    assumes a constant bore, no bubbles and a level surface. The holder slides on a rail and rests on a peg. The script
    does not simulate flow, bending stiffness, friction or adhesion.
Usage: Run make model connected-vessels or make render connected-vessels from the project root.
Outputs: Add the box, rail, slider, peg, tray, tube and water to the shared Blender studio. Print fit measurements.
Failure: Raise ValueError before export on invalid dimensions, a blocked opening, a misplaced tube, a jammed slider or a stand that
    tips easily.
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
    for x, y, z, angle in path:
        for i in range(sides):
            a = 2 * pi * i / sides
            radial = radius * cos(a)
            vertices.append((x + radial * cos(angle), y + radius * sin(a), z - radial * sin(angle)))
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
            raise ValueError("Keep the water in the straight sections below the tape and the slider")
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
        if not isclose(measured, expected, abs_tol=0.001):
            raise ValueError(f"{label}: measured {measured} cm, expected {expected} cm")
    print(
        f"Rims {wall[0].z:g}/{wall[-1].z:g} cm, water {wet[0].z:g} cm, tray clearance {min(p.z for p in wall) - outside:.3f} cm"
    )


def _bend(d, front):
    """Return the lower half circle as offsets from its ends, moving forward to the slider, and its length."""
    r = d["spacing"] / 2
    points = []
    for i in range(97):
        share = i / 96
        a = pi * (1 - share)
        points.append((r * cos(a), front * share * share * (3 - 2 * share), -r * sin(a), a))
    return points, sum((Vector(a[:3]) - Vector(b[:3])).length for a, b in pairwise(points))


def _check_slider(d, right):
    """Check that the slider moves freely, stays on the rail and rests on a peg clear of the tube."""
    rail, slider, peg = d["rail"], d["slider"], d["peg"]
    low = right - slider["height"]
    inside = rail["width"] + 2 * slider["play"]
    lip = (slider["width"] - inside - 2 * (d["board"] + slider["thickness"])) / 2
    foot_gap = inside / 2 - lip - rail["foot"] / 2
    if lip < 0.8 or foot_gap < 0.2 or slider["thickness"] > d["board"] / 3:
        raise ValueError("The folded edges need to hold behind the rail without touching its foot")
    if low < rail["bottom"] + 3 or right > rail["top"] or d["spacing"] / 2 + inside / 2 + 1 > d["box"][0] / 2:
        raise ValueError("The slider needs to stay on the rail and the rail on the box")
    inner, outer = peg["offset"] - peg["radius"], peg["offset"] + peg["radius"]
    if inner < d["outer_radius"] + 0.5 or inner < rail["foot"] / 2 + 0.2 or outer > rail["width"] / 2 - 0.5:
        raise ValueError("Keep the peg clear of the tube, the foot and the edge of the rail")
    if right not in d["stops"] or min(b - a for a, b in pairwise(d["stops"])) < 3 * 2 * peg["radius"]:
        raise ValueError("Every tested height needs its own hole with card left between the holes")
    if peg["length"] < 3 * d["board"] + 4:
        raise ValueError("The peg needs to pass the rail and the box and leave a grip")
    print(f"Slider {low:g}-{right:g} cm, folded edges {lip:.2f} cm deep, {foot_gap:.2f} cm from the foot")


def _check_stand(d, tube_front):
    """Compare the weight behind the front edge with the full tube and print the push that tips the stand."""
    width, depth, _ = d["box"]
    vinyl = pi * (d["outer_radius"] ** 2 - d["inner_radius"] ** 2) * d["length"] * 1.25
    water = pi * d["inner_radius"] ** 2 * (d["length"] - 2 * (d["left"] - d["initial_level"]))
    front = (vinyl + water + 25) * tube_front
    for name, weight in (("empty", d["weight"]["box"]), ("with the bottle", sum(d["weight"].values()))):
        forward = (weight * depth / 2 - front) / d["right"][-1]
        side = weight * width / 2 / d["right"][-1]
        print(f"Box {name}: tips with {forward:.0f} g forward or {side:.0f} g sideways at {d['right'][-1]} cm")
    if forward < 100 or front * 10 > weight * depth / 2:
        raise ValueError("The stand needs more weight")


def _add_holder(d, top, face, kraft):
    """Add the rail with its foot, the folded slider and the peg below it.

    Return the front of the slider.
    """
    x, t = d["spacing"] / 2, d["board"]
    rail, slider, peg = d["rail"], d["slider"], d["peg"]
    long = rail["top"] - rail["bottom"]
    middle = (rail["top"] + rail["bottom"]) / 2
    box("Rail foot", (x, face - t / 2, middle), (rail["foot"], t, long), kraft, 0.02)
    box("Rail", (x, face - 1.5 * t, middle), (rail["width"], t, long), kraft, 0.02)
    red = material("Red paper", (0.72, 0.075, 0.035), (4, 4, 4), 0.003)
    thin, half = slider["thickness"], rail["width"] / 2 + slider["play"]
    lip = (slider["width"] - 2 * half - 2 * (t + thin)) / 2
    front = face - 2 * t - thin
    z, high = top - slider["height"] / 2, slider["height"]
    box("Slider front", (x, front + thin / 2, z), (2 * (half + thin), thin, high), red, 0)
    for side in (-1, 1):
        box("Slider side", (x + side * (half + thin / 2), face - 1.5 * t, z), (thin, t + 2 * thin, high), red, 0)
        box("Slider lip", (x + side * (half - lip / 2), face - t + thin / 2, z), (lip, thin, high), red, 0)
    wood = material("Wooden skewer", (0.72, 0.47, 0.22), (2, 2, 14), 0.004)
    out = peg["length"] - 3 * t - 1
    bpy.ops.mesh.primitive_cylinder_add(
        radius=peg["radius"],
        depth=peg["length"],
        location=(x + peg["offset"], face - 2 * t - out + peg["length"] / 2, top - high - peg["radius"]),
        rotation=(pi / 2, 0, 0),
    )
    bpy.context.object.name = "Peg"
    bpy.context.object.data.materials.append(wood)
    return front


def _tape(x, y, reach, low, high, outer, finish):
    """Lay a band over the front half of the tube and onto the card on both sides."""
    strip = [(-reach, outer), (-outer - 0.5, outer)]
    strip.extend((outer * sin(a), -outer * cos(a)) for a in (i * pi / 24 for i in range(-12, 13)))
    strip.extend([(outer + 0.5, outer), (reach, outer)])
    vertices = [(x + dx, y + dy - 0.01, z) for dx, dy in strip for z in (high, low)]
    mesh = bpy.data.meshes.new("Tape")
    mesh.from_pydata(vertices, [], [(i, i + 1, i + 3, i + 2) for i in range(0, len(vertices) - 2, 2)])
    mesh.update()
    bpy.context.collection.objects.link(bpy.data.objects.new("Tape", mesh))
    mesh.materials.append(finish)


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
    pale = material("Pale kraft", (0.78, 0.56, 0.32), (18, 8, 3), 0.02)
    box("Carton", (0, depth / 2 + outer, h / 2), (w, depth, h), cardboard, 0.09)
    slider_front = _add_holder(d, start, outer, pale)
    # The tube lies on the box at the left and on the slider at the right.
    forward = slider_front - outer
    pencil = material("Pencil line", (0.05, 0.06, 0.08), (4, 4, 4), 0)
    box("Upright line", (-r, outer, h / 2), (0.08, 0.04, h - 0.4), pencil, 0)
    rail_front = outer - 2 * d["board"]
    for x, y, heights in (
        (-r, outer, (d["initial_level"], start)),
        (r, rail_front, (d["initial_level"], *d["stops"])),
    ):
        for z in heights:
            if z >= h or abs(x) + d["mark"] >= w / 2:
                raise ValueError("Each mark needs to fit on the box")
            box("Height mark", (x, y, z), (2 * d["mark"], 0.04, 0.08), pencil, 0)
    plastic = material("Molded teal plastic", (0.016, 0.37, 0.35), (4, 4, 4), 0, 0.23)
    spill_tray = molded_basin(tray, span, 0.4, 0.25, 1.1, 1.8, plastic)
    spill_tray.location = (0, depth / 2, -0.4)

    tube = material("Clear vinyl", (0.66, 0.92, 0.99), (1, 1, 1), 0, 0.14)
    clear_wall(tube)
    blue = material("Water", (0.002, 0.075, 0.51), (1, 1, 1), 0, 0.16)
    liquid(blue, (0.06, 0.32, 0.9), ripple=0)
    tape = material("Yellow tape", (1, 0.68, 0.013), (16, 16, 16), 0.005)
    offsets, curve = _bend(d, forward)
    for right in (high, d["challenge"], middle, start):
        # Raising one end shares the remaining length between the two straight runs.
        tangent = (start + right - d["length"] + curve) / 2
        level = d["initial_level"] + (right - start) / 2
        bend = [(x, y, tangent + z, a) for x, y, z, a in offsets]
        wall = _sweep("Tube", [(-r, 0, start, pi), *bend, (r, forward, right, 0)], outer, tube, hollow=True)
        shell = wall.modifiers.new("Open bore", "SOLIDIFY")
        shell.thickness = outer - bore
        shell.offset = -1
        water = _sweep("Water", [(-r, 0, level, pi), *bend, (r, forward, level, 0)], bore, blue)
        _check_fit(d, wall, water, right)
        _check_slider(d, right)
        if right != start:
            for obj in (wall, water):
                bpy.data.objects.remove(obj, do_unlink=True)
    _check_stand(d, outer - slider_front + outer)

    for low, top in ((0.8, 2.3), (3.8, 5.3)):
        _tape(-r, 0, 3, start - top, start - low, outer, tape)
    for low, top in ((0.8, 2.3), (3.8, 5.3)):
        _tape(r, forward, d["rail"]["width"] / 2 + d["slider"]["play"], start - top, start - low, outer, tape)
    box("Splash tape", (0, outer - 0.01, 0.5), (w, 0.02, 1), tape, 0)

    surface = material("Blue tabletop", (0.075, 0.19, 0.36), (4, 4, 4), 0.005)
    box("Table", (0, 0, -1.4), (500, 500, 2), surface, 0)
    box("Backdrop", (0, 48, 40), (200, 1, 100), surface, 0)
    for pos, power, size in [((-30, -36, 48), 21500, 25), ((24, -23, 28), 7000, 18)]:
        light(pos, Vector((0, 0, 14)), power, size)
