"""Assemble the suspended paper spiral above a tabletop radiator model.

Purpose: Show a light cut-paper spiral held by a thread over a shallow bowl of lukewarm water.
Scope: Build the bowl, water surface, ruler, book supports and hanging paper from centimetre dimensions. The
    supported shape is a static illustration. The second test uses an identical bowl with cooler water.
Usage: Run make model radiator-spiral or make render radiator-spiral from the repository root.
Outputs: Populate the Blender studio and report the support overlap, spiral width, tip clearance and water depth.
Failure: Raise ValueError if the spiral profile overlaps, the water has no headroom or the hanging assembly does not fit.
Used by: Standalone illustrated radiator spiral card and chapter cover.
"""

from math import cos, floor, isclose, sin, tau

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _surface(name, vertices, faces, finish):
    """Make an editable mesh with the requested material."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    mesh.materials.append(finish)
    return obj


def _bowl(radius, height, wall, floor, finish):
    """Sweep a flat-bottomed bowl wide enough to expose the water to the paper above."""
    sides = 80
    rings = [(radius - 1.0, 0), (radius, height), (radius - wall, height), (radius - 1.0 - wall, floor)]
    vertices = [(r * cos(tau * i / sides), r * sin(tau * i / sides), z) for r, z in rings for i in range(sides)]
    faces = [tuple(reversed(range(sides))), tuple(range(3 * sides, 4 * sides))]
    for start in range(0, 3 * sides, sides):
        for i in range(sides):
            a, b = start + i, start + (i + 1) % sides
            faces.append((a, b, b + sides, a + sides))
    bowl = _surface("Bowl", vertices, faces, finish)
    for face in bowl.data.polygons:
        face.use_smooth = len(face.vertices) == 4
    return bowl


def _line(angle, width, radius):
    """Return the radius of the cut: a slanted entry, then one strip width inside the previous turn."""
    lap, rest = divmod(angle, tau)
    entry = min(1, rest / (tau * 70 / 360))
    return radius - width * lap - width * entry * entry * (3 - 2 * entry)


def _spiral(d, centre, paper, ink):
    """Sweep the cut strip from its coloured tip to the level disc that holds the thread."""
    radius, width = d["spiral_diameter"] / 2, d["rib_width"]
    end = tau * d["turns"]
    if _line(end, width, radius) <= 0:
        raise ValueError(f"A {width:.2f} cm strip leaves no centre disc after {d['turns']} turns")
    segments = 180
    vertices = []
    for i in range(segments + 1):
        angle = end * i / segments
        inner = _line(angle, width, radius)
        outer = radius if angle < tau else _line(angle - tau, width, radius)
        z = centre - d["spiral_drop"] * (1 - i / segments)
        vertices.extend((r * cos(angle), r * sin(angle), z) for r in (inner, outer))
    faces: list[tuple[int, ...]] = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(segments)]
    # The uncut disc: the last turn of the line closes on itself beyond the end of the cut.
    first, rim = len(vertices), 90
    vertices.append((0, 0, centre))
    for i in range(rim + 1):
        angle = end + tau * i / rim
        r = _line(angle - tau, width, radius) if angle < tau * (floor(d["turns"]) + 1 + 70 / 360) else width
        vertices.append((r * cos(angle), r * sin(angle), centre))
    faces.extend((first, first + 1 + i, first + 2 + i) for i in range(rim))
    coil = _surface("Cut paper spiral", vertices, faces, paper)
    coil.data.materials.append(ink)
    for face in coil.data.polygons[: round(segments / d["turns"] / 4)]:
        face.material_index = 1
    skin = coil.modifiers.new("Paper thickness", "SOLIDIFY")
    skin.thickness = 0.025
    return coil


def assemble() -> None:
    """Check fit and display the paper over one bowl on the indoor test table."""
    d = dimensions()
    bowl_finish = material("Sage plastic bowl", (0.02, 0.30, 0.24), (12, 12, 12), 0.003, 0.34)
    water = material("Blue-tinted water", (0.22, 0.56, 0.78), (1, 1, 1), 0, 0.14)
    yellow = material("Gold drawing card", (0.94, 0.42, 0.03), (38, 38, 38), 0.003, 0.7)
    ink = material("Red marker", (0.55, 0.03, 0.015), (18, 18, 18), 0.002, 0.58)
    thread = material("Blue sewing thread", (0.01, 0.02, 0.06), (22, 22, 22), 0.002, 0.48)
    pages = material("Book pages", (0.80, 0.68, 0.46), (13, 30, 45), 0.007, 0.75)
    blue = material("Blue book covers", (0.04, 0.16, 0.40), (16, 16, 16), 0.01, 0.68)
    red = material("Red book covers", (0.50, 0.09, 0.05), (16, 16, 16), 0.01, 0.68)
    wood = material("Wooden ruler", (0.62, 0.34, 0.10), (3, 18, 26), 0.008, 0.54)

    stand, gap = d["stand_height"], d["stand_gap"]
    width, length = d["book_width"], d["book_depth"]
    # The thread runs over the front edge, so the ruler lies just behind it.
    back = 1.25 + d["thread_radius"]
    ruler = box("Ruler", (0, back, stand + 0.15), (d["ruler_length"], 2.5, 0.3), wood, 0.04)
    for sign in (-1, 1):
        x = sign * (gap + width) / 2
        for level in range(4):
            bottom = stand * level / 4
            height = stand / 4
            box("Book pages", (x, 0, bottom + height / 2), (width - 0.18, length - 0.20, height - 0.70), pages, 0.06)
            for z in (bottom + 0.18, bottom + height - 0.18):
                box("Book cover", (x, 0, z), (width, length, 0.35), (blue, red)[level % 2], 0.08)

    base, depth, rim = d["bowl_floor"], d["water_depth"], d["bowl_height"]
    radius, wall = d["bowl_diameter"] / 2, d["bowl_wall"]
    bowl = _bowl(radius, rim, wall, base, bowl_finish)
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=80,
        radius=radius - wall - 1 + (base + depth) / rim,
        depth=0.035,
        location=(0, 0, base + depth - 0.0175),
    )
    bpy.context.object.name = "Water surface"
    bpy.context.object.data.materials.append(water)
    centre = rim + d["tip_clearance"] + d["spiral_drop"]
    coil = _spiral(d, centre, yellow, ink)
    thread_length = stand + 0.34 - centre
    if thread_length <= 0:
        raise ValueError("The ruler must be above the spiral centre")
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=12, radius=d["thread_radius"], depth=thread_length, location=(0, 0, centre + thread_length / 2)
    )
    bpy.context.object.name = "Suspension thread"
    bpy.context.object.data.materials.append(thread)

    box("Thread over the ruler", (0, 0.9, stand + 0.33), (0.07, 1.8, 0.06), thread, 0.01)
    tape = material("Paper tape", (0.96, 0.92, 0.70), (20, 20, 20), 0.002, 0.6)
    box("Tape on the ruler", (0, 1.1, stand + 0.37), (2.8, 1.2, 0.03), tape, 0.01)
    box("Tape on the disc", (0, 0, centre + 0.03), (1.0, 0.8, 0.03), tape, 0.01)

    bpy.context.view_layer.update()
    overlap = max((ruler.matrix_world @ v.co).x for v in ruler.data.vertices) - gap / 2
    clearance = min(v.co.z for v in coil.data.vertices) - max(v.co.z for v in bowl.data.vertices)
    spiral_radius = max(v.co.xy.length for v in coil.data.vertices)
    if overlap <= 0 or gap <= 2 * radius or not isclose(clearance, d["tip_clearance"], abs_tol=0.0001):
        raise ValueError("The ruler must span the bowl and the tip must hang freely above the rim")
    if min(rim - base - depth, radius - wall - spiral_radius) <= 0:
        raise ValueError("The water needs headroom and the whole spiral must be over the bowl")
    print(
        f"Ruler overlap {overlap:.2f} cm per stack; {clearance:.2f} cm tip clearance; "
        f"{2 * spiral_radius:.2f} cm spiral diameter; {rim - base - depth:.2f} cm water headroom"
    )

    table = material("Muted lavender table", (0.48, 0.42, 0.58), (6, 8, 8), 0.005, 0.63)
    box("Table", (0, 0, -0.75), (100, 100, 1.5), table, 0.1)
    target = Vector((0, 0, 7))
    light((-20, -14, 33), target, 13000, 19)
    light((17, 15, 26), target, 7500, 17)
