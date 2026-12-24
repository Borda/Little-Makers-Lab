"""Check the profile and clearances of a folded paper drop pad.

Purpose: Model the assembled concertina and the wooden block set on its card for the lab opening image.
Scope: Read centimetres from out/geometry.json and place a thin continuous paper surface between two feet.
    The cardboard distributes the block's contact across three crests. The pose shows the first trial, before any fold bends.
Usage: Run make model paper-damper or make render paper-damper from the repository root.
Outputs: Add the folded strip, support card, block and an indoor table to the shared Blender scene.
Failure: Raise an error when the folds, supporting surfaces or release positions fail a dimensional check.
Used by: The local Blender workflow for the paper shock absorber lab.
"""

from itertools import pairwise
from math import hypot, isclose, sqrt

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _paper(profile, width, thickness):
    """Make one paper mesh with shared vertex pairs across the creases."""
    vertices = [(x, y, z) for x, z in profile for y in (-width / 2, width / 2)]
    faces = [(i, i + 2, i + 3, i + 1) for i in range(0, len(vertices) - 2, 2)]
    mesh = bpy.data.meshes.new("Folded strip")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    paper = bpy.data.objects.new("Accordion", mesh)
    bpy.context.collection.objects.link(paper)
    paper.data.materials.append(material("Orange craft paper", (0.91, 0.28, 0.045), (16, 19, 20), 0.012))
    modifier = paper.modifiers.new("Sheet thickness", "SOLIDIFY")
    modifier.thickness = thickness
    modifier.offset = 0
    return paper


def assemble() -> None:
    """Check all release gaps above the card and rest the block on the card in the render."""
    d = dimensions()
    panels, panel_length, span = d["panels"], d["panel_length"], d["accordion_span"]
    width, thickness = d["paper_width"], d["paper_thickness"]
    pitch = span / panels
    rise = sqrt(panel_length**2 - pitch**2)
    foot = thickness / 2
    profile = [(-span / 2 + i * pitch, foot + rise * (i % 2)) for i in range(panels + 1)]
    profile = [(-span / 2 - panel_length, foot), *profile, (span / 2 + panel_length, foot)]
    facet_lengths = [hypot(bx - ax, bz - az) for (ax, az), (bx, bz) in pairwise(profile)]
    if panels % 2 or not all(isclose(length, panel_length) for length in facet_lengths):
        raise ValueError("The feet must lie flat and the folds must preserve the equal panel lengths")
    if not isclose(sum(facet_lengths), d["strip_length"]):
        raise ValueError("The folded strip must preserve the original length")
    paper = _paper(profile, width, thickness)
    graph = bpy.context.evaluated_depsgraph_get()
    paper_bounds = paper.evaluated_get(graph).bound_box
    if not isclose(min(corner[2] for corner in paper_bounds), 0, abs_tol=0.00001):
        raise ValueError("Both paper feet must rest on the table")
    paper_top = max(corner[2] for corner in paper_bounds)

    card_x, card_y, card_z = d["platform_size"]
    size = d["block_size"]
    crests = [x for x, z in profile if isclose(z, rise + foot)]
    if not all(abs(x) < card_x / 2 for x in crests) or size > min(card_x, card_y) or card_y > width:
        raise ValueError("The card must sit on the crests and hold the block inside its edges")
    kraft = material("Kraft card", (0.66, 0.42, 0.17), (8, 8, 20), 0.024)
    board = box("Card platform", (0, 0, paper_top + card_z / 2), (card_x, card_y, card_z), kraft, 0.02)
    tape = material("Paper tape", (0.93, 0.74, 0.41), (8, 8, 12), 0.011)
    for side in (-1, 1):
        box("Anchor tape", (side * (span + panel_length) / 2, 0, thickness), (0.9, width + 0.6, 0.03), tape, 0.01)

    wood = material("Blue stained beech", (0.035, 0.31, 0.65), (3, 10, 14), 0.018)
    board_top = board.location.z + max(corner[2] for corner in board.bound_box)
    block = box("Wooden block", (0, 0, size / 2), (size, size, size), wood, 0.07)
    block_base = min(corner[2] for corner in block.bound_box)
    for height in d["release_heights"]:
        block.location.z = height + size / 2
        gap = block.location.z + block_base - board_top
        if not isclose(gap, height - board_top, abs_tol=0.00001) or gap < size:
            raise ValueError(f"Release height {height:g} cm leaves no clear drop above the card")
        print(f"Drop fit verified: {height:g} cm above the table, {gap:.3f} cm above the card at {board_top:.3f} cm")
    # The first trial sets the block down, so nothing hangs in the opening image.
    block.location.z = board_top + size / 2

    stone = material("Pale blue worktop", (0.62, 0.73, 0.80), (8, 8, 11), 0.009)
    box("Table", (0, 0, -0.5), (80, 65, 1), stone, 0.07)
    target = Vector((0, 0, 2))
    light((-8, -12, 17), target, 3900, 13)
    light((10, 5, 14), target, 2500, 10)
