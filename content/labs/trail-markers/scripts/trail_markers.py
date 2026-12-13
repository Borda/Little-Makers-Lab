"""Build the corner model and the route used to compare trail marker gaps.

Purpose: Arrange the paper, opaque obstacle and proposed marker positions in the same tabletop geometry.
Scope: Centimetres come from the lab YAML. The marker is depicted at one station. Other dots preserve the
    two alternative target positions for the physical experiment.
Usage: Run make model trail-markers at the repository root to verify fit before making the lab.
Outputs: Populate the Blender scene and report cumulative walking distances, the obstacle gap and eye height.
Failure: Raise ValueError if the box covers the route, leaves the sheet or fails to rise above the eye.
Used by: The shared workshop studio in tools/studio.py for standalone and publication illustrations.
"""

from math import isclose

import bpy
from studio import box, dimensions, light, material


def _dot(name, x, y, radius, finish):
    """Mark a station with a thin coloured disk at the top surface of the sheet."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=radius, depth=0.01, location=(x, y, 0.045))
    dot = bpy.context.object
    dot.name = name
    dot.data.materials.append(finish)


def assemble() -> None:
    """Check the route geometry against the box mesh and distinguish all three trial positions."""
    d = dimensions()
    left, right, near, far = d["board_limits"]
    width, length, height = d["box_size"]
    gap = d["box_corner_gap"]
    start, targets = d["start_before_turn"], d["after_turn"]
    marker, eye = d["marker_width"], d["eye_height"]
    half_marker = marker / 2
    if not near < -start < 0 < far or not 0 < marker <= eye < height or min(width, length) < 10:
        raise ValueError("The start and cube must sit on the sheet and below the box top")
    if len(targets) != 3 or len(set(targets)) != 3 or min(targets) <= 0 or max(targets) + half_marker >= right:
        raise ValueError("Place three different cube centres on the second leg")
    if not 0 < half_marker < gap or gap + width >= right or -gap - length <= near:
        raise ValueError("Keep the box footprint inside the paper with both route legs clear")

    paper = material("Ivory paper", (0.90, 0.81, 0.63), (18, 19, 20), 0.011)
    clay = material("Kraft cardboard", (0.55, 0.28, 0.12), (11, 12, 17), 0.026)
    tape = material("Pale packing tape", (0.82, 0.63, 0.33), (17, 18, 21), 0.015)
    blue = material("Blue route ink", (0.035, 0.23, 0.40), (19, 18, 20), 0.009)
    amber = material("Yellow marker cube", (0.93, 0.65, 0.11), (18, 16, 20), 0.013)
    desk = material("Cool green surface", (0.22, 0.42, 0.40), (21, 4, 12), 0.014)
    paper_top = 0.035
    box(
        "Paper terrain",
        ((left + right) / 2, (near + far) / 2, paper_top / 2),
        (right - left, far - near, paper_top),
        paper,
        0.019,
    )
    centre = (gap + width / 2, -gap - length / 2, height / 2 + paper_top)
    obstacle = box("Cardboard shelter", centre, (width, length, height), clay, 0.09)
    box(
        "Packing tape across the top",
        (*centre[:2], height + paper_top + 0.013),
        (width - 0.05, 2.2, 0.026),
        tape,
        0.015,
    )
    box("Packing tape over the edge", (gap + width + 0.01, centre[1], height - 1.15), (0.026, 2.2, 2.2), tape, 0.013)
    box("First leg", (0, -start / 2, paper_top + 0.004), (0.14, start + 0.14, 0.008), blue, 0)
    box("Second leg", (max(targets) / 2, 0, paper_top + 0.004), (max(targets) + 0.14, 0.14, 0.008), blue, 0)
    _dot("Start", 0, -start, 0.38, blue)
    for position in targets:
        _dot("Candidate marker position", position, 0, 0.30, blue)
    token = box("Moveable marker", (targets[1], 0, marker / 2 + paper_top), (marker, marker, marker), amber, 0.12)
    bpy.context.view_layer.update()
    world = [obstacle.matrix_world @ vertex.co for vertex in obstacle.data.vertices]
    first_leg_gap = min(vertex.x for vertex in world)
    second_leg_gap = -max(vertex.y for vertex in world)
    if not all(isclose(measured, gap, abs_tol=0.00001) for measured in (first_leg_gap, second_leg_gap)):
        raise ValueError("The box must clear each leg by the same measured gap")
    if not isclose(
        min((token.matrix_world @ vertex.co).z for vertex in token.data.vertices), paper_top, abs_tol=0.00001
    ):
        raise ValueError("The marker cube must rest on the paper")

    box("Table", (0, 0, -0.55), (85, 74, 1.1), desk, 0)
    light((-12, -16, 26), (3, -2, 0), 4700, 19)
    light((17, 15, 20), (3, -2, 0), 2400, 16)
    gaps = ", ".join(f"{start + position:g}" for position in targets)
    print(
        f"Path gaps {gaps} cm; box clearances {first_leg_gap:.2f} and {second_leg_gap:.2f} cm; eye {eye:g} cm; marker {marker:g} cm"
    )
