"""Assemble three paper lap joints and measure their bonded areas.

Purpose: Give the glued-joints card a tabletop model of the three glued specimens.
Scope: Read centimetre measurements from out/geometry.json and place the paper strips, glue layers and grip marks.
Usage: Run make model glued-joints from the repository root or use the illustrated lab build to request renders.
Outputs: Provide the shared studio with a scene and report the overlap, contact area and grip spacing for each pair.
Failure: Raise an error when the measured paper and glue surfaces or the grip marks do not fit their intended positions.
Used by: The glued-joints lab opening and the geometry verification workflow. The scene represents the dry layout only.
"""

from math import isclose

from mathutils import Vector
from studio import box, dimensions, light, material


def _bounds(obj):
    """Measure each axis of a rectangular mesh in world coordinates."""
    return [(min(axis), max(axis)) for axis in zip(*(obj.matrix_world @ Vector(v) for v in obj.bound_box))]


def assemble() -> None:
    """Place strips on the table and check all three overlap configurations."""
    d = dimensions()
    length, width, thickness = d["strip_length"], d["strip_width"], d["paper_thickness"]
    glue = d["glue_thickness"]
    lower = material("Ivory paper", (0.87, 0.76, 0.52), (20, 20, 20), 0.001)
    upper = material("White paper", (0.93, 0.91, 0.80), (20, 20, 20), 0.001)
    adhesive = material("Dry school glue", (0.51, 0.63, 0.47), (15, 15, 15), 0.001)
    graphite = material("Pencil marks", (0.08, 0.12, 0.15), (10, 10, 10), 0.001)
    for row, overlap in enumerate(d["overlaps"], start=-1):
        y = row * d["row_pitch"]
        shift = (length - overlap) / 2
        left = box("Lower strip", (-shift, y, thickness / 2), (length, width, thickness), lower, 0)
        right_z = thickness + glue
        right = box("Upper strip", (shift, y, right_z + thickness / 2), (length, width, thickness), upper, 0)
        bond = box("Lap glue", (0, y, thickness + glue / 2), (overlap, width, glue), adhesive, 0)
        grip = overlap / 2 + d["grip_offset"]
        marks = [
            box("Grip mark", (x, y, top + 0.001), (0.04, width * 0.92, 0.002), graphite, 0)
            for x, top in [(-grip, thickness), (grip, right_z + thickness)]
        ]
        lx, ly, lz = _bounds(left)
        rx, ry, rz = _bounds(right)
        bx, by, bz = _bounds(bond)
        measured = min(lx[1], rx[1]) - max(lx[0], rx[0])
        checks = (
            (measured, overlap),
            (bx[0], rx[0]),
            (bx[1], lx[1]),
            (by[0], ly[0]),
            (by[1], ry[1]),
            (by[1] - by[0], width),
            (bz[0], lz[1]),
            (bz[1], rz[0]),
        )
        mark_x = [sum(_bounds(mark)[0]) / 2 for mark in marks]
        if not (
            all(isclose(actual, target, abs_tol=0.00001) for actual, target in checks)
            and lx[0] < mark_x[0] < bx[0] < bx[1] < mark_x[1] < rx[1]
            and isclose(mark_x[1] - mark_x[0] - measured, 2 * d["grip_offset"], abs_tol=0.00001)
        ):
            raise ValueError(f"{overlap:g} cm lap or pull marks do not fit the strip meshes")
        print(
            f"Lap verified: {measured:g} cm × {width:g} cm = {measured * width:g} cm², grip span {mark_x[1] - mark_x[0]:g} cm"
        )
    surface = material("Blue tabletop", (0.08, 0.27, 0.36), (11, 11, 11), 0.015)
    box("Table", (0, 0, -0.5), (100, 100, 1), surface, 0)
    light((-16, -8, 24), (0, 0, 0), 6200, 16)
    light((10, 16, 20), (0, 0, 0), 2500, 12)
