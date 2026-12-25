"""Model the arm on its board and check where the wrist can draw.

Purpose: Give the family a scale view of the glued upper arm, the split pin and the forearm with its hand. Check that
    the wrist stays equally far from the pin and that its whole path lies on the drawing card.
Scope: Dimensions in centimetres come from dimensions.yaml. The holes are cut through each layer and measured in three
    static positions. The split pin has an ideal round stem with flat legs. The model ignores glue, friction, the flex
    of the card and the wear of the holes.
Usage: Run make model elbow-joint or make render elbow-joint from the project root.
Outputs: Draw the half-bent arm with a pencil in the wrist hole and print the measurements for all three positions.
Failure: Raise ValueError if the pin does not fit, a piece leaves its place, the pencil cannot reach the card or the
    wrist leaves the drawing card.
Used by: The shared studio for lab, chapter and book image assets.
"""

import sys
from itertools import pairwise
from math import cos, pi, radians, sin
from pathlib import Path

import bpy
from geometry import check_length, mesh_extent, mesh_object, plan_stroke, smooth_cylinder
from mathutils import Vector
from studio import box, dimensions, light, material

# Blender runs this file by path, so its folder is not searched for modules.
sys.path.insert(0, str(Path(__file__).parent))
from elbow_outline import creases, forearm, stripes, turned, upper_arm

#: Radius of the pencil and length of its sharpened cone.
PENCIL = (0.38, 2.2)
#: Least distance from the pencil path to an edge of the drawing card.
MIN_MARGIN = 0.5


def _sheet(name: str, outline: list, low: float, thickness: float, surface) -> bpy.types.Object:
    """Extrude a flat outline into a piece of card."""
    count = len(outline)
    corners = [(x, y, z) for z in (low, low + thickness) for x, y in outline]
    walls = [(i, (i + 1) % count, count + (i + 1) % count, count + i) for i in range(count)]
    return mesh_object(name, corners, [tuple(reversed(range(count))), tuple(range(count, 2 * count)), *walls], surface)


def _punch(part: bpy.types.Object, x: float, radius: float) -> None:
    """Cut a round hole through a piece before it turns."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=radius, depth=4, location=(x, 0, 0))
    cutter = bpy.context.object
    cut = part.modifiers.new("Pencil hole", "BOOLEAN")
    cut.operation = "DIFFERENCE"
    cut.object = cutter
    bpy.context.view_layer.objects.active = part
    bpy.ops.object.modifier_apply(modifier=cut.name)
    bpy.data.objects.remove(cutter, do_unlink=True)


def _vertices(part: bpy.types.Object) -> list[Vector]:
    """Return all mesh vertices after placement in the scene."""
    bpy.context.view_layer.update()
    return [part.matrix_world @ v.co for v in part.data.vertices]


def _hole(points: list[Vector], near: Vector, radius: float) -> Vector:
    """Locate both rims of a through hole and measure its centre in the plane of the board."""
    rim = [p for p in points if (p.xy - near).length < 1.5 * radius]
    if len(rim) < 128:
        raise ValueError("Both circular rims must survive the cut")
    # The middle of the extent ignores a corner that the cut may have split in two.
    centre = Vector([(min(p[axis] for p in rim) + max(p[axis] for p in rim)) / 2 for axis in (0, 1)])
    check_length("Hole position", (centre - near).length, 0)
    distances = [(p.xy - centre).length for p in rim]
    check_length("Hole radius", max(distances), radius)
    # The cut may add a corner in the middle of one of the 64 straight sides.
    if min(distances) < radius * cos(pi / 64) - 1e-4:
        raise ValueError("The hole is not round")
    return centre


def _check_layout(d: dict, layer: float) -> None:
    """Raise if the glued arm, the drawing card, the pencil or the printed frame does not fit."""
    (width, height, base), (left, above) = d["board"], d["pin_place"]
    sheet_width, sheet_height = d["drawing_card"]
    fixed = turned(upper_arm(d), d["upper_arm_deg"])
    if min(x for x, _ in fixed) < -left + 0.5 or min(y for _, y in fixed) < above - height + 0.5:
        raise ValueError("The shoulder leaves the board")
    gap = above - sheet_height - max(y for _, y in fixed)
    if gap < 1:
        raise ValueError("The drawing card touches the glued arm")
    if left != width / 2 or sheet_width > width:
        raise ValueError("Keep the drawing card in the middle of the top edge")
    margins = []
    for reach in (d["wrist"], d["second_hole"]):
        first, last = d["angles_deg"][0], d["angles_deg"][-1]
        path = [turned([(reach, 0)], first + (last - first) * i / 90)[0] for i in range(91)]
        margins.append(min(min(sheet_width / 2 - abs(x), y - above + sheet_height, above - y) for x, y in path))
    if min(margins) < MIN_MARGIN:
        raise ValueError("The pencil leaves the drawing card")
    radius, cone = PENCIL
    lead = radius / cone * 2 * layer
    if lead >= d["hole_radius"]:
        raise ValueError("The pencil tip cannot reach the card through the wrist hole")
    spread = d["pin_length"] - base - 2 * layer
    if not d["head_radius"] < spread < d["tape_length"] / 2 or not 0 < d["pin_radius"] < d["hole_radius"]:
        raise ValueError("The split pin does not fit through the layers or its legs pass the tape")
    print(
        f"Drawing card {gap:.2f} cm above the glued arm; the pencil path stays {margins[0]:.2f} cm inside its edges, "
        f"{margins[1]:.2f} cm from the second hole; pencil {lead:.2f} cm thick in radius at the wrist hole"
    )
    print(
        f"Pin radial clearance {d['hole_radius'] - d['pin_radius']:.2f} cm; {spread:.2f} cm of each leg opens under "
        f"the board, {d['tape_length'] / 2 - spread:.2f} cm of tape past it"
    )


def _draw(rows: list, height: float, ink, width: float = 0.07) -> None:
    """Draw printed lines on the face of a piece."""
    for row in rows:
        for start, end in pairwise(row):
            plan_stroke("Printed line", start, end, height, ink, width)


def _pencil(place: Vector, bottom: float, ink) -> None:
    """Stand a sharp pencil in the wrist hole, leaning back towards the right."""
    paint = material("Red lacquer", (0.78, 0.033, 0.012), (1, 5, 5), 0.002, 0.36)
    wood = material("Cedar", (0.85, 0.53, 0.26), (16, 16, 0.6), 0.006)
    lean = Vector((0.55, -0.12, 1)).normalized()
    tip = Vector((place.x, place.y, bottom))
    radius, cone = PENCIL
    for start, end, r1, r2, finish, sides in (
        (0, 0.45, 0, radius * 0.45 / cone, ink, 32),
        (0.45, cone, radius * 0.45 / cone, radius, wood, 32),
        (cone, 9, radius, radius, paint, 6),
        (9, 9.4, radius, radius, ink, 6),
    ):
        bpy.ops.mesh.primitive_cone_add(
            vertices=sides, radius1=r1, radius2=r2, depth=end - start, location=tip + lean * (start + end) / 2
        )
        part = bpy.context.object
        part.rotation_euler = lean.to_track_quat("Z", "Y").to_euler()
        part.data.materials.append(finish)


def _measure(d: dict, lower: bpy.types.Object, upper: bpy.types.Object) -> float:
    """Turn the forearm through the three positions, measure the wrist and keep the half-bent one."""
    pivot = _hole(_vertices(lower), Vector((0, 0)), d["hole_radius"])
    straight, half, bent = d["angles_deg"]
    for angle in (straight, bent, half):
        upper.rotation_euler.z = radians(angle)
        points = _vertices(upper)
        elbow = _hole(points, pivot, d["hole_radius"])
        direction = Vector((cos(radians(angle)), sin(radians(angle))))
        wrist = _hole(points, d["wrist"] * direction, d["hole_radius"])
        distance = (wrist - elbow).length
        check_length("Elbow to wrist", distance, d["wrist"])
        bend = angle - d["upper_arm_deg"] + 180
        print(f"Elbow bent {bend} degrees: wrist ({wrist.x:.3f}, {wrist.y:.3f}) cm, reach {distance:.3f} cm")
    return half


def assemble() -> None:
    """Build the board, both pieces and the drawing card, then measure the wrist in three positions."""
    d = dimensions()
    layer = d["card_thickness"] + d["paper_thickness"]
    _check_layout(d, layer)
    width, height, base = d["board"]
    above = d["pin_place"][1]
    sheet_width, sheet_height = d["drawing_card"]

    table = material("Pale tabletop", (0.80, 0.86, 0.89), (4, 17, 4), 0.02)
    brown = material("Box cardboard", (0.55, 0.33, 0.16), (140, 180, 90), 0.06)
    white = material("Paper", (0.97, 0.96, 0.92), (210, 220, 100), 0.03)
    skin = material("Coloured paper on card", (0.93, 0.42, 0.17), (120, 120, 120), 0.02)
    sleeve = material("Violet sleeve", (0.17, 0.075, 0.36), (140, 180, 90), 0.03)
    brass = material("Brass pin", (0.80, 0.55, 0.17), (160, 160, 100), 0.04)
    tape = material("Tape", (0.96, 0.73, 0.26), (160, 160, 100), 0.03)
    ink = material("Pencil line", (0.04, 0.09, 0.14), (160, 160, 100), 0.02)
    box("Table", (0, 0, -0.5), (90, 70, 1), table, 0.04)
    # The flat, taped legs are not drawn, so the board rests level.
    board = box("Board", (0, above - height / 2, base / 2), (width, height, base), brown, 0.04)
    for axis, size in ((0, width), (1, height)):
        low, high = mesh_extent(board, axis)
        check_length("Board", high - low, size)
    box("Drawing card", (0, above - sheet_height / 2, base + 0.01), (sheet_width, sheet_height, 0.02), white, 0)
    for side in (-1, 1):
        box("Tape", (side * (sheet_width / 2 - 0.1), above - 0.5, base + 0.03), (1.6, 0.9, 0.02), tape, 0)

    lower = _sheet("Upper arm", upper_arm(d), base, layer, skin)
    upper = _sheet("Forearm and hand", forearm(d), base + layer, layer, skin)
    low, high = mesh_extent(upper, 0)
    check_length("Forearm", high - low, d["elbow_radius"] + d["fingertip"])
    if high - low > d["frame"][1]:
        raise ValueError("The forearm does not fit on its card")
    _punch(lower, 0, d["hole_radius"])
    for x in (0, d["wrist"]):
        _punch(upper, x, d["hole_radius"])
    lower.rotation_euler.z = radians(d["upper_arm_deg"])
    pose = _measure(d, lower, upper)

    # Colour the sleeve as a thin layer on the glued piece, with paper stripes across it.
    hem = d["sleeve"][0]
    fixed = [p for p in upper_arm(d) if p[0] >= hem - 1e-6 and (p[0] > hem or abs(p[1]) > 2.4)]
    face = base + layer
    _sheet("Sleeve", turned(fixed, d["upper_arm_deg"]), face, 0.004, sleeve)
    _draw([turned(row, d["upper_arm_deg"]) for row in stripes(d)], face + 0.008, white, 0.32)
    outline = upper_arm(d)
    _draw([turned([*outline, outline[0]], d["upper_arm_deg"])], face + 0.01, ink)
    outline = forearm(d)
    face += layer
    _draw([turned(row, pose) for row in ([*outline, outline[0]], *creases())], face + 0.004, ink)
    head = smooth_cylinder("Split-pin head", (0, 0, face + 0.06), d["head_radius"], 0.12, brass, sides=32)
    check_length("Head contact", min(p.z for p in _vertices(head)), face)
    _pencil(Vector(turned([(d["wrist"], 0)], pose)[0]), base + 0.02, ink)
    light((-24, 12, 20), (0, 0, 0), 3000, 14)
    light((24, 14, 18), (0, 0, 0), 2000, 14)
