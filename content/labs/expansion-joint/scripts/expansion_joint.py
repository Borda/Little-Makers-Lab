"""Assemble the tabletop road and measure the space at the expansion joint.

Purpose: Give the illustration and layout a measured example of the road before the push.
Scope: Make two same-sized cardstock sections and their book grips using centimetres from
    the lab dimensions file. Verify contact, overlap and the starting gap for each trial.
Usage: Run make model expansion-joint or make render expansion-joint from the repository root.
Outputs: Add the books, road, ruler and lighting to the shared Blender scene.
Failure: Raise an error on unexpected widths, overlaps, contact or starting gaps before saving the model.
Used by: The lab's local geometry and realistic illustration workflows. The result is a static assembly.
"""

from math import isclose

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _bounds(part):
    """Measure finished mesh bounds in world coordinates."""
    part = part.evaluated_get(bpy.context.evaluated_depsgraph_get())
    corners = [part.matrix_world @ Vector(vertex) for vertex in part.bound_box]
    return [(min(axis), max(axis)) for axis in zip(*corners)]


def _check_fit(gap, strips, grips, expected_overlap):
    """Confirm both book grips seat on their strip ends and the seam starts at the selected gap."""
    left, right = map(_bounds, strips)
    if not isclose(right[0][0] - left[0][1], gap, abs_tol=0.0001):
        raise ValueError(f"Incorrect joint gap for {gap} cm trial")
    for strip, grip in zip((left, right), map(_bounds, grips)):
        overlap = min(grip[0][1], strip[0][1]) - max(grip[0][0], strip[0][0])
        if not isclose(overlap, expected_overlap, abs_tol=0.0001):
            raise ValueError(f"Book overlaps the road by {overlap:g} cm")
        if not isclose(grip[2][0], strip[2][1], abs_tol=0.0001) or not (
            grip[1][0] <= strip[1][0] < strip[1][1] <= grip[1][1]
        ):
            raise ValueError("Book must sit flat on the full width of the grip end")
    print(f"Road fit verified: {gap:g} cm gap, {expected_overlap:g} cm under each book")


def assemble() -> None:
    """Save the widest of the three measured road setups on the studio table."""
    d = dimensions()
    length, width, thickness = d["strip_length"], d["strip_width"], d["strip_thickness"]
    book_length, book_width, book_height = d["book_length"], d["book_width"], d["book_height"]
    overlap = d["end_overlap"]
    road = material("Brown cardstock", (0.60, 0.36, 0.16), (24, 24, 24), 0.008)
    cloth = material("Teal book covers", (0.035, 0.34, 0.33), (17, 17, 17), 0.018)
    blue = material("Blue book covers", (0.07, 0.27, 0.58), (17, 17, 17), 0.018)
    cream = material("Book pages", (0.87, 0.82, 0.64), (12, 12, 22), 0.006)
    pencil = material("Pencil line", (0.05, 0.06, 0.08), (12, 12, 22), 0.002)
    tape = material("Yellow paper tape", (0.95, 0.45, 0.04), (12, 12, 22), 0.004)
    gaps = d["gaps"]
    for gap in gaps:
        strips, grips, details = [], [], []
        for side in (-1, 1):
            seam = side * gap / 2
            cover = cloth if side < 0 else blue
            book_center = seam + side * (length - overlap + book_length / 2)
            strips.append(
                box("Card road", (seam + side * length / 2, 0, thickness / 2), (length, width, thickness), road, 0)
            )
            grips.append(
                box("Bottom cover", (book_center, 0, thickness + 0.08), (book_length, book_width, 0.16), cover, 0.025)
            )
            details.append(
                box(
                    "Top cover",
                    (book_center, 0, thickness + book_height - 0.08),
                    (book_length, book_width, 0.16),
                    cover,
                    0.025,
                )
            )
            details.append(
                box(
                    "Page block",
                    (book_center, 0, thickness + book_height / 2),
                    (book_length - 0.22, book_width - 0.22, book_height - 0.32),
                    cream,
                    0.04,
                )
            )
            for offset in (1.2, 3.8, 6.4, 9):
                details.append(
                    box("Centre dash", (seam + side * offset, 0, thickness + 0.003), (1.4, 0.10, 0.006), pencil, 0)
                )
        _check_fit(gap, strips, grips, overlap)
        if gap != max(gaps):
            for part in strips + grips + details:
                bpy.data.objects.remove(part, do_unlink=True)

    # The ruler lies against the front of the books, and its zero meets the edge of the left book.
    ruler = material("Maple ruler", (0.92, 0.62, 0.16), (2, 19, 20), 0.015)
    zero = -max(gaps) / 2 - (length - overlap)
    ruler_length, ruler_width = d["ruler_length"], d["ruler_width"]
    front = -book_width / 2 - 0.2
    middle = zero - d["ruler_zero"] + ruler_length / 2
    box("Ruler", (middle, front - ruler_width / 2, 0.11), (ruler_length, ruler_width, 0.22), ruler, 0.07)
    for mark in range(21):
        size = 1.3 if mark % 5 == 0 else 0.8
        box("Ruler mark", (zero + mark, front - 0.05 - size / 2, 0.222), (0.05, size, 0.004), pencil, 0)
    for spot in (6, 18.3):
        box("Tape over ruler", (zero + spot, front - ruler_width / 2, 0.24), (1.8, ruler_width + 0.02, 0.03), tape, 0)
        box("Tape on table", (zero + spot, front - ruler_width - 0.45, 0.02), (1.8, 0.9, 0.03), tape, 0)
    surface = material("Blue-grey table", (0.36, 0.50, 0.56), (4, 4, 4), 0.01)
    box("Table", (0, 0, -1), (160, 140, 2), surface, 0.2)
    light((-20, -14, 33), (0, 0, 0), 9500, 25)
    light((17, 10, 29), (0, 0, 0), 4200, 21)
