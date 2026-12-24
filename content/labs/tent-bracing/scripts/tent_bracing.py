"""Model a folded tabletop tent and measure its alternative guy positions.

Purpose: Show the ridge attachment and the difference between side and end anchors.
Scope: Read all lengths in centimetres. The opening shows the tent at rest with a loose line and band. Hidden cords measure both anchor positions at the onset of tension and the flat length of the band.
Usage: Run make model tent-bracing or make render tent-bracing from the repository root.
Outputs: Build the tent and its two alternative anchor locations. Report roof fit, anchor reach, and pull alignment.
Failure: Invalid roof dimensions or unavailable anchoring space fail the model before publishing it.
Used by: The local model workflow for the tent bracing project.
"""

from math import isclose, sqrt

import bpy
from garden import picnic_table
from mathutils import Vector
from studio import box, dimensions, material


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


def _roof(d: dict, card):
    """Fold one sheet at its centre and leave the tent ends open."""
    half_span = d["foot_spacing"] / 2
    height = sqrt((d["sheet_width"] / 2) ** 2 - half_span**2)
    profile = ((-half_span, 0), (0, height), (half_span, 0))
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


def _check_trial(d: dict, cover, base, cords: list, elastic) -> None:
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
            ((top - left).length, d["sheet_width"] / 2),
            ((right - top).length, d["sheet_width"] / 2),
            ((vertices[3] - vertices[2]).length, d["sheet_length"]),
            (left.z, base.location.z + base.dimensions.z / 2),
            (right.z, left.z),
            (ridge.y, 0),
        )
    ):
        raise ValueError("Tent fold or contact does not match the card dimensions")
    elastic_start, elastic_end = [elastic.matrix_world @ p.co.xyz for p in elastic.data.splines[0].points]
    pull = elastic_end - elastic_start
    if not (isclose(pull.length, d["elastic_length"], abs_tol=0.00001) and (ridge - elastic_start).length < 0.01):
        raise ValueError("The relaxed ridge is the start of the prescribed elastic length")
    end_view = []
    for cord, expected_direction in zip(cords, (-1, 0)):
        start, anchor = [cord.matrix_world @ p.co.xyz for p in cord.data.splines[0].points]
        run = anchor - start
        planar = Vector((run.x, run.y, 0))
        if not (
            (ridge - start).length < 0.01
            and isclose(planar.length, d["anchor_radius"], abs_tol=0.00001)
            and max(abs(anchor.x), abs(anchor.y)) < d["base_size"] / 2
            and run.length < d["line_length"]
            and (anchor.x < left.x or anchor.y < left.y)
            and isclose(planar.normalized().dot(pull.normalized()), expected_direction, abs_tol=0.00001)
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
    ridge = Vector((0, 0, cover.data.vertices[2].co.z))
    for side in (-1, 1):
        # The strip lies on the outside of the roof and turns under the floor.
        foot = (side * (d["foot_spacing"] / 2 - 0.36 + 0.07), d["sheet_length"] / 2, 0.48 + 0.05)
        strip = box("Foot tape", foot, (1.2, d["sheet_length"] - 1, 0.03), tape, 0.01)
        strip.rotation_euler.y = side * 0.9273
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
    box("Tent floor", (0, d["sheet_length"] / 2, 0.03), (d["foot_spacing"], d["sheet_length"], 0.045), fiber, 0.01)
    tip = ridge + Vector((d["elastic_length"], 0, 0))
    elastic = _cord("Elastic length reference", [ridge, tip], 0.095, rubber)
    for part in (*cords, elastic):
        part.hide_set(True)
        part.hide_render = True
    _cord("Loose guy", _curve(ridge, Vector((-7, 0, 8.6)), Vector((-6, -5, 0.1)), Vector((-11, -8, 0.1))), 0.2, twine)
    # The slack loop rests on the roof side that faces D.
    low = ridge + Vector((3.9, 1.6, -5.2)) + Vector((0.16, 0, 0.12))
    top = ridge + Vector((0.1, 0.45, 0.02))
    for offset in (-0.9, 0.9):
        side = Vector((0, offset, 0))
        _cord("Resting band", _curve(top, top.lerp(low, 0.35) + side, top.lerp(low, 0.8) + side, low), 0.13, rubber)
    for side_x in (-1, 1):
        patch = box("Tip tape", (side_x * 0.55, 0.65, ridge.z - 0.52), (1.5, 1.2, 0.05), tape, 0.01)
        patch.rotation_euler.y = side_x * 0.9273
    _check_trial(d, cover, base, cords, elastic)
    picnic_table(-0.4, 18, cool=True)
