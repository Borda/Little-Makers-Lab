"""Stage a paper maze and verify each proposed repair against its printed map.

Purpose: Model a robot token, a fixed map and interchangeable paper command cards.
Scope: Resolve each command as a one-square translation on a grid measured from
    the finished mesh. The blocked square is represented by a drawn cross.
Usage: Run make model paper-robot or make render paper-robot from the project root.
Outputs: Add the table scene used by the lab and chapter art and report the first
    stopped command, last legal cell and tightest measured clearance on each run.
Failure: Raise ValueError if any route, fit or contact differs from the lab design.
Used by: The shared Blender studio for geometry verification and lab opening images.
"""

from math import cos, isclose, pi, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _mark(name, origin, points, ink):
    """Place a filled ink shape on a flat paper surface."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata([(origin[0] + x, origin[1] + y, origin[2]) for x, y in points], [], [list(range(len(points)))])
    figure = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(figure)
    figure.data.materials.append(ink)


def _bounds(part):
    """Read the world-space bounds of an evaluated mesh."""
    evaluated = part.evaluated_get(bpy.context.evaluated_depsgraph_get())
    corners = [evaluated.matrix_world @ Vector(vertex) for vertex in evaluated.bound_box]
    return [(min(axis), max(axis)) for axis in zip(*corners)]


def _check_routes(robot, paper, lines, cards, cell):
    """Check legal placements and a unique one-card repair."""
    token = _bounds(robot)
    sheet = _bounds(paper)
    if not isclose(token[2][0], sheet[2][1], abs_tol=1e-5):
        raise ValueError("The token must rest on the paper")
    card_boxes = [_bounds(card) for card in cards]
    for index, card_bounds in enumerate(card_boxes):
        if card_bounds[0][0] <= sheet[0][1] or not isclose(card_bounds[2][0], 0, abs_tol=1e-5):
            raise ValueError("Command cards must sit beside the paper on the table")
        for other_bounds in card_boxes[:index]:
            if all(a[0] < b[1] and b[0] < a[1] for a, b in zip(card_bounds[:2], other_bounds[:2])):
                raise ValueError("Command cards overlap")

    edges = [[_bounds(line)[axis] for line in group] for axis, group in enumerate(lines)]
    for axis, marks in enumerate(edges):
        if marks[0][0] < sheet[axis][0] or marks[-1][1] > sheet[axis][1]:
            raise ValueError("The grid must fit on the paper")
    directions = {"U": (0, 1), "L": (-1, 0), "R": (1, 0), "": (0, 0)}
    for second, expected in (("R", (2, 0, 1)), ("L", (2, 0, 1)), ("U", (None, 2, 2))):
        x, y = 0, 0
        stopped = None
        clearance = cell
        for number, move in enumerate(("", "U", second, "R", "R")):
            dx, dy = directions[move]
            next_square = x + dx, y + dy
            if next_square == (1, 1) or not all(0 <= axis < 3 for axis in next_square):
                stopped = number
                break
            x, y = next_square
            for axis, index in enumerate(next_square):
                near, far = token[axis]
                low, high = edges[axis][index][1], edges[axis][index + 1][0]
                clearance = min(clearance, near + index * cell - low, high - far - index * cell)
        if (stopped, x, y) != expected or clearance <= 0:
            raise ValueError(f"Unexpected result or inadequate clearance with second command {second}")
        print(f"Second command {second}: blocked command {stopped}, end {(x, y)}, clearance {clearance:.3f} cm")


def assemble() -> None:
    """Set out the robot and marked map with the faulty row and two spare arrows."""
    d = dimensions()
    sheet, cell, card = d["sheet"], d["cell"], d["card"]
    gap, thick, line = d["gap"], d["thickness"], d["line"]
    table = material("Slate blue wood", (0.057, 0.16, 0.25), (0.15, 5, 6), 0.009)
    white = material("Cream paper", (0.94, 0.89, 0.75), (17, 17, 17), 0.004)
    mint = material("Mint paper", (0.18, 0.65, 0.49), (17, 17, 17), 0.004)
    yellow = material("Amber paper", (0.93, 0.54, 0.09), (17, 17, 17), 0.004)
    ink = material("Midnight ink", (0.014, 0.024, 0.041), (8, 8, 8), 0.002)
    red = material("Russet ink", (0.56, 0.055, 0.029), (8, 8, 8), 0.002)
    box("Table", (0, 0, -1), (160, 160, 2), table, 0.1)
    centre = -2 * (card + gap)
    paper = box("Map", (centre, 0, thick / 2), (sheet, sheet, thick), white, thick / 4)
    lines: list[list[bpy.types.Object]] = [[], []]
    for i in range(4):
        offset = (i - 1.5) * cell
        lines[0].append(box("Column", (centre + offset, 0, thick + 0.001), (line, 3 * cell, 0.002), ink, 0))
        lines[1].append(box("Row", (centre, offset, thick + 0.002), (3 * cell, line, 0.002), ink, 0))
    for sign in (-1, 1):
        cross = box("Obstacle", (centre, 0, thick + 0.003), (cell * 0.7, line * 3, 0.002), red, 0)
        cross.rotation_euler.z = sign * pi / 4
    star = [(cos(i * pi / 5 + pi / 2), sin(i * pi / 5 + pi / 2)) for i in range(10)]
    _mark(
        "Goal",
        (centre + cell, cell, thick + 0.005),
        [(x * (1.65 if i % 2 == 0 else 0.7), y * (1.65 if i % 2 == 0 else 0.7)) for i, (x, y) in enumerate(star)],
        ink,
    )
    robot_x, robot_y = centre - cell, -cell
    start_ring = [(cos(i * pi / 16) * 2.26, sin(i * pi / 16) * 2.26) for i in range(32)]
    _mark("Start circle", (robot_x, robot_y, thick + 0.003), start_ring, ink)
    _mark("Start centre", (robot_x, robot_y, thick + 0.004), [(x * 0.92, y * 0.92) for x, y in start_ring], white)
    robot = box("Paper robot", (robot_x, robot_y, thick * 1.5), (card, card, thick), mint, thick / 4)
    z = 2 * thick + 0.003
    box("Robot head", (robot_x, robot_y, z), (2.4, 1.8, 0.002), ink, 0)
    box("Robot aerial", (robot_x, robot_y + 1.15, z), (0.22, 0.7, 0.002), ink, 0)
    box("Robot mouth", (robot_x, robot_y - 0.49, z + 0.003), (0.9, 0.16, 0.002), white, 0)
    for side in (-1, 1):
        box("Robot eye", (robot_x + side * 0.55, robot_y + 0.35, z + 0.003), (0.29, 0.32, 0.002), white, 0)

    cards = []
    outline = [(-0.37, -0.07), (0.05, -0.07), (0.05, -0.27), (0.37, 0), (0.05, 0.27), (0.05, 0.07), (-0.37, 0.07)]
    for i, angle in enumerate((pi / 2, 0, 0, 0, pi, pi / 2)):
        x = centre + sheet / 2 + gap + card / 2 + (i % 4) * (card + gap)
        y = (0.5 - i // 4) * (card + gap)
        cards.append(box("Command card", (x, y, thick / 2), (card, card, thick), yellow, thick / 4))
        arrow = [
            (card * (u * cos(angle) - v * sin(angle)), card * (u * sin(angle) + v * cos(angle))) for u, v in outline
        ]
        _mark("Command arrow", (x, y, thick + 0.003), arrow, ink)
    _check_routes(robot, paper, lines, cards, cell)
    light((-20, 15, 35), (0, 0, 0), 18000, 21)
    light((24, -20, 30), (0, 0, 0), 9000, 28)
