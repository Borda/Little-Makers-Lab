"""Check the travel, stop margin and lane clearance of the tabletop gate.

Purpose: Model a downward output plunger acting on the short end of a taped barrier, with a loaded toy car waiting behind it.
Scope: Dimensions are in centimetres except the marked syringe volumes. The flat plunger pad meets the tilted barrier at
    its edge nearest the hinge, so the check uses that contact. Clearances use an ideal liquid stroke and a stiff barrier.
    Air, friction, flexible tubing and the taped joints need a bench trial.
Usage: Run make model hydraulic-gate or make lab hydraulic-gate from the project root.
Outputs: Show the closed gate in the studio and print the clearance and the margin above the tray at each setting.
Failure: Raise ValueError if a load clears the closed gate, the barrier meets the tray early or two parts collide.
Used by: The illustrated standalone lab, chapter and book through tools/studio.py.
"""

from itertools import pairwise
from math import atan, cos, isclose, pi, sin, tan

from basin import molded_basin
from geometry import mesh_object, plan_stroke, smooth_cylinder
from liquids import clear_wall, liquid
from studio import box, dimensions, light, material


def _check_travel(d: dict) -> float:
    """Compare the gap at the near lane edge with the load and return the output stroke at the start."""
    area = pi * (d["bore"] / 2) ** 2
    hinge_z = d["post"][2]
    lever = d["contact"] - d["pad"][0]
    gaps = []
    for ml in d["trials_ml"]:
        angle = atan(ml / area / lever)
        gap = hinge_z + d["lane"][0] * tan(angle)
        margin = hinge_z * cos(angle) - d["short_arm"] * sin(angle)
        if margin <= 0:
            raise ValueError("The short end must stay above the tray at each marked setting")
        gaps.append(gap)
        print(f"{ml} ml from A: gap {gap * 10:.1f} mm at the lane edge, short end {margin * 10:.1f} mm above the tray.")
    low, high = d["load_height"]
    if not hinge_z < gaps[0] < low <= gaps[1] < high < gaps[2]:
        raise ValueError("The load must hit the closed gate and its height must change the first setting that clears")
    print(f"Short end meets the tray after {area * lever * hinge_z / d['short_arm']:.2f} ml from A.")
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


def _syringe(name, x, y, tip, way, stroke, d, m):
    """Place one syringe.

    way is 1 for a tip pointing down and -1 for a tip pointing up.
    """
    r = d["bore"] / 2

    def solid(part, start, end, radius, finish):
        smooth_cylinder(f"{name} {part}", (x, y, tip + way * (start + end) / 2), radius, end - start, finish, sides=48)

    zero, base, top = d["barrel_zero"], d["barrel_base"], d["barrel_top"]
    level = zero + stroke
    pad = level + d["shaft_length"]
    solid("tip", 0, base, d["tip_od"] / 2, m["clear"])
    solid("barrel", base, top, r + d["barrel_wall"], m["clear"])
    solid("wings", top, top + 0.19, r + d["barrel_wall"] + 0.4, m["clear"])
    solid("water", base + 0.12, level, r - 0.02, m["water"])
    solid("seal", level, level + 0.28, r, m["rubber"])
    box(f"{name} plunger rod", (x, y, tip + way * (level + pad) / 2), (0.55, 0.55, pad - level), m["plunger"], 0.04)
    solid("pad", pad, pad + d["pad"][1], d["pad"][0], m["plunger"])
    for ml in range(1, 11):
        z = tip + way * (zero + ml / (pi * r * r))
        box(f"{name} mark", (x, y - r - d["barrel_wall"], z), (0.6, 0.025, 0.035), m["ink"], 0.005)
    for along in (1.65, 6.3):
        wrap = [(x - 1.65, -d["support"][1] / 2 - 0.02), (x - r - 0.12, y)]
        wrap += [(x + (r + 0.12) * sin(a), y - (r + 0.12) * cos(a)) for a in (i * pi / 24 for i in range(-11, 12))]
        wrap += [(x + r + 0.12, y), (x + 1.65, -d["support"][1] / 2 - 0.02)]
        z = tip + way * along
        points = [(px, py, z + dz) for px, py in wrap for dz in (-0.39, 0.39)]
        faces = [(i, i + 2, i + 3, i + 1) for i in range(0, len(points) - 2, 2)]
        mesh_object(f"{name} tape strip", points, faces, m["tape"])


def _car(x, y, d, m):
    """Build a 7 cm toy car with two bricks, nose towards the reader."""
    box("Toy car body", (x, y, 0.95), (2.7, 7, 0.95), m["red"], 0.25)
    box("Toy car cabin", (x, y + 0.3, 1.9), (2.1, 3.4, 1.15), m["red"], 0.3)
    box("Toy car windscreen", (x, y - 1.36, 1.93), (1.6, 0.12, 0.6), m["glass"], 0.05)
    for side in (-1, 1):
        box("Toy car lamp", (x + side * 0.9, y - 3.49, 1.05), (0.42, 0.06, 0.3), m["lamp"], 0.03)
        for end in (-2.1, 2.1):
            wheel = smooth_cylinder("Toy car wheel", (x + side * 1.2, y + end, 0.62), 0.62, 0.5, m["rubber"], sides=40)
            wheel.rotation_euler.y = pi / 2
    top = 2.475
    for finish in (m["yellow"], m["blue"]):
        box("Building brick", (x, y + 0.3, top + 0.48), (1.6, 1.6, 0.96), finish, 0.04)
        for dx in (-0.4, 0.4):
            for dy in (-0.4, 0.4):
                smooth_cylinder("Brick stud", (x + dx, y + 0.3 + dy, top + 1.04), 0.24, 0.17, finish, sides=24)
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
        "tape": material("Yellow masking tape", (0.98, 0.73, 0.24), (12, 12, 12), 0.002),
        "plunger": material("White plunger plastic", (0.80, 0.84, 0.86), (1, 1, 1), 0, 0.3),
        "rubber": material("Dark rubber", (0.03, 0.034, 0.038), (2, 2, 2), 0.002),
        "ink": material("Graduation ink", (0.022, 0.032, 0.038), (1, 1, 1), 0),
        "red": material("Red toy plastic", (0.72, 0.06, 0.04), (1, 1, 1), 0, 0.25),
        "glass": material("Pale window plastic", (0.62, 0.80, 0.88), (1, 1, 1), 0, 0.2),
        "lamp": material("Cream lamp plastic", (0.95, 0.88, 0.62), (1, 1, 1), 0, 0.3),
        "yellow": material("Yellow brick plastic", (0.95, 0.62, 0.08), (1, 1, 1), 0, 0.25),
        "blue": material("Blue brick plastic", (0.08, 0.33, 0.72), (1, 1, 1), 0, 0.25),
    }


def _gate(d, y, m):
    """Stand the striped barrier on post C and rest its long end with a coin on post D."""
    long, width, thick = d["barrier"]
    side, _, height = d["post"]
    card = material("Folded card post", (0.80, 0.60, 0.36), (13, 7, 3), 0.004)
    board = material("Corrugated cardboard barrier", (0.86, 0.66, 0.40), (13, 7, 3), 0.006)
    red = material("Red marker stripe on card", (0.78, 0.09, 0.06), (13, 7, 3), 0.004)
    for name, left in (("C", 0), ("D", d["far_post"])):
        for dx, dy, size in (
            (0.03, side / 2, (0.06, side, height)),
            (side - 0.03, side / 2, (0.06, side, height)),
            (side / 2, 0.03, (side, 0.06, height)),
            (side / 2, side - 0.03, (side, 0.06, height)),
        ):
            box(f"Post {name} wall", (left + dx, y - side / 2 + dy, height / 2), size, card, 0.01)
    box("Barrier", (long / 2 - d["short_arm"], y, height + thick / 2), (long, width, thick), board, 0.02)
    for start in (0.25, 2.75, 5.25, 7.75):
        box("Marker stripe", (start + 0.625, y, height + thick / 2), (1.25, width + 0.02, thick + 0.02), red, 0.02)
    box("Hinge tape on the barrier", (-0.85, y, height - 0.012), (1.7, width - 0.4, 0.02), m["tape"], 0)
    box("Hinge tape on the post", (-0.012, y, height - 0.9), (0.02, width - 0.4, 1.8), m["tape"], 0)
    coin = material("Brass coin", (0.80, 0.56, 0.18), (1, 1, 1), 0, 0.25)
    smooth_cylinder("Coin", (7.7, y, height + thick + 0.115), 1.18, 0.19, coin, sides=64)


def assemble() -> None:
    """Check all settings and show the closed barrier with a waiting car in the studio."""
    d = dimensions()
    start = _check_travel(d)
    m = _finishes()
    width, depth, tall = d["support"]
    front = -depth / 2
    y = front - d["bore"] / 2 - d["barrel_wall"]
    gate_y = front - 0.3 - d["post"][1] / 2
    if not gate_y - d["barrier"][1] / 2 < y - 0.3 or d["post"][0] >= d["lane"][0] or d["far_post"] <= d["lane"][1]:
        raise ValueError("The pad must land on the barrier and the lane must run between the posts")
    if d["far_post"] >= d["barrier"][0] - d["short_arm"]:
        raise ValueError("The long end must reach post D")

    # The wings of A rest on the box edge. The pad of B rests on the closed barrier.
    tip_a = tall - d["barrel_top"]
    reach = d["barrel_zero"] + start + d["shaft_length"] + d["pad"][1]
    tip_b = d["post"][2] + d["barrier"][2] + reach
    area = pi * (d["bore"] / 2) ** 2
    if tip_b >= tall or tip_b - d["barrel_top"] - 0.19 < d["post"][2] + d["barrier"][2]:
        raise ValueError("B must fit on the box with its wings above the barrier")
    xa, xb = -d["a_centre"], -d["contact"]
    _syringe("A", xa, y, tip_a, 1, d["start_ml"] / area, d, m)
    _syringe("B", xb, y, tip_b, -1, start, d, m)

    # Two half turns join the tips. Their height follows from the tube length.
    r = (xb - xa) / 4
    mouth_a, mouth_b = tip_a + d["tip_insertion"], tip_b - d["tip_insertion"]
    rise = (d["tube_length"] - 2 * pi * r - mouth_a + mouth_b) / 2
    low = (mouth_a + mouth_b - rise) / 2 - 0.4
    high = low + rise
    if not (low < tip_a and high > tip_b and low - r > 0.5 and high + r < tall):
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

    _gate(d, gate_y, m)
    car_y = gate_y + d["barrier"][1] / 2 + 0.6 + 3.5
    _car(sum(d["lane"]) / 2, car_y, d, m)
    teal = material("Dark teal box", (0.062, 0.27, 0.24), (5, 5, 5), 0.004)
    box("Support box", (-width / 2, 0, tall / 2), d["support"], teal, 0.12)
    paper = material("White paper mat", (0.90, 0.90, 0.87), (2, 2, 2), 0.001)
    box("Paper mat", (2.8, front - 4.1, 0.012), (16, 8.2, 0.02), paper, 0)
    for x in d["lane"]:
        plan_stroke("Lane edge", (x, front), (x, front - 8.2), 0.028, m["ink"], 0.12)
    tray_w, tray_d = d["tray"]
    tray = material("Blue-grey molded plastic", (0.15, 0.26, 0.35), (3, 3, 3), 0, 0.23)
    spill_tray = molded_basin(tray_w, tray_d, 0.44, 0.22, 0.78, 1.8, tray)
    spill_tray.location = (-3.6, -3.4, -0.44)
    if d["far_post"] + d["post"][0] > tray_w / 2 - 3.6 or -width < -tray_w / 2 - 3.6:
        raise ValueError("The tray must hold the box and both posts")
    table = material("Warm grey tabletop", (0.69, 0.58, 0.50), (4, 8, 4), 0.006)
    box("Table", (0, 0, -0.94), (300, 300, 1), table, 0)
    light((-20, -32, 39), (-3, 0, 8), 13000, 25)
    light((25, -10, 31), (-3, 0, 8), 7100, 19)
