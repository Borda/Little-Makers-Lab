"""Build the two card strips and check where the wrist can draw.

Purpose: Give the family a scale view of the split pin, the fixed upper arm and the rotating forearm.
Scope: Dimensions in centimetres come from the lab's prepared geometry. Measure the holes cut through
    the three layers and check three static positions on landscape A4. The split pin has an ideal round
    stem with folded tabs. Ignore the slight curl in the paper over the tape and the flex of the card.
Usage: Run make model elbow-joint or make render elbow-joint from the project root.
Outputs: Populate the Blender scene for the diagonal position and print the measurements for all three.
Failure: Raise ValueError for missing holes, a poor fit or a trace outside the sheet before export.
Used by: The shared studio for the illustrated lab and chapter openings.
"""

from math import cos, isclose, pi, radians, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _check(label, measured, expected):
    """Allow for single-precision coordinates after cutting and rotating card."""
    if not isclose(measured, expected, abs_tol=0.00001):
        raise ValueError(f"{label}: measured {measured:g} cm, expected {expected:g} cm")


def _punch(part, x, radius):
    """Cut through the unrotated layer so the hole follows the strip when it turns."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=radius, depth=1, location=(x, 0, part.location.z))
    cutter = bpy.context.object
    cut = part.modifiers.new("Pencil hole", "BOOLEAN")
    cut.operation = "DIFFERENCE"
    cut.object = cutter
    bpy.context.view_layer.objects.active = part
    bpy.ops.object.modifier_apply(modifier=cut.name)
    bpy.data.objects.remove(cutter, do_unlink=True)


def _vertices(part):
    """Return all mesh vertices after placement in the scene."""
    bpy.context.view_layer.update()
    return [part.matrix_world @ v.co for v in part.data.vertices]


def _hole(points, near, radius, bottom, top):
    """Locate both rims of a through hole and measure its centre in the paper plane."""
    rim = [p for p in points if (p.xy - near).length < 2 * radius]
    if len(rim) < 128:
        raise ValueError("Both circular rims must survive the cut")
    centre = sum((p.xy for p in rim), Vector((0, 0))) / len(rim)
    _check("Hole position", (centre - near).length, 0)
    _check("Lower face", min(p.z for p in rim), bottom)
    _check("Upper face", max(p.z for p in rim), top)
    for p in rim:
        _check("Hole radius", (p.xy - centre).length, radius)
    return centre


def _fastener(d, stack):
    """Fit the shank through the layers and check that tape covers both open tabs."""
    stem, hole, head = d["pin_radius"], d["hole_radius"], d["head_radius"]
    length = d["pin_length"] - stack
    if not 0 < stem < hole < head < d["inset"] or not head < length < d["tape_length"] / 2:
        raise ValueError("Allow a turning gap, a head wider than the hole and tape beyond both tabs")
    brass = material("Brass", (0.95, 0.48, 0.045), (9, 9, 9), 0.002, 0.24)
    brass.node_tree.nodes.get("Principled BSDF").inputs["Metallic"].default_value = 0.68
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=stem, depth=stack, location=(0, 0, stack / 2))
    shaft = bpy.context.object
    shaft.data.materials.append(brass)
    points = _vertices(shaft)
    _check("Shank reaches underside", min(p.z for p in points), 0)
    _check("Shank reaches top", max(p.z for p in points), stack)
    _check("Shank clearance", hole - max(p.xy.length for p in points), hole - stem)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=head, location=(0, 0, stack + 0.09))
    cap = bpy.context.object
    cap.scale.z = 0.09 / head
    cap.data.materials.append(brass)
    bpy.ops.object.shade_smooth()
    _check("Head contact", min(p.z for p in _vertices(cap)), stack)
    tape = material("Masking tape", (1, 0.7, 0.05), (20, 20, 20), 0.003)
    cover = box("Tape under sheet", (0, 0, -0.035), (d["tape_length"], 1.5, 0.01), tape, 0)
    for side in (-1, 1):
        tab = box("Bent tab", (side * length / 2, 0, -0.015), (length, 2 * stem, 0.03), brass, 0)
        reach = max(side * p.x for p in _vertices(tab))
        if reach >= max(side * p.x for p in _vertices(cover)):
            raise ValueError("A pin end extends beyond its protective tape")
        _check("Pin length", reach + stack, d["pin_length"])
    print(
        f"Pin: stack {stack:g} cm, radial gap {hole - stem:g} cm, tape beyond tabs {d['tape_length'] / 2 - length:g} cm"
    )


def _pencil(z, ink):
    """Rest a short sharpened pencil beside the assembly for scale."""
    paint = material("Red lacquer", (0.78, 0.033, 0.012), (1, 5, 5), 0.002, 0.36)
    wood = material("Cedar", (0.85, 0.53, 0.26), (16, 16, 0.6), 0.006)
    for start, end, r1, r2, finish, sides in [
        (-1.5, -1.15, 0, 0.08, ink, 32),
        (-1.15, 0, 0.08, 0.38, wood, 32),
        (0, 8.6, 0.38, 0.38, paint, 6),
        (8.6, 8.8, 0.38, 0.38, ink, 6),
        (8.8, 9.3, 0.38, 0.38, paint, 6),
    ]:
        bpy.ops.mesh.primitive_cone_add(
            vertices=sides,
            radius1=r1,
            radius2=r2,
            depth=end - start,
            location=((start + end) / 2, -4.4, z + 0.38),
            rotation=(0, pi / 2, 0),
        )
        bpy.context.object.data.materials.append(finish)


def assemble() -> None:
    """Check all three bends around one pin and retain the diagonal pose for the camera."""
    d = dimensions()
    length, width, inset = d["length"], d["width"], d["inset"]
    offset, reach = length / 2 - inset, length - 2 * inset
    sheet, card, radius = d["sheet_thickness"], d["card_thickness"], d["hole_radius"]
    if d["angles_deg"] != [0, 45, 90] or not 0 < radius < inset == width / 2 < length / 2:
        raise ValueError("Centre the holes in the end squares and use the three directions on the card")
    paper = material("Ivory paper", (0.87, 0.87, 0.81), (32, 32, 32), 0.003)
    teal = material("Teal card", (0.012, 0.31, 0.33), (17, 17, 17), 0.009)
    ochre = material("Orange card", (0.96, 0.33, 0.035), (20, 20, 20), 0.009)
    ink = material("Graphite", (0.014, 0.02, 0.038), (22, 22, 22), 0.001)
    desk = material("Blue desk", (0.035, 0.13, 0.26), (2, 17, 10), 0.009)
    box("Table", (0, 0, -0.54), (64, 64, 1), desk, 0)
    page = box("Landscape A4", (0, 0, sheet / 2), (*d["sheet"], sheet), paper, 0)
    arm = box("Upper arm", (-offset, 0, sheet + card / 2), (length, width, card), teal, 0)
    forearm = box("Forearm", (offset, 0, sheet + 1.5 * card), (length, width, card), ochre, 0)
    for layer in (page, arm, forearm):
        _punch(layer, 0, radius)
    _punch(forearm, reach, radius)
    edges = _vertices(page)
    pivot = _hole(edges, Vector((0, 0)), radius, 0, sheet)
    upper = _vertices(arm)
    _hole(upper, pivot, radius, sheet, sheet + card)
    _check("Upper arm inset", max(p.x for p in upper), inset)
    _check("Upper arm length", max(p.x for p in upper) - min(p.x for p in upper), length)
    _fastener(d, sheet + 2 * card)
    right, diagonal, up = d["angles_deg"]
    for angle in (right, up, diagonal):
        turn = radians(angle)
        direction = Vector((cos(turn), sin(turn)))
        forearm.rotation_euler.z = turn
        forearm.location.xy = offset * direction
        points = _vertices(forearm)
        elbow = _hole(points, pivot, radius, sheet + card, sheet + 2 * card)
        wrist = _hole(points, reach * direction, radius, sheet + card, sheet + 2 * card)
        distance = (wrist - elbow).length
        _check("Elbow to wrist", distance, reach)
        _check("Wrist inset", max(p.xy.dot(direction) for p in points) - distance, inset)
        for axis in (0, 1):
            if max(abs(p[axis]) for p in points + upper) > max(p[axis] for p in edges):
                raise ValueError("Keep both strips on the sheet")
        print(f"B at {angle} degrees: wrist ({wrist.x:.3f}, {wrist.y:.3f}) cm, reach {distance:.3f} cm")
    for strip, letter in ((arm, "A"), (forearm, "B")):
        bpy.ops.object.text_add(location=strip.location + Vector((0, 0, card / 2 + 0.001)))
        label = bpy.context.object
        label.rotation_euler.z = strip.rotation_euler.z
        label.data.body = letter
        label.data.size = 2.2
        label.data.align_x = label.data.align_y = "CENTER"
        label.data.materials.append(ink)
    _pencil(sheet, ink)
    light((-8, -8, 16), Vector((0, 0, 0)), 3300, 9)
    light((10, 4, 10), Vector((0, 0, 0)), 1350, 10)
