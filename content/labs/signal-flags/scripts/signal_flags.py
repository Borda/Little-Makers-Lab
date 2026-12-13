"""Build two tabletop pencil flags and measure their four permitted pose pairs.

Purpose: Check attachment and clearance where each flag can point forward or out from its own pivot.
Scope: Dimensions come from the lab's YAML. The tape strips and flag patterns show how the physical
    materials are arranged and keep the two flags visually distinct in the illustrated triangle pose.
Usage: Run make model signal-flags from the repository root before making the standalone card.
Outputs: Save a Blender scene of two paper flags and report bounds over every permitted combination.
Failure: Raise ValueError for flags that do not have enough exposed handle or collide in any pose.
Used by: The shared workshop studio in tools/studio.py for standalone and publication illustrations.
"""

from itertools import product
from math import pi

import bpy
from garden import picnic_table
from mathutils import Matrix, Vector
from studio import box, dimensions, material


def _outline(parts, transform):
    """Measure the horizontal interval occupied by all parts in this pose."""
    positions = [transform @ part.matrix_world @ vertex.co for part in parts for vertex in part.data.vertices]
    return min(point.x for point in positions), max(point.x for point in positions)


def _pencil(pivot, width, length, wood):
    """Stand the cylinder on one of its hexagonal sides and point it forward."""
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=6, radius=width / 2, depth=length, location=(pivot, length / 2 - 5, width / 2)
    )
    pencil = bpy.context.object
    pencil.name = "Blunt pencil flag pole"
    pencil.rotation_euler.x = pi / 2
    pencil.data.materials.append(wood)
    return pencil


def assemble() -> None:
    """Check all four pairs, then show the orange flag out and the blue flag forward."""
    d = dimensions()
    side, length, width = d["flag_side"], d["pencil_length"], d["pencil_width"]
    left, right = d["pole_centres"]
    if length - side < side or right <= left or side <= width:
        raise ValueError("Leave a full handle on each pencil and separate the pivots")
    orange = material("Orange craft paper", (0.90, 0.39, 0.08), (17, 18, 19), 0.015)
    blue = material("Dark blue craft paper", (0.045, 0.28, 0.52), (19, 16, 20), 0.010)
    ink = material("Terracotta crayon stripe", (0.44, 0.10, 0.045), (21, 21, 17), 0.010)
    white = material("White paper dot", (0.94, 0.83, 0.62), (19, 19, 22), 0.010)
    wood = material("Pencil cedar", (0.59, 0.29, 0.10), (5, 23, 9), 0.022)
    tape = material("Pale masking tape", (0.74, 0.66, 0.45), (24, 21, 20), 0.014)

    assemblies = []
    for pivot, colour in zip((left, right), (orange, blue)):
        pencil = _pencil(pivot, width, length, wood)
        flag_y = length - 5 - side / 2
        flag_x = pivot + side / 2 - width / 4
        flag = box("Paper flag", (flag_x, flag_y, width + 0.01), (side, side, 0.04), colour, 0.025)
        tab = box("Tape across the pencil", (pivot + 0.32, flag_y - 1.1, width + 0.05), (1.7, 1.3, 0.05), tape, 0.017)
        if pivot == left:
            mark = box(
                "Crayon stripe", (flag_x + 0.15, flag_y - 0.12, width + 0.032), (side - 0.8, 0.9, 0.012), ink, 0.006
            )
        else:
            bpy.ops.mesh.primitive_cylinder_add(
                vertices=48, radius=0.93, depth=0.014, location=(flag_x + 0.2, flag_y, width + 0.035)
            )
            mark = bpy.context.object
            mark.name = "White dot"
            mark.data.materials.append(white)
        assemblies.append((pencil, flag, tab, mark))

    bpy.context.view_layer.update()
    for pencil, flag, tab, _ in assemblies:
        pole_edge = max((pencil.matrix_world @ v.co).x for v in pencil.data.vertices)
        flag_edge = min((flag.matrix_world @ v.co).x for v in flag.data.vertices)
        if not tab.location.x - 0.85 < flag_edge < pole_edge < tab.location.x + 0.85:
            raise ValueError("The tape must straddle the pencil edge and catch the paper")
    # Compare horizontal envelopes in all four arrangements before posing the camera scene.
    turns = [
        Matrix.Translation(Vector((pivot, -5, 0)))
        @ Matrix.Rotation(angle, 4, "Z")
        @ Matrix.Translation(Vector((-pivot, 5, 0)))
        for pivot, angle in ((left, pi / 2), (right, -pi / 2))
    ]
    clearances = []
    for rotate_left, rotate_right in product((False, True), repeat=2):
        _, left_end = _outline(assemblies[0], turns[0] if rotate_left else Matrix.Identity(4))
        right_start, _ = _outline(assemblies[1], turns[1] if rotate_right else Matrix.Identity(4))
        clearances.append(right_start - left_end)
    if min(clearances) <= 0:
        raise ValueError("Separate the pivots so the flags remain distinct in every pose")
    for part in assemblies[0]:
        part.matrix_world = turns[0] @ part.matrix_world

    ref_w, ref_h = d["reference_size"]
    box("Blank score slip", (7, -8, 0.02), (ref_w, ref_h, 0.04), white, 0.028)
    picnic_table(0, 10)
    print(
        f"Two flags {side:g} × {side:g} cm; {length - side:g} cm free handle; minimum {min(clearances):.2f} cm across four pose pairs"
    )
