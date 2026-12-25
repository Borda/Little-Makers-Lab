"""Check the nominal mechanism and draw the ladder climber.

Purpose: Check the crank stroke, the hand-over between both paper catches and the track length.
Scope: Rigid geometry and ideal catch transfer without force, friction or bending.
Usage: Run make model rung-climber or make render rung-climber.
Outputs: Log both strokes, the hand-over margins and the resulting theoretical rungs.
Failure: Raise ValueError on touching parts, a missed catch or a track that is too short.
Used by: The shared Blender studio.
"""

from math import asin, cos, floor, hypot, pi, sin

from geometry import mesh_object, smooth_cylinder
from mathutils import Vector
from studio import box, dimensions, light, material


def check_transfer(d: dict) -> None:
    """Follow both catches through every turn and compare the ends of the track."""
    pitch, rod = d["rung_pitch"], d["rod_hole_distance"]
    last_rung = d["first_rung"] + (d["rung_count"] - 1) * pitch
    gains = []
    # Both cards carry the catch in the same place, so the tips are as far apart as the two pins.
    for radius in d["wheel_holes"]:
        b_rungs = floor((rod + radius) / pitch)
        over_b = rod + radius - b_rungs * pitch
        a_travel = b_rungs * pitch - rod + radius
        gain = floor(a_travel / pitch)
        over_a = a_travel - gain * pitch
        if min(over_a, over_b, pitch - over_a, pitch - over_b) < 0.5:
            raise ValueError(f"A catch has less than 5 mm to spare at radius {radius:.1f} cm.")
        start = d["first_rung"] + (d["turns"] - 1) * gain * pitch
        if start + b_rungs * pitch > last_rung or d["turns"] * gain > d["last_number"]:
            raise ValueError("The climber runs out of rungs or numbers.")
        # The hand of B is farthest up while the holes point up the slope during the last turn.
        reach = start + d["catch_tip_from_hole"] + radius + rod + length_above_hole(d["card_b"])
        if reach > d["board"][0]:
            raise ValueError("The hand of the climber leaves the board.")
        gains.append(gain)
        print(f"Radius {radius:.1f} cm: stroke {2 * radius:.1f} cm; ideal advance {gain} rung(s) per turn.")
        print(f"The upper hand reaches {reach:.2f} cm along the board.")
        print(f"B passes its rung by {over_b:.2f} cm; A passes its rung by {over_a:.2f} cm.")
    if gains != [1, 3]:
        raise ValueError(f"The two holes must advance differently in the ideal model: {gains}.")


def length_above_hole(card: dict) -> float:
    """Return how far a card reaches up the slope from its hole."""
    return max(u for u, _ in card["outline"]) - card["hole"]


def check_clearance(d: dict) -> None:
    """Check that cards, wheel, rails and catches keep clear of each other."""
    width, thick = d["card"]
    gap = d["rod_hole_distance"] - max(d["wheel_holes"]) - length_above_hole(d["card_a"]) - d["card_b"]["hole"]
    play = d["board"][1] - 2 * d["rail"][1] - width
    wheel_gap = thick + d["spacer"][2] - d["rail"][2]
    if min(gap, play, wheel_gap) <= 0:
        raise ValueError("Two parts of the climber touch.")
    if not d["straw_diameter"] / 2 < d["catch_drop"] < d["straw_diameter"]:
        raise ValueError("A catch tip must rest below the middle of a straw and above the board.")
    if d["catch_free_length"] <= d["rung_pitch"] - d["straw_diameter"] - 0.1:
        raise ValueError("The free half of a catch is too short to reach down between two straws.")
    half = d["spacer"][0] / 2
    pin_gap = min(d["wheel_holes"]) - d["pin_head"] / 2 - hypot(half, half - d["spacer_corner_cut"])
    if pin_gap <= 0:
        raise ValueError("The pin heads under the wheel hit the corners of the squares.")
    print(f"Gap between A and B {gap:.2f} cm; side play {play:.2f} cm; wheel above rails {wheel_gap:.2f} cm.")
    print(f"Pin heads pass the trimmed squares by {pin_gap:.2f} cm.")


def check_figure(d: dict) -> None:
    """Check that the outline guides both cards and leaves the joints and the catch covered."""
    for name in ("card_a", "card_b"):
        card = d[name]
        sides = [y for _, y in card["outline"]]
        if (min(sides), max(sides)) != (-d["card"][0] / 2, d["card"][0] / 2):
            raise ValueError("Both sides of a card must run along the rails.")
        if min(u for u, _ in card["outline"]) != 0:
            raise ValueError("Each outline must start at its lower edge.")
    notch = max(u for u, y in d["card_a"]["outline"] if abs(y) < d["card"][0] / 2)
    if notch >= d["card_a"]["hole"] - d["catch_tip_from_hole"]:
        raise ValueError("The gap between the legs cuts into the catch.")
    legs = d["card_a"]["hole"] - d["wheel_diameter"] / 2
    chin = d["head"][0] - d["head"][2] - d["card_b"]["hole"] - (d["rod"][0] - d["rod_hole_distance"]) / 2
    if min(legs, chin) <= 0:
        raise ValueError("The wheel hides the legs or the rod covers the face.")
    print(f"The legs show {legs:.2f} cm below the wheel; the rod ends {chin:.2f} cm below the head.")


def keep(points: list, axis: int, limit: float, above: bool) -> list:
    """Cut an outline along one straight line and keep one side."""
    kept = []
    for one, two in zip(points, points[1:] + points[:1], strict=True):
        inside, next_inside = ((p[axis] >= limit) == above for p in (one, two))
        if inside:
            kept.append(one)
        if inside != next_inside:
            part = (limit - one[axis]) / (two[axis] - one[axis])
            kept.append([a + part * (b - a) for a, b in zip(one, two, strict=True)])
    return kept


def octagon(size: float, cut: float) -> list:
    """Return a square with its four corners cut off."""
    h, k = size / 2, size / 2 - cut
    return [[h, -k], [h, k], [k, h], [-k, h], [-h, k], [-h, -k], [-k, -h], [k, -h]]


def assemble() -> None:
    """Check the mechanism and place the climber at number zero."""
    d = dimensions()
    check_transfer(d)
    check_clearance(d)
    check_figure(d)
    length, width, thick = d["board"]
    angle = asin(d["slope_rise"] / length)
    kraft = material("Corrugated cardboard board", (0.62, 0.38, 0.19), (12, 12, 12), 0.012)
    rail_card = material("Corrugated cardboard rail", (0.50, 0.29, 0.13), (12, 12, 12), 0.012)
    straw = material("Teal paper straw", (0.10, 0.50, 0.45), (1, 1, 1), 0)
    blue = material("Blue stiff card A", (0.10, 0.36, 0.66), (10, 10, 10), 0.01)
    orange = material("Orange stiff card B", (0.86, 0.32, 0.10), (10, 10, 10), 0.01)
    yellow = material("Yellow stiff card wheel", (0.92, 0.65, 0.16), (10, 10, 10), 0.01)
    white = material("White paper", (0.90, 0.90, 0.87), (10, 10, 10), 0.01)
    metal = material("Brass metal", (0.72, 0.56, 0.24), (1, 1, 1), 0)
    skin = material("Skin coloured paper", (0.86, 0.50, 0.32), (10, 10, 10), 0.01)
    helmet = material("Red paper helmet", (0.75, 0.10, 0.08), (10, 10, 10), 0.01)
    tape = material("Sticky tape", (0.90, 0.82, 0.52), (1, 1, 1), 0)
    dark = material("Ink", (0.03, 0.05, 0.09), (1, 1, 1), 0)
    table = material("Table", (0.86, 0.81, 0.68), (12, 12, 12), 0.02)

    def place(x: float, y: float, z: float) -> Vector:
        """Map board coordinates onto the inclined tabletop scene."""
        return Vector((x * cos(angle) - z * sin(angle) - 24, y, x * sin(angle) + z * cos(angle) + 0.1))

    def sheet(name: str, centre: tuple, size: tuple, finish) -> None:
        """Place one flat part along the slope."""
        part = box(name, place(*centre), size, finish, 0.02)
        part.rotation_euler.y = -angle

    def disc(name: str, centre: tuple, radius: float, depth: float, finish) -> None:
        """Place one round part flat on the slope."""
        part = smooth_cylinder(name, place(*centre), radius, depth, finish, sides=48)
        part.rotation_euler.y = -angle

    def plate(name: str, start: float, points: list, low: float, high: float, finish) -> None:
        """Extrude one flat outline whose lower edge lies at start along the slope."""
        turn = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(points, points[1:] + points[:1], strict=True))
        row = points if turn > 0 else points[::-1]
        n = len(row)
        corners = [place(start + u, y, z) for z in (low, high) for u, y in row]
        sides = [(i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)]
        mesh_object(name, corners, [tuple(range(n))[::-1], tuple(range(n, 2 * n)), *sides], finish)

    box("Table", (0, 0, -0.6), (160, 100, 1.2), table, 0.04)
    book_x = place(length, 0, 0).x - 1
    for i, finish in enumerate((blue, white, orange, yellow)):
        height = (d["slope_rise"] - 0.5) / 4
        box("Book", (book_x + 4, 0, height * (i + 0.5)), (15 - i % 2, 20, height - 0.04), finish, 0.1)
    sheet("Board", (length / 2, 0, thick / 2), (length, width, thick), kraft)
    top = thick + d["straw_diameter"]
    for i in range(d["rung_count"]):
        x = d["first_rung"] + i * d["rung_pitch"] - d["straw_diameter"] / 2
        rung = smooth_cylinder(
            "Rung", place(x, 0, thick + d["straw_diameter"] / 2), d["straw_diameter"] / 2, width, straw, sides=24
        )
        rung.rotation_euler.x = pi / 2
    rail_length, rail_width, rail_height = d["rail"]
    for sign in (-1, 1):
        y = sign * (width - rail_width) / 2
        sheet("Rail", (rail_length / 2, y, top + rail_height / 2), (rail_length, rail_width, rail_height), rail_card)
    zero = d["first_rung"] - d["card_a"]["hole"] + d["catch_tip_from_hole"]
    for i in range(d["last_number"] + 1):
        line = (zero + i * d["rung_pitch"], -(width - rail_width) / 2, top + rail_height + 0.01)
        sheet("Number line", line, (0.1, rail_width, 0.02), dark)
    sheet("Tape", (0.5, 0, thick + 0.02), (1, 6, 0.03), tape)
    box("Tape", (-24.8, 0, 0.03), (1.4, 6, 0.03), tape, 0)

    card = d["card"][1]
    # The opening picture shows the climber on its way, six rungs above the start.
    sole = zero + 6 * d["rung_pitch"]
    axle = sole + d["card_a"]["hole"]
    b_pin = axle - d["wheel_holes"][0] + d["rod_hole_distance"]
    hem = b_pin - d["card_b"]["hole"]
    spacer = d["spacer"][2]
    wheel_z = top + card + spacer + card / 2
    face = top + card
    for name, start, pin, finish in (("card_a", sole, axle, blue), ("card_b", hem, b_pin, orange)):
        plate(f"Stiff {name}", start, d[name]["outline"], top, face, finish)
        square = octagon(d["spacer"][0], d["spacer_corner_cut"])
        plate("Corrugated spacer", pin, square, face, face + spacer, kraft)
    legs, jacket = d["card_a"]["outline"], d["card_b"]["outline"]
    for limit, left in ((0.8, False), (1.8, True)):
        plate("Boot", sole, keep(keep(legs, 1, 0, left), 0, limit, False), face, face + 0.03, dark)
    lower_arm = keep(jacket, 0, 7.4, False)
    for arm, limit, side, left in ((jacket, 9.7, 1.6, True), (lower_arm, 6.5, -1.65, False)):
        plate("Hand", hem, keep(keep(arm, 1, side, left), 0, limit, True), face, face + 0.03, skin)
    head, middle, radius = d["head"]
    disc("Face", (hem + head, middle, face + 0.02), radius, 0.04, skin)
    dome = [[head + radius * sin(a * pi / 24), middle + radius * cos(a * pi / 24)] for a in range(3, 22)]
    plate("Helmet", hem, dome, face + 0.03, face + 0.08, helmet)
    for y in (-0.5, 0.5):
        disc("Eye", (hem + head - 0.05, middle + y, face + 0.05), 0.17, 0.04, dark)
    mouth = [[head - 0.95 + 0.7 * y * y, middle + y] for y in (-0.5, -0.25, 0, 0.25, 0.5)]
    mouth += [[u + 0.14, y] for u, y in reversed(mouth)]
    plate("Mouth", hem, mouth, face + 0.03, face + 0.07, dark)
    disc("Coin", (b_pin - 4, 0, face + 0.1), 1.1, 0.18, metal)
    disc("Wheel", (axle, 0, wheel_z), d["wheel_diameter"] / 2, card, yellow)
    rod_z = wheel_z + 0.18
    centre = (axle - d["wheel_holes"][0] + b_pin) / 2
    sheet("Rod", (centre, 0, rod_z), d["rod"], white)
    for x, z in ((axle - d["wheel_holes"][0], rod_z), (axle - d["wheel_holes"][1], wheel_z), (b_pin, rod_z)):
        disc("Split pin", (x, 0, z + 0.1), d["pin_head"] / 2, 0.12, metal)

    light((-20, -23, 45), (0, 0, 6), 14500, 25)
    light((25, 16, 42), (0, 0, 5), 9800, 23)
