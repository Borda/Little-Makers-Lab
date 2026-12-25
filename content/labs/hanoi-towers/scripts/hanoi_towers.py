"""Build the pegged tabletop Towers of Hanoi puzzle.

Purpose: Model a cardboard board with three rolled paper pegs and a tower of holed card discs
    and check the clearances shared by the one-, two- and three-disc puzzles.
Scope: Dimensions are in centimetres. The opening shows the three-disc starting
    position. A breadth-first search of legal moves also checks the comparison's
    minimum move counts independently of the rendered objects.
Usage: Run make model hanoi-towers or make lab hanoi-towers from the repository root.
Outputs: Add the parts, light and tabletop to the shared Blender scene and report
    the peg fit, disc clearances, board margins, stack height and shortest move counts.
Failure: Raise ValueError if a disc binds on its peg, touches a neighbouring peg or disc,
    spills off the board or hides a letter, or the sizes and legal move counts fail the activity design.
Used by: tools/studio.py for standalone and collected edition assets.
"""

from collections import deque
from itertools import pairwise
from math import cos, pi, sin, sqrt

import bpy
from studio import box, dimensions, light, material

LETTER = 1.7


def _ring(name, center, outer, inner, depth, finish):
    """Make a round part with a round hole through it, such as a disc or a peg."""
    count = 96
    verts, faces = [], []
    for radius, z in ((outer, -depth / 2), (outer, depth / 2), (inner, depth / 2), (inner, -depth / 2)):
        verts += [(radius * cos(2 * pi * i / count), radius * sin(2 * pi * i / count), z) for i in range(count)]
    for loop in range(4):
        for i in range(count):
            j, after = (i + 1) % count, (loop + 1) % 4
            faces.append((loop * count + i, loop * count + j, after * count + j, after * count + i))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    part = bpy.data.objects.new(name, mesh)
    part.location = center
    bpy.context.collection.objects.link(part)
    mesh.materials.append(finish)
    return part


def _moves(count):
    """Find the shortest legal route from station A to station B."""
    start = (0,) * count
    goal = (1,) * count
    seen = {start}
    pending = deque([(start, 0)])
    while pending:
        state, steps = pending.popleft()
        if state == goal:
            return steps
        # The first disc listed at a station is the smallest there and therefore on top.
        tops = tuple(state.index(spot) if spot in state else count for spot in range(3))
        for source in tops:
            for spot, target in enumerate(tops):
                if source >= target:
                    continue
                next_state = (*state[:source], spot, *state[source + 1 :])
                if next_state not in seen:
                    seen.add(next_state)
                    pending.append((next_state, steps + 1))
    raise ValueError("No legal route to B")


def _peg(letter, x, d, finish, tape):
    """Stand one rolled paper peg on its four splayed feet and tape them down."""
    row, top, foot = d["station_row"], d["board"][2], d["foot_length"]
    length, width, sheet = d["strip"]
    bore = d["pencil_diameter"]
    # The strip fills the area between the pencil and the outer face of the roll.
    outer = sqrt(bore**2 + 4 * length * sheet / pi)
    wall = (outer - bore) / 2
    standing = width - foot
    peg = _ring(f"Paper peg {letter}", (x, row, top + standing / 2), outer / 2, bore / 2, standing, finish)
    for i in range(4):
        turn = pi / 4 + i * pi / 2
        reach = bore / 2 + foot / 2
        place = (x + reach * cos(turn), row + reach * sin(turn), top + wall / 2)
        part = box(f"Peg {letter} foot {i + 1}", place, (foot, pi * bore / 4, wall), finish, 0)
        part.rotation_euler.z = turn
    for side in (-1, 1):
        place = (x, row + side * (outer / 2 + d["tape"][1] / 2), top + wall + d["tape"][2] / 2)
        box(f"Peg {letter} tape {side}", place, tuple(d["tape"]), tape, 0)
    return peg, outer, wall


def _check(d, outer, floor):
    """Check the peg fit, the room around every disc and the board margins."""
    width, length, _ = d["board"]
    spots, diameters, hole = d["stations"], d["disc_diameters"], d["hole_diameter"]
    play = (hole - outer) / 2
    grip = d["strip"][1] - d["foot_length"] + d["board"][2] - floor - d["disc_thickness"] * len(diameters)
    ring = (min(diameters) - hole) / 2
    # A disc can sit off centre by its play, so every margin allows for that.
    side = width / 2 - max(abs(x) for x in spots) - max(diameters) / 2 - play
    back = length / 2 - d["station_row"] - max(diameters) / 2 - play
    letters = length / 2 + d["station_row"] - max(diameters) / 2 - play
    gap = min(b - a for a, b in pairwise(spots)) - sum(sorted(diameters)[-2:]) / 2 - 2 * play
    if not 0.3 <= play <= 0.7 or grip < 2:
        raise ValueError("Let every disc drop on its peg freely and keep the peg well above the tower")
    if ring < 0.8 or any(b - a < 2 * play for a, b in pairwise(sorted(diameters))):
        raise ValueError("Keep a sound ring in the smallest disc and every disc inside the one below")
    if min(side, back, gap) <= 0 or letters < LETTER:
        raise ValueError("Keep the discs on the board, apart from each other and off the letters")
    if d["tape"][1] + outer / 2 < d["foot_length"] * sin(pi / 4):
        raise ValueError("Cover the four feet with tape")
    print(f"Peg {outer:.2f} cm across; play {play:.2f} cm all round; peg above the tower {grip:.2f} cm")
    print(f"Side margin {side:.2f} cm; back margin {back:.2f} cm; gap between discs {gap:.2f} cm; ring {ring:.2f} cm")


def assemble() -> None:
    """Set the tower on peg A and check fit and the three comparison cases."""
    d = dimensions()
    width, length, thickness = d["board"]
    spots, diameters, row = d["stations"], d["disc_diameters"], d["station_row"]
    disc_depth = d["disc_thickness"]
    kraft = material("Kraft cardboard", (0.60, 0.38, 0.19), (13, 13, 13), 0.012)
    paper = material("Cream paper", (0.94, 0.90, 0.80), (13, 13, 13), 0.006)
    tape = material("Yellow tape", (0.95, 0.72, 0.16), (13, 13, 13), 0.004)
    ink = material("Dark blue ink", (0.035, 0.092, 0.17), (14, 14, 14), 0.004)
    teal = material("Teal card", (0.034, 0.42, 0.39), (12, 12, 18), 0.02)
    coral = material("Coral card", (0.82, 0.22, 0.13), (12, 12, 18), 0.02)
    gold = material("Gold card", (0.94, 0.56, 0.055), (12, 12, 18), 0.02)
    box("Cardboard board", (0, 0, thickness / 2), (width, length, thickness), kraft, 0.03)
    for letter, x in zip("ABC", spots, strict=True):
        _, outer, wall = _peg(letter, x, d, paper, tape)
        bpy.ops.object.text_add(location=(x, -length / 2 + 1.15, thickness + 0.004))
        label = bpy.context.object.data
        label.body, label.align_x, label.align_y, label.size = letter, "CENTER", "CENTER", LETTER
        label.materials.append(ink)
    floor = thickness + wall + d["tape"][2]
    discs = []
    for i, (diameter, finish) in enumerate(zip(reversed(diameters), (teal, coral, gold), strict=True)):
        place = (spots[0], row, floor + (i + 0.5) * disc_depth)
        name = f"{diameter} cm cardboard disc"
        discs.append(_ring(name, place, diameter / 2, d["hole_diameter"] / 2, disc_depth, finish))
    bpy.context.view_layer.update()
    _check(d, outer, floor)
    contacts = [disc.location.z - disc.dimensions.z / 2 for disc in discs]
    if any(abs(z - (floor + i * disc_depth)) > 1e-5 for i, z in enumerate(contacts)):
        raise ValueError("Keep every disc seated on the one below")
    counts = [_moves(n) for n in (1, 2, 3)]
    if counts != [1, 3, 7]:
        raise ValueError(f"Unexpected shortest move counts: {counts}")
    print(f"Stack height {disc_depth * len(discs):.2f} cm; shortest legal move counts for one to three discs: {counts}")
    tabletop = material("Matte blue table", (0.07, 0.20, 0.29), (6, 4, 8), 0.017)
    box("Table", (0, 0, -0.5), (140, 140, 1), tabletop, 0.08)
    light((-20, -14, 22), (0, 0, 0), 4700, 18)
    light((17, 12, 26), (0, 0, 0), 2900, 16)
