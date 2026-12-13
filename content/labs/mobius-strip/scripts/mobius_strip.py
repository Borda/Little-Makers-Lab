"""Join three paper ribbons and measure how their sides connect at the seam.

Purpose: Model how zero, one and two half-turns change the path of a pencil along the band.
Scope: Dimensions are in centimetres. A smoothly varying twist approximates a bent paper strip, with a circular
    centreline and an undeformed cross section. End faces are butted with paper tape.
Usage: Run make model mobius-strip or make render mobius-strip from the repository root.
Outputs: Log width, centreline length, seam closure and lap count. Populate the studio with the half-turn loop.
Failure: Raise an error if the ribbon dimensions or its orientation at the join differ from the intended shape.
Used by: The local Blender workflow for the standalone Möbius strip card and its cover.
"""

from itertools import pairwise
from math import cos, isclose, pi, sin, tau

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _ribbon(d, half_turns, finishes):
    """Measure seam alignment and build the single connected surface."""
    segments = 256
    length, width = d["length"], d["width"]
    radius, half_width = length / tau, width / 2
    mark = d["pencil_line_width"] / 2
    offsets = (-half_width, -mark, mark, half_width)
    rows = []
    centres = []
    for i in range(segments + 1):
        turn = i * tau / segments
        angle = pi / 2 + half_turns * turn / 2
        radial = Vector((cos(turn), sin(turn), 0))
        centre = radial * radius + Vector((0, 0, half_width))
        across = radial * cos(angle) + Vector((0, 0, sin(angle)))
        rows.append([centre + across * offset for offset in offsets])
        centres.append(centre)
    measured = sum((right - left).length for left, right in pairwise(centres))
    if not isclose(measured, length, abs_tol=0.005):
        raise ValueError(f"Ribbon centre measures {measured:.3f} cm; expected {length:g} cm")
    if any(not isclose((row[-1] - row[0]).length, width, abs_tol=0.0001) for row in rows):
        raise ValueError("A ribbon cross section has changed width")

    # The seam swaps the across-strip direction after an odd number of half-turns.
    end = rows[-1]
    direct_error = max((a - b).length for a, b in zip(rows[0], end))
    reverse_error = max((a - b).length for a, b in zip(rows[0], reversed(end)))
    error, laps, seam = min((direct_error, 1, offsets), (reverse_error, 2, tuple(reversed(offsets))))
    expected_laps = 2 if half_turns % 2 else 1
    if error > 0.0001 or laps != expected_laps:
        raise ValueError(f"Seam does not close as expected after {half_turns} half-turns")
    print(f"{half_turns} half-turns: {measured:.3f} × {width:.2f} cm, seam error {error:.6f} cm, {laps} laps")

    if half_turns != 1:
        return

    # Join the last three face strips directly to the first row in seam order.
    vertices = [point for row in rows[:-1] for point in row]
    faces = []
    for i in range(segments):
        left = [4 * i + j for j in range(4)]
        right = [4 * (i + 1) + j for j in range(4)] if i + 1 < segments else [offsets.index(x) for x in seam]
        faces.extend((left[j], right[j], right[j + 1], left[j + 1]) for j in range(3))
    mesh = bpy.data.meshes.new("Paper ribbon surface")
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    paper = bpy.data.objects.new("Half-turn paper ribbon", mesh)
    bpy.context.collection.objects.link(paper)
    for finish in finishes:
        mesh.materials.append(finish)
    half_tape_steps = round(d["tape_length"] / length * segments / 2)
    for polygon in mesh.polygons:
        row, across = divmod(polygon.index, 3)
        on_tape = min(row, segments - 1 - row) < half_tape_steps
        polygon.material_index = 1 if across == 1 else 2 if on_tape else 0


def assemble() -> None:
    """Check all three turn settings and show the one-sided sample on a contrasting flat table."""
    d = dimensions()
    paper = material("Apricot paper", (0.9, 0.45, 0.14), (31, 30, 24), 0.003)
    pencil = material("Graphite line", (0.055, 0.048, 0.052), (14, 14, 15), 0.002)
    tape = material("Cream paper tape", (0.84, 0.71, 0.38), (28, 27, 21), 0.003)
    for turns in d["half_turns"]:
        _ribbon(d, turns, (paper, pencil, tape))
    table = material("Blue tabletop", (0.068, 0.21, 0.30), (8, 9, 12), 0.008)
    box("Table", (0, 0, -0.5), (70, 65, 1), table, 0.05)
    light((-12, -9, 24), (0, 0, 1), 8900, 15)
    light((10, 10, 17), (0, 0, 1), 4200, 12)
