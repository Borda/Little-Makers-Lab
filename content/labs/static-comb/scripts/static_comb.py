"""Show a plastic comb, tissue scraps and a folded card that stands by itself.

Purpose: Let readers line up the tips of the teeth with a mark measured from the tabletop.
Scope: Read centimetres from out/geometry.json and check the comb and paper at each approach height.
    The model treats the torn tissue as a flat square. It does not simulate charge or movement.
Usage: Run make model static-comb or make render static-comb from the repository root.
Outputs: Add the table, marked card, comb, paper and lighting to the studio scene. Keep the comb
    lying on the table for the opening image and report all measured heights to the build log.
Failure: Raise ValueError on a misplaced tooth, scale mark or scrap before the studio saves the model.
Used by: The shared Blender studio for the illustrated card and chapter preview.
"""

from math import cos, isclose, pi, radians, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _check_fit(table, card, mark, scrap, spine, teeth, height, size):
    """Check finished meshes against the tabletop rather than the scene origin."""
    graph = bpy.context.evaluated_depsgraph_get()

    def bounds(obj):
        """Measure the world limits after all edge rounding."""
        mesh = obj.evaluated_get(graph)
        corners = [mesh.matrix_world @ Vector(v) for v in mesh.bound_box]
        return [(min(axis), max(axis)) for axis in zip(*corners)]

    def check(label, actual, expected):
        """Allow for Blender's single precision in centimetres."""
        if not isclose(actual, expected, abs_tol=0.00001):
            raise ValueError(f"{label}: measured {actual} cm, expected {expected} cm")

    base = bounds(table)[2][1]
    left, right = bounds(card)[0]
    check("Card contact", bounds(card)[2][0], base)
    mark_x, _, mark_z = bounds(mark)
    level = sum(mark_z) / 2
    check("Mark height", level - base, height)
    if not left <= mark_x[0] < mark_x[1] <= right or mark_z[1] >= bounds(card)[2][1]:
        raise ValueError("The mark must fit on the card")
    x, y, z = bounds(scrap)
    check("Paper contact", z[0], base)
    for start, end in (x, y):
        check("Paper side", end - start, size)
    beam, _, back = bounds(spine)
    if beam[0] <= right or level <= z[1]:
        raise ValueError("The comb must clear both the card and the paper")
    previous = beam[0]
    for i, tooth in enumerate(teeth):
        row, depth, tip = bounds(tooth)
        if row[0] <= previous or row[1] >= beam[1]:
            raise ValueError("Keep the teeth apart and inside the spine")
        previous = row[1]
        check("Tooth root", tip[1], back[0])
        check("Tip at mark", tip[0], level)
        if i == len(teeth) // 2:
            check("Tooth above paper", sum(row) / 2, sum(x) / 2)
            check("Tooth depth alignment", sum(depth) / 2, sum(y) / 2)
    print(f"Checked {len(teeth)} tips at {level - base:.2f} cm above the table, tissue side {x[1] - x[0]:.2f} cm")


def _fold_card(card, fold, width, height, depth, stock, graphite, levels):
    """Add the second half of the card, opened like a book, so the scale stands without a hand."""
    lean = radians(60)
    across = Vector((-cos(lean), sin(lean), 0))
    outward = Vector((-sin(lean), -cos(lean), 0))
    centre = Vector((fold, 0, height / 2)) + across * width / 2
    half = box("Scale half", centre, (width, depth, height), stock, 0.01)
    half.rotation_euler.z = -lean
    for level in levels:
        place = Vector((fold, 0, level)) + across * width / 2 + outward * depth / 2
        line = box("Pencil mark", place, (width * 0.98, 0.008, 0.06), graphite, 0)
        line.rotation_euler.z = -lean
        front = (fold + width / 2, -depth / 2, level)
        box("Pencil mark", front, (width * 0.98, 0.008, 0.06), graphite, 0)
    bpy.context.view_layer.update()
    base = min((half.matrix_world @ Vector(v)).z for v in half.bound_box)
    if not isclose(base, 0, abs_tol=0.00001) or card.location.x <= fold:
        raise ValueError("Both halves of the card must stand on the table")


def _lay_comb(table, spine, teeth, spine_size, tooth_size):
    """Turn the comb flat, teeth towards the reader, and check that it rests on the table."""
    # The comb also slides to the left in front of the card, so that the picture can close in on both.
    spine.location.x -= 2.4
    spine.location.y, spine.location.z = -1.6, spine_size[1] / 2
    spine.rotation_euler.x = -pi / 2
    for tooth in teeth:
        tooth.location.x -= 2.4
        tooth.location.y = -1.6 - spine_size[2] / 2 - tooth_size[2] / 2
        tooth.location.z = spine_size[1] / 2
        tooth.rotation_euler.x = -pi / 2
    bpy.context.view_layer.update()
    low = min((spine.matrix_world @ Vector(v)).z for v in spine.bound_box)
    if not isclose(low, 0, abs_tol=0.001):
        raise ValueError(f"The comb must lie on the table, measured {low} cm")
    print("Checked the comb lying on the table for the opening")


def assemble() -> None:
    """Lower the comb to each scale mark, then lay it down beside the paper for the opening."""
    d = dimensions()
    high, middle, low = d["heights"]
    count = d["tooth_count"]
    if not high > middle > low > 0 or count < 3 or count % 2 == 0:
        raise ValueError("Use three descending heights and a central tooth")

    wood = material("Blue table", (0.27, 0.45, 0.54), (0.4, 6, 6), 0.012)
    table = box("Table", (0, 0, -1), (100, 100, 2), wood, 0.1)
    paper = material("Tissue", (1, 0.98, 0.94), (30, 30, 30), 0.014)
    size, thickness = d["scrap_size"], d["scrap_thickness"]
    scrap = box("Tissue square", (1, 0, thickness / 2), (size, size, thickness), paper, 0)

    width, height, depth = d["card_width"], d["card_height"], d["card_thickness"]
    length = d["comb_length"]
    start = 1 - d["toothed_length"] / 2
    middle_x = start + length / 2
    edge = start - 0.5
    stock = material("Tea carton", (0.94, 0.7, 0.32), (20, 20, 20), 0.006)
    card = box("Scale", (edge - width / 2, 0, height / 2), (width, depth, height), stock, 0.01)
    graphite = material("Graphite", (0.04, 0.03, 0.02), (12, 12, 12), 0.002)

    plastic = material("Teal plastic", (0.02, 0.42, 0.36), (16, 16, 16), 0.001, 0.23)
    spine_size = (length, d["comb_depth"], d["spine_height"])
    spine = box("Spine", (middle_x, 0, 0), spine_size, plastic, 0.2)
    tooth_size = (d["tooth_width"], d["comb_depth"] * 0.7, d["tooth_length"])
    teeth = []
    for i in range(count):
        x = 1 + (i - count // 2) * d["toothed_length"] / count
        teeth.append(box("Tooth", (x, 0, 0), tooth_size, plastic, 0.1))
    for level in (high, low, middle):
        mark = box("Pencil mark", (edge - width / 3, -depth / 2, level), (width * 0.65, 0.008, 0.06), graphite, 0)
        spine.location.z = level + tooth_size[2] + spine_size[2] / 2
        for tooth in teeth:
            tooth.location.z = level + tooth_size[2] / 2
        _check_fit(table, card, mark, scrap, spine, teeth, level, size)
    _fold_card(card, edge - width, width, height, depth, stock, graphite, d["heights"])
    for x in (2.5, 4):
        box("Spare square", (x, 0, thickness / 2), (size, size, thickness), paper, 0)
    _lay_comb(table, spine, teeth, spine_size, tooth_size)
    light((-8, -8, 13), (0, 0, 2), 1750, 9)
    light((9, 3, 10), (0, 0, 2), 1050, 8)
