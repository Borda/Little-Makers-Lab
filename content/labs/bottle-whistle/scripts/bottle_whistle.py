"""Build the bottle and card mask for the bottle whistle comparison.

Purpose: Let maintainers inspect the same bottle held upright with a repeatable near blowing edge and far mask.
Scope: Resolve the bottle shell, cardboard support and card position from the lab dimensions in centimetres.
Usage: Run make model bottle-whistle or build the illustrated lab to render the opening image.
Outputs: Provide the shared studio scene and report cradle clearance and the unmasked length of the mouth.
Failure: Raise an error if the bottle cannot fit its cradle, or the card overlaps the near blowing edge.
Used by: Standalone proofing and opening artwork. The geometric comparison does not establish which clear notes a physical bottle can produce.
"""

from math import cos, sin, tau

import bpy
from geometry import check_length, mesh_extent, mesh_object, smooth_cylinder
from studio import box, dimensions, light, material


def assemble() -> None:
    """Check cradle clearance and compare the open and masked mouth positions."""
    d = dimensions()
    radius, height, neck, wall = (d[key] for key in ("bottle_radius", "height", "neck_radius", "wall"))
    width, length, sleeve_z = d["sleeve"]
    board, clearance, overlap = d["board"], d["sleeve_clearance"], d["overlap"]
    card_w, card_l, card_t = d["card"]
    opening = radius + clearance
    if opening + board >= min(width, length) / 2 or not 0 < overlap < neck - wall:
        raise ValueError("The cradle must contain the bottle and the card must clear the blowing edge")
    if card_w <= 2 * neck:
        raise ValueError("The card must reach across the far neck edge")

    bottle = material("Bottle green", (0.25, 0.60, 0.45), (24, 24, 24), 0.005, 0.32)
    cardboard = material("Kraft cradle", (0.69, 0.43, 0.21), (16, 16, 17), 0.02)
    card = material("Stiff coral card", (0.84, 0.34, 0.20), (14, 14, 14), 0.007)
    ink = material("Position line", (0.15, 0.14, 0.12), (26, 26, 26), 0.003)
    table = material("Table blue", (0.07, 0.21, 0.32), (9, 9, 11), 0.008)

    # The folded cross-section leaves the bottle open at the mouth and closes it at the base.
    profile = [
        (0.01, 0),
        (radius - 0.25, 0),
        (radius, 0.35),
        (radius, height - 5),
        (neck, height - 2),
        (neck, height),
        (neck - wall, height),
        (neck - wall, height - 2),
        (radius - wall, height - 5),
        (radius - wall, wall + 0.2),
        (0.01, wall),
    ]
    sides = 64
    vertices = [(r * cos(tau * i / sides), r * sin(tau * i / sides), z) for r, z in profile for i in range(sides)]
    faces: list[tuple[int, ...]] = [
        (j * sides + i, j * sides + (i + 1) % sides, (j + 1) * sides + (i + 1) % sides, (j + 1) * sides + i)
        for j in range(len(profile) - 1)
        for i in range(sides)
    ]
    faces.extend((tuple(reversed(range(sides))), tuple(range(len(vertices) - sides, len(vertices)))))
    shell = mesh_object("Bottle", vertices, faces, bottle)
    for face in shell.data.polygons:
        face.use_smooth = len(face.vertices) == 4

    roof = box("Cradle top", (0, 0, sleeve_z - board / 2), (width, length, board), cardboard, 0)
    cutter = smooth_cylinder("Cradle opening", (0, 0, sleeve_z), opening, 3 * board, cardboard, sides=sides)
    bpy.context.view_layer.update()
    check_length("Cradle clearance", mesh_extent(cutter, 0)[1] - mesh_extent(shell, 0)[1], clearance)
    cut = roof.modifiers.new("Bottle cut-out", "BOOLEAN")
    cut.object = cutter
    bpy.context.view_layer.objects.active = roof
    bpy.ops.object.modifier_apply(modifier=cut.name)
    bpy.data.objects.remove(cutter, do_unlink=True)
    for side in (-1, 1):
        box(
            "Cradle side",
            (side * (width - board) / 2, 0, (sleeve_z - board) / 2),
            (board, length, sleeve_z - board),
            cardboard,
            0,
        )
        box(
            "Cradle end",
            (0, side * (length - board) / 2, (sleeve_z - board) / 2),
            (width - 2 * board, board, sleeve_z - board),
            cardboard,
            0,
        )

    mask_edge = neck - wall - overlap
    mask = box("Mask card", (0, mask_edge + card_l / 2, height + card_t / 2), (card_w, card_l, card_t), card, 0)
    box("Overlap line", (0, mask_edge + overlap, height + card_t + 0.005), (card_w, 0.04, 0.01), ink, 0)
    check_length("Card contacts lip", mesh_extent(mask, 2)[0], mesh_extent(shell, 2)[1])
    check_length("Clear mouth in B", mesh_extent(mask, 1)[0] + neck - wall, 2 * (neck - wall) - overlap)
    print(
        f"Cradle clearance {clearance:g} cm; clear mouth A {2 * (neck - wall):g} cm, B {2 * (neck - wall) - overlap:g} cm"
    )
    box("Table", (0, 0, -0.5), (145, 85, 1), table, 0)
    light((-20, -14, 32), (0, 0, 9), 8200, 17)
    light((14, 17, 26), (0, 0, 9), 4300, 17)
