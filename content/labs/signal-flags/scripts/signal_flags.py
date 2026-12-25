"""Build two tabletop pencil flags and measure their four permitted pose pairs.

Purpose: Check the wrapped flag, its tape stops and the clearance where each flag can point forward or out.
Scope: Dimensions come from the lab's YAML. A paper strip goes round each pencil and closes on itself.
    Tape wound above and below keeps it in place. The patterns keep the two flags distinct.
Usage: Run make model signal-flags from the repository root before making the standalone card.
Outputs: Save a Blender scene of two paper flags and report bounds over every permitted combination.
Failure: Raise ValueError for flags that do not have enough exposed handle or collide in any pose.
Used by: The shared workshop studio in tools/studio.py for standalone and publication illustrations.
"""

from itertools import product
from math import cos, pi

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


def _sleeve(name, pivot, centre, size, colour):
    """Wrap a hexagonal layer round the pencil.

    Size holds its radius and its length along the pencil.
    """
    radius, along = size
    bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=radius, depth=along, location=(pivot, centre, radius))
    sleeve = bpy.context.object
    sleeve.name = name
    sleeve.rotation_euler.x = pi / 2
    sleeve.data.materials.append(colour)
    return sleeve


def _check_wrap(assembly, side, reach):
    """Require a snug sleeve, paper leaving the pencil and tape that touches the paper at both ends."""
    pencil, sleeve, flag, upper, lower, _ = assembly

    def span(part, axis):
        values = [(part.matrix_world @ v.co)[axis] for v in part.data.vertices]
        return min(values), max(values)

    if not 0 < span(sleeve, 0)[1] - span(pencil, 0)[1] < 0.1 or span(flag, 0)[0] > span(sleeve, 0)[1]:
        raise ValueError("The paper must go closely round the pencil and run on into the flag")
    if abs(span(flag, 0)[1] - span(pencil, 0)[1] - reach) > 0.05 or abs(reach - side) > 0.3:
        raise ValueError("The closed strip must leave a flag about as wide as it is high")
    if abs(span(upper, 1)[0] - span(flag, 1)[1]) > 0.01 or abs(span(lower, 1)[1] - span(flag, 1)[0]) > 0.01:
        raise ValueError("Each tape ring must touch the edge of the paper")
    if span(upper, 1)[1] > span(pencil, 1)[1]:
        raise ValueError("The upper tape must stay on the pencil")


def assemble() -> None:
    """Check all four pairs, then show the orange flag out and the blue flag forward."""
    d = dimensions()
    side, length, width = d["flag_side"], d["pencil_length"], d["pencil_width"]
    gap, tape_width = d["top_gap"], d["tape_width"]
    left, right = d["pole_centres"]
    # Half the strip goes round half the hexagonal pencil, whose side equals its radius.
    reach = d["strip_length"] / 2 - 1.5 * width
    handle = length - gap - side - tape_width
    if handle < side or right <= left or reach <= width:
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
        flag_y = length - 5 - gap - side / 2
        edge = pivot + (width / 2 + 0.04) * cos(pi / 6) - 0.01
        flag_x = edge + reach / 2
        sleeve = _sleeve("Paper round the pencil", pivot, flag_y, (width / 2 + 0.04, side), colour)
        flag = box("Closed paper flag", (flag_x, flag_y, width / 2 + 0.04), (reach, side, 0.06), colour, 0.025)
        rings = [
            _sleeve("Tape ring", pivot, flag_y + way * (side + tape_width) / 2, (width / 2 + 0.07, tape_width), tape)
            for way in (1, -1)
        ]
        if pivot == left:
            mark = box(
                "Crayon stripe", (flag_x + 0.1, flag_y, width / 2 + 0.075), (reach - 0.8, 0.9, 0.012), ink, 0.006
            )
        else:
            bpy.ops.mesh.primitive_cylinder_add(
                vertices=48, radius=0.93, depth=0.014, location=(flag_x, flag_y, width / 2 + 0.077)
            )
            mark = bpy.context.object
            mark.name = "White dot"
            mark.data.materials.append(white)
        assemblies.append((pencil, sleeve, flag, *rings, mark))

    bpy.context.view_layer.update()
    for assembly in assemblies:
        _check_wrap(assembly, side, reach)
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

    picnic_table(0, 10)
    print(
        f"Two flags {reach:.2f} × {side:g} cm beside the pencil; {handle:.1f} cm bare handle; "
        f"minimum {min(clearances):.2f} cm across four pose pairs"
    )
