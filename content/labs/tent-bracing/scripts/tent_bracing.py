"""Model a folded tabletop tent and measure its alternative guy positions.

Purpose: Show the ridge attachment and the difference between side and end anchors.
Scope: Read all lengths in centimetres. The card model shows the tent at rest. The guy is represented as a line at the onset of tension and the elastic is shown outstretched at the prescribed measuring length.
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
    """Set up the two measured guy positions and show the side-anchor trial."""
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
        x = side * (d["foot_spacing"] / 2 + 0.13)
        box("Foot tape", (x, d["sheet_length"] / 2, 0.011), (1.45, d["sheet_length"], 0.025), tape, 0.01)
    radius = d["anchor_radius"]
    anchors = (Vector((-radius, 0, 0.02)), Vector((0, -radius, 0.02)))
    cords = [_cord(f"Guy {name}", [ridge, point], 0.15, twine) for name, point in zip(("B", "C"), anchors)]
    cords[1].hide_set(True)
    cords[1].hide_render = True
    box("Guy tape B", (-radius, 0, 0.03), (1.8, 2, 0.055), tape, 0.024)
    for angle in (-0.78, 0.78):
        mark = box("Anchor C pencil mark", (0, -radius, 0.015), (1.3, 0.10, 0.025), pencil, 0.01)
        mark.rotation_euler.z = angle
    tip = ridge + Vector((d["elastic_length"], 0, 0))
    elastic = _cord("Elastic length reference", [ridge, tip], 0.095, rubber)
    # Two sides of the drawn-out loop converge at the hand position.
    stretch = tip - ridge
    _cord("Elastic loop", [ridge, ridge + stretch * 0.60 + Vector((0, 0.22, 0)), tip], 0.095, rubber)
    _check_trial(d, cover, base, cords, elastic)
    picnic_table(-0.4, 18, cool=True)
