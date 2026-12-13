"""Model a paper bag and the reading face of a ruler.

Purpose: Check the fixed mouth opening and the gaps for a noncontact puff.
Scope: Dimensions are centimetres. The open pose illustrates where the bag is read.
Usage: Run make model paper-bag from the project root.
Outputs: Log the bag fit, test gaps and ruler range and leave the tabletop assembly in the scene.
Failure: Raise an error if the mouth, test range or measuring scale does not fit.
Used by: The shared Blender studio for the opening and cover images.
"""

from itertools import pairwise
from math import isclose

import bpy
from studio import box, dimensions, light, material


def _paper(name, vertices, faces, kraft):
    """Build the thin folded surfaces with a visible cut edge."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    paper = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(paper)
    mesh.materials.append(kraft)
    paper.modifiers.new("Paper thickness", "SOLIDIFY").thickness = 0.016
    return paper


def assemble() -> None:
    """Check the bag aperture, measurement fit and clear approach to the tabletop model."""
    d = dimensions()
    half = d["width"] / 2
    length, mouth, body = d["length"], d["mouth_height"], d["body_height"]
    front, back = -length / 2, length / 2
    base = 0.04
    kraft = material("Brown kraft", (0.58, 0.32, 0.13), (11, 17, 18), 0.018)
    fold = material("Inner kraft folds", (0.43, 0.20, 0.073), (11, 18, 19), 0.014)
    # The inward crease gives each gusset its own faces and leaves the front open.
    vertices = []
    sections = [
        (front, half, mouth),
        (front + 4, half, mouth + 0.8),
        (back - 3, half - 0.3, body),
        (back, half - 0.5, body - 0.15),
    ]
    for y, x, height in sections:
        vertices.extend(
            [
                (-x, y, base),
                (-x, y, base + height),
                (-x + 0.85, y, base + height / 2),
                (x - 0.85, y, base + height / 2),
                (x, y, base + height),
                (x, y, base),
            ]
        )
    faces = [
        (offset + a, offset + b, offset + b + 6, offset + a + 6)
        for offset in range(0, 18, 6)
        for a, b in ((1, 4), (5, 0))
    ]
    bag = _paper("Kraft bag and folded bottom", vertices, [*faces, (18, 19, 22, 23)], kraft)
    for indices in ((0, 2, 1), (4, 3, 5)):
        for start, end in pairwise(indices):
            _paper(
                "Inward side crease",
                vertices,
                [(offset + start, offset + end, offset + end + 6, offset + start + 6) for offset in range(0, 18, 6)],
                fold,
            )

    jade = material("Sea-green tape", (0.11, 0.49, 0.40), (12, 12, 15), 0.008)
    wood = material("Beech ruler", (0.81, 0.62, 0.32), (18, 18, 1), 0.012)
    ink = material("Ruler lines", (0.08, 0.04, 0.02), (12, 12, 12), 0.004)
    for x in (-5.8, 5.8):
        box("Tape across the lower lip", (x, front, 0.049), (2, 2.8, 0.018), jade, 0.006)
    ruler = box("Upright centimetre ruler", (half + 1.25, back - 2.2, 5), (0.24, 2.7, 10), wood, 0.09)
    for index in range(1, 20):
        mark_width = 1.23 if index % 2 == 0 else 0.58
        box(
            "Ruler graduation",
            (half + 1.119, back - 3.32 + mark_width / 2, index * 0.5),
            (0.025, mark_width, 0.045),
            ink,
            0,
        )
    # The floor ruler and tabletop ticks show the three tested approach positions.
    box("Approach ruler", (-5.8, front - 7.5, 0.14), (2.1, 16, 0.28), wood, 0.07)
    for index in range(16):
        mark_width = 1.25 if index in d["gaps"] else 0.58
        box("Gap graduation", (-5.15 - mark_width / 2, front - index, 0.284), (mark_width, 0.045, 0.01), ink, 0)

    lip = [vertex.co for vertex in bag.data.vertices[:6]]
    measured_mouth = lip[1].z - lip[0].z
    clear_width = lip[3].x - lip[2].x
    free_gaps = [lip[0].y - (front - gap) for gap in d["gaps"]]
    if not (
        isclose(measured_mouth, mouth, abs_tol=0.00001)
        and clear_width > 0
        and all(0 < gap <= 15 for gap in free_gaps)
        and max(vertex.co.z for vertex in bag.data.vertices) < ruler.dimensions.z
    ):
        raise ValueError("Check the open lip, noncontact approach and ruler height.")
    print(
        f"Mouth {measured_mouth:.2f} cm high × {clear_width:.2f} cm clear; gaps {free_gaps} cm; ruler {ruler.dimensions.z:g} cm"
    )
    surface = material("Muted blue worktable", (0.26, 0.42, 0.54), (4, 4, 4), 0.005)
    box("Worktop", (0, 0, -1), (100, 130, 2), surface, 0.12)
    light((-30, -32, 39), (0, -1, 2), 15500, 25)
    light((27, 21, 33), (0, 0, 3), 9500, 22)
