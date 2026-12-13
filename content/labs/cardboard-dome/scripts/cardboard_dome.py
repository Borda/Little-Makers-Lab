"""Build the five cut pieces of a tabletop cardboard dome.

Purpose: Check how four folded side panels join and support the square crown.
Scope: Resolve the cut widths and fold heights in centimetres, using ideal mid-surfaces for the seams and a modest
    material thickness for rendering. The light test block rests at the centre of the crown.
Usage: Run make model cardboard-dome from the repository root.
Outputs: Populate the Blender scene and report the footprint, crown, rise and matched seams.
Failure: Raise ValueError if the cuts cannot close up to form the shell or the block does not fit.
Used by: The lab model and illustration targets through tools/studio.py.
"""

from itertools import pairwise
from math import isclose, sqrt

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _panel(name, points, faces, finish, thickness):
    """Make a thin piece from its outer surface and preserve the edge joins."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.update()
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    mesh.materials.append(finish)
    if thickness:
        solid = part.modifiers.new("Card thickness", "SOLIDIFY")
        solid.thickness = thickness
        solid.offset = -1
    return part


def assemble() -> None:
    """Check all four matching side panels, the folded seams and the block seat."""
    d = dimensions()
    widths = d["ring_widths"]
    slant = d["panel_slant"]
    if (
        len(widths) != 3
        or widths[-1] <= d["block_width"]
        or not all(0 < (a - b) / 2 < slant for a, b in pairwise(widths))
    ):
        raise ValueError("Check three shrinking widths, positive rise and room for the block")
    rises = [sqrt(slant**2 - ((a - b) / 2) ** 2) for a, b in pairwise(widths)]
    levels = (0, rises[0], sum(rises))
    rings = [
        [Vector((x * width / 2, y * width / 2, z)) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        for width, z in zip(widths, levels)
    ]
    card = material("Reclaimed cereal card", (0.63, 0.33, 0.14), (26, 26, 26), 0.025)
    tape = material("Gold masking tape", (0.9, 0.62, 0.24), (18, 18, 18), 0.006)
    foam = material("Turquoise foam", (0.04, 0.48, 0.51), (20, 20, 20), 0.022)
    worktop = material("Slate blue desk", (0.10, 0.20, 0.31), (10, 10, 10), 0.008)
    sides = []
    for side in range(4):
        next_side = (side + 1) % 4
        points = [ring[corner] for ring in rings for corner in (side, next_side)]
        part = _panel(f"Folded card side {side + 1}", points, [(0, 1, 3, 2), (2, 3, 5, 4)], card, d["card_thickness"])
        sides.append([vertex.co.copy() for vertex in part.data.vertices])
    cap = _panel("Square crown", rings[-1], [(0, 1, 2, 3)], card, d["card_thickness"])
    cap_points = [vertex.co for vertex in cap.data.vertices]
    block = box(
        "Test block",
        (0, 0, levels[-1] + d["block_height"] / 2),
        (d["block_width"],) * 2 + (d["block_height"],),
        foam,
        0.12,
    )

    for index, (left, right) in enumerate(zip(sides, sides[1:] + sides[:1])):
        for tier, (edge_left, edge_right) in enumerate(zip(left[::2], left[1::2])):
            if not isclose((edge_left - edge_right).length, widths[tier], abs_tol=1e-5):
                raise ValueError("A panel width differs from the flat pattern")
            if (edge_right - right[2 * tier]).length > 1e-5:
                raise ValueError("Neighbouring panels do not close at a corner")
            if tier:
                centre = (edge_left + edge_right) / 2
                lower = (left[2 * tier - 2] + left[2 * tier - 1]) / 2
                if not isclose((centre - lower).length, slant, abs_tol=1e-5):
                    raise ValueError("The fold-to-edge distance differs from the flat pattern")
        if (left[-2] - cap_points[index]).length > 1e-5:
            raise ValueError("The crown fails to meet all four panel corners")

        # Each tape patch follows the crease and overlaps both neighbouring faces.
        offset = (left[1] - left[0]).normalized() * (d["tape_width"] / 2)
        across = (right[1] - right[0]).normalized() * (d["tape_width"] / 2)
        patch: list[Vector] = []
        for point in left[1::2]:
            seam = point + Vector((0, 0, 0.012))
            patch.extend((seam - offset, seam, seam + across))
        _panel("Corner seam tape", patch, [(0, 1, 4, 3), (1, 2, 5, 4), (3, 4, 7, 6), (4, 5, 8, 7)], tape, 0)
        crown_edge = (left[-2] + left[-1]) / 2
        shoulder_edge = (left[2] + left[3]) / 2
        down = (shoulder_edge - crown_edge).normalized() * (d["tape_width"] / 2)
        inward = Vector((-crown_edge.x, -crown_edge.y, 0)).normalized() * (d["tape_width"] / 2)
        tape_edge = [point + Vector((0, 0, 0.016)) for point in left[-2:]]
        _panel(
            "Crown seam tape",
            [point + shift for shift in (down, Vector((0, 0, 0)), inward) for point in tape_edge],
            [(0, 1, 3, 2), (2, 3, 5, 4)],
            tape,
            0,
        )

    if not isclose(block.location.z - block.dimensions.z / 2, levels[-1], abs_tol=1e-5):
        raise ValueError("The block does not sit on the crown")
    box("Table", (0, 0, -0.5), (110, 110, 1), worktop, 0.05)
    light((-20, -14, 26), (0, 0, 4), 5500, 17)
    light((17, 15, 20), (0, 0, 4), 3400, 19)
    print(
        f"Dome fit: {widths[0]} cm base, {widths[-1]} cm crown, {levels[-1]:g} cm rise, 4 folds, 8 corner seams, 4 crown joins"
    )
