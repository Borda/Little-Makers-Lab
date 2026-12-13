"""Build the string compass and measure the three circles it can trace.

Purpose: Check the compass geometry and show the child where to hold each pencil.
Scope: Dimensions are in centimetres. Model a straight length of taut cord between the stationary
    eraser and the upright drawing pencil. The paths represent ideal traces with a stationary pivot.
Usage: Run make model string-compass or make render string-compass from the repository root.
Outputs: Add a sheet, the checked traces, the pencils, the longest cord setting and lights to the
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
    """Check all settings and leave the pencils and the longest taut cord in view."""
    d = dimensions()
    paper = d["paper"]
    top = paper[2]
    box("A4 paper", (0, 0, top / 2), paper, material("Ivory paper", (0.89, 0.85, 0.72), (24, 21, 21), 0.004), 0)
    box("Table", (0, 0, -0.75), (120, 110, 1.5), material("Blue tabletop", (0.075, 0.19, 0.32), (3, 5, 6), 0.009), 0.1)
    cotton = material("Vermilion cotton", (0.7, 0.058, 0.018), (35, 29, 22), 0.017)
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
        if length != d["lengths"][-1]:
            bpy.data.objects.remove(cord, do_unlink=True)

    pencil = direction * radius
    tip = pencil + Vector((0, 0, top))
    lead_edge = tip_flat + (pencil_radius - tip_flat) * tip_body / tip_height
    _segment("Graphite point", tip, tip + Vector((0, 0, tip_body)), tip_flat, lead_edge, graphite)
    _segment(
        "Cedar cone", tip + Vector((0, 0, tip_body)), tip + Vector((0, 0, tip_height)), lead_edge, pencil_radius, wood
    )
    _segment(
        "Drawing pencil",
        tip + Vector((0, 0, tip_height)),
        tip + Vector((0, 0, d["drawing_pencil_height"])),
        pencil_radius,
        pencil_radius,
        jade,
        6,
    )
    tape_top = reach + 0.17
    tape_radius = tip_flat + (pencil_radius - tip_flat) * tape_top / tip_height
    _segment(
        "Tape cuff",
        tip + Vector((0, 0, reach - 0.10)),
        tip + Vector((0, 0, tape_top)),
        contact_radius + cord_radius * 0.6,
        tape_radius + 0.025,
        tape,
    )
    # The short free tail hangs past the taped mark and does not change the working length.
    tail = d["cord_length"] - d["lengths"][-1]
    across = Vector((-direction.y, direction.x, 0))
    bend = attachment - across * 0.55
    tail_height = top + cord_radius
    fall = bend.z - tail_height
    tail_end = bend - across * sqrt((tail - 0.55) ** 2 - fall**2)
    tail_end.z = tail_height
    _segment("Cord tail at tape", attachment, bend, cord_radius, cord_radius, cotton)
    _segment("Cord tail on paper", bend, tail_end, cord_radius, cord_radius, cotton)

    # The turned-over pencil catches the cord under its blunt eraser end.
    eraser_base = top + 2 * cord_radius
    eraser_top = eraser_base + d["eraser_height"]
    ferrule_top = eraser_top + 0.55
    _segment("Eraser", (0, 0, eraser_base), (0, 0, eraser_top), pencil_radius * 0.94, pencil_radius, rubber)
    _segment("Eraser ferrule", (0, 0, eraser_top), (0, 0, ferrule_top), pencil_radius, pencil_radius, foil)
    _segment(
        "Pivot pencil", (0, 0, ferrule_top), (0, 0, d["pivot_pencil_height"]), pencil_radius, pencil_radius, ochre, 6
    )
    _segment(
        "Pivot pencil cedar",
        (0, 0, d["pivot_pencil_height"]),
        (0, 0, d["pivot_pencil_height"] + 0.75),
        pencil_radius,
        0.12,
        wood,
    )

    for position, power, size in [((-20, -14, 35), 17500, 25), ((21, 17, 26), 8400, 23)]:
        light(position, (0, 0, 0), power, size)
