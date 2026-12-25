"""Build the string compass and measure the three circles it can trace.

Purpose: Check the compass geometry and show the pegged board, the looped string and the largest circle it draws.
Scope: Dimensions are in centimetres. Model a straight length of taut cord between the axis of the fixed
    peg and the upright drawing pencil. The paths represent ideal traces with a loop that turns freely.
    After the checks the pencil lies on the sheet, because nobody holds it in the opening view.
Usage: Run make model string-compass or make render string-compass from the repository root.
Outputs: Add the two-layer board, a sheet, the peg, the 8 cm trace, the resting pencil, the longest cord setting
    and lights to the studio scene. The shared studio script saves and frames this assembly.
Failure: Raise an error if the peg, loop, cord, pencil or circle does not fit the intended placement.
Used by: The local Blender workflow for the standalone string compass guide and its cover.
"""

from math import atan, atan2, isclose, pi, sqrt

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _segment(name, start, end, lower, upper, finish, sides=32):
    """Add a straight round or faceted part between two cross-section centres."""
    start, end = Vector(start), Vector(end)
    axis = end - start
    bpy.ops.mesh.primitive_cone_add(
        vertices=sides, radius1=lower, radius2=upper, depth=axis.length, location=(start + end) / 2
    )
    obj = bpy.context.object
    obj.name = name
    obj.rotation_euler = axis.to_track_quat("Z", "Y").to_euler()
    obj.data.materials.append(finish)
    bpy.context.view_layer.update()
    return obj


def _check_fit(cord, trace, pivot, attachment, length, radius, paper, line_width, top):
    """Measure the finished cord ends and circle bounds against the paper."""
    vertices = [(v.co, cord.matrix_world @ v.co) for v in cord.data.vertices]
    start, end = (
        sum((world for local, world in vertices if isclose(local.z, z, abs_tol=0.0001)), Vector()) / 32
        for z in (-length / 2, length / 2)
    )
    measured = (end - start).length
    if not isclose(measured, length, abs_tol=0.0001):
        raise ValueError(f"Taut cord measures {measured:g} cm, expected {length:g} cm")
    if (start - pivot).length > 0.0001 or (end - attachment).length > 0.0001:
        raise ValueError("Cord has left the pivot or drawing pencil")
    xs, ys, zs = zip(*(trace.matrix_world @ v.co for v in trace.data.vertices))
    diameter = max(xs) - min(xs) - 2 * line_width
    if not isclose(diameter, 2 * radius, abs_tol=0.0001) or not isclose(
        max(ys) - min(ys) - 2 * line_width, diameter, abs_tol=0.0001
    ):
        raise ValueError("The trace must stay at the drawing tip's distance from the pivot")
    if max(map(abs, xs)) >= paper[0] / 2 or max(map(abs, ys)) >= paper[1] / 2 or min(zs) > top:
        raise ValueError("The trace must touch the sheet and fit inside its edges")
    print(f"Cord {measured:.2f} cm, tip radius {radius:.2f} cm, trace diameter {diameter:.2f} cm")


def _check_peg(d):
    """Check that the loop turns on the peg and clears its tape and the first mark."""
    play = d["loop_radius"] - d["cord_radius"] - d["peg_radius"]
    if play < 0.1:
        raise ValueError(f"The loop leaves only {play:g} cm around the peg")
    if d["peg_height"] < d["attachment_height"] + 0.3:
        raise ValueError("The loop could slip over the top of the peg")
    # The loop hangs off the peg, so its far side and the tape lie towards the pencil.
    offset = play
    tape_end = offset + d["loop_radius"] + d["loop_tape"][0]
    if tape_end + 0.5 > d["lengths"][0]:
        raise ValueError(f"The loop tape ends at {tape_end:g} cm, too close to the first mark")
    print(
        f"Loop play {play:.2f} cm, loop tape ends {tape_end:.2f} cm from the peg, first mark at {d['lengths'][0]:g} cm"
    )
    print(f"Peg {d['board'][2] + d['peg_height']:.1f} cm long, {d['board'][2]:g} cm of it inside the board")
    return offset, tape_end


def _add_board(d, top):
    """Stack two corrugated layers with taped edges, the sheet and the peg through their middle."""
    width, depth, thick = d["board"]
    card = material("Corrugated cardboard", (0.62, 0.42, 0.22), (20, 24, 8), 0.02)
    tape = material("Masking tape", (0.88, 0.73, 0.35), (24, 22, 12), 0.008)
    layer = thick / 2
    for i in range(2):
        box(f"Cardboard layer {i + 1}", (0, 0, layer * (i + 0.5)), (width, depth, layer - 0.02), card, 0.02)
    # Tape folds over every edge and covers one centimetre of both faces.
    for side in (-1, 1):
        box("Edge tape", (side * (width / 2 - 0.47), 0, thick / 2), (1, depth + 0.06, thick + 0.012), tape, 0.02)
        box("Edge tape", (0, side * (depth / 2 - 0.47), thick / 2), (width + 0.06, 1, thick + 0.012), tape, 0.02)
    sheet = d["paper"]
    finish = material("Ivory paper", (0.89, 0.85, 0.72), (24, 21, 21), 0.004)
    box("A4 paper", (0, 0, top - sheet[2] / 2), sheet, finish, 0)
    wood = material("Skewer wood", (0.72, 0.52, 0.30), (12, 10, 3), 0.012)
    _segment("Peg", (0, 0, 0.01), (0, 0, top + d["peg_height"]), d["peg_radius"], d["peg_radius"], wood)


def assemble() -> None:
    """Check all settings and leave the resting pencil and the longest circle in view."""
    d = dimensions()
    paper = d["paper"]
    if d["board"][0] < paper[0] or d["board"][1] < paper[1]:
        raise ValueError("The sheet must lie fully on the board")
    # The sheet rests on the tape, a hair above the bare board.
    top = d["board"][2] + 0.006 + paper[2]
    offset, tape_end = _check_peg(d)
    _add_board(d, top)
    box("Table", (0, 0, -0.75), (120, 110, 1.5), material("Blue tabletop", (0.075, 0.19, 0.32), (3, 5, 6), 0.009), 0.1)
    cotton = material("Brown cotton", (0.33, 0.115, 0.045), (35, 29, 22), 0.017)
    graphite = material("Graphite", (0.065, 0.061, 0.073), (24, 25, 16), 0.002)
    jade = material("Jade pencil", (0.009, 0.38, 0.30), (11, 12, 3), 0.009)
    wood = material("Sharpened cedar", (0.69, 0.43, 0.24), (12, 10, 3), 0.017)
    tape = material("Masking tape", (0.88, 0.73, 0.35), (24, 22, 12), 0.008)

    cord_radius = d["cord_radius"]
    pencil_radius = d["pencil_radius"]
    tip_height = d["tip_height"]
    tip_flat = 0.012
    tip_body = 0.23
    reach = d["attachment_height"]
    # The taut cord ends at the near side of the pencil cone, slightly inside the tape wrap.
    contact_radius = tip_flat + (pencil_radius - tip_flat) * reach / tip_height
    pivot = Vector((0, 0, top + cord_radius))
    attachment_z = top + reach
    direction = Vector((0.959, -0.283, 0)).normalized()
    for length in d["lengths"]:
        projected = sqrt(length**2 - (attachment_z - pivot.z) ** 2)
        attachment = direction * projected + Vector((0, 0, attachment_z))
        cord = _segment("Taut cord", pivot, attachment, cord_radius, cord_radius, cotton)
        radius = projected + contact_radius
        bpy.ops.mesh.primitive_torus_add(
            major_radius=radius,
            minor_radius=d["trace_radius"],
            major_segments=128,
            minor_segments=8,
            location=(0, 0, top),
        )
        trace = bpy.context.object
        trace.name = f"Graphite trace, {length:g} cm cord"
        trace.data.materials.append(graphite)
        bpy.context.view_layer.update()
        _check_fit(cord, trace, pivot, attachment, length, radius, paper, d["trace_radius"], top)
        # The smaller circles would give away the answer, so the opening keeps the largest one alone.
        bpy.data.objects.remove(cord, do_unlink=True)
        if length != d["lengths"][-1]:
            bpy.data.objects.remove(trace, do_unlink=True)

    # The drawing pencil rests beside its circle with the point on the trace.
    across = Vector((-direction.y, direction.x, 0))
    axis_height = top + pencil_radius
    mark = direction * (d["lengths"][-1] + contact_radius)
    tip = mark - across * reach + Vector((0, 0, axis_height))
    lead_edge = tip_flat + (pencil_radius - tip_flat) * tip_body / tip_height
    _segment("Graphite point", tip, tip + across * tip_body, tip_flat, lead_edge, graphite)
    _segment("Cedar cone", tip + across * tip_body, tip + across * tip_height, lead_edge, pencil_radius, wood)
    _segment(
        "Drawing pencil",
        tip + across * tip_height,
        tip + across * d["drawing_pencil_height"],
        pencil_radius,
        pencil_radius,
        jade,
        6,
    )
    tape_top = reach + 0.17
    tape_radius = tip_flat + (pencil_radius - tip_flat) * tape_top / tip_height
    _segment(
        "Tape cuff",
        tip + across * (reach - 0.10),
        tip + across * tape_top,
        contact_radius + cord_radius * 0.6,
        tape_radius + 0.025,
        tape,
    )
    attachment = direction * d["lengths"][-1] + Vector((0, 0, axis_height))
    ring = d["loop_radius"]
    low = top + cord_radius
    bpy.ops.mesh.primitive_torus_add(
        major_radius=ring,
        minor_radius=cord_radius,
        major_segments=64,
        minor_segments=10,
        location=direction * offset + Vector((0, 0, low)),
    )
    loop = bpy.context.object
    loop.name = "Cord loop"
    loop.data.materials.append(cotton)
    start = direction * (offset + ring) + Vector((0, 0, low))
    _segment("Taut cord", start, attachment, cord_radius, cord_radius, cotton)
    flag = box("Loop tape", (0, 0, 0), (d["loop_tape"][0], d["loop_tape"][1], 2.4 * cord_radius), tape, 0.02)
    middle = (offset + ring + tape_end) / 2
    slope = (attachment.z - low) / (d["lengths"][-1] - offset - ring)
    flag.location = direction * middle + Vector((0, 0, low + slope * (middle - offset - ring)))
    flag.rotation_euler = (0, -atan(slope), atan2(direction.y, direction.x))
    # The end folded back under the tape and the loop itself use up part of the string.
    used = d["lengths"][-1] + 2 * pi * ring + d["loop_tape"][0]
    tail = d["cord_length"] - used
    if tail < 1:
        raise ValueError(f"Only {tail:.1f} cm of string is left past the last mark")
    print(f"String: {used:.1f} cm used up to the last mark, {tail:.1f} cm left over")
    leave = attachment + direction * 2 * contact_radius
    tail_end = leave + (direction - across * 0.6).normalized() * (tail - 2 * contact_radius)
    tail_end.z = low
    _segment("Cord tail", leave, tail_end, cord_radius, cord_radius, cotton)

    for position, power, size in [((-20, -14, 35), 17500, 25), ((21, 17, 26), 8400, 23)]:
        light(position, (0, 0, 0), power, size)
