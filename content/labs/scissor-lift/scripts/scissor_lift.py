"""Build the double crossed cardboard linkage and check room for the straws and deck.

Purpose: Give the scissor lift card an editable view and verify that the marked straw spacings fit.
Scope: Read centimetres from the studio geometry. Model two crossed frames of round-ended strips, five hollow
    straws through their holes, a paper track and an empty platform. The check is geometric. It does not simulate
    friction, tape, cardboard bending or finger motion.
Usage: Run make model scissor-lift or make lab scissor-lift from the repository root.
Outputs: Populate the shared Blender scene with the middle comparison position, tabletop and lighting.
Failure: Raise ValueError on an invalid pose or insufficient clearance.
Used by: tools/studio.py during model preparation and illustration of the cardboard scissor lift card.
"""

from math import atan2, cos, pi, sin, sqrt

import bpy
from studio import box, dimensions, light, material


def _strip(name, d, offset, z, angle, finish):
    """Round the ends around the outer holes so each foot rests on the table at every angle."""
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


def _check(d: dict) -> None:
    """Reject poses in which a strip, straw or the deck loses its support."""
    foot, rail, diagonal = d["strip_width"] / 2, d["rail_radius"], d["hole_distance"]
    side_gap = d["outer_strip_offset"] - d["inner_strip_offset"] - d["board"]
    grip = d["rail_length"] / 2 - d["outer_strip_offset"] - d["board"] / 2
    if abs(d["strip_length"] - diagonal - 2 * foot) > 1e-6:
        raise ValueError("Centre each rounded end on its outer hole")
    if d["pivot_hole_radius"] <= rail or rail <= d["rail_wall"] or foot - d["pivot_hole_radius"] < 0.8:
        raise ValueError("The middle straw needs a loose hole with solid cardboard around it")
    if side_gap < 0.2 or grip < 1:
        raise ValueError("The two frames need side clearance and straw ends to hold")
    if len(d["spacings"]) != 3 or sorted(d["spacings"], reverse=True) != d["spacings"]:
        raise ValueError("Set three descending comparison spacings")
    centre = d["deck_length"] / 2 - d["deck_overhang"]
    for spacing in [*d["spacings"], d["challenge_spacing"]]:
        if not 2 * foot < spacing < diagonal:
            raise ValueError("Both feet need space and must fit within the strip diagonal")
        rise = sqrt(diagonal**2 - spacing**2)
        # The nearest straw of one frame must stay clear of the strips of the other frame.
        straw_gap = rise * spacing / diagonal - foot - rail
        if straw_gap <= 0 or not 0 < centre < spacing or d["deck_length"] - d["deck_overhang"] < spacing:
            raise ValueError("Straws must clear the strips and the deck must balance on both top ends")
        print(
            f"Spacing {spacing:g} cm, top {rise + 2 * foot + d['board']:.2f} cm, straw clearance {straw_gap:.2f} cm, "
            f"deck centre {spacing - centre:.2f} cm inside, side gap {side_gap:.2f} cm, grip {grip:.2f} cm per end"
        )


def assemble() -> None:
    """Check all spacings and draw the middle trial."""
    d = dimensions()
    _check(d)
    foot = d["strip_width"] / 2
    gap = d["spacings"][1]
    rise = sqrt(d["hole_distance"] ** 2 - gap**2)
    mid = foot + rise / 2
    angle = atan2(rise, gap)
    kraft = material("Deck cardboard", (0.65, 0.42, 0.21), (10, 11, 34), 0.019)
    teal = material("Teal card", (0.018, 0.35, 0.39), (10, 19, 34), 0.012)
    amber = material("Orange card", (0.87, 0.31, 0.047), (10, 18, 30), 0.012)
    straw = material("Blue paper straw", (0.055, 0.38, 0.65), (18, 19, 1), 0.010)
    paper = material("Track paper", (0.86, 0.88, 0.86), (12, 12, 12), 0.004)
    ink = material("Track line", (0.02, 0.10, 0.30), (12, 12, 12), 0.002)
    for side in (-1, 1):
        _strip("Teal strip", d, side * d["inner_strip_offset"], mid, -angle, teal)
        _strip("Orange strip", d, side * d["outer_strip_offset"], mid, angle, amber)
    _rail(0, mid, d, straw)
    for x in (-gap / 2, gap / 2):
        for z in (foot, foot + rise):
            _rail(x, z, d, straw)
    top = 2 * foot + rise
    left = -gap / 2 - d["deck_overhang"]
    deck = (d["deck_length"], d["deck_depth"], d["board"])
    box("Empty platform", (left + deck[0] / 2, 0, top + d["board"] / 2), deck, kraft, 0.06)
    front = 0.7 - d["outer_strip_offset"] - d["track_depth"] / 2
    start = -gap / 2 - 1
    box(
        "Track",
        (start + d["track_length"] / 2, front, -0.01),
        (d["track_length"], d["track_depth"], 0.02),
        paper,
        0.004,
    )
    for mark in (0, *d["spacings"]):
        box("Track line", (-gap / 2 + mark, front, 0.004), (0.09, d["track_depth"], 0.008), ink, 0.001)
    surface = material("Warm grey tabletop", (0.47, 0.52, 0.56), (12, 12, 12), 0.008)
    box("Table", (0, 0, -1.02), (250, 250, 2), surface, 0.2)
    light((-20, -17, 26), (0, 0, 6), 10500, 19)
    light((17, 6, 32), (0, 0, 6), 5000, 25)
