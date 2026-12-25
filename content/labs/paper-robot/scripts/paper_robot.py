"""Stage a paper maze and verify each proposed repair against its printed map.

Purpose: Model a standing robot, a fixed map and interchangeable paper command cards.
    The robot is half a toilet roll taped to a square card foot, with one card as its face.
    Also measure the optional big robot on egg-carton feet and its larger map.
Scope: Resolve each command as a one-square translation on a grid measured from
    the finished mesh. The blocked square is represented by a drawn cross.
    The standing robot is checked on the narrowest and widest roll and shown with a middle one.
    The big robot is checked for the narrowest and widest roll and cups and hidden from the opening render.
Usage: Run make model paper-robot or make render paper-robot from the project root.
Outputs: Add the table scene used by the lab and chapter art and report the first
    stopped command, last legal cell and tightest measured clearance on each run.
    Report how far the half roll stays inside its foot.
    Report the big robot height, footprint, cup support and its end square on the larger map.
Failure: Raise ValueError if any route, fit or contact differs from the lab design.
    Raise ValueError if the half roll sticks out over its foot or the face does not fit on it.
    Raise ValueError if a foot floats, the roll misses a cup floor or the robot touches a line on the larger map.
Used by: The shared Blender studio for geometry verification and lab opening images.
"""

from itertools import product
from math import cos, hypot, isclose, pi, sin

import bpy
from geometry import evaluated_box_bounds, mesh_bounds, mesh_object
from studio import box, dimensions, light, material

#: Map directions of the command arrows. The robot moves one square without turning.
DIRECTIONS = {"U": (0, 1), "L": (-1, 0), "R": (1, 0), "": (0, 0)}
#: Each trial second command with the first stopped command, or None, and the last legal square.
ROUTES = (("R", (2, 0, 1)), ("L", (2, 0, 1)), ("U", (None, 2, 2)))
#: Square holding the drawn cross, counted from the circle at the lower left.
CROSS = (1, 1)
#: Squares along each side of both maps.
SQUARES = 3
#: Segments around each round part of the roll robot.
SIDES = 48
#: Centre of the hidden larger map, well away from the table scene.
LARGE_MAP_X = 90.0


def _mark(name, origin, points, ink):
    """Place a filled ink shape on a flat paper surface."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata([(origin[0] + x, origin[1] + y, origin[2]) for x, y in points], [], [list(range(len(points)))])
    figure = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(figure)
    figure.data.materials.append(ink)


def _grid(centre: tuple, cell: float, height: float, line: float, ink) -> list[list[bpy.types.Object]]:
    """Draw the four column and four row lines of a three-by-three map.

    Args:
        centre: Middle of the map on the table, x then y.
        cell: Spacing of the lines.
        height: Height of the paper top.
        line: Width of a drawn line.
        ink: Material for the lines.

    Returns:
        The column lines and the row lines, each from low to high.

    Examples:
        >>> columns, rows = _grid((0, 0), 5, 0.035, 0.14, ink)  # doctest: +SKIP
    """
    lines: list[list[bpy.types.Object]] = [[], []]
    for i in range(SQUARES + 1):
        offset = (i - SQUARES / 2) * cell
        size = SQUARES * cell
        lines[0].append(box("Column", (centre[0] + offset, centre[1], height + 0.001), (line, size, 0.002), ink, 0))
        lines[1].append(box("Row", (centre[0], centre[1] + offset, height + 0.002), (size, line, 0.002), ink, 0))
    return lines


def _walk(second: str) -> tuple[int | None, tuple[int, int], list[tuple[int, int]]]:
    """Run one command row from the circle and stop before the cross or the edge.

    Args:
        second: Arrow on the second command card.

    Returns:
        The stopped command number or None, the last legal square and every square entered.

    Examples:
        >>> _walk("U")
        (None, (2, 2), [(0, 0), (0, 1), (0, 2), (1, 2), (2, 2)])
        >>> _walk("R")
        (2, (0, 1), [(0, 0), (0, 1)])
    """
    x, y = 0, 0
    visited: list[tuple[int, int]] = []
    for number, move in enumerate(("", "U", second, "R", "R")):
        dx, dy = DIRECTIONS[move]
        square = x + dx, y + dy
        if square == CROSS or not all(0 <= axis < SQUARES for axis in square):
            return number, (x, y), visited
        x, y = square
        visited.append(square)
    return None, (x, y), visited


def _clearance(footprint: list, edges: list, squares: list, cell: float) -> float:
    """Return the smallest gap between a footprint and the ink lines of the squares it enters.

    Args:
        footprint: Horizontal bounds of the robot on the start square, x then y.
        edges: Bounds of the drawn lines across each axis, from low to high.
        squares: Squares the robot enters.
        cell: Spacing of the lines.

    Returns:
        The tightest gap in centimetres. A negative value means the robot covers a line.

    Examples:
        >>> _clearance([(-2, 2), (-2, 2)], [[(-2.57, -2.43)] * 2, [(-2.57, -2.43)] * 2], [(0, 0)], 5)  # doctest: +SKIP
    """
    gaps = []
    for square in squares:
        for axis, index in enumerate(square):
            near, far = footprint[axis]
            low, high = edges[axis][index][1], edges[axis][index + 1][0]
            gaps += [near + index * cell - low, high - far - index * cell]
    return min(gaps)


def _line_edges(lines: list, sheet: list) -> list:
    """Measure the drawn lines and check that the grid fits on its paper.

    Args:
        lines: Column lines and row lines from the grid step.
        sheet: Bounds of the paper along each axis.

    Returns:
        Bounds of each line across its own axis, from low to high.

    Raises:
        ValueError: If a line leaves the paper.

    Examples:
        >>> edges = _line_edges(lines, evaluated_box_bounds(paper))  # doctest: +SKIP
    """
    edges = [[evaluated_box_bounds(line)[axis] for line in group] for axis, group in enumerate(lines)]
    for axis, marks in enumerate(edges):
        if marks[0][0] < sheet[axis][0] or marks[-1][1] > sheet[axis][1]:
            raise ValueError("The grid must fit on the paper")
    return edges


def _check_routes(robot, paper, lines, cards, cell):
    """Check legal placements and a unique one-card repair."""
    token = evaluated_box_bounds(robot)
    sheet = evaluated_box_bounds(paper)
    if not isclose(token[2][0], sheet[2][1], abs_tol=1e-5):
        raise ValueError("The robot foot must rest on the paper")
    card_boxes = [evaluated_box_bounds(card) for card in cards]
    for index, card_bounds in enumerate(card_boxes):
        if card_bounds[0][0] <= sheet[0][1] or not isclose(card_bounds[2][0], 0, abs_tol=1e-5):
            raise ValueError("Command cards must sit beside the paper on the table")
        for other_bounds in card_boxes[:index]:
            if all(a[0] < b[1] and b[0] < a[1] for a, b in zip(card_bounds[:2], other_bounds[:2])):
                raise ValueError("Command cards overlap")

    edges = _line_edges(lines, sheet)
    for second, expected in ROUTES:
        stopped, (x, y), visited = _walk(second)
        clearance = _clearance(token[:2], edges, visited, cell)
        if (stopped, x, y) != expected or clearance <= 0:
            raise ValueError(f"Unexpected result or inadequate clearance with second command {second}")
        print(f"Second command {second}: blocked command {stopped}, end {(x, y)}, clearance {clearance:.3f} cm")


def _tube(name: str, centre: tuple, radius: float, wall: float, height: float, surface) -> bpy.types.Object:
    """Model an open cardboard tube standing on one end.

    Args:
        name: Blender object name.
        centre: Centre of the bottom edge in centimetres.
        radius: Outer radius of the tube.
        wall: Wall thickness.
        height: Length of the tube.
        surface: Material for the cardboard.

    Returns:
        The closed tube mesh with outer, inner, top and bottom faces.

    Examples:
        >>> roll = _tube("Toilet roll", (0, 0, 3), 2.25, 0.1, 10, card)  # doctest: +SKIP
    """
    x, y, z = centre
    loops = ((radius, 0), (radius, height), (radius - wall, height), (radius - wall, 0))
    vertices = [
        (x + r * cos(2 * pi * i / SIDES), y + r * sin(2 * pi * i / SIDES), z + h)
        for r, h in loops
        for i in range(SIDES)
    ]
    faces: list[tuple[int, ...]] = []
    for loop in range(len(loops)):
        start, end = loop * SIDES, (loop + 1) % len(loops) * SIDES
        faces.extend((start + i, start + (i + 1) % SIDES, end + (i + 1) % SIDES, end + i) for i in range(SIDES))
    return mesh_object(name, vertices, faces, surface)


def _patch(name: str, axis: tuple, radius: float, middle: tuple, size: tuple, surface) -> bpy.types.Object:
    """Bend a small rectangle round the front of an upright tube.

    Args:
        name: Blender object name.
        axis: Position of the tube axis, x then y.
        radius: Distance of the patch from the axis.
        middle: Arc length from the front line and height of the middle of the patch.
        size: Width along the arc and height.
        surface: Material for the patch.

    Returns:
        The curved patch.

    Examples:
        >>> face = _patch("Robot face", (0, 0), 2.26, (0, 2.6), (4, 4), mint)  # doctest: +SKIP
    """
    steps = 16
    angles = [(middle[0] + size[0] * (i / steps - 0.5)) / radius for i in range(steps + 1)]
    vertices = [
        (axis[0] + radius * sin(t), axis[1] - radius * cos(t), middle[1] + side * size[1] / 2)
        for side in (-1, 1)
        for t in angles
    ]
    faces = [(i, i + 1, steps + 2 + i, steps + 1 + i) for i in range(steps)]
    return mesh_object(name, vertices, faces, surface)


def _standing_robot(d: dict, start: tuple, diameter: float, finishes: tuple) -> list:
    """Tape half a toilet roll to its foot and bend the face card round its front.

    Args:
        d: Lab dimensions in centimetres.
        start: Centre of the start square, x, y and the paper top.
        diameter: Outer diameter of the roll.
        finishes: Materials for the roll, the face, the ink, the light marks and the tape.

    Returns:
        The foot, the half roll, the face card and every further part.

    Examples:
        >>> parts = _standing_robot(d, (-15, -6, 0.035), 4.5, (roll, mint, ink, white, tape))  # doctest: +SKIP
    """
    roll, mint, ink, white, tape = finishes
    x, y, base = start
    foot, radius = d["foot"], diameter / 2
    floor = base + d["foot_thickness"]
    parts = [
        box("Robot foot", (x, y, base + d["foot_thickness"] / 2), (foot, foot, d["foot_thickness"]), roll, 0),
        _tube("Robot body", (x, y, floor), radius, d["roll_wall"], d["roll_length"] / 2, roll),
        _patch("Robot face", (x, y), radius + 0.02, (0, floor + 2.6), (d["card"], d["card"]), mint),
        _patch("Robot head", (x, y), radius + 0.025, (0, floor + 2.25), (2.4, 1.8), ink),
        _patch("Robot aerial", (x, y), radius + 0.025, (0, floor + 3.5), (0.22, 0.7), ink),
        _patch("Robot mouth", (x, y), radius + 0.03, (0, floor + 1.8), (0.9, 0.18), white),
    ]
    for side in (-1, 1):
        parts.append(_patch("Robot eye", (x, y), radius + 0.03, (side * 0.55, floor + 2.55), (0.34, 0.4), white))
        parts.append(_patch("Face tape", (x, y), radius + 0.035, (side * 2, floor + 2.6), (0.8, 4), tape))
    for quarter in range(4):
        turn = quarter * pi / 2
        parts.append(
            _patch("Foot tape", (x, y), radius + 0.01, (turn * (radius + 0.01), floor + 0.75), (1.5, 1.5), tape)
        )
        reach = foot / 2 - radius
        if reach > 0:
            middle = radius + reach / 2
            size = (reach, 1.5) if quarter % 2 else (1.5, reach)
            parts.append(
                box(
                    "Foot tape", (x + middle * sin(turn), y - middle * cos(turn), floor + 0.005), (*size, 0.01), tape, 0
                )
            )
    return parts


def _standing_robots(d: dict, start: tuple, finishes: tuple) -> bpy.types.Object:
    """Check the robot with the narrowest and widest roll, then leave a middle one in the scene.

    Args:
        d: Lab dimensions in centimetres.
        start: Centre of the start square, x, y and the paper top.
        finishes: Materials for the roll, the face, the ink, the light marks and the tape.

    Returns:
        The foot of the robot that stays visible.

    Raises:
        ValueError: If the half roll floats, sticks out over the foot or is too small for the face.

    Examples:
        >>> foot = _standing_robots(d, (-15, -6, 0.035), (roll, mint, ink, white, tape))  # doctest: +SKIP
    """
    middle = sum(d["roll_diameters"]) / 2
    for diameter in (*d["roll_diameters"], middle):
        parts = _standing_robot(d, start, diameter, finishes)
        foot, body, face = (mesh_bounds(part) for part in parts[:3])
        spare = min(min(b[0] - f[0], f[1] - b[1]) for b, f in zip(body[:2], foot[:2]))
        if not isclose(body[2][0], foot[2][1], abs_tol=1e-5) or spare < -1e-5:
            raise ValueError("The half roll must stand inside the edges of its foot")
        if face[2][0] < body[2][0] or face[2][1] > body[2][1] or d["card"] > pi * diameter / 2:
            raise ValueError("The face card must fit on the front of the half roll")
        print(
            f"Standing robot, {diameter} cm roll: height {body[2][1] - start[2]:.2f} cm on a {d['foot']} cm foot, "
            f"{abs(spare):.2f} cm of foot beside the roll"
        )
        if diameter != middle:
            for part in parts:
                part.hide_render = True
                part.hide_set(True)
    return parts[0]


def _cup(name: str, centre: tuple, rim: float, depth: float, taper: float, surface) -> bpy.types.Object:
    """Model one egg-carton cup turned over, its rim on the map and its closed floor on top.

    Args:
        name: Blender object name.
        centre: Centre of the rim in centimetres.
        rim: Width across the rim.
        depth: Height of the cup.
        taper: Narrowing of each side from the rim to the floor.
        surface: Material for the moulded pulp.

    Returns:
        The cup shell with a closed floor and an open rim.

    Examples:
        >>> foot = _cup("Egg-carton foot", (-2.25, 0, 0.035), 4.5, 3, 0.7, pulp)  # doctest: +SKIP
    """
    x, y, z = centre
    loops = ((rim / 2, 0), (rim / 2 - taper, depth))
    vertices = [
        (x + r * cos(2 * pi * i / SIDES), y + r * sin(2 * pi * i / SIDES), z + h)
        for r, h in loops
        for i in range(SIDES)
    ]
    vertices.append((x, y, z + depth))
    faces: list[tuple[int, ...]] = [(i, (i + 1) % SIDES, SIDES + (i + 1) % SIDES, SIDES + i) for i in range(SIDES)]
    faces.extend((SIDES + i, SIDES + (i + 1) % SIDES, 2 * SIDES) for i in range(SIDES))
    return mesh_object(name, vertices, faces, surface)


def _roll_robot(d: dict, start: tuple, sizes: tuple, finishes: tuple) -> list:
    """Stand a toilet roll on a joined pair of egg-carton cups turned over.

    Args:
        d: Lab dimensions in centimetres.
        start: Centre of the start square on the larger map, x, y and the paper top.
        sizes: Roll diameter and cup rim width.
        finishes: Materials for the roll and the cups.

    Returns:
        The left foot, the right foot and the roll.

    Examples:
        >>> parts = _roll_robot(d, (78, -12, 0.035), (5, 5), (card, pulp))  # doctest: +SKIP
    """
    diameter, rim = sizes
    card, pulp = finishes
    x, y, z = start
    feet = [
        _cup("Egg-carton foot", (x + side * rim / 2, y, z), rim, d["cup_depth"], d["cup_taper"], pulp)
        for side in (-1, 1)
    ]
    roll = _tube("Toilet-roll body", (x, y, z + d["cup_depth"]), diameter / 2, d["roll_wall"], d["roll_length"], card)
    return [*feet, roll]


def _check_robot(d: dict, parts: list, start: tuple, sizes: tuple) -> tuple[list, float, float]:
    """Check that the roll stands on both cup floors and the feet rest on the map.

    Args:
        d: Lab dimensions in centimetres.
        parts: Left foot, right foot and roll.
        start: Centre of the start square, x, y and the paper top.
        sizes: Roll diameter and cup rim width.

    Returns:
        The footprint bounds along x and y, the height above the map and the smallest overlap of the roll rim with
        a cup floor.

    Raises:
        ValueError: If a foot floats, the roll misses a cup floor or the robot misses its height.

    Examples:
        >>> footprint, height, overlap = _check_robot(d, parts, (78, -12, 0.035), (5, 5))  # doctest: +SKIP
    """
    diameter, rim = sizes
    limits = [mesh_bounds(part) for part in parts]
    *feet, roll = limits
    base = start[2]
    if not all(isclose(foot[2][0], base, abs_tol=1e-5) for foot in feet):
        raise ValueError("Both egg-carton feet must rest on the map")
    if not isclose(roll[2][0], base + d["cup_depth"], abs_tol=1e-5):
        raise ValueError("The roll must stand on the cup floors")
    axis_x, axis_y = (sum(roll[0]) / 2, sum(roll[1]) / 2)
    floor = rim / 2 - d["cup_taper"]
    overlaps = []
    for foot in feet:
        distance = hypot(sum(foot[0]) / 2 - axis_x, sum(foot[1]) / 2 - axis_y)
        # The roll rim rests on a cup floor only where its circle passes over that flat disc.
        overlaps.append(floor - abs(diameter / 2 - distance))
    if min(overlaps) <= 0:
        raise ValueError("The roll rim must rest on the floor of each cup")
    if not isclose(feet[0][0][1], feet[1][0][0], abs_tol=1e-5):
        raise ValueError("The two cups must stay joined at their rims")
    if not isclose(axis_x, feet[0][0][1], abs_tol=1e-5) or not isclose(axis_x, start[0], abs_tol=1e-5):
        raise ValueError("The roll must stand on the middle of the joined feet")
    height = max(limit[2][1] for limit in limits) - base
    if not isclose(height, d["cup_depth"] + d["roll_length"], abs_tol=1e-4):
        raise ValueError("The roll robot misses its height")
    footprint = [(min(limit[axis][0] for limit in limits), max(limit[axis][1] for limit in limits)) for axis in (0, 1)]
    return footprint, height, min(overlaps)


def _large_map(d: dict, finishes: tuple) -> tuple:
    """Lay four A4 sheets two by two and draw the same map with larger squares.

    Args:
        d: Lab dimensions in centimetres.
        finishes: Materials for the paper and the ink.

    Returns:
        The paper, its line bounds and the centre of the start square with the paper top.

    Examples:
        >>> paper, edges, start = _large_map(d, (white, ink))  # doctest: +SKIP
    """
    white, ink = finishes
    width, length = d["a4"]
    thick, cell = d["thickness"], d["large_cell"]
    paper = box("Large map", (LARGE_MAP_X, 0, thick / 2), (2 * width, 2 * length, thick), white, thick / 4)
    lines = _grid((LARGE_MAP_X, 0), cell, thick, d["line"], ink)
    edges = _line_edges(lines, evaluated_box_bounds(paper))
    for part in [paper, *lines[0], *lines[1]]:
        part.hide_render = True
        part.hide_set(True)
    return paper, edges, (LARGE_MAP_X - cell, -cell, thick)


def _roll_robots(d: dict, finishes: tuple) -> None:
    """Run the same rows with the roll robot on the larger map for the narrowest and widest parts.

    The same cards give the same squares as the card robot by construction, so only the fit is checked.

    Args:
        d: Lab dimensions in centimetres.
        finishes: Materials for the paper, the ink, the roll and the cups.

    Raises:
        ValueError: If the robot covers a line on any square it enters.

    Examples:
        >>> _roll_robots(d, (white, ink, card, pulp))  # doctest: +SKIP
    """
    white, ink, card, pulp = finishes
    cell = d["large_cell"]
    _, edges, start = _large_map(d, (white, ink))
    for sizes in product(d["roll_diameters"], d["cup_widths"]):
        parts = _roll_robot(d, start, sizes, (card, pulp))
        footprint, height, overlap = _check_robot(d, parts, start, sizes)
        ends = []
        clearance = cell
        for second, _ in ROUTES:
            _, end, visited = _walk(second)
            clearance = min(clearance, _clearance(footprint, edges, visited, cell))
            ends.append(f"{second} {end}")
        if clearance <= 0:
            raise ValueError("The roll robot must fit inside every square it enters")
        for part in parts:
            part.hide_render = True
            part.hide_set(True)
        print(
            f"Roll robot, {sizes[0]} cm roll on {sizes[1]} cm cups: height {height:.3f} cm, footprint "
            f"{footprint[0][1] - footprint[0][0]:.2f} × {footprint[1][1] - footprint[1][0]:.2f} cm, "
            f"{overlap:.2f} cm rim over each cup floor, clearance {clearance:.3f} cm, ends {', '.join(ends)}"
        )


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
    roll = material("Grey toilet-roll card", (0.58, 0.50, 0.40), (18, 18, 18), 0.012)
    tape = material("Paper tape", (0.93, 0.78, 0.36), (30, 30, 30), 0.004)
    pulp = material("Grey egg-carton pulp", (0.55, 0.53, 0.48), (20, 20, 20), 0.015)
    box("Table", (0, 0, -1), (160, 160, 2), table, 0.1)
    centre = -2 * (card + gap)
    paper = box("Map", (centre, 0, thick / 2), (sheet, sheet, thick), white, thick / 4)
    lines = _grid((centre, 0), cell, thick, line, ink)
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
    start_ring = [(cos(i * pi / 16) * cell * 0.45, sin(i * pi / 16) * cell * 0.45) for i in range(32)]
    _mark("Start circle", (robot_x, robot_y, thick + 0.003), start_ring, ink)
    _mark("Start centre", (robot_x, robot_y, thick + 0.004), [(x * 0.92, y * 0.92) for x, y in start_ring], white)
    robot = _standing_robots(d, (robot_x, robot_y, thick), (roll, mint, ink, white, tape))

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
    # The optional big robot walks its own larger map with the same cards, so it stays out of the opening render.
    _roll_robots(d, (white, ink, roll, pulp))
    light((-20, 15, 35), (0, 0, 0), 18000, 21)
    light((24, -20, 30), (0, 0, 0), 9000, 28)
