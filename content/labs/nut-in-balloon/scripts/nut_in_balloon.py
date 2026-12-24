"""Build the folded cardboard nut on its paper track.

Purpose: Let maintainers check that one strip closes round half a toilet roll core and that each landing covers one side length.
Scope: Resolve the six panels, the overlap, the core and the A4 track in centimetres. No balloon or metal part is modelled.
Usage: Run make model nut-in-balloon to check geometry or build the illustrated lab to render the opening.
Outputs: Provide the shared studio with the nut at the start line and print the fit, the overlap and the number of landings.
Failure: Raise an error if the core does not fit, the strip is too short or long, or the finish falls outside the paper.
Used by: Standalone proofing and opening artwork. Sound and handling need physical evidence.
"""

from itertools import pairwise
from math import ceil, cos, dist, pi, sin, sqrt

import bpy
from geometry import check_length, mesh_extent, mesh_object
from studio import box, dimensions, light, material

PAPER_TOP = 0.02


def tube(name: str, outer: list, inner: list, ends: tuple, finish: bpy.types.Material) -> bpy.types.Object:
    """Extrude the wall between two closed outlines of equal length along the axis of the nut."""
    count = len(outer)
    vertices = [(x, y, z) for y in ends for outline in (outer, inner) for x, z in outline]
    faces: list[tuple] = []
    for i in range(count):
        j = (i + 1) % count
        near, far = 0, 2 * count
        faces += [
            (near + i, near + j, far + j, far + i),
            (near + count + j, near + count + i, far + count + i, far + count + j),
            (near + j, near + i, near + count + i, near + count + j),
            (far + i, far + j, far + count + j, far + count + i),
        ]
    return mesh_object(name, vertices, faces, finish)


def ring(center: tuple, radius: float, count: int, turn: float = 0) -> list[tuple]:
    """List the corners of a regular outline round the axis."""
    return [
        (center[0] + radius * cos(turn + 2 * pi * i / count), center[1] + radius * sin(turn + 2 * pi * i / count))
        for i in range(count)
    ]


def check_fit(d: dict) -> int:
    """Check the strip, core and track, then return the landings needed to cover the finish line."""
    side, start, run = d["side"], d["start"], d["run"]
    room = side * sqrt(3) - 2 * d["card"]
    overlap = d["strip"][0] - 6 * side
    if not 0 <= room - d["core"]["diameter"] <= 0.3:
        raise ValueError("The core must fill the six-sided tube without bulging it")
    if not 1 <= overlap <= side:
        raise ValueError("The narrow end must lie on one side of the nut")
    landings = ceil(run / side)
    if start < side or start + landings * side > d["paper"][0]:
        raise ValueError("The nut must rest on the paper at the start and at the finish")
    print(f"Core gap {room - d['core']['diameter']:.2f} cm; overlap {overlap:g} cm; {landings} landings to {run:g} cm")
    return landings


def assemble() -> None:
    """Place the taped nut with its front edge on the start line."""
    d = dimensions()
    check_fit(d)
    side, card, core = d["side"], d["card"], d["core"]
    length, width = d["paper"]
    kraft = material("Ochre cardboard", (0.77, 0.49, 0.23), (20, 20, 21), 0.014)
    pulp = material("Pale cardboard core", (0.66, 0.52, 0.38), (20, 20, 21), 0.01)
    paper = material("Warm white paper", (0.92, 0.89, 0.77), (25, 25, 25), 0.004)
    ink = material("Blue ink", (0.13, 0.28, 0.52), (40, 40, 40), 0.006)
    tape = material("Yellow tape", (0.95, 0.68, 0.12), (30, 30, 30), 0.004)
    table = material("Teal table", (0.2, 0.42, 0.44), (11, 11, 11), 0.008)

    start = d["start"] - length / 2
    center = (start - side / 2, PAPER_TOP + side * sqrt(3) / 2)
    ends = (-d["strip"][1] / 2, d["strip"][1] / 2)
    outer = ring(center, side, 6)
    for near, far in pairwise([*outer, outer[0]]):
        check_length("Side of the nut", dist(near, far), side)
    nut = tube("Cardboard nut", outer, ring(center, side - card * 2 / sqrt(3), 6), ends, kraft)
    radius = core["diameter"] / 2
    tube("Half core", ring(center, radius, 96), ring(center, radius - core["wall"], 96), ends, pulp)
    top = center[1] + side * sqrt(3) / 2
    flap = d["strip"][0] - 6 * side
    box("Overlap", (center[0] - side / 2 + flap / 2, 0, top + card / 2), (flap, d["strip"][1], card), kraft, 0)
    box("Tape", (center[0] - side / 2 + flap, 0, top + card + 0.01), (1.2, 2.4, 0.02), tape, 0)

    sheet = box("Paper track", (0, 0, PAPER_TOP / 2), (length, width, PAPER_TOP), paper, 0)
    check_length("Nut rests on the paper", mesh_extent(nut, 2)[0], mesh_extent(sheet, 2)[1])
    for x in (start, start + d["run"]):
        box("Track line", (x, 0, PAPER_TOP + 0.004), (0.12, width * 0.98, 0.008), ink, 0)
    for x in (-length / 2, length / 2):
        for y in (-width / 2 + 1, width / 2 - 1):
            box("Corner tape", (x, y, PAPER_TOP + 0.01), (2.2, 1.4, 0.02), tape, 0)
    box("Table", (0, 0, -0.5), (140, 90, 1), table, 0)
    light((-20, -14, 30), (0, 0, 0), 6200, 13)
    light((17, 11, 22), (0, 0, 0), 3400, 14)
