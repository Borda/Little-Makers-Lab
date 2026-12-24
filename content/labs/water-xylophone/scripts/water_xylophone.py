"""Build the three matching drinking glasses for the water xylophone.

Purpose: Give the illustrator a consistent row of glasses with visible fill levels, tape strips and a pencil.
Scope: Read centimetres from out/geometry.json. The water fills are static closed meshes. The geometry shows how far
    the water stands below each rim. It does not calculate or predict a pitch.
Usage: Run make model water-xylophone or make render water-xylophone from the project root.
Outputs: Add the table, glasses, water, strips, pencil and area lamps to the common Blender studio.
Failure: Raise ValueError if the glasses overlap, the capacity leaves the listed range or a fill misses its level.
Used by: tools/studio.py during the geometry check and the two realistic cover renders.
"""

from math import asin, cos, isclose, pi, sin, tau

import bmesh
import bpy
from geometry import check_length, mesh_bounds
from liquids import clear_wall, liquid
from studio import box, dimensions, light, material


def _vessel(name, profile, position, finish):
    """Turn a radial section into a closed mesh with flat top and bottom faces."""
    count = 96
    verts = [(r * cos(tau * i / count), r * sin(tau * i / count), z) for r, z in profile for i in range(count)]
    faces = [tuple(reversed(range(count))), tuple(range((len(profile) - 1) * count, len(profile) * count))]
    for start in range(0, (len(profile) - 1) * count, count):
        for i in range(count):
            a, b = start + i, start + (i + 1) % count
            faces.append((a, b, b + count, a + count))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    vessel = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(vessel)
    vessel.location = position
    vessel.data.materials.append(finish)
    for face in mesh.polygons[2:]:
        face.use_smooth = True
    return vessel


def _check_fit(vessel, water, limits):
    """Measure the open cavity, then the water volume, its depth and its distance from the rim."""
    floor = vessel.data.polygons[1]
    wall = vessel.data.vertices[-1].co.length_squared - floor.center.z**2
    rim = max(vertex.co.z for vertex in vessel.data.vertices)
    capacity = floor.area * (rim - floor.center.z)
    if not limits[0] <= capacity <= limits[1]:
        raise ValueError(f"Capacity must stay between {limits[0]} and {limits[1]} mL, measured {capacity:.0f} mL")
    if water is None:
        print(f"Empty, {capacity:.0f} mL to the rim")
        return 0.0
    mesh = bmesh.new()
    mesh.from_mesh(water.data)
    measured = mesh.calc_volume()
    mesh.free()
    lower = min(vertex.co.z for vertex in water.data.vertices)
    upper = max(vertex.co.z for vertex in water.data.vertices)
    radial = max(vertex.co.x**2 + vertex.co.y**2 for vertex in water.data.vertices)
    if not isclose(lower, floor.center.z, abs_tol=0.00001) or upper >= rim or radial > wall + 0.00001:
        raise ValueError("The water must sit against the floor inside the open vessel")
    print(f"{measured:.0f} mL, {upper - lower:.2f} cm deep, {rim - upper:.2f} cm below the rim")
    return measured


def _tin_row(d, water) -> None:
    """Measure the three taped tins and their fills without changing the glass illustration."""
    radius, base, height = d["tin_radius"], d["tin_base"], d["tin_height"]
    outer = radius + d["tin_wall"]
    tape, edge = d["tape_thickness"], height - d["tape_drop"]
    # Include the folded tape in the envelope on both sides of the rim.
    profile = [
        (outer, 0),
        (outer, edge),
        (outer + tape, edge),
        (outer + tape, height + tape),
        (radius - tape, height + tape),
        (radius - tape, edge),
        (radius, edge),
        (radius, base),
    ]
    metal = material("Food tin", (0.68, 0.72, 0.76), (1, 1, 1), 0)
    previous, total = None, 0.0
    print("Taped tins")
    for index, depth in enumerate(d["tin_depth"]):
        position = ((index - 1) * d["tin_spacing"], 30, 0)
        tin = _vessel("Taped tin", profile, position, metal)
        tin.hide_render = True
        (left, right), _, (bottom, top) = mesh_bounds(tin)
        check_length("Tin bottom", bottom, 0)
        check_length("Taped height", top, height + tape)
        if previous is not None:
            if left <= previous:
                raise ValueError("Taped rims must have a gap")
            print(f"Taped rim gap: {left - previous:.2f} cm")
        previous = right
        fill = None
        if depth:
            level = base + depth
            if level >= edge:
                raise ValueError("Water must stay below the tape")
            fill = _vessel("Tin water", [(radius, base), (radius, level)], position, water)
            fill.hide_render = True
            print(f"Water to tape: {edge - level:.2f} cm")
        total += _check_fit(tin, fill, (380, 430))
    print(f"Water for the tins: {total:.0f} mL")


def _strip(size, radius, position, top, finish) -> None:
    """Wrap a short strip of tape on the front of a glass with its top edge at the given height."""
    width, tall = size
    half, count = asin(width / 2 / radius), 12
    verts = []
    for shell in (radius + 0.005, radius + 0.03):
        for z in (top - tall, top):
            for i in range(count + 1):
                a = -pi / 2 - half + 2 * half * i / count
                verts.append((shell * cos(a), shell * sin(a), z))
    row = count + 1
    faces = []
    for i in range(count):
        faces.append((2 * row + i, 2 * row + i + 1, 3 * row + i + 1, 3 * row + i))
        faces.append((i + 1, i, row + i, row + i + 1))
        faces.append((row + i, 3 * row + i, 3 * row + i + 1, row + i + 1))
        faces.append((i, i + 1, 2 * row + i + 1, 2 * row + i))
    faces += [(0, 2 * row, 3 * row, row), (count, row + count, 3 * row + count, 2 * row + count)]
    mesh = bpy.data.meshes.new("Tape strip")
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    strip = bpy.data.objects.new("Tape strip", mesh)
    bpy.context.collection.objects.link(strip)
    strip.location = position
    strip.data.materials.append(finish)


def _pencil(d, x, y) -> None:
    """Lay the pencil on the table with its blunt end at x."""
    paint = material("Yellow lacquer", (1, 0.51, 0.005), (1, 8, 8), 0.004, 0.35)
    wood = material("Cedar", (0.86, 0.52, 0.22), (1, 14, 14), 0.024)
    lead = material("Graphite", (0.035, 0.05, 0.065), (8, 8, 8), 0.005)
    radius = d["pencil_radius"]
    for length, left, right, finish in (
        (d["pencil_length"] - 1.5, radius, radius, paint),
        (1.2, radius, 0.08, wood),
        (0.3, 0.08, 0.03, lead),
    ):
        bpy.ops.mesh.primitive_cone_add(
            vertices=6,
            radius1=left,
            radius2=right,
            depth=length,
            location=(x + length / 2, y, radius * cos(pi / 6)),
            rotation=(0, pi / 2, 0),
        )
        part = bpy.context.object
        part.name = finish.name
        part.data.materials.append(finish)
        x += length


def assemble() -> None:
    """Set up three matching glasses with a pencil lying in front of them."""
    d = dimensions()
    clear = material("Drinking glass", (0.94, 0.99, 1.0), (1, 1, 1), 0, 0.09)
    clear_wall(clear)
    water = material("Pale blue water", (0.42, 0.72, 0.95), (1, 1, 1), 0, 0.065)
    liquid(water, (0.16, 0.52, 0.86), ripple=0)
    tape = material("Yellow paper tape", (0.95, 0.66, 0.05), (15, 15, 15), 0.002)

    # A darker rim and foot keep the clear walls visible against the table.
    edge = material("Glass edge", (0.08, 0.20, 0.27), (1, 1, 1), 0)

    radius, rim, base = d["inner_radius"], d["rim"], d["base"]
    outer = radius + d["wall"]
    spacing = 2 * outer + d["glass_gap"]
    profile = [
        (outer - 0.08, 0),
        (outer, 0.09),
        (outer, rim - 0.06),
        (outer - 0.05, rim),
        (radius, rim),
        (radius, base),
    ]
    total, previous = 0.0, None
    for index, below in enumerate(d["below_rim"]):
        position = ((index - 1) * spacing, 0.8, 0)
        vessel = _vessel("Glass", profile, position, clear)
        left, right = mesh_bounds(vessel)[0]
        if previous is not None:
            check_length("Gap between glasses", left - previous, d["glass_gap"])
        previous = right
        for z in (rim, 0.08):
            bpy.ops.mesh.primitive_torus_add(
                major_radius=radius + d["wall"] / 2,
                minor_radius=0.07,
                major_segments=96,
                location=(position[0], position[1], z),
            )
            bpy.context.object.name = "Glass edge"
            bpy.context.object.data.materials.append(edge)
        fill = None
        if below:
            level = rim - below
            # A hair of clearance keeps the water and glass surfaces apart in the render.
            fill = _vessel("Water", [(radius - 0.004, base), (radius - 0.004, level)], position, water)
            check_length("Water below the rim", rim - mesh_bounds(fill)[2][1], below)
            _strip(d["strip"], outer, position, level, tape)
        total += _check_fit(vessel, fill, (200, 300))
    print(f"Glass-to-glass gap: {d['glass_gap']:.2f} cm, water for the glasses: {total:.0f} mL")
    _tin_row(d, water)

    _pencil(d, -7.5, -7)
    surface = material("Pale blue tabletop", (0.22, 0.33, 0.40), (11, 11, 11), 0.006)
    box("Table", (0, 0, -1), (250, 140, 2), surface, 0.2)
    light((-20, -8, 25), (0, 0, 2), 8500, 22)
    light((10, 14, 19), (0, 0, 3), 7000, 13)
    light((0, -18, 30), (0, 0, 0), 3500, 27)
