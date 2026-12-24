"""Build two tabletop dice and a place to record their sums.

Purpose: Model distinguishable six-sided dice in a shallow tray and a tally sheet alongside.
Scope: Read centimetres and example upper-face pairs from out/geometry.json. Check the tray clearances, dice contact, pip placement and paper margins for the illustrative station. Keep the 3 and 5 result in the final scene. The model shows where to look for one result and does not simulate rolling.
Usage: Run make model dice-sums or make lab dice-sums from the repository root.
Outputs: Provide the shared Blender studio with the fitted station and lighting for both publication views.
Failure: Raise an error on inconsistent dimensions, a bad face pattern or any overlap.
Used by: tools/studio.py during model preparation and illustrated publication builds.
"""

from itertools import product
from math import isclose, radians

import bpy
from geometry import mesh_bounds
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material

_PIPS = (
    (),
    ((0, 0),),
    ((-1, 1), (1, -1)),
    ((-1, 1), (0, 0), (1, -1)),
    tuple(product((-1, 1), repeat=2)),
    (*product((-1, 1), repeat=2), (0, 0)),
    tuple(product((-1, 1), (-1, 0, 1))),
)


def _die(centre, edge, top, finish, pip_finish, turn):
    """Add a rounded cube with pip patterns on all faces and opposing sums of seven."""
    cube = box("Six-sided die", centre, (edge, edge, edge), finish, 0.08 * edge)
    rotation = Matrix.Rotation(radians(turn), 3, "Z")
    cube.rotation_euler.z = radians(turn)
    front, right = tuple(face for face in (1, 2, 3, 4, 5, 6) if face not in (top, 7 - top))[:2]
    faces = (
        (top, (0, 0, 1), (1, 0, 0), (0, 1, 0)),
        (7 - top, (0, 0, -1), (1, 0, 0), (0, 1, 0)),
        (front, (0, -1, 0), (1, 0, 0), (0, 0, 1)),
        (7 - front, (0, 1, 0), (1, 0, 0), (0, 0, 1)),
        (right, (1, 0, 0), (0, 1, 0), (0, 0, 1)),
        (7 - right, (-1, 0, 0), (0, 1, 0), (0, 0, 1)),
    )
    pitch, radius = 0.22 * edge, 0.069 * edge
    parts = [cube]
    for face, direction, across, up in faces:
        normal = rotation @ Vector(direction)
        for x, y in _PIPS[face]:
            if abs(x) * pitch + radius >= 0.42 * edge or abs(y) * pitch + radius >= 0.42 * edge:
                raise ValueError(f"Pip extends into bevel on face {face}")
            offset = pitch * (x * Vector(across) + y * Vector(up))
            position = Vector(centre) + normal * (edge / 2 + 0.001) + rotation @ offset
            bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=radius, depth=0.003, location=position)
            pip = bpy.context.object
            pip.name = f"{face}-face pip"
            pip.rotation_euler = normal.to_track_quat("Z", "Y").to_euler()
            pip.data.materials.append(pip_finish)
            parts.append(pip)
    return parts


def _record(d, paper, ink):
    """Fit the column of eleven sums and the first mark, beside the sum of the shown roll, inside one sheet."""
    x = 14
    thickness = d["paper_thickness"]
    record = box("Record sheet", (x, 0, thickness / 2), (d["record_width"], d["record_depth"], thickness), paper, 0.01)
    (left, right), (front, back), (_, top) = mesh_bounds(record)
    for index, count in enumerate([0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0], 2):
        y = 2.25 * (7 - index)
        bpy.ops.object.text_add(location=(left + 2.4, y, thickness + 0.002))
        label = bpy.context.object
        label.name = f"Sum {index}"
        label.data.body = str(index)
        label.data.align_x = "CENTER"
        label.data.align_y = "CENTER"
        label.data.size = 1.7
        label.data.materials.append(ink)
        for mark in range(count):
            tally = box("Tally mark", (left + 5.5 + 0.8 * mark, y, thickness + 0.004), (0.2, 1.5, 0.008), ink, 0)
            (x0, x1), (y0, y1), (base, _) = mesh_bounds(tally)
            if not (left < x0 < x1 < right and front < y0 < y1 < back and isclose(base, top, abs_tol=0.00001)):
                raise ValueError("A tally mark extends off the sheet")
    return left


def assemble() -> None:
    """Check all illustrated die-face combinations before saving the example roll."""
    d = dimensions()
    edge, floor = d["die_edge"], d["floor"]
    width, depth = d["tray_width"], d["tray_depth"]
    wall, rim = d["wall"], d["rim_height"]
    if d["faces"] != [[3, 5], [5, 3], [2, 4]]:
        raise ValueError("Keep the top faces in sync with the cover drawing")
    copper = material("Warm board tray", (0.44, 0.23, 0.105), (13, 13, 13), 0.016)
    navy = material("Blue die", (0.032, 0.19, 0.42), (10, 10, 10), 0.008, 0.38)
    orange = material("Orange die", (0.74, 0.20, 0.046), (10, 10, 10), 0.008, 0.38)
    white = material("Pip enamel", (0.95, 0.90, 0.72), (10, 10, 10), 0.003)
    paper = material("Ivory note paper", (0.90, 0.86, 0.73), (22, 22, 22), 0.004)
    ink = material("Graphite", (0.027, 0.048, 0.068), (16, 16, 16), 0.003)
    centre_y, centre_x = 0, -8
    bottom = box("Tray floor", (centre_x, centre_y, floor / 2), (width, depth, floor), copper, 0.07)
    z = floor + rim / 2
    for side in (-1, 1):
        box("Side rim", (centre_x + side * (width - wall) / 2, 0, z), (wall, depth, rim), copper, 0.06)
        box("End rim", (centre_x, side * (depth - wall) / 2, z), (width - 2 * wall, wall, rim), copper, 0.06)
    ((x0, x1), (y0, y1), (_, top)) = mesh_bounds(bottom)
    if _record(d, paper, ink) <= x1:
        raise ValueError("The record sheet must sit clear of the tray")

    for faces in (*d["faces"][1:], d["faces"][0]):
        pair = [
            _die((x, y, top + edge / 2), edge, face, finish, white, turn)
            for x, y, face, finish, turn in zip(
                (-10.4, -5.2), (-0.8, 0.8), faces, (navy, orange), (15, -12), strict=True
            )
        ]
        for die in pair:
            (lo, hi), (front, back), (base, high) = mesh_bounds(die[0])
            if not (x0 + wall < lo < hi < x1 - wall and y0 + wall < front < back < y1 - wall):
                raise ValueError("Die overlaps the tray rim")
            if not isclose(base, top, abs_tol=0.00001) or not isclose(high - base, edge, abs_tol=0.00001):
                raise ValueError("Die has the wrong height or is not resting on the tray")
            if len(die) != 22:
                raise ValueError("A standard die needs a total of 21 pips")
        clearance = mesh_bounds(pair[1][0])[0][0] - mesh_bounds(pair[0][0])[0][1]
        if clearance <= 0:
            raise ValueError("The dice must be separated to show both top faces")
        print(f"Dice fit verified: faces {faces}, sum {sum(faces)}, {edge:g} cm high, {clearance:.2f} cm apart")
        if faces != d["faces"][0]:
            for parts in pair:
                for part in parts:
                    bpy.data.objects.remove(part, do_unlink=True)

    tabletop = material("Cool green tabletop", (0.13, 0.33, 0.31), (13, 13, 13), 0.007, 0.84)
    box("Table", (0, 0, -1), (150, 150, 2), tabletop, 0.18)
    light((-20, -8, 28), (0, 0, 0), 7800, 22)
    light((16, -14, 24), (6, 0, 0), 9000, 18)
