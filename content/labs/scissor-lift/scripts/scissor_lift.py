"""Build the crossed cardboard linkage and check room for the rails and deck.

Purpose: Give the scissor lift card an editable view and verify that the three marked rail spacings fit.
Scope: Read centimetres from the studio geometry. Model straight round-ended strips, hollow rails across the
    ends and a loose lightweight platform. The check is geometric. It does not simulate friction, tape
    deformation, loading, finger motion or the tendency of the platform to tip.
Usage: Run make model scissor-lift or make lab scissor-lift from the repository root.
Outputs: Populate the shared Blender scene with the middle comparison position, tabletop and lighting.
Failure: Raise ValueError on an invalid pose or insufficient clearance.
Used by: tools/studio.py during model preparation and illustration of the cardboard scissor lift card.
"""

from math import atan2, cos, pi, sin, sqrt

import bpy
from studio import box, dimensions, light, material


def _strip(name, d, offset, z, angle, finish):
    """Round the ends so the strips clear the tabletop at the shallowest angle."""
    radius = d["strip_width"] / 2
    end = d["strip_length"] / 2 - radius
    outline = []
    for side in (-1, 1):
        for i in range(25):
            a = -pi / 2 + i * pi / 24
            outline.append((side * (end + radius * cos(a)), side * radius * sin(a)))
    count = len(outline)
    board = d["board"] / 2
    points = [(x, y, v) for y in (-board, board) for x, v in outline]
    mesh = bpy.data.meshes.new(name)
    sides = [(i, (i + 1) % count, (i + 1) % count + count, i + count) for i in range(count)]
    mesh.from_pydata(points, [], [list(reversed(range(count))), list(range(count, 2 * count)), *sides])
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    obj.location = (0, offset, z)
    obj.rotation_euler.y = angle
    obj.data.materials.append(finish)
    bevel = obj.modifiers.new("Soft cardboard edge", "BEVEL")
    bevel.width = 0.035
    bevel.segments = 4


def _rail(x, z, d, finish):
    """Make an open-ended paper straw with the painted side visible."""
    n = 48
    outer, half = d["rail_radius"], d["rail_length"] / 2
    vertices = []
    for y, rad in [(-half, outer), (half, outer), (half, outer - d["rail_wall"]), (-half, outer - d["rail_wall"])]:
        vertices.extend((x + rad * cos(2 * pi * i / n), y, z + rad * sin(2 * pi * i / n)) for i in range(n))
    faces = []
    for layer in range(4):
        for i in range(n):
            start = layer * n
            next_start = (layer + 1) % 4 * n
            j = (i + 1) % n
            faces.append((start + i, start + j, next_start + j, next_start + i))
    mesh = bpy.data.meshes.new("Open straw")
    mesh.from_pydata(vertices, [], faces)
    obj = bpy.data.objects.new("Cross rail", mesh)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(finish)


def assemble() -> None:
    """Check all spacings and draw the centre trial with the rails level."""
    d = dimensions()
    rail = d["rail_radius"]
    cap = d["strip_width"] / 2
    diagonal = d["strip_length"] + 2 * rail
    offset = (d["board"] + d["pivot_gap"]) / 2
    grip = d["rail_length"] / 2 - offset - d["board"] / 2
    if d["pivot_hole_radius"] <= d["split_pin_radius"] or grip < 3 or rail <= d["rail_wall"]:
        raise ValueError("Provide a loose pivot, hollow rails and at least 3 cm of grip beyond the strips")
    if len(d["spacings"]) != 3 or sorted(d["spacings"], reverse=True) != d["spacings"]:
        raise ValueError("Set three descending comparison spacings")
    for spacing in d["spacings"]:
        if not 2 * rail < spacing < diagonal:
            raise ValueError("Both rails need space and must fit within the strip diagonal")
        rise = sqrt(diagonal**2 - spacing**2)
        strip_gap = rail + (rail + cap) * rise / diagonal - cap
        if strip_gap <= 0 or d["deck_length"] <= spacing + 2 * rail or d["deck_depth"] > d["rail_length"]:
            raise ValueError("Both strips must clear the table and deck while the upper rails support the deck")
        print(
            f"Centre spacing {spacing:g} cm, top {rise + 2 * rail + d['board']:.2f} cm, "
            f"minimum strip clearance {strip_gap:.2f} cm, grip {grip:.2f} cm per end"
        )

    gap = d["spacings"][1]
    rise = sqrt(diagonal**2 - gap**2)
    mid = rail + rise / 2
    angle = atan2(rise, gap)
    kraft = material("Deck cardboard", (0.65, 0.42, 0.21), (10, 11, 34), 0.019)
    sky = material("Teal card", (0.018, 0.35, 0.39), (10, 19, 34), 0.012)
    amber = material("Orange card", (0.87, 0.31, 0.047), (10, 18, 30), 0.012)
    straw = material("Blue paper straw", (0.055, 0.38, 0.65), (18, 19, 1), 0.010)
    brass = material("Brass head", (0.77, 0.44, 0.12), (24, 24, 24), 0.003, 0.3)
    _strip("Teal strip", d, -offset, mid, -angle, sky)
    _strip("Orange strip", d, offset, mid, angle, amber)
    for x in (-gap / 2, gap / 2):
        for z in (rail, rail + rise):
            _rail(x, z, d, straw)
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=48,
        radius=0.38,
        depth=0.16,
        location=(0, -offset - d["board"] / 2 - 0.08, mid),
        rotation=(pi / 2, 0, 0),
    )
    bpy.context.object.name = "Split pin head"
    bpy.context.object.data.materials.append(brass)
    top = 2 * rail + rise
    box("Empty platform", (0, 0, top + d["board"] / 2), (d["deck_length"], d["deck_depth"], d["board"]), kraft, 0.06)
    surface = material("Warm grey tabletop", (0.47, 0.52, 0.56), (12, 12, 12), 0.008)
    box("Table", (0, 0, -1), (250, 250, 2), surface, 0.2)
    light((-20, -17, 26), (0, 0, 6), 10500, 19)
    light((17, 6, 32), (0, 0, 6), 5000, 25)
