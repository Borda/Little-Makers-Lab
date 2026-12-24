"""Assemble a chain of four paper strips and measure its three bonded areas.

Purpose: Give the glued-joints card a tabletop model of the glued paper chain.
Scope: Read centimetre measurements from out/geometry.json and place the paper strips and glue layers.
Usage: Run make model glued-joints from the repository root or use the illustrated lab build to request renders.
Outputs: Provide the shared studio with a scene and report the overlap and contact area of each joint and the chain length.
Failure: Raise an error when the measured paper and glue surfaces do not fit their intended positions.
Used by: The glued-joints lab opening and the geometry verification workflow. The scene represents the layout only.
"""

from math import isclose, radians

from geometry import box_bounds
from mathutils import Matrix
from studio import box, dimensions, light, material


def assemble() -> None:
    """Place the chain on the table and check all three overlaps."""
    d = dimensions()
    length, width, thickness = d["strip_length"], d["strip_width"], d["paper_thickness"]
    glue, overlaps = d["glue_thickness"], d["overlaps"]
    white = material("White paper", (0.93, 0.92, 0.88), (20, 20, 20), 0.001)
    orange = material("Orange paper", (0.93, 0.45, 0.12), (20, 20, 20), 0.001)
    adhesive = material("School glue", (0.51, 0.63, 0.47), (15, 15, 15), 0.001)
    total = (len(overlaps) + 1) * length - sum(overlaps)
    start, strips, bonds = -total / 2, [], []
    for index, overlap in enumerate([*overlaps, 0]):
        bottom = index * (thickness + glue)
        center = (start + length / 2, 0, bottom + thickness / 2)
        strips.append(box("Paper strip", center, (length, width, thickness), orange if index % 2 else white, 0))
        if overlap:
            place = (start + length - overlap / 2, 0, bottom + thickness + glue / 2)
            bonds.append(box("Joint glue", place, (overlap, width, glue), adhesive, 0))
        start += length - overlap
    for lower, upper, bond, overlap in zip(strips, strips[1:], bonds, overlaps, strict=False):
        (lx, _, lz), (ux, uy, uz), (bx, by, bz) = box_bounds(lower), box_bounds(upper), box_bounds(bond)
        checks = ((lx[1] - ux[0], overlap), (bx[0], ux[0]), (bx[1], lx[1]), (by[1] - by[0], uy[1] - uy[0]))
        contacts = ((bz[0], lz[1]), (bz[1], uz[0]))
        if not all(isclose(actual, target, abs_tol=0.00001) for actual, target in checks + contacts):
            raise ValueError(f"{overlap:g} cm joint does not fit the strip meshes")
        print(f"Joint verified: {overlap:g} cm × {width:g} cm = {overlap * width:g} cm²")
    measured = box_bounds(strips[-1])[0][1] - box_bounds(strips[0])[0][0]
    if not isclose(measured, total, abs_tol=0.00001):
        raise ValueError(f"Chain measures {measured:g} cm instead of {total:g} cm")
    print(f"Chain length {measured:g} cm")
    turn = Matrix.Rotation(radians(d["display_angle"]), 4, "Z")
    for part in strips + bonds:
        part.matrix_world = turn @ part.matrix_world
    surface = material("Blue tabletop", (0.08, 0.27, 0.36), (11, 11, 11), 0.015)
    box("Table", (0, 0, -0.5), (100, 100, 1), surface, 0)
    light((-16, -8, 24), (0, 0, 0), 6200, 16)
    light((10, 16, 20), (0, 0, 0), 2500, 12)
