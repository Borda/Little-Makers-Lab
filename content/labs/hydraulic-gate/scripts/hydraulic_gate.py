"""Check the travel, stop margin, bearing and lane clearance of the tabletop gate.

Purpose: Model a downward output plunger acting on the short end of a folded barrier that turns on a skewer through the
    box, with a loaded toy car waiting in front of it.
Scope: Dimensions are in centimetres except the marked syringe volumes. Heights start at the top of the base. The flat
    plunger pad meets the tilted barrier at its edge nearest the axle, so the check uses that contact. Clearances use an
    ideal liquid stroke and a stiff barrier. Air, friction, flexible tubing and glued joints need a bench trial.
Usage: Run make model hydraulic-gate or make lab hydraulic-gate from the project root.
Outputs: Show the closed gate in the studio and print the clearance and the margin above the base at each setting.
Failure: Raise ValueError if a load clears the closed gate, the barrier meets the base early or two parts collide.
Used by: The illustrated standalone lab, chapter and book through tools/studio.py.
"""

from itertools import pairwise
from math import cos, degrees, isclose, pi, sin, tan

from basin import molded_basin
from geometry import mesh_object, plan_stroke, smooth_cylinder
from liquids import clear_wall, liquid
from studio import box, dimensions, light, material


def _angle(stroke: float, d: dict) -> float:
    """Return the tilt at which the pad has pushed the top of the barrier down by one stroke."""
    lever, half = d["contact"] - d["pad"][0], d["barrier"][2] / 2
    low, high = 0.0, 1.0
    for _ in range(60):
        mid = (low + high) / 2
        low, high = (mid, high) if lever * tan(mid) + half * (1 - 1 / cos(mid)) < stroke else (low, mid)
    return low


def _check_travel(d: dict) -> float:
    """Compare the gap at the near lane edge with the load and return the output stroke at the start."""
    area = pi * (d["bore"] / 2) ** 2
    centre, half = d["axle"][1], d["barrier"][2] / 2

    def margin(angle):
        return centre - d["short_arm"] * sin(angle) - half * cos(angle)

    gaps = []
    for ml in d["trials_ml"]:
        angle = _angle(ml / area, d)
        gaps.append(centre + d["lane"][0] * tan(angle) - half / cos(angle))
        if margin(angle) <= 0:
            raise ValueError("The short end must stay above the base at each marked setting")
        print(
            f"{ml} ml from A: barrier turned {degrees(angle):.1f}°, gap {gaps[-1] * 10:.1f} mm at the lane edge, "
            f"short end {margin(angle) * 10:.1f} mm above the base."
        )
    low, high = d["load_height"]
    closed = centre - half
    if not isclose(closed, d["rest"][1]):
        raise ValueError("The closed barrier must lie level on D")
    if not closed < gaps[0] < low <= gaps[1] < high < gaps[2]:
        raise ValueError("The load must hit the closed gate and its height must change the first setting that clears")
    ml = d["trials_ml"][-1]
    while margin(_angle(ml / area, d)) > 0:
        ml += 0.01
    print(f"Closed gate {closed:.2f} cm. The short end meets the base after {ml:.2f} ml from A.")
    return (d["primed_ml"] - d["start_ml"]) / area


def _tube(name, path, radius, finish):
    """Sweep a round section along a planar route in the xz plane."""
    sides = 20
    vertices, faces = [], []
    for i, (x, y, z) in enumerate(path):
        a, b = path[max(i - 1, 0)], path[min(i + 1, len(path) - 1)]
        dx, dz = b[0] - a[0], b[2] - a[2]
        n = (dx * dx + dz * dz) ** 0.5
        for k in range(sides):
            u, v = radius * cos(2 * pi * k / sides), radius * sin(2 * pi * k / sides)
            vertices.append((x + u * dz / n, y + v, z - u * dx / n))
    for i in range(len(path) - 1):
        for k in range(sides):
            a, b = i * sides + k, i * sides + (k + 1) % sides
            faces.append((a, b, b + sides, a + sides))
    part = mesh_object(name, vertices, faces, finish)
    for face in part.data.polygons:
        face.use_smooth = True


def _syringe(name, x, y, tip, way, stroke, wings, tapes, d, m):
    """Place one syringe.

    way is 1 for a tip pointing down and -1 for a tip pointing up. wings is the size of the wings along x and y. Each
    tape is given by its distance from the tip.
    """
    r = d["bore"] / 2
    face = -d["support"][1] / 2

    def solid(part, start, end, radius, finish):
        smooth_cylinder(f"{name} {part}", (x, y, tip + way * (start + end) / 2), radius, end - start, finish, sides=48)

    zero, base, top = d["barrel_zero"], d["barrel_base"], d["barrel_top"]
    level = zero + stroke
    pad = level + d["shaft_length"]
    thick = d["wings"][2]
    solid("tip", 0, base, d["tip_od"] / 2, m["clear"])
    solid("barrel", base, top, r + d["barrel_wall"], m["clear"])
    box(f"{name} wings", (x, y, tip + way * (top + thick / 2)), (*wings, thick), m["clear"], 0.08)
    solid("water", base + 0.12, level, r - 0.02, m["water"])
    solid("seal", level, level + 0.28, r, m["rubber"])
    box(f"{name} plunger rod", (x, y, tip + way * (level + pad) / 2), (0.55, 0.55, pad - level), m["plunger"], 0.04)
    solid("pad", pad, pad + d["pad"][1], d["pad"][0], m["plunger"])
    for ml in range(1, 11):
        z = tip + way * (zero + ml / (pi * r * r))
        box(f"{name} mark", (x, y - r - d["barrel_wall"], z), (0.6, 0.025, 0.035), m["ink"], 0.005)
    for along, foot, height in tapes:
        wrap = [(x - foot - 1.2, face - height - 0.02), (x - foot, face - height - 0.02), (x - r - 0.12, y)]
        wrap += [(x + (r + 0.12) * sin(a), y - (r + 0.12) * cos(a)) for a in (i * pi / 24 for i in range(-11, 12))]
        wrap += [(x + r + 0.12, y), (x + foot, face - height - 0.02), (x + foot + 1.2, face - height - 0.02)]
        z = tip + way * along
        points = [(px, py, z + dz) for px, py in wrap for dz in (-0.45, 0.45)]
        faces = [(i, i + 2, i + 3, i + 1) for i in range(0, len(points) - 2, 2)]
        mesh_object(f"{name} tape strip", points, faces, m["tape"])


def _car(x, y, d, m):
    """Build a 7 cm toy car with two bricks, nose towards the gate."""
    box("Toy car body", (x, y, 0.95), (2.7, 7, 0.95), m["red"], 0.25)
    box("Toy car cabin", (x, y - 0.3, 1.9), (2.1, 3.4, 1.15), m["red"], 0.3)
    box("Toy car windscreen", (x, y + 1.36, 1.93), (1.6, 0.12, 0.6), m["glass"], 0.05)
    box("Toy car rear window", (x, y - 1.98, 1.93), (1.6, 0.12, 0.6), m["glass"], 0.05)
    for side in (-1, 1):
        box("Toy car lamp", (x + side * 0.9, y + 3.49, 1.05), (0.42, 0.06, 0.3), m["lamp"], 0.03)
        for end in (-2.1, 2.1):
            wheel = smooth_cylinder("Toy car wheel", (x + side * 1.2, y + end, 0.62), 0.62, 0.5, m["rubber"], sides=40)
            wheel.rotation_euler.y = pi / 2
    top = 2.475
    for finish in (m["yellow"], m["blue"]):
        box("Building brick", (x, y - 0.3, top + 0.48), (1.6, 1.6, 0.96), finish, 0.04)
        for dx in (-0.4, 0.4):
            for dy in (-0.4, 0.4):
                smooth_cylinder("Brick stud", (x + dx, y - 0.3 + dy, top + 1.04), 0.24, 0.17, finish, sides=24)
        top += 0.96
    if not d["load_height"][0] < top < d["load_height"][1]:
        raise ValueError("The illustrated load must be 4 to 5 cm tall")


def _finishes() -> dict:
    """Name the finishes shared by the syringes, the car and the gate."""
    clear = material("Clear dispenser plastic", (0.63, 0.90, 0.98), (1, 1, 1), 0, 0.14)
    clear_wall(clear)
    water = material("Water in the gate", (0.035, 0.32, 0.70), (1, 1, 1), 0, 0.19)
    liquid(water, (0.48, 0.82, 0.98), ripple=0)
    return {
        "clear": clear,
        "water": water,
        "tape": material("Yellow plastic tape", (0.98, 0.73, 0.24), (12, 12, 12), 0.001, 0.35),
        "plunger": material("White plunger plastic", (0.80, 0.84, 0.86), (1, 1, 1), 0, 0.3),
        "rubber": material("Dark rubber", (0.03, 0.034, 0.038), (2, 2, 2), 0.002),
        "ink": material("Graduation ink", (0.022, 0.032, 0.038), (1, 1, 1), 0),
        "red": material("Red toy plastic", (0.72, 0.06, 0.04), (1, 1, 1), 0, 0.25),
        "glass": material("Pale window plastic", (0.62, 0.80, 0.88), (1, 1, 1), 0, 0.2),
        "lamp": material("Cream lamp plastic", (0.95, 0.88, 0.62), (1, 1, 1), 0, 0.3),
        "yellow": material("Yellow brick plastic", (0.95, 0.62, 0.08), (1, 1, 1), 0, 0.25),
        "blue": material("Blue brick plastic", (0.08, 0.33, 0.72), (1, 1, 1), 0, 0.25),
        "board": material("Corrugated cardboard", (0.80, 0.60, 0.36), (13, 7, 3), 0.006),
    }


def _along_y(name, x, z, near, far, radius, finish):
    """Lay a round bar towards the reader."""
    bar = smooth_cylinder(name, (x, (near + far) / 2, z), radius, far - near, finish, sides=32)
    bar.rotation_euler.x = pi / 2


def _gate(d, y, m):
    """Hang the closed barrier on its axle and rest its long end on D."""
    long, width, high, card = d["barrier"]
    centre = d["axle"][1]
    middle = long / 2 - d["short_arm"]
    white = material("White card barrier", (0.93, 0.92, 0.88), (8, 8, 8), 0.002)
    red = material("Red printed stripe on card", (0.78, 0.09, 0.06), (8, 8, 8), 0.002)
    for side in (-1, 1):
        box("Barrier face", (middle, y, centre + side * (high - card) / 2), (long, width, card), white, 0.01)
        box("Barrier side", (middle, y + side * (width - card) / 2, centre), (long, card, high), white, 0.01)
    for start in (1.5, 4.5, 7.5, 10):
        wide = 1 if start == 10 else 1.5
        box("Barrier stripe", (start + wide / 2, y, centre), (wide, width + 0.02, high + 0.02), red, 0.02)
    box("Coin in the end", (9.6, y, centre), (d["coin"][0], d["coin"][0], d["coin"][1]), m["ink"], 0.05)
    for turn in (-0.35, 0.35):
        plan_stroke(
            "Cross for the pad",
            (-d["contact"] - 0.35, y - turn),
            (-d["contact"] + 0.35, y + turn),
            centre + high / 2 + 0.01,
            m["ink"],
            0.1,
        )
    # The skewer sits in both walls of the box. The straw in the barrier turns on it.
    face = -d["support"][1] / 2
    straw, reach = d["straw"]
    blue = material("Blue paper straw", (0.10, 0.36, 0.68), (3, 3, 3), 0.001)
    wood = material("Bamboo skewer", (0.76, 0.55, 0.28), (3, 9, 3), 0.002)
    near = face - 0.05 - reach
    _along_y("Straw in the barrier", 0, centre, near, face - 0.05, straw / 2, blue)
    ends = (near - 0.9, near - 0.9 + d["skewer"][1])
    _along_y("Skewer axle", 0, centre, *ends, d["skewer"][0] / 2, wood)
    _along_y("Tape ring at the near end", 0, centre, near - 0.7, near - 0.05, 0.38, m["tape"])
    _along_y("Tape ring at the far end", 0, centre, -face + 0.05, -face + 0.7, 0.38, m["tape"])
    if ends[1] < -face + 0.7:
        raise ValueError("The skewer must reach through both walls and both tape rings")
    if d["straw"][0] >= high or d["skewer"][0] >= straw:
        raise ValueError("The straw must fit the barrier and turn on the skewer")

    side, height, foot = d["rest"]
    left = d["rest_left"]
    for dx, dy, size in (
        (0.02, side / 2, (0.04, side, height)),
        (side - 0.02, side / 2, (0.04, side, height)),
        (side / 2, 0.02, (side, 0.04, height)),
        (side / 2, side - 0.02, (side, 0.04, height)),
    ):
        box("Wall of D", (left + dx, y - side / 2 + dy, height / 2), size, white, 0.01)
    for dx, dy, size in (
        (-foot / 2, side / 2, (foot, side, 0.04)),
        (side + foot / 2, side / 2, (foot, side, 0.04)),
        (side / 2, -foot / 2, (side, foot, 0.04)),
        (side / 2, side + foot / 2, (side, foot, 0.04)),
    ):
        box("Foot of D", (left + dx, y - side / 2 + dy, 0.02), size, white, 0.01)


def _hose(d, tip_a, tip_b, y, m):
    """Join both tips by two half turns whose height follows from the tube length."""
    xa, xb = -d["a_centre"], -d["contact"]
    r = (xb - xa) / 4
    mouth_a, mouth_b = tip_a + d["tip_insertion"], tip_b - d["tip_insertion"]
    rise = (d["tube_length"] - 2 * pi * r - mouth_a + mouth_b) / 2
    low = (mouth_a + mouth_b - rise) / 2 - 1.2
    high = low + rise
    if not (low < tip_a and high > tip_b and low - r > 0.5 and high + r + d["tube_od"] / 2 < d["support"][2]):
        raise ValueError("The tube must bend beyond both tips and stay on the face of the box")
    path = [(xa, y, mouth_a)]
    path += [(xa + r - r * cos(a), y, low - r * sin(a)) for a in (i * pi / 48 for i in range(49))]
    path += [(xb - r - r * cos(a), y, high + r * sin(a)) for a in (i * pi / 48 for i in range(49))]
    path.append((xb, y, mouth_b))
    length = sum(((a[0] - b[0]) ** 2 + (a[2] - b[2]) ** 2) ** 0.5 for a, b in pairwise(path))
    if not isclose(length, d["tube_length"], abs_tol=0.02):
        raise ValueError("The drawn tube must match its cut length")
    print(f"Tube {length:.2f} cm, bend radius {r:.2f} cm, lowest point {low - r:.2f} cm, tip of B at {tip_b:.2f} cm.")
    _tube("Water inside tube", path, d["tube_id"] / 2, m["water"])
    _tube("Clear tube", path, d["tube_od"] / 2, m["clear"])


def assemble() -> None:
    """Check all settings and show the closed barrier with a waiting car in the studio."""
    d = dimensions()
    start = _check_travel(d)
    m = _finishes()
    width, depth, tall = d["support"]
    front = -depth / 2
    y = front - d["standoff"]
    long, wide, high, _ = d["barrier"]
    gate_y = front - 0.3 - wide / 2
    right = d["axle"][0]
    side, _, foot = d["rest"]
    if not gate_y - wide / 2 < y - d["pad"][0] or d["pad"][0] > d["standoff"]:
        raise ValueError("The pad must land on the barrier and slide clear of the box")
    if right + 1 >= d["lane"][0] or d["rest_left"] < d["lane"][1]:
        raise ValueError("The lane must run between the box and D")
    if d["rest_left"] + side > long - d["short_arm"]:
        raise ValueError("The long end must cover D")

    # A wing of A rests on the top edge of the box. The pad of B rests on the closed barrier.
    tip_a = tall - d["barrel_top"]
    top = d["axle"][1] + high / 2
    tip_b = top + d["barrel_zero"] + start + d["shaft_length"] + d["pad"][1]
    wings_b = tip_b - d["barrel_top"]
    area = pi * (d["bore"] / 2) ** 2
    span, across, thick = d["wings"]
    if tip_b >= tall or wings_b - thick < top:
        raise ValueError("B must fit on the box with its wings above the barrier")
    xa, xb = -d["a_centre"], -d["contact"]
    # Wings of B point left and right under the blocks, wings of A towards the box and the reader.
    wide_b, high_b, deep_b = d["block"]
    inner = d["block_gap"] / 2
    grip = span / 2 - inner
    if inner < d["bore"] / 2 + d["barrel_wall"] or grip < 0.3 or d["standoff"] - across / 2 > deep_b - 0.3:
        raise ValueError("The barrel must fit between the blocks and its wings must hook under them")
    print(f"Wings of B at {wings_b:.2f} cm, hooked {grip:.2f} cm under each block.")
    _syringe("A", xa, y, tip_a, 1, d["start_ml"] / area, (across, span), ((1.65, 1, 0), (6, 1, 0)), d, m)
    _syringe("B", xb, y, tip_b, -1, start, (span, across), ((2.0, 1, 0), (5.2, inner + 0.3, deep_b)), d, m)
    for way in (-1, 1):
        at = (xb + way * (inner + wide_b / 2), front - deep_b / 2, wings_b + 0.01 + high_b / 2)
        box("Block above a wing", at, (wide_b, deep_b, high_b), m["board"], 0.03)
    if xb + inner + wide_b > right or wings_b + high_b > tall:
        raise ValueError("The blocks must fit on the box")
    _hose(d, tip_a, tip_b, y, m)

    _gate(d, gate_y, m)
    car_y = gate_y - wide / 2 - 1.5 - 3.5
    _car(sum(d["lane"]) / 2, car_y, d, m)
    teal = material("Dark teal box", (0.062, 0.27, 0.24), (5, 5, 5), 0.004)
    box("Support box", (right - width / 2, 0, tall / 2), d["support"], teal, 0.12)
    base_l, base_w, board = d["base"]
    x0, y0 = d["base_corner"]
    box("Corrugated base", (x0 + base_l / 2, y0 + base_w / 2, -board / 2), d["base"], m["board"], 0.05)
    if right - width < x0 or -front > y0 + base_w or d["rest_left"] + side + foot > x0 + base_l:
        raise ValueError("The base must carry the box and D")
    for x in d["lane"]:
        plan_stroke("Lane edge", (x, y0 + 0.1), (x, y0 + base_w - 0.1), 0.01, m["ink"], 0.15)
    box("Tape along the box", (right - width / 2, front - 0.01, 1.2), (width, 0.02, 2.4), m["tape"], 0)
    box("Tape on the base", (right - width / 2, front - 1.2, 0.012), (width, 2.4, 0.02), m["tape"], 0)
    tray_w, tray_d = d["tray"]
    if base_l + 1 > tray_w or base_w + 1 > tray_d:
        raise ValueError("The tray must hold the base")
    tray = material("Blue-grey molded plastic", (0.15, 0.26, 0.35), (3, 3, 3), 0, 0.23)
    spill_tray = molded_basin(tray_w + 1, tray_d + 1, 0.44, 0.22, 0.78, 1.8, tray)
    spill_tray.location = (x0 + base_l / 2, y0 + base_w / 2, -0.44 - board)
    table = material("Warm grey tabletop", (0.69, 0.58, 0.50), (4, 8, 4), 0.006)
    box("Table", (0, 0, -0.94 - board), (300, 300, 1), table, 0)
    light((-20, -32, 39), (-3, 0, 8), 13000, 25)
    light((25, -10, 31), (-3, 0, 8), 7100, 19)
