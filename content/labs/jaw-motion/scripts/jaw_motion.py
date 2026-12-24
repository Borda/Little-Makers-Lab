"""Stage the side-view jaw sketch and pencil for the lab opening.

Purpose: Give the jaw-motion card a tabletop model of the paper record and resting pencil used during the observation.
Scope: Read dimensions in centimetres from the isolated lab build. The drawing depicts one side of the head and uses
    two schematic jaw transformations to check how to represent turning and sliding while the upper profile stays fixed.
Usage: Run make model jaw-motion or make lab jaw-motion from the repository root.
Outputs: Populate the shared Blender scene and report the checked paper, pencil and schematic jaw geometry.
Failure: Raise an error during scene preparation if a drawing leaves the page or the pieces of the pencil do not meet.
Used by: The lab builder and the local studio camera workflow. The scene does not estimate a person's joint motion.
"""

from math import cos, isclose, radians, sin

import bpy
from geometry import evaluated_box_bounds
from studio import box, dimensions, light, material

# Positions on the paper, with the head facing right. The dot is just in front of the ear.
_HEAD = (
    (-4.9, -5),
    (-4.2, -2.4),
    (-6.2, 0),
    (-6.5, 2.8),
    (-4.7, 5),
    (-1.6, 5.6),
    (1.2, 4.8),
    (2.1, 3.3),
    (2.15, 2.25),
    (3.4, 1.0),
    (2.7, 0.6),
    (2.75, -0.05),
    (2.9, -0.3),
)
_EAR = ((-1.6, 0.05), (-2.4, 0.3), (-2.7, 1.7), (-2.15, 2.2), (-1.5, 1.9), (-1.5, 1.2), (-1.9, 1))
_JOINT = (-1.05, 0.85)
_CHIN = (2.55, -3.2)
_JAW = (_JOINT, (-1.3, -1.55), (-0.6, -2.75), (0.95, -3.4), (2.4, -3.35), (3.0, -2.55), (2.8, -1.35), (2.9, -0.3))


def _smooth(points: tuple) -> list[tuple[float, float]]:
    """Round a stroke like a drawn line while it still passes through every given point."""
    if len(points) < 3:
        return list(points)
    padded = (points[0], *points, points[-1])
    line = []
    for a, b, c, d in zip(padded, padded[1:], padded[2:], padded[3:]):
        for step in range(8):
            t = step / 8
            line.append(
                tuple(
                    q + t * (r - p) / 2 + t * t * (p - 2.5 * q + 2 * r - s / 2) + t**3 * (1.5 * (q - r) + (s - p) / 2)
                    for p, q, r, s in zip(a, b, c, d)
                )
            )
    return [*line, points[-1]]


def _stroke(name: str, points: tuple, origin: float, z: float, ink: bpy.types.Material, width: float) -> None:
    """Place rounded pencil strokes just over the paper surface."""
    line = _smooth(points)
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = width
    spline = curve.splines.new("POLY")
    spline.points.add(len(line) - 1)
    for vertex, (x, y) in zip(spline.points, line):
        vertex.co = (x + origin, y, z, 1)
    obj = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(ink)


def _check_sketch(d: dict) -> None:
    """Keep the ink on the page and preserve a rigid jaw outline in both comparisons."""
    width, height, _ = d["paper_size"]
    open_dx, open_dy = d["jaw_slide_open"]
    forward_dx, forward_dy = d["jaw_slide_forward"]
    turn = -radians(d["jaw_turn_open"])
    if not 0 < open_dx < forward_dx or not -0.5 < open_dy < forward_dy <= 0 or not -0.5 < turn < 0:
        raise ValueError("The opening must turn down and the forward pose must slide farther forward")
    hinge_x, hinge_y = _JOINT
    for theta, dx, dy in ((0, 0, 0), (turn, open_dx, open_dy), (0, forward_dx, forward_dy)):
        jaw = []
        for x, y in _JAW:
            a, b = x - hinge_x, y - hinge_y
            new_x = a * cos(theta) - b * sin(theta) + hinge_x + dx
            new_y = a * sin(theta) + b * cos(theta) + hinge_y + dy
            if not isclose((new_x - hinge_x - dx) ** 2 + (new_y - hinge_y - dy) ** 2, a * a + b * b, abs_tol=1e-10):
                raise ValueError("A jaw pose changed the distance from the marked joint")
            jaw.append((new_x, new_y))
        for x, y in (*_HEAD, *_EAR, *jaw):
            if abs(x) > width / 2 - 0.25 or abs(y) > height / 2 - 0.25:
                raise ValueError("A sketch stroke reaches the edge of the page")
        print(f"Sketch pose checked: rotation {theta:.3f} rad, joint shift ({dx:g}, {dy:g}) cm")


def _pencil(d: dict) -> None:
    """Build the resting pencil and check that its point meets the shaft away from the paper."""
    radius, length, point = d["pencil_radius"], d["pencil_body"], d["pencil_point"]
    x, y = d["pencil_centre"]
    yellow = material("Apricot pencil paint", (0.95, 0.32, 0.055), (14, 14, 0.12), 0.008)
    wood = material("Sharpened cedar", (0.74, 0.48, 0.25), (5, 5, 0.15), 0.013)
    graphite = material("Graphite point", (0.038, 0.04, 0.04), (12, 12, 12), 0.005)
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=6, radius=radius, depth=length, location=(x, y, radius), rotation=(radians(90), 0, 0)
    )
    shaft = bpy.context.object
    shaft.name = "Painted hexagonal pencil"
    shaft.data.materials.append(yellow)
    # Both pieces use the same local axis so adjacent hexagonal planes meet.
    base = y - length / 2
    tip_radius = radius * 0.23
    bpy.ops.mesh.primitive_cone_add(
        vertices=6,
        radius1=radius,
        radius2=tip_radius,
        depth=point,
        location=(x, base - point / 2, radius),
        rotation=(radians(90), 0, 0),
    )
    tip = bpy.context.object
    tip.name = "Cedar taper"
    tip.data.materials.append(wood)
    bpy.ops.mesh.primitive_cone_add(
        vertices=6,
        radius1=tip_radius,
        radius2=0,
        depth=0.32,
        location=(x, base - point - 0.16, radius),
        rotation=(radians(90), 0, 0),
    )
    lead = bpy.context.object
    lead.name = "Graphite tip"
    lead.data.materials.append(graphite)
    bpy.context.view_layer.update()
    shaft_box, tip_box, lead_box = map(evaluated_box_bounds, (shaft, tip, lead))
    for a, b in ((shaft_box[1][0], tip_box[1][1]), (tip_box[1][0], lead_box[1][1]), (shaft_box[2][0], 0)):
        if not isclose(a, b, abs_tol=0.00001):
            raise ValueError(f"Pencil faces or tabletop fail to meet at {a:g} and {b:g} cm")
    clearance = shaft_box[0][0] - (d["paper_x"] + d["paper_size"][0] / 2)
    if clearance <= 0:
        raise ValueError("Pencil crosses the page edge")
    print(f"Pencil fit checked: {lead_box[1][0]:.2f} to {shaft_box[1][1]:.2f} cm, gap to paper {clearance:.2f} cm")


def assemble() -> None:
    """Model the sketch on one sheet and check its placement before saving."""
    d = dimensions()
    _check_sketch(d)
    paper = material("Warm sketch paper", (0.89, 0.84, 0.70), (22, 23, 16), 0.009)
    ink = material("Blue pencil line", (0.02, 0.055, 0.13), (18, 19, 2), 0.006)
    teal = material("Teal joint mark", (0.025, 0.31, 0.30), (18, 19, 2), 0.006)
    table = material("Blue linoleum worktop", (0.07, 0.25, 0.30), (0.25, 1.7, 12), 0.018)
    thickness = d["paper_size"][2]
    box("Sketch paper", (d["paper_x"], 0, thickness / 2), tuple(d["paper_size"]), paper, 0.005)
    box("Table", (0, 0, -1), (160, 150, 2), table, 0.2)
    for name, points in (("Head contour", _HEAD), ("Ear", _EAR), ("Lower jaw", _JAW)):
        _stroke(name, points, d["paper_x"], thickness + 0.025, ink, 0.085)
    _stroke("Eye", ((0.75, 2.4), (1.28, 2.45)), d["paper_x"], thickness + 0.025, ink, 0.07)
    for name, (x, y) in (("Joint dot", _JOINT), ("Resting chin dot", _CHIN)):
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=48, radius=0.3, depth=0.02, location=(d["paper_x"] + x, y, thickness + 0.01)
        )
        bpy.context.object.name = name
        bpy.context.object.data.materials.append(teal)
    _pencil(d)
    light((-20, 7, 41), (0, 0, 0), 18000, 25)
    light((17, -19, 32), (0, 0, 0), 6500, 26)
