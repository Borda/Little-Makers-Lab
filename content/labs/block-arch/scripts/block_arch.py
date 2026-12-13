"""Build and check a three-wedge arch on a removable folded form.

Purpose: Show how the wedge blocks, paper form and stop books fit together.
Scope: Model centimetre geometry for the setup and the form's straight withdrawal.
Usage: Run make model block-arch from the repository root.
Outputs: Populate the Blender scene and report contacts and withdrawal clearance.
Failure: Raise an error on a gap, overlap or blocked withdrawal.
Used by: The model and render targets for the block arch card.
"""

from itertools import pairwise
from math import cos, isclose, pi, sin, sqrt

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _mesh(name, points, faces, finish):
    """Add an editable mesh in studio coordinates."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    mesh.materials.append(finish)
    return obj


def assemble() -> None:
    """Check wedge seams, stop positions and the form's open withdrawal path."""
    d = dimensions()
    inner, outer = d["opening"] / 2, d["outer_width"] / 2
    rise = inner * sqrt(3) / 2
    depth, card_depth = d["foam_depth"], d["form_depth"]
    foam = material("Blue firm foam", (0.03, 0.39, 0.67), (26, 26, 26), 0.026)
    key = material("Amber firm foam", (0.95, 0.52, 0.07), (26, 26, 26), 0.026)
    paper = material("Cream card", (0.93, 0.87, 0.72), (15, 15, 10), 0.008)
    cloth = material("Dark teal linen", (0.035, 0.19, 0.21), (20, 20, 20), 0.017)
    page = material("Book pages", (0.84, 0.78, 0.67), (0.7, 0.7, 22), 0.015)
    wedges = []
    for index in range(3):
        start, end = index * pi / 3, (index + 1) * pi / 3
        outline = [(r * cos(a), r * sin(a)) for r, a in [(inner, start), (outer, start), (outer, end), (inner, end)]]
        points = [(x, y, z) for y in (-depth / 2, depth / 2) for x, z in outline]
        faces = [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)]
        wedge = _mesh(f"Foam wedge {index + 1}", points, faces, key if index == 1 else foam)
        wedges.append(wedge)

    form_profile = [(-inner, 0), (-inner / 2, rise), (inner / 2, rise), (inner, 0)]
    form_front, form_back = -(card_depth + depth) / 2, (card_depth - depth) / 2
    form = _mesh(
        "Three folded card faces",
        [(x, y, z) for x, z in form_profile for y in (form_front, form_back)],
        [(0, 1, 3, 2), (2, 3, 5, 4), (4, 5, 7, 6)],
        paper,
    )
    # The pull tab joins the form ahead of the wedge faces, leaving both feet on the table.
    sheet = box(
        "Sliding card base",
        (0, form_front + depth / 2, d["card_thickness"] / 2),
        (d["opening"], depth, d["card_thickness"]),
        paper,
        0.01,
    )
    for side in (-1, 1):
        centre = side * (outer + d["book_width"] / 2)
        for z in (0.10, d["book_height"] - 0.10):
            cover = box("Book cover", (centre, 0, z), (d["book_width"], 10, 0.2), cloth, 0.02)
        box(
            "Book pages",
            (centre + side * 0.07, 0, d["book_height"] / 2),
            (d["book_width"] - 0.14, 9.7, d["book_height"] - 0.4),
            page,
            0.02,
        )
        stop_face = centre - side * cover.dimensions.x / 2
        foot = wedges[0 if side == 1 else 2].data.vertices[1 if side == 1 else 2].co
        if not isclose(stop_face, foot.x, abs_tol=0.00001) or abs(foot.z) > 0.00001:
            raise ValueError("A book does not reach the foot of the arch")

    for lower, upper in pairwise(wedges):
        for left, right in ((2, 1), (3, 0), (6, 5), (7, 4)):
            if (lower.data.vertices[left].co - upper.data.vertices[right].co).length > 0.00001:
                raise ValueError("Wedges do not share the full seam")
    contact = [form.data.vertices[index].co for index in (0, 2, 4, 6)]
    for index, wedge in enumerate(reversed(wedges)):
        for edge, vertex in ((index, 3), (index + 1, 0)):
            part = wedge.data.vertices[vertex].co
            if (Vector((part.x, part.z)) - Vector((contact[edge].x, contact[edge].z))).length > 0.00001:
                raise ValueError("Folded card does not match the wedge underside")

    pull = form_back + depth / 2
    if not (form_front < -depth / 2 < depth / 2 < form_back and sheet.dimensions.x < 2 * outer):
        raise ValueError("The form does not cover the wedges or clear the book faces")
    print(f"Arch fit verified: 3 matched seams of the paper form, 2 block seams, 2 stops, {pull:g} cm withdrawal")
    table = material("Pale blue worktop", (0.57, 0.70, 0.73), (8, 8, 8), 0.008)
    box("Table", (0, 0, -0.5), (145, 145, 1), table, 0.1)
    target = Vector((0, 0, 2))
    light((-16, -12, 24), target, 6200, 17)
    light((14, 9, 18), target, 3600, 19)
