"""Model a square card frame with folded hinges and two diagonal tape ties.

Purpose: Check the card folds, the span of each tie and the grip available at its ends.
Scope: Use centimetres from the lab's prepared geometry. The creases and tape folds are ideal sharp corners.
    A geometric comparison of corner distances tests which tie would tighten during a sideways shift.
    It cannot predict how far real card will move, how tightly a child holds it or whether the tape will stick.
Usage: Run make model triangle-brace or make render triangle-brace at the repository root.
Outputs: Populate the Blender scene with the crossed frame and report the measurements for all three stages.
Failure: Raise ValueError on an invalid fit before the studio saves the scene.
Used by: The shared Blender studio for this lab's preview and illustrated opening.
"""

from math import hypot, isclose, sqrt

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _check(label, measured, expected):
    """Allow for single-precision mesh coordinates in centimetres."""
    if not isclose(measured, expected, abs_tol=0.00001):
        raise ValueError(f"{label}: measured {measured:g} cm, expected {expected:g} cm")


def _corners(part):
    """Read a finished box in scene coordinates after applying its transforms."""
    part = part.evaluated_get(bpy.context.evaluated_depsgraph_get())
    return [part.matrix_world @ Vector(vertex) for vertex in part.bound_box]


def _tie(d, ends, layer, tape):
    """Clip the diagonal strip to the square rim and fold its tails down both outer faces."""
    width, thickness = d["tape_width"], d["tape_thickness"]
    span = (ends[1] - ends[0]).length
    tail = (d["tape_length"] - span) / 2
    if not width <= tail <= d["height"]:
        raise ValueError("Allow at least one tape width at each end without reaching below the table")

    # A strip at 45 degrees reaches this far along each edge from the corner.
    edge = width / sqrt(2)
    top = []
    for corner in ends:
        x, y, z = corner
        sx, sy = (1 if x > 0 else -1), (1 if y > 0 else -1)
        high = z + layer * thickness
        section = [(x - sx * edge, y, high), (x, y, high), (x, y - sy * edge, high)]
        top.extend(section if sx != sy else reversed(section))
        for axis, sign in enumerate((sx, sy)):
            centre = [x - sx * edge / 2, y - sy * edge / 2, high - tail / 2]
            centre[axis] = corner[axis] + sign * thickness / 2
            size = [edge, edge, tail]
            size[axis] = thickness
            tab = _corners(box("Tape folded outside", centre, size, tape, 0))
            _check("Wall contact", min(sign * v[axis] for v in tab), abs(corner[axis]))
            _check("Rim contact", max(v.z for v in tab), high)
            _check("Tape tail", high - min(v.z for v in tab), tail)

    mesh = bpy.data.meshes.new("Diagonal")
    mesh.from_pydata(top, [], [tuple(range(6))])
    mesh.update()
    tie = bpy.data.objects.new("Crossing tape", mesh)
    bpy.context.collection.objects.link(tie)
    mesh.materials.append(tape)
    solid = tie.modifiers.new("Tape thickness", "SOLIDIFY")
    solid.thickness = thickness
    solid.offset = 1
    finished = tie.evaluated_get(bpy.context.evaluated_depsgraph_get())
    vertices = [v.co for v in finished.data.vertices]
    _check("Tie underside", min(v.z for v in vertices), d["height"] + layer * thickness)
    for end in ends:
        _check("Corner alignment", min((v.xy - end.xy).length for v in vertices), 0)
    _check("Tie span", max((a.xy - b.xy).length for a in vertices for b in vertices), span)
    print(f"{layer + 1} tie(s): span {span:.3f} cm, grip {tail:.3f} cm per end")


def assemble() -> None:
    """Check the open frame, then add a single diagonal and its mirror in trial order."""
    d = dimensions()
    side, height, card = d["length"] / 4, d["height"], d["card_thickness"]
    radius, thickness = side / 2, d["tape_thickness"]
    if d["folds"] != [side, 2 * side, 3 * side] or not 0 < card < radius:
        raise ValueError("The folds must divide the strip into four equal walls")
    board = material("Teal cereal box", (0.008, 0.29, 0.32), (19, 19, 14), 0.005)
    tape = material("Yellow masking tape", (1.0, 0.58, 0.02), (23, 23, 23), 0.004)
    corners = []
    for sign in (-1, 1):
        offset = sign * (radius - card / 2)
        wall = box("Front or back", (0, offset, height / 2), (side, card, height), board, 0.008)
        end = box("Side", (offset, 0, height / 2), (card, side - 2 * card, height), board, 0.008)
        outer = sorted((v for v in _corners(wall) if v.z > 0 and sign * v.y > radius - card / 2), key=lambda v: v.x)
        left, right = outer
        _check("Side length", (left - right).length, side)
        _check("Side meets fold", max(v.y for v in _corners(end)), radius - card)
        _check("Rim height", left.z, height)
        corners.extend(outer)
    front_left, front_right, back_left, back_right = corners
    _check("Square depth", (front_left - back_left).length, side)
    # The short tape wraps the rear left joint below the diagonal tabs.
    half = height / 2
    seam = d["tape_width"] / 2
    box("Seam back", (-radius + half / 2, radius + thickness / 2, seam), (half, thickness, d["tape_width"]), tape, 0)
    box("Seam left", (-radius - thickness / 2, radius - half / 2, seam), (thickness, half, d["tape_width"]), tape, 0)

    # Keep both side walls at full length during a hypothetical 1 cm shift.
    depth = sqrt(side**2 - 1)
    diagonal = (back_right - front_left).length
    shorter, longer = hypot(side - 1, depth), hypot(side + 1, depth)
    if not shorter < diagonal < longer:
        raise ValueError("Opposite diagonals must change length in opposite directions")
    print(f"Open frame: side {side:g} cm, diagonals at 1 cm shift {shorter:.3f} cm and {longer:.3f} cm")
    _tie(d, (front_left, back_right), 0, tape)
    _tie(d, (front_right, back_left), 1, tape)

    surface = material("Pale maple", (0.76, 0.65, 0.51), (0.5, 14, 14), 0.007)
    box("Table", (0, 0, -1), (80, 80, 2), surface, 0)
    for position, power in [((-8, -6, 14), 2400), ((9, 4, 9), 950)]:
        light(position, Vector((0, 0, 1.5)), power, 10)
