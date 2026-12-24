"""Model two hanging strips on the open frame and check the gap.

Purpose: Check the supports, the continuous top folds, the free airflow path and a second hanging arrangement.
Scope: Dimensions in centimetres describe a notched card and two paper strips. The card lies half on a table under a book. A second static pose
    moves the ends inward while preserving their surface length. The model contains no flow or force simulation.
Usage: Run make model paper-curtains or make lab paper-curtains from the project root.
Outputs: Add the card, folded strips, tape, book, table edge and floor to the shared studio and report the measured gaps.
Failure: Raise ValueError if the sheets or tape miss their seats, obstruct the opening, touch the table edge or reach the floor.
Used by: The Blender studio for the standalone lab, the air chapter and the illustrated book.
"""

from itertools import pairwise
from math import hypot, isclose, sqrt

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _frame(d, finish):
    """Build a single thin notch with a solid bridge behind the paper strips."""
    w, depth, gap, cut = d["frame_width"], d["frame_depth"], d["notch_width"], d["notch_depth"]
    z = d["frame_z"]
    edge = [
        (-w / 2, -depth / 2),
        (-gap / 2, -depth / 2),
        (-gap / 2, -depth / 2 + cut),
        (gap / 2, -depth / 2 + cut),
        (gap / 2, -depth / 2),
        (w / 2, -depth / 2),
        (w / 2, depth / 2),
        (-w / 2, depth / 2),
    ]
    vertices = [(x, y, h) for h in (z - d["frame_thickness"], z) for x, y in edge]
    faces = [tuple(reversed(range(8))), tuple(range(8, 16))]
    faces.extend((i, (i + 1) % 8, (i + 1) % 8 + 8, i + 8) for i in range(8))
    mesh = bpy.data.meshes.new("Notched cardboard")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    obj = bpy.data.objects.new("Notched cardboard", mesh)
    bpy.context.collection.objects.link(obj)
    return obj


def _strip(d, side, shift, finish):
    """Fold one sheet at the top and pose its free panel as two straight segments."""
    edge = side * d["notch_width"] / 2
    z = d["frame_z"]
    length = d["strip_length"] - d["fold"]
    p = [(edge + side * d["fold"], z), (edge, z)]
    if shift:
        p.append((edge, z - length / 3))
    rise = sqrt((length * 2 / 3) ** 2 - shift**2) + length / 3
    p.append((edge - side * shift, z - rise))
    y = -d["frame_depth"] / 2
    mesh = bpy.data.meshes.new("Folded paper")
    vertices = [(x, v, h) for x, h in p for v in (y, y + d["strip_width"])]
    faces = [(i, i + 1, i + 3, i + 2) for i in range(0, len(vertices) - 2, 2)]
    if side == -1:
        faces = [tuple(reversed(face)) for face in faces]
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    obj = bpy.data.objects.new("Hanging paper", mesh)
    bpy.context.collection.objects.link(obj)
    thickness = obj.modifiers.new("Paper thickness", "SOLIDIFY")
    thickness.thickness = d["paper_thickness"]
    thickness.offset = 1
    return obj


def _check_fit(d, frame, strips, tape, shift):
    """Measure the bent sheets and check both supports and the unobstructed path."""
    bpy.context.view_layer.update()
    graph = bpy.context.evaluated_depsgraph_get()
    z = max(p.co.z for p in frame.data.vertices)
    width = d["notch_width"]
    mid_y = (d["notch_depth"] - d["frame_depth"]) / 2
    tips = []
    for i, paper in enumerate(strips):
        side = 2 * i - 1
        points = [paper.data.vertices[k].co for k in range(0, len(paper.data.vertices), 2)]
        length = sum(hypot(a.x - b.x, a.z - b.z) for a, b in pairwise(points))
        if not isclose(length, d["strip_length"], abs_tol=0.00001):
            raise ValueError(f"Paper length changed in the pose: {length:g} cm")
        end = points[-1]
        tips.append(end.x)
        if end.z <= 0 or side * end.x <= d["paper_thickness"]:
            raise ValueError("The loose sheets must clear the floor and one another")
        frame_seat = bpy.context.scene.ray_cast(graph, (side * (width / 2 + d["fold"] / 2), mid_y, z - 1), (0, 0, 1))
        if not frame_seat[0] or frame_seat[4] != frame:
            raise ValueError("The fold does not sit on a side of the notch")
        top = bpy.context.scene.ray_cast(graph, (side * (width / 2 + d["fold"] / 2), mid_y, z + 1), (0, 0, -1))
        if not top[0] or top[4] != tape[i]:
            raise ValueError("The tape must reach across the paper fold")

    gap = tips[1] - tips[0]
    if not isclose(gap, width - 2 * shift, abs_tol=0.00001):
        raise ValueError("The bottom gap does not match the two strip positions")
    for x in (-gap / 4, 0, gap / 4):
        hit = bpy.context.scene.ray_cast(graph, (x, mid_y, z + 2), (0, 0, -1), distance=z)
        if hit[0]:
            raise ValueError(f"Air path crosses {hit[4].name}")
    print(f"Frame notch {width:g} × {d['notch_depth']:g} cm, folded paper length {length:g} cm, bottom gap {gap:g} cm")


def assemble() -> None:
    """Rest half of the card on the table under a book and show the curtains at rest."""
    d = dimensions()
    inset = (d["frame_width"] - d["notch_width"]) / 2
    if not (0 < d["tape_length"] < d["strip_width"] <= d["notch_depth"] < d["frame_depth"]):
        raise ValueError("The strips and tape must lie within the length of the notch")
    if not 0 < d["fold"] < d["tape_width"] < inset or not 0 < d["posed_tip_shift"] < d["notch_width"] / 2:
        raise ValueError("The strip fold and tape must fit a side and leave space to move")
    edge = d["frame_depth"] / 2 - d["overhang"]
    clearance = edge - (d["notch_depth"] - d["frame_depth"] / 2)
    seat = d["frame_depth"] / 2 - max(edge, d["book_y"] - d["book_depth"] / 2)
    if clearance <= 0 or seat < d["min_book_seat"]:
        raise ValueError("The notch must clear the table edge and the book must hold the back of the card")
    print(f"Card overhang {d['overhang']:g} cm, notch to table edge {clearance:g} cm, book over card {seat:g} cm")
    card = material("Brown cereal-box card", (0.50, 0.29, 0.11), (8, 8, 22), 0.015)
    paper = material("Cream paper", (0.97, 0.79, 0.49), (32, 25, 16), 0.003)
    tape_finish = material("Washi tape", (0.98, 0.68, 0.03), (13, 13, 13), 0.001)
    frame = _frame(d, card)
    tape = [
        box(
            "Tape over top fold",
            (
                side * (d["notch_width"] / 2 + d["tape_width"] / 2),
                (d["notch_depth"] - d["frame_depth"]) / 2,
                d["frame_z"] + 0.016,
            ),
            (d["tape_width"], d["tape_length"], 0.014),
            tape_finish,
            0.004,
        )
        for side in (-1, 1)
    ]
    for shift in (d["posed_tip_shift"], 0):
        strips = [_strip(d, side, shift, paper) for side in (-1, 1)]
        _check_fit(d, frame, strips, tape, shift)
        if shift:
            for strip in strips:
                bpy.data.objects.remove(strip, do_unlink=True)

    under = d["frame_z"] - d["frame_thickness"]
    table = material("Blue tabletop", (0.045, 0.26, 0.38), (11, 11, 11), 0.012)
    box("Table", (0, edge + 35, under - 2), (160, 70, 4), table, 0.2)
    floor = material("Wooden floor", (0.55, 0.40, 0.25), (6, 6, 6), 0.012)
    box("Floor", (0, 0, -1), (400, 400, 2), floor, 0)
    size, height = (d["book_width"], d["book_depth"]), d["book_height"]
    cover = material("Teal book cover", (0.03, 0.30, 0.34), (9, 9, 9), 0.01)
    pages = material("White paper pages", (0.90, 0.87, 0.78), (4, 4, 60), 0.004)
    base = d["frame_z"]
    for low in (0, height - 0.2):
        box("Book cover", (0, d["book_y"], base + low + 0.1), (*size, 0.2), cover, 0.04)
    box("Book pages", (0, d["book_y"], base + height / 2), (size[0] - 0.6, size[1] - 0.6, height - 0.4), pages, 0.02)
    for pos, power, spread in [((-21, -29, 88), 12700, 25), ((25, -9, 78), 7700, 19)]:
        light(pos, Vector((0, -5, 66)), power, spread)
