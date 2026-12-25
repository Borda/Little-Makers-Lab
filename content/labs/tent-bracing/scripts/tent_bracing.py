"""Model a folded tabletop tent and measure its alternative guy positions.

Purpose: Show the slot joint between roof and floor, the knotted tip and the difference between side and end anchors.
Scope: Read all lengths in centimetres. The opening shows the tent at rest with a loose line and band. Hidden cords measure both anchor positions at the onset of tension and the flat length of the band.
Usage: Run make model tent-bracing or make render tent-bracing from the repository root.
Outputs: Build the tent and its two alternative anchor locations. Report roof fit, slot joint, anchor reach, and pull alignment.
Failure: Invalid roof dimensions or unavailable anchoring space fail the model before publishing it.
Used by: The local model workflow for the tent bracing project.
"""

from math import isclose, sqrt

import bpy
from garden import picnic_table
from mathutils import Vector
from studio import box, dimensions, material

# The loop through both holes, the knot, the tape on the mark and 1 cm of slack for the older challenge.
LOOP_AND_TAPE = 10


def _cord(name: str, points: list[Vector], width: float, color):
    """Draw a solid round cord following its measured centreline."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = width / 2
    curve.bevel_resolution = 4
    line = curve.splines.new("POLY")
    line.points.add(len(points) - 1)
    for point, position in zip(line.points, points):
        point.co = (*position, 1)
    obj = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(obj)
    curve.materials.append(color)
    return obj


def _curve(start: Vector, first: Vector, second: Vector, end: Vector) -> list[Vector]:
    """Sample a cubic curve for a slack string or band."""
    points = []
    for index in range(33):
        t = index / 32
        u = 1 - t
        points.append(start * u**3 + first * 3 * u * u * t + second * 3 * u * t * t + end * t**3)
    return points


def _panel(name: str, corners: list, color):
    """Draw one flat card panel from its four corners."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(corners, [], [(0, 1, 2, 3)])
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    mesh.materials.append(color)
    return obj


def _slot_joint(d: dict, card, dark) -> None:
    """Lay the floor card on the base, with both tabs folded outwards below it, and check that they lock."""
    half, length = d["foot_spacing"] / 2, d["sheet_length"]
    margin = (d["floor_width"] - d["foot_spacing"]) / 2
    if not (
        isclose(2 * (d["side_length"] + d["tab_depth"]), d["sheet_width"])
        and d["tab_width"] < d["slit_length"] < length
        and d["tab_depth"] < margin
        and d["floor_width"] / 2 < d["anchor_radius"]
    ):
        raise ValueError("The tabs need to pass the slits, stay below the floor and leave the marks free")
    thick = d["card_thickness"]
    for side in (-1, 1):
        center = (side * (half + d["tab_depth"] / 2), length / 2, thick / 2)
        box("Folded tab", center, (d["tab_depth"], d["tab_width"], thick), card, 0.005)
        slit = (side * half, length / 2, 2 * thick + 0.004)
        box("Slit", slit, (0.12, d["slit_length"], 0.006), dark, 0.001)
    box("Tent floor", (0, length / 2, 1.5 * thick), (d["floor_width"], length, thick), card, 0.01)
    print(
        f"Slot joint verified: {d['tab_width']:g} cm tabs in {d['slit_length']:g} cm slits, floor lies loose on the base"
    )


def _tip(d: dict, height: float, tape, dark) -> Vector:
    """Tape and punch the front tip and return the place of the knot on the ridge."""
    inset, slope = d["hole_inset"], Vector((0.6, 0, -0.8))
    ridge = Vector((0, 0, height))
    for side in (-1, 1):
        down, out = Vector((side * slope.x, 0, slope.z)), Vector((side * 0.8, 0, 0.6)) * 0.07
        near, far = ridge + out, ridge + down * 2 * inset + out
        deep = Vector((0, 2 * inset, 0))
        _panel("Tip tape", [near, far, far + deep, near + deep], tape)
        bpy.ops.mesh.primitive_cylinder_add(
            radius=0.27, depth=0.02, location=ridge + down * inset + deep / 2 + out * 1.15
        )
        bpy.context.object.rotation_euler.y = side * 0.9273
        bpy.context.object.name = "Punched hole"
        bpy.context.object.data.materials.append(dark)
    return ridge + Vector((0, inset, 0.12))


def _roof(d: dict, card):
    """Fold one sheet at its centre and leave the tent ends open."""
    half_span = d["foot_spacing"] / 2
    height, low = sqrt(d["side_length"] ** 2 - half_span**2), 2 * d["card_thickness"]
    profile = ((-half_span, low), (0, height + low), (half_span, low))
    vertices = [(x, y, z) for x, z in profile for y in (0, d["sheet_length"])]
    mesh = bpy.data.meshes.new("Folded card profile")
    mesh.from_pydata(vertices, [], [(0, 2, 3, 1), (2, 4, 5, 3)])
    mesh.update()
    cover = bpy.data.objects.new("Orange paper tent", mesh)
    bpy.context.collection.objects.link(cover)
    mesh.materials.append(card)
    thickness = cover.modifiers.new("Card thickness", "SOLIDIFY")
    thickness.thickness = d["card_thickness"]
    thickness.offset = 1
    return cover


def _check_trial(d: dict, cover, base, cords: list, elastic, knot: Vector) -> None:
    """Check equal roof panels, anchor reach and both pull directions on the meshes."""
    bpy.context.view_layer.update()
    vertices = [cover.matrix_world @ vertex.co for vertex in cover.data.vertices]
    left, top, right = vertices[0], vertices[2], vertices[4]
    foot_span = (right - left).length
    ridge = top
    if not all(
        isclose(actual, expected, abs_tol=0.00001)
        for actual, expected in (
            (foot_span, d["foot_spacing"]),
            ((top - left).length, d["side_length"]),
            ((right - top).length, d["side_length"]),
            ((vertices[3] - vertices[2]).length, d["sheet_length"]),
            (left.z, base.location.z + base.dimensions.z / 2 + 2 * d["card_thickness"]),
            (right.z, left.z),
            (ridge.y, 0),
        )
    ):
        raise ValueError("Tent fold or contact does not match the card dimensions")
    elastic_start, elastic_end = [elastic.matrix_world @ p.co.xyz for p in elastic.data.splines[0].points]
    pull = elastic_end - elastic_start
    if not (isclose(pull.length, d["elastic_length"], abs_tol=0.00001) and (knot - elastic_start).length < 0.01):
        raise ValueError("The knot on the ridge is the start of the prescribed elastic length")
    end_view = []
    for cord, expected_direction in zip(cords, (-1, 0)):
        start, anchor = [cord.matrix_world @ p.co.xyz for p in cord.data.splines[0].points]
        run = anchor - start
        planar = Vector((run.x, run.y, 0))
        spare = d["line_length"] - run.length - LOOP_AND_TAPE
        if not (
            (knot - start).length < 0.01
            and isclose(anchor.xy.length, d["anchor_radius"], abs_tol=0.00001)
            and max(abs(anchor.x), abs(anchor.y)) < d["base_size"] / 2
            and spare > 0
            and (anchor.x < left.x or anchor.y < left.y)
            and isclose(planar.normalized().dot(pull.normalized()), expected_direction, abs_tol=0.1)
        ):
            raise ValueError("The guy needs to reach the marked anchor at the chosen direction")
        end_view.append(run.length)
    print(
        f"Tent fit verified: {foot_span:g} cm span, {ridge.z:g} cm ridge, side/end guys {end_view[0]:.2f}/{end_view[1]:.2f} cm"
    )


def assemble() -> None:
    """Measure both hidden guy positions and show the tent before an anchor is chosen."""
    d = dimensions()
    fiber = material("Orange card", (0.84, 0.25, 0.036), (25, 20, 19), 0.021)
    base_color = material("Heavy paperboard", (0.55, 0.32, 0.16), (12, 18, 19), 0.038)
    twine = material("Teal cotton yarn", (0.009, 0.1, 0.14), (15, 17, 13), 0.018)
    rubber = material("Red elastic", (0.48, 0.018, 0.01), (20, 20, 21), 0.01)
    tape = material("Ivory masking tape", (0.90, 0.68, 0.30), (13, 22, 17), 0.009)
    pencil = material("Anchor pencil mark", (0.10, 0.075, 0.061), (13, 22, 17), 0.009)
    size = d["base_size"]
    base = box("Cardboard base", (0, 0, -0.2), (size, size, 0.4), base_color, 0.13)
    cover = _roof(d, fiber)
    _slot_joint(d, fiber, pencil)
    ridge = _tip(d, cover.data.vertices[2].co.z, tape, pencil)
    radius = d["anchor_radius"]
    anchors = (Vector((-radius, 0, 0.02)), Vector((0, -radius, 0.02)))
    cords = [_cord(f"Guy {name}", [ridge, point], 0.15, twine) for name, point in zip(("B", "C"), anchors)]
    for name, x, y in (("B", -radius, 0), ("C", 0, -radius), ("D", radius, 0)):
        bpy.ops.mesh.primitive_cylinder_add(radius=0.35, depth=0.03, location=(x, y, 0.015))
        bpy.context.object.name = f"Mark {name}"
        bpy.context.object.data.materials.append(pencil)
        font = bpy.data.curves.new(f"Letter {name}", "FONT")
        font.body = name
        font.size = 2.6
        font.extrude = 0.01
        font.align_x = "CENTER"
        font.materials.append(pencil)
        letter = bpy.data.objects.new(f"Letter {name}", font)
        letter.location = (x + (1.6 if name == "C" else 0), y - (0.8 if name == "C" else 2.7), 0.02)
        bpy.context.collection.objects.link(letter)
    toward_d = (Vector((radius, 0, ridge.z)) - ridge).normalized()
    tip = ridge + toward_d * d["elastic_length"]
    elastic = _cord("Elastic length reference", [ridge, tip], 0.095, rubber)
    for part in (*cords, elastic):
        part.hide_set(True)
        part.hide_render = True
    _cord("Loose guy", _curve(ridge, Vector((-7, 0, 8.6)), Vector((-6, -5, 0.1)), Vector((-11, -8, 0.1))), 0.2, twine)
    # The slack band rests on the roof side that faces D. The line holds it at the right hole.
    top = ridge + Vector((0.72, 0, -0.8))
    low = top + Vector((3.9, 1.6, -5.2))
    for offset in (-0.9, 0.9):
        side = Vector((0, offset, 0))
        _cord("Resting band", _curve(top, top.lerp(low, 0.35) + side, top.lerp(low, 0.8) + side, low), 0.13, rubber)
    over = [
        Vector((-0.6, 1, 7.38)),
        Vector((-0.4, 1, 7.85)),
        Vector((0, 1, 8.18)),
        Vector((0.4, 1, 7.85)),
        Vector((0.72, 1, 7.4)),
    ]
    _cord("Knotted loop", [*over, Vector((0.35, 1, 7.2)), Vector((-0.35, 1, 7.2)), over[0]], 0.2, twine)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.24, location=ridge + Vector((0, 0, 0.06)))
    bpy.context.object.name = "Knot on the ridge"
    bpy.context.object.data.materials.append(twine)
    _check_trial(d, cover, base, cords, elastic, ridge)
    picnic_table(-0.4, 18, cool=True)
