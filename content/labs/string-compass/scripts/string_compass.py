"""Build the string compass and measure the three circles it can trace.

Purpose: Check the compass geometry and show the taped string beside the largest circle it draws.
Scope: Dimensions are in centimetres. Model a straight length of taut cord between the stationary
    eraser and the upright drawing pencil. The paths represent ideal traces with a stationary pivot.
    After the checks both pencils lie on the sheet, because nobody holds them in the opening view.
Usage: Run make model string-compass or make render string-compass from the repository root.
Outputs: Add a sheet, the 8 cm trace, the resting pencils, the longest cord setting and lights to the
    studio scene. The shared studio script saves and frames this assembly.
Failure: Raise an error if the cord, pencil or circle does not fit the intended placement.
Used by: The local Blender workflow for the standalone string compass guide and its cover.
"""

from math import isclose, sqrt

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


def _check_fit(cord, trace, pivot, attachment, length, radius, paper, line_width):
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
    if max(map(abs, xs)) >= paper[0] / 2 or max(map(abs, ys)) >= paper[1] / 2 or min(zs) > paper[2]:
        raise ValueError("The trace must touch the sheet and fit inside its edges")
    print(f"Cord {measured:.2f} cm, tip radius {radius:.2f} cm, trace diameter {diameter:.2f} cm")


def assemble() -> None:
    """Check all settings and leave the resting pencils and the longest circle in view."""
    d = dimensions()
    paper = d["paper"]
    top = paper[2]
    box("A4 paper", (0, 0, top / 2), paper, material("Ivory paper", (0.89, 0.85, 0.72), (24, 21, 21), 0.004), 0)
    box("Table", (0, 0, -0.75), (120, 110, 1.5), material("Blue tabletop", (0.075, 0.19, 0.32), (3, 5, 6), 0.009), 0.1)
    cotton = material("Brown cotton", (0.33, 0.115, 0.045), (35, 29, 22), 0.017)
    graphite = material("Graphite", (0.065, 0.061, 0.073), (24, 25, 16), 0.002)
    jade = material("Jade pencil", (0.009, 0.38, 0.30), (11, 12, 3), 0.009)
    ochre = material("Ochre pencil", (0.95, 0.40, 0.028), (11, 12, 3), 0.008)
    wood = material("Sharpened cedar", (0.69, 0.43, 0.24), (12, 10, 3), 0.017)
    rubber = material("Brick eraser", (0.65, 0.16, 0.12), (14, 14, 10), 0.01)
    foil = material("Ferrule", (0.45, 0.49, 0.52), (9, 9, 26), 0.006, 0.35)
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
        _check_fit(cord, trace, pivot, attachment, length, radius, paper, d["trace_radius"])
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
    _segment("Taut cord", pivot, attachment, cord_radius, cord_radius, cotton)
    # The short free tail lies past the taped mark and does not change the working length.
    tail = d["cord_length"] - d["lengths"][-1]
    leave = attachment + direction * 2 * contact_radius
    tail_end = leave + (direction - across * 0.6).normalized() * (tail - 2 * contact_radius)
    tail_end.z = top + cord_radius
    _segment("Cord tail", leave, tail_end, cord_radius, cord_radius, cotton)

    # The second pencil rests with its eraser beside the centre dot.
    _segment("Centre dot", (0, 0, top), (0, 0, top + 0.012), 0.16, 0.16, graphite)
    away = Vector((-0.62, 0.78, 0)).normalized()
    start = away * 0.9 + Vector((0, 0, axis_height))
    eraser_end = start + away * d["eraser_height"]
    ferrule_end = eraser_end + away * 0.55
    body_end = start + away * d["pivot_pencil_height"]
    _segment("Eraser", start, eraser_end, pencil_radius * 0.94, pencil_radius, rubber)
    _segment("Eraser ferrule", eraser_end, ferrule_end, pencil_radius, pencil_radius, foil)
    _segment("Pivot pencil", ferrule_end, body_end, pencil_radius, pencil_radius, ochre, 6)
    _segment("Pivot pencil cedar", body_end, body_end + away * 0.75, pencil_radius, 0.12, wood)

    for position, power, size in [((-20, -14, 35), 17500, 25), ((21, 17, 26), 8400, 23)]:
        light(position, (0, 0, 0), power, size)
