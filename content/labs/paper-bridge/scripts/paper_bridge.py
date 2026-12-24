"""Build the folded paper bridge and check how the pieces meet.

Purpose: Give the illustrator an editable, dimensioned view of the experiment.
Scope: Read centimetres from out/geometry.json in the lab working directory. The paper is a single folded sheet
    with a finite thickness. The static scene shows placement only and makes no prediction about load capacity.
Usage: Run make model paper-bridge or make render paper-bridge from the repository root.
Outputs: Populate the shared Blender scene with the books, folded paper, block and camera.
Failure: Invalid input, misplaced components or file errors propagate to the Blender caller before it publishes the
    generated files.
Used by: The local model preparation workflow for the paper bridge lab.
"""

from math import isclose

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _books(d):
    """Build matching clothbound books and return the load-bearing covers."""
    cloth = material("Teal linen", (0.012, 0.18, 0.21), (16, 16, 16), 0.025)
    pages = material("Page edges", (0.88, 0.83, 0.73), (0.1, 0.1, 19), 0.025)
    width, depth, height = d["book_width"], d["book_depth"], d["book_height"]
    covers = []
    for side in (-1, 1):
        x = side * (d["gap"] + width) / 2
        for z in (0.10, height - 0.10):
            cover = box("Cover", (x, 0, z), (width, depth, 0.20), cloth, 0.075)
        covers.append(cover)
        box("Spine", (x - width / 2 + 0.16, 0, height / 2), (0.32, depth, height), cloth, 0.15)
        box("Pages", (x + 0.06, 0, height / 2), (width - 0.52, depth - 0.4, height - 0.40), pages, 0.025)
    return covers


def _sheet(d):
    """Fold a continuous mid-surface, preserving the length across both creases."""
    span = d["sheet_length"] / 2
    fold = d["fold"]
    edge = d["sheet_width"] / 2 - fold
    if fold < 0 or edge <= 0:
        raise ValueError("Both folds must fit within the sheet and leave a deck")
    profile = [(-edge, 0), (edge, 0)]
    if fold:
        profile = [(-edge, fold), *profile, (edge, fold)]
    mesh = bpy.data.meshes.new("Folded sheet")
    vertices = [(x, y, z) for y, z in profile for x in (-span, span)]
    faces = [(i, i + 1, i + 3, i + 2) for i in range(0, len(vertices) - 2, 2)]
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    paper = bpy.data.objects.new("Paper bridge", mesh)
    bpy.context.collection.objects.link(paper)
    paper.location.z = d["book_height"] + d["paper_thickness"] / 2
    paper.data.materials.append(material("Sunflower paper", (1, 0.61, 0.008), (21, 21, 21), 0.006))
    thickness = paper.modifiers.new("Paper thickness", "SOLIDIFY")
    thickness.thickness = d["paper_thickness"]
    thickness.offset = 0
    thickness.use_even_offset = True
    return paper


def _check_fit(d, covers, paper, block, *, support=None):
    """Measure the sheet, load and optional centre support using finished meshes."""
    graph = bpy.context.evaluated_depsgraph_get()

    def bounds(obj):
        """Return world-space limits for each axis of a finished object."""
        obj = obj.evaluated_get(graph)
        corners = [obj.matrix_world @ Vector(v) for v in obj.bound_box]
        return [(min(axis), max(axis)) for axis in zip(*corners)]

    def check(label, actual, expected):
        """Allow for Blender's single-precision coordinates in centimetres."""
        if not isclose(actual, expected, abs_tol=0.00001):
            raise ValueError(f"{label}: measured {actual} cm, expected {expected} cm")

    left, right = map(bounds, covers)
    (start, end), (front, back), (base, rim) = bounds(paper)
    check("Gap", right[0][0] - left[0][1], d["gap"])
    check("Sheet centred across gap", (start + end) / 2, (left[0][1] + right[0][0]) / 2)
    overlap = (d["sheet_length"] - d["gap"]) / 2
    if overlap <= 0:
        raise ValueError("Both ends must rest on the books")
    for book in (left, right):
        check("Sheet centred front to back", (front + back) / 2, sum(book[1]) / 2)
        check("Support", min(end, book[0][1]) - max(start, book[0][0]), overlap)
        check("Paper contact", base, book[2][1])
        if front < book[1][0] or back > book[1][1]:
            raise ValueError("Paper extends beyond the depth of a cover")
    check("Deck underside", base, d["book_height"])
    check("Sheet length", end - start, d["sheet_length"])
    # A flat sheet has no upright walls contributing thickness at the sides.
    wall = d["paper_thickness"] if d["fold"] else 0
    check("Fold height", rim - base - d["paper_thickness"] + wall / 2, d["fold"])
    check("Deck width", back - front - wall, d["sheet_width"] - 2 * d["fold"])

    # The rims also face up. Use the broad deck rather than the highest face.
    sheet = paper.evaluated_get(graph)
    surface = max((face for face in sheet.data.polygons if face.normal.z > 0.999), key=lambda face: face.area)
    deck = (sheet.matrix_world @ surface.center).z
    check("Deck surface", deck, base + d["paper_thickness"])
    (x0, x1), (y0, y1), (bottom, top) = bounds(block)
    check("Block contact", bottom, deck)
    check("Block height", top - bottom, d["block"])
    check("Block across gap", (x0 + x1) / 2, (start + end) / 2)
    check("Block between folds", (y0 + y1) / 2, (front + back) / 2)
    if x0 < start or x1 > end or y0 < front + wall or y1 > back - wall:
        raise ValueError("Block does not fit on the deck")
    print(f"Bridge fit verified: fold {d['fold']:g} cm, {overlap:g} cm on each book, block at {deck:g} cm")
    if support is not None:
        (west, east), (near, far), (foot, contact) = bounds(support)
        left_span, right_span = west - left[0][1], right[0][0] - east
        check("Centre support spans", left_span, right_span)
        check("Centre support flush with covers", contact, base)
        check("Centre support on table", foot, 0)
        if left_span <= 0 or right_span <= 0:
            raise ValueError("The centre support must slide between the books")
        if not (west <= x0 < x1 <= east and front < near <= y0 < y1 <= far < back):
            raise ValueError("The centre support must fit under the deck and beneath the load")
        print(
            f"Centre support fit verified: {east - west:g} × {far - near:g} × {contact - foot:g} cm, "
            f"{left_span:g} cm to each book"
        )


def assemble() -> None:
    """Centre the sheet on the two covers before checking the block and supports."""
    d = dimensions()
    covers = _books(d)
    # The strip runs along the front edge of the books and fills the gap from cover to cover.
    masking = material("Masking tape", (0.93, 0.80, 0.52), (3, 8, 3), 0.01)
    front = -d["book_depth"] / 2 + 0.5 + d["tape_width"] / 2
    tape = box(
        "Gap tape",
        (0, front, d["tape_thickness"] / 2),
        (d["gap"], d["tape_width"], d["tape_thickness"]),
        masking,
        0.002,
    )
    bpy.context.view_layer.update()
    ends = [(tape.matrix_world @ Vector(corner)).x for corner in tape.bound_box]
    if not (isclose(min(ends), -d["gap"] / 2, abs_tol=0.00001) and isclose(max(ends), d["gap"] / 2, abs_tol=0.00001)):
        raise ValueError("The tape must reach from one book to the other")
    print(f"Gap tape verified: {max(ends) - min(ends):g} cm from book to book")
    blue = material("Stained beech", (0.055, 0.47, 0.85), (1.3, 12, 12), 0.023)
    size = d["block"]
    z = d["book_height"] + d["paper_thickness"] + size / 2
    block = box("Wooden block", (0, 0, z), (size, size, size), blue, 0.09)
    # Check every fold, keeping only the middle one in the saved scene.
    flat, middle, high = d["folds"]
    if not flat == 0 < middle < high:
        raise ValueError("Start with a flat sheet and increase the fold height for each trial")
    for fold in (flat, high, middle):
        trial = d | {"fold": fold}
        paper = _sheet(trial)
        _check_fit(trial, covers, paper, block)
        if fold != middle:
            bpy.data.objects.remove(paper, do_unlink=True)
    # Compare the same bridge and load with the additional support. Hide it in the opening view.
    cardboard = material("Corrugated cardboard", (0.50, 0.29, 0.12), (3, 5, 23), 0.018)
    height = d["book_height"]
    support = box(
        "Optional centre support",
        (0, 0, height / 2),
        (d["center_support_width"], d["center_support_depth"], height),
        cardboard,
        0.03,
    )
    _check_fit(trial, covers, paper, block, support=support)
    support.hide_set(True)
    support.hide_render = True
    surface = material("Pale stone", (0.63, 0.68, 0.73), (8, 8, 8), 0.009, 0.88)
    box("Table", (0, 0, -1), (180, 160, 2), surface, 0.2)
    target = Vector((0, 0, 2.8))
    for pos, power, size in [((-32, 5, 32), 15000, 23), ((18, -25, 30), 5500, 32)]:
        light(pos, target, power, size)
