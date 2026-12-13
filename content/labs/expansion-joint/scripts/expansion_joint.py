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
    road = material("Slate cardstock", (0.18, 0.23, 0.26), (24, 24, 24), 0.008)
    cloth = material("Teal book covers", (0.035, 0.34, 0.33), (17, 17, 17), 0.018)
    cream = material("Book pages and painted dashes", (0.87, 0.82, 0.64), (12, 12, 22), 0.006)
    gaps = d["gaps"]
    for gap in gaps:
        strips, grips, details = [], [], []
        for side in (-1, 1):
            seam = side * gap / 2
            book_center = seam + side * (length - overlap + book_length / 2)
            strips.append(
                box("Card road", (seam + side * length / 2, 0, thickness / 2), (length, width, thickness), road, 0)
            )
            grips.append(
                box("Bottom cover", (book_center, 0, thickness + 0.08), (book_length, book_width, 0.16), cloth, 0.025)
            )
            details.append(
                box(
                    "Top cover",
                    (book_center, 0, thickness + book_height - 0.08),
                    (book_length, book_width, 0.16),
                    cloth,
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
            for offset in (1, 3.5, 6, 8.5):
                details.append(
                    box("Centre dash", (seam + side * offset, 0, thickness + 0.003), (0.9, 0.10, 0.006), cream, 0)
                )
        _check_fit(gap, strips, grips, overlap)
        if gap != max(gaps):
            for part in strips + grips + details:
                bpy.data.objects.remove(part, do_unlink=True)

    ruler = material("Maple ruler", (0.67, 0.38, 0.13), (2, 19, 20), 0.015)
    box("Ruler", (8, -6.3, 0.11), (20, 1.8, 0.22), ruler, 0.07)
    for mark in range(-1, 18):
        box("Ruler mark", (mark, -5.72, 0.222), (0.032, 0.46 if mark % 5 == 0 else 0.30, 0.004), road, 0)
    surface = material("Pale clay table", (0.72, 0.56, 0.41), (4, 4, 4), 0.01)
    box("Table", (0, 0, -1), (160, 140, 2), surface, 0.2)
    light((-20, -14, 33), (0, 0, 0), 14500, 25)
    light((17, 10, 29), (0, 0, 0), 6200, 21)
