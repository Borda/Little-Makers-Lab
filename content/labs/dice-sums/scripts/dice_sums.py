"""Build a race board with bottle-cap racers and two dice in a tray.

Purpose: Model the board with a lane for every sum of two dice, a cap that counts the rolls and a shallow tray with two distinguishable dice.
Scope: Read centimetres and example upper-face pairs from dimensions.yaml. Check the lane and step spacing against the caps and numbers, the tray clearances, dice contact and pip placement. Keep the 3 and 5 result in the final scene with racer 8 and the counter one step ahead. The model shows one roll and does not simulate rolling.
Usage: Run make model dice-sums or make lab dice-sums from the repository root.
Outputs: Provide the shared Blender studio with the fitted game and lighting for both publication views.
Failure: Raise an error on inconsistent dimensions, a bad face pattern or any overlap.
Used by: tools/studio.py during model preparation and illustrated publication builds.
"""

from itertools import product
from math import cos, isclose, pi, radians, sin

import bpy
from geometry import beveled_cylinder, mesh_bounds, mesh_object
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


def _label(name, value, position, size, ink, across=1.0):
    """Write one flat number and return it with its outline inside the space given to it."""
    bpy.ops.object.text_add(location=position)
    label = bpy.context.object
    label.name, label.data.body = name, value
    label.data.align_x, label.data.align_y, label.data.size = "CENTER", "CENTER", size
    label.data.materials.append(ink)
    bpy.context.view_layer.update()
    if label.dimensions.x > across:
        label.data.size = size * across / label.dimensions.x
    return label


def _star(centre, radius, ink):
    """Lay a five-pointed star, the mark of the cap that counts the rolls."""
    x, y, z = centre
    points = [(x + r * sin(pi * i / 5), y + r * cos(pi * i / 5), z) for i, r in enumerate((radius, radius * 0.45) * 5)]
    return mesh_object("Roll-counter star", points, [tuple(reversed(range(10)))], ink)


def _check_board(d):
    """Confirm that both strips fill the board and that every cap stays clear of its neighbours and the numbers."""
    radius, lane, step = d["cap_diameter"] / 2, d["lane_strip"], d["step_strip"]
    side = d["board_width"] - d["lanes"] * lane
    start = d["board_height"] - (d["steps"] + 1) * step
    if not isclose(side, lane):
        raise ValueError(f"The lane strip leaves a {side:g} cm margin instead of {lane:g} cm")
    if lane <= 2 * radius or step <= radius:
        raise ValueError("Caps must pass each other and leave the next crossing in view")
    if lane - radius < 1 or start - radius < d["number_size"]:
        raise ValueError("The caps would cover the numbers of the lanes or lines")
    print(
        f"Race board verified: {d['lanes']} lanes {lane:g} cm apart, {d['steps']} steps of {step:g} cm, "
        f"{lane - 2 * radius:.1f} cm between caps, {step - radius:.1f} cm from a cap to the next crossing, "
        f"{lane - radius:.1f} cm for line numbers and {start - radius:.1f} cm for lane numbers"
    )
    return start


def _race_board(d, moved, finishes):
    """Draw the lanes and cross lines and stand one numbered cap on each lane."""
    card, line, ink, racer, counter, white = finishes
    start = _check_board(d)
    left, low, top = -d["board_width"] - d["gap_to_tray"] / 2, -d["board_height"] / 2, d["board_thickness"]
    width, height, lane, step = d["board_width"], d["board_height"], d["lane_strip"], d["step_strip"]
    box("Race board", (left + width / 2, 0, top / 2), (width, height, top), card, 0.03)
    for index in range(1, d["lanes"] + 1):
        box("Lane line", (left + index * lane, start / 2, top + 0.004), (0.12, height - start, 0.008), line, 0)
    for row in range(d["steps"] + 1):
        y, thick = low + start + row * step, 0.26 if row in (0, d["steps"]) else 0.12
        box("Cross line", (left + width / 2, y, top + 0.005), (width, thick, 0.008), line, 0)
        if row:
            _label(f"Line {row}", str(row), (left + 0.8, y + 0.62, top + 0.012), 1.1, ink)
    for index in range(1, d["lanes"] + 1):
        x, last = left + index * lane, index == d["lanes"]
        number = index + 1
        y = low + start + (step if last or number == moved else 0)
        spot = (x, y, top + d["cap_height"] / 2)
        beveled_cylinder(f"Cap {number}", spot, d["cap_diameter"] / 2, d["cap_height"], counter if last else racer)
        face, base = top + d["cap_height"] + 0.004, (x, low + (start - d["cap_diameter"] / 2) / 2, top + 0.012)
        if last:
            _star((x, y, face), 0.95, ink)
            _star(base, 0.8, ink)
        else:
            _label(f"Racer {number}", str(number), (x, y, face), 1.9, white, 1.9)
            _label(f"Lane {number}", str(number), base, d["number_size"] * 1.35, ink, 1.8)


def assemble() -> None:
    """Check all illustrated die-face combinations before saving the example roll beside the race board."""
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
    card = material("Warm cream cardboard", (0.80, 0.66, 0.45), (10, 8, 24), 0.014)
    line = material("Lane ink", (0.10, 0.20, 0.26), (16, 16, 16), 0.002)
    ink = material("Graphite", (0.027, 0.048, 0.068), (16, 16, 16), 0.003)
    teal = material("Teal bottle caps", (0.02, 0.46, 0.49), (22, 22, 3), 0.007)
    gold = material("Yellow counter cap", (0.95, 0.62, 0.08), (22, 22, 3), 0.007)
    _race_board(d, sum(d["faces"][0]), (card, line, ink, teal, gold, white))
    centre_x = d["gap_to_tray"] / 2 + width / 2
    bottom = box("Tray floor", (centre_x, 0, floor / 2), (width, depth, floor), copper, 0.07)
    z = floor + rim / 2
    for side in (-1, 1):
        box("Side rim", (centre_x + side * (width - wall) / 2, 0, z), (wall, depth, rim), copper, 0.06)
        box("End rim", (centre_x, side * (depth - wall) / 2, z), (width - 2 * wall, wall, rim), copper, 0.06)
    ((x0, x1), (y0, y1), (_, top)) = mesh_bounds(bottom)

    for faces in (*d["faces"][1:], d["faces"][0]):
        pair = [
            _die((x, y, top + edge / 2), edge, face, finish, white, turn)
            for x, y, face, finish, turn in zip(
                (centre_x - 2.6, centre_x + 2.6), (-0.8, 0.8), faces, (navy, orange), (15, -12), strict=True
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
    light((-30, -14, 40), (-10, 0, 0), 15000, 26)
    light((26, -20, 34), (6, 0, 0), 14000, 24)
