"""Model a square card frame with folded hinges and two diagonal tape ties, plus the optional toothpick cube.

Purpose: Check the card folds, the span of each tie and the grip available at its ends. For the optional
    toothpick cube, check how far each stick enters its clay ball, the room between sticks inside a ball and
    which braced faces stop the top from leaning.
Scope: Use centimetres from the lab's prepared geometry. The creases and tape folds are ideal sharp corners.
    A geometric comparison of corner distances tests which tie would tighten during a sideways shift.
    The cube's clay joints are treated as free hinges and its sticks as straight rods of fixed length.
    It cannot predict how far real card or clay will move, how tightly a child holds it or whether the tape will stick.
Usage: Run make model triangle-brace or make render triangle-brace at the repository root.
Outputs: Populate the Blender scene with the crossed frame and report the measurements for all three stages.
    The braced toothpick cube stands beside it, hidden from renders, and its checks are reported too.
Failure: Raise ValueError on an invalid fit before the studio saves the scene.
Used by: The shared Blender studio for this lab's preview and illustrated opening.
"""

from itertools import combinations
from math import hypot, sqrt

import bpy
from geometry import check_length, mesh_bounds, segment_gap, smooth_cylinder
from mathutils import Vector
from studio import box, dimensions, light, material

# Each stick end must stay at least this deep inside its clay ball.
MIN_GRIP = 0.4
# Hypothetical sideways shift of the top in centimetres, as in the card check.
SHIFT = 1
# Thickness of the sheet under the frame.
PAPER = 0.01
# Wall i joins plan corners i and i + 1, counted anticlockwise from the front left seen from above.
WALLS = ("front", "right", "back", "left")
PLAN = ((0, 0), (1, 0), (1, 1), (0, 1))
# The child compares the cube with no braces, the front and back walls braced, then all four walls.
VARIANTS = {"no braces": (), "front and back": (0, 2), "four walls": (0, 1, 2, 3)}
# Expected lean to the right (x) and away from the child (y) with the bottom held on the table.
EXPECTED = {"no braces": (True, True), "front and back": (False, True), "four walls": (False, False)}
TOLERANCE = 1e-9


def _corners(part):
    """Read a finished box in scene coordinates after applying its transforms."""
    part = part.evaluated_get(bpy.context.evaluated_depsgraph_get())
    return [part.matrix_world @ Vector(vertex) for vertex in part.bound_box]


def _tie(d, ends, layer, tape):
    """Clip the diagonal strip to the square rim and fold its tails down both outer faces."""
    width, thickness = d["tape_width"], d["tape_thickness"]
    span = (ends[1] - ends[0]).length
    tail = (d["tape_length"] - span) / 2
    if not width <= tail <= d["height"]:
        raise ValueError("Allow at least one tape width at each end without reaching below the table")

    # A strip at 45 degrees reaches this far along each edge from the corner.
    edge = width / sqrt(2)
    top = []
    for corner in ends:
        x, y, z = corner
        sx, sy = (1 if x > 0 else -1), (1 if y > 0 else -1)
        high = z + layer * thickness
        section = [(x - sx * edge, y, high), (x, y, high), (x, y - sy * edge, high)]
        top.extend(section if sx != sy else reversed(section))
        for axis, sign in enumerate((sx, sy)):
            centre = [x - sx * edge / 2, y - sy * edge / 2, high - tail / 2]
            centre[axis] = corner[axis] + sign * thickness / 2
            size = [edge, edge, tail]
            size[axis] = thickness
            tab = _corners(box("Tape folded outside", centre, size, tape, 0))
            check_length("Wall contact", min(sign * v[axis] for v in tab), abs(corner[axis]))
            check_length("Rim contact", max(v.z for v in tab), high)
            check_length("Tape tail", high - min(v.z for v in tab), tail)

    mesh = bpy.data.meshes.new("Diagonal")
    mesh.from_pydata(top, [], [tuple(range(6))])
    mesh.update()
    tie = bpy.data.objects.new("Crossing tape", mesh)
    bpy.context.collection.objects.link(tie)
    mesh.materials.append(tape)
    solid = tie.modifiers.new("Tape thickness", "SOLIDIFY")
    solid.thickness = thickness
    solid.offset = 1
    finished = tie.evaluated_get(bpy.context.evaluated_depsgraph_get())
    vertices = [v.co for v in finished.data.vertices]
    check_length("Tie underside", min(v.z for v in vertices), d["height"] + layer * thickness)
    for end in ends:
        check_length("Corner alignment", min((v.xy - end.xy).length for v in vertices), 0)
    check_length("Tie span", max((a.xy - b.xy).length for a in vertices for b in vertices), span)
    print(f"{layer + 1} tie(s): span {span:.3f} cm, grip {tail:.3f} cm per end")


def _null_space(rows: list[list[float]], size: int) -> list[list[float]]:
    """Solve rows · v = 0 by Gauss-Jordan elimination and return one vector per free unknown."""
    matrix = [list(row) for row in rows]
    pivots: list[int] = []
    for column in range(size):
        rank = len(pivots)
        best = max(range(rank, len(matrix)), key=lambda i: abs(matrix[i][column]), default=None)
        if best is None or abs(matrix[best][column]) < TOLERANCE:
            continue
        matrix[rank], matrix[best] = matrix[best], matrix[rank]
        lead = matrix[rank][column]
        matrix[rank] = [value / lead for value in matrix[rank]]
        for i, row in enumerate(matrix):
            if i != rank and abs(row[column]) > TOLERANCE:
                matrix[i] = [x - row[column] * y for x, y in zip(row, matrix[rank], strict=True)]
        pivots.append(column)
    basis = []
    for column in (c for c in range(size) if c not in pivots):
        vector = [0.0] * size
        vector[column] = 1.0
        for i, pivot in enumerate(pivots):
            vector[pivot] = -matrix[i][column]
        basis.append(vector)
    return basis


def _free_motions(points: dict, bars: list, fixed: set, flat: bool = False) -> list[dict]:
    """List independent small motions of the unheld balls that keep every stick the same length."""
    free = [key for key in points if key not in fixed]
    index = {key: 3 * i for i, key in enumerate(free)}
    rows = []
    for a, b in bars:
        row = [0.0] * (3 * len(free))
        for node, sign in ((a, 1), (b, -1)):
            if node in index:
                for axis in range(3):
                    row[index[node] + axis] += sign * (points[a][axis] - points[b][axis])
        rows.append(row)
    if flat:
        # The table stops a square lying flat from lifting.
        for node in free:
            row = [0.0] * (3 * len(free))
            row[index[node] + 2] = 1.0
            rows.append(row)
    return [{key: Vector(v[index[key] : index[key] + 3]) for key in free} for v in _null_space(rows, 3 * len(free))]


def _leans(motions: list[dict], axis: int) -> bool:
    """Report whether any allowed motion moves a free ball along the axis."""
    return any(abs(move[axis]) > TOLERANCE for motion in motions for move in motion.values())


def _brace(wall: int) -> tuple:
    """Run each wall's brace from its lower left to its upper right corner seen from outside.

    Every ball then holds exactly one brace.
    """
    return (wall, 0), ((wall + 1) % 4, 1)


def _cube_bars(walls: tuple) -> list:
    """List the twelve toothpick edges and the braces of the chosen walls."""
    rings = [((i, level), ((i + 1) % 4, level)) for level in (0, 1) for i in range(4)]
    return rings + [((i, 0), (i, 1)) for i in range(4)] + [_brace(wall) for wall in walls]


def _cube_nodes(side: float, origin: Vector, top: Vector) -> dict:
    """Place the bottom balls on the table and the top balls at the given offset from each."""
    nodes = {}
    for i, (x, y) in enumerate(PLAN):
        nodes[i, 0] = origin + Vector((x * side, y * side, 0))
        nodes[i, 1] = nodes[i, 0] + top
    return nodes


def _check_rigidity(side: float) -> None:
    """Check which pushes each braced version can still follow when the clay corners act as hinges."""
    nodes = _cube_nodes(side, Vector(), Vector((0, 0, side)))
    square = [(a, b) for a, b in _cube_bars(()) if a[1] == b[1] == 0]
    front = {(0, 0), (1, 0)}
    bare = _free_motions(nodes, square, front | {key for key in nodes if key[1]}, flat=True)
    braced = _free_motions(nodes, [*square, ((0, 0), (2, 0))], front | {key for key in nodes if key[1]}, flat=True)
    if not _leans(bare, 0) or braced:
        raise ValueError("A held square must lean sideways until one stiff brace crosses it")
    print(f"Toothpick square: leans sideways without a brace, {len(braced)} free motions with one")
    bottom = {key for key in nodes if not key[1]}
    for name, walls in VARIANTS.items():
        motions = _free_motions(nodes, _cube_bars(walls), bottom)
        right, away = _leans(motions, 0), _leans(motions, 1)
        if (right, away) != EXPECTED[name]:
            raise ValueError(f"Cube with {name}: expected lean {EXPECTED[name]}, found {(right, away)}")
        print(f"Cube with {name}: {len(motions)} free motions, leans right {right}, leans away {away}")


def _check_shift(side: float) -> None:
    """Compare the brace lengths a 1 cm shift of the top would need while the uprights keep their length."""
    drop = Vector((0, 0, sqrt(side**2 - SHIFT**2)))
    square = _cube_nodes(side, Vector(), Vector((0, 0, side)))
    resting = (square[_brace(0)[1]] - square[_brace(0)[0]]).length
    for axis, direction in enumerate(("right", "away")):
        shift = Vector((SHIFT if axis == 0 else 0, SHIFT if axis == 1 else 0, 0))
        nodes = _cube_nodes(side, Vector(), drop + shift)
        lengths = []
        for wall, name in enumerate(WALLS):
            a, b = _brace(wall)
            length = (nodes[b] - nodes[a]).length
            along = abs((Vector(PLAN[(wall + 1) % 4]) - Vector(PLAN[wall])).dot(shift.xy)) > 0
            if not along:
                check_length(f"{name.title()} brace across a shift {direction}", length, resting)
            elif abs(length - resting) < TOLERANCE:
                raise ValueError(f"The {name} brace must change length during a shift {direction}")
            lengths.append(f"{name} {length:.3f}")
        print(f"Top shifted 1 cm {direction}: brace spans {', '.join(lengths)} cm (square {resting:.3f} cm)")


def _corner_margin(d: dict, toothpick: float) -> tuple[float, float]:
    """Return the brace grip and the narrowest gap between sticks in a corner ball for one toothpick length."""
    radius = d["ball_diameter"] / 2
    edge_gap = radius - d["toothpick_depth"]
    side = toothpick + 2 * edge_gap
    brace_gap = (side * sqrt(2) - d["brace_length"]) / 2
    sticks = [(Vector(axis), edge_gap, d["toothpick_diameter"]) for axis in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
    sticks.append((Vector((1, 0, 1)).normalized(), brace_gap, d["skewer_diameter"]))
    margin = min(
        segment_gap(u * g, u * radius, w * h, w * radius) - (a + b) / 2
        for (u, g, a), (w, h, b) in combinations(sticks, 2)
    )
    return radius - brace_gap, margin


def _stick(name: str, ends: tuple, length: float, diameter: float, finish) -> tuple[float, float]:
    """Centre a stick between two ball centres and measure how deep its mesh reaches into each ball."""
    a, b = ends
    axis = (b - a).normalized()
    part = smooth_cylinder(name, (a + b) / 2, diameter / 2, length, finish, sides=16)
    part.rotation_euler = axis.to_track_quat("Z", "Y").to_euler()
    part.hide_render = True
    bpy.context.view_layer.update()
    finished = part.evaluated_get(bpy.context.evaluated_depsgraph_get())
    reach = [(finished.matrix_world @ v.co - a).dot(axis) for v in finished.data.vertices]
    check_length(f"{name} length", max(reach) - min(reach), length)
    return min(reach), (b - a).length - max(reach)


def _cube_sticks(d: dict, nodes: dict) -> dict:
    """Fit the toothpicks and the four wall braces, then list the stick ends inside every ball."""
    radius = d["ball_diameter"] / 2
    wood = material("Pale toothpick wood", (0.86, 0.7, 0.45), (40, 40, 4), 0.002)
    skewer = material("Skewer wood", (0.78, 0.55, 0.28), (40, 40, 4), 0.002)
    inside: dict[tuple, list] = {key: [] for key in nodes}
    for i, (a, b) in enumerate(_cube_bars(VARIANTS["four walls"])):
        brace = i >= 12
        length = d["brace_length" if brace else "toothpick_length"]
        diameter = d["skewer_diameter" if brace else "toothpick_diameter"]
        gaps = _stick(
            "Brace" if brace else "Toothpick", (nodes[a], nodes[b]), length, diameter, skewer if brace else wood
        )
        axis = (nodes[b] - nodes[a]).normalized()
        for key, gap, direction in ((a, gaps[0], axis), (b, gaps[1], -axis)):
            if not 0 < gap <= radius - MIN_GRIP:
                raise ValueError(f"Each stick end must stop short of the ball centre and grip {MIN_GRIP} cm of clay")
            inside[key].append((direction, gap, diameter, brace))
    return inside


def _cube_balls(d: dict, nodes: dict, inside: dict) -> list:
    """Shape a clay ball at every corner and check that its sticks keep clear of one another."""
    radius = d["ball_diameter"] / 2
    clay = material("Orange modelling clay", (0.85, 0.32, 0.12), (3, 3, 3), 0.01, 0.8)
    balls = []
    for key, centre in nodes.items():
        bpy.ops.mesh.primitive_uv_sphere_add(radius=radius, location=centre, segments=32, ring_count=16)
        ball = bpy.context.object
        ball.name = "Clay ball"
        ball.data.materials.append(clay)
        ball.hide_render = True
        balls.append(ball)
        if sorted(brace for *_, brace in inside[key]) != [False, False, False, True]:
            raise ValueError("Each corner ball holds three toothpicks and one brace")
        for (u, g, a, _), (w, h, b, _) in combinations(inside[key], 2):
            if segment_gap(centre + u * g, centre + u * radius, centre + w * h, centre + w * radius) < (a + b) / 2:
                raise ValueError("Two sticks would meet inside a clay ball")
    return balls


def _toothpick_cube(d: dict, origin: Vector) -> None:
    """Build the braced cube beside the card frame, check every joint and hide it from renders."""
    radius = d["ball_diameter"] / 2
    side = d["toothpick_length"] + 2 * (radius - d["toothpick_depth"])
    nodes = _cube_nodes(side, origin + Vector((0, 0, radius)), Vector((0, 0, side)))
    balls = _cube_balls(d, nodes, _cube_sticks(d, nodes))
    check_length("Cube resting on the table", min(mesh_bounds(ball)[2][0] for ball in balls), 0)
    check_length("Cube height", max(mesh_bounds(ball)[2][1] for ball in balls), side + 2 * radius)
    grip, margin = _corner_margin(d, d["toothpick_length"])
    print(f"Toothpick cube: side {side:g} cm between ball centres, outside {side + 2 * radius:g} cm")
    print(
        f"Toothpick grip {d['toothpick_depth']:g} cm, brace grip {grip:.3f} cm, narrowest gap in a ball {margin:.3f} cm"
    )
    # Sweep toothpick lengths in millimetre steps at the same depth to find where the fixed brace still fits.
    fits = []
    for millimetres in range(50, 81):
        grip_at, margin_at = _corner_margin(d, millimetres / 10)
        if MIN_GRIP <= grip_at < radius and margin_at > 0:
            fits.append(millimetres / 10)
    print(f"A {d['brace_length']:g} cm brace fits toothpicks from {min(fits):g} to {max(fits):g} cm at the same depth")
    _check_shift(side)
    _check_rigidity(side)


def _squared_paper(d: dict) -> None:
    """Lay the squared paper under the frame.

    Its lines show how far the back wall leaves the drawn square.
    """
    width, depth = d["paper"]
    grid = d["grid"]
    side = d["length"] / 4
    if min(width, depth) < side + 4 * SHIFT or side % grid or SHIFT % grid:
        raise ValueError("The paper must hold the square with room to move, and its lines must match 6 cm and 1 cm")
    white = material("White paper", (0.93, 0.95, 0.96), (20, 20, 20), 0.001)
    pale = material("Pale blue ink", (0.5, 0.68, 0.8), (20, 20, 20), 0.0)
    box("Squared paper", (0, 0, -PAPER / 2), (width, depth, PAPER), white, 0)
    for axis, (across, along) in enumerate(((width, depth), (depth, width))):
        for i in range(1, round(across / grid)):
            centre, size = [0.0, 0.0, 0.0005], [along, along, 0.001]
            centre[axis], size[axis] = i * grid - across / 2, 0.025
            box("Paper line", tuple(centre), tuple(size), pale, 0)


def assemble() -> None:
    """Check the open frame, then add a single diagonal and its mirror in trial order."""
    d = dimensions()
    side, height, card = d["length"] / 4, d["height"], d["card_thickness"]
    radius, thickness = side / 2, d["tape_thickness"]
    if d["folds"] != [side, 2 * side, 3 * side] or not 0 < card < radius:
        raise ValueError("The folds must divide the strip into four equal walls")
    board = material("Teal cereal box", (0.008, 0.29, 0.32), (19, 19, 14), 0.005)
    tape = material("Yellow masking tape", (1.0, 0.58, 0.02), (23, 23, 23), 0.004)
    corners = []
    for sign in (-1, 1):
        offset = sign * (radius - card / 2)
        wall = box("Front or back", (0, offset, height / 2), (side, card, height), board, 0.008)
        end = box("Side", (offset, 0, height / 2), (card, side - 2 * card, height), board, 0.008)
        outer = sorted((v for v in _corners(wall) if v.z > 0 and sign * v.y > radius - card / 2), key=lambda v: v.x)
        left, right = outer
        check_length("Side length", (left - right).length, side)
        check_length("Side meets fold", max(v.y for v in _corners(end)), radius - card)
        check_length("Rim height", left.z, height)
        corners.extend(outer)
    front_left, front_right, back_left, back_right = corners
    check_length("Square depth", (front_left - back_left).length, side)
    # The short tape wraps the front right joint below the diagonal tabs.
    half = height / 2
    seam = d["tape_width"] / 2
    box("Seam front", (radius - half / 2, -radius - thickness / 2, seam), (half, thickness, d["tape_width"]), tape, 0)
    box("Seam right", (radius + thickness / 2, -radius + half / 2, seam), (thickness, half, d["tape_width"]), tape, 0)

    # Keep both side walls at full length during a hypothetical 1 cm shift.
    depth = sqrt(side**2 - 1)
    diagonal = (back_right - front_left).length
    shorter, longer = hypot(side - 1, depth), hypot(side + 1, depth)
    if not shorter < diagonal < longer:
        raise ValueError("Opposite diagonals must change length in opposite directions")
    print(f"Open frame: side {side:g} cm, diagonals at 1 cm shift {shorter:.3f} cm and {longer:.3f} cm")
    _tie(d, (front_left, back_right), 0, tape)
    _tie(d, (front_right, back_left), 1, tape)
    # The optional toothpick cube stands to the right of the card frame and stays out of every render.
    _toothpick_cube(d, Vector((8, -4, 0)))

    _squared_paper(d)
    surface = material("Pale maple", (0.76, 0.65, 0.51), (0.5, 14, 14), 0.007)
    box("Table", (0, 0, -1 - PAPER), (80, 80, 2), surface, 0)
    for position, power in [((-8, -6, 14), 2400), ((9, 4, 9), 950)]:
        light(position, Vector((0, 0, 1.5)), power, 10)
