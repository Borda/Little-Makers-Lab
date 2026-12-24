"""Check the nominal mechanism and draw the ladder climber.

Purpose: Check the crank stroke, the hand-over between both paper catches and the track length.
Scope: Rigid geometry and ideal catch transfer without force, friction or bending.
Usage: Run make model rung-climber or make render rung-climber.
Outputs: Log both strokes, the hand-over margins and the resulting theoretical rungs.
Failure: Raise ValueError on touching parts, a missed catch or a track that is too short.
Used by: The shared Blender studio.
"""

from math import asin, cos, floor, pi, sin

from geometry import smooth_cylinder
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
        gains.append(gain)
        print(f"Radius {radius:.1f} cm: stroke {2 * radius:.1f} cm; ideal advance {gain} rung(s) per turn.")
        print(f"B passes its rung by {over_b:.2f} cm; A passes its rung by {over_a:.2f} cm.")
    if gains != [1, 3]:
        raise ValueError(f"The two holes must advance differently in the ideal model: {gains}.")


def check_clearance(d: dict) -> None:
    """Check that cards, wheel, rails and catches keep clear of each other."""
    tail = d["car_tail_to_pin"]
    gap = d["rod_hole_distance"] - max(d["wheel_holes"]) - d["car"][0]
    play = d["board"][1] - 2 * d["rail"][1] - d["car"][1]
    wheel_gap = d["car"][2] + d["spacer"][2] - d["rail"][2]
    if min(gap, play, wheel_gap) <= 0 or d["wheel_diameter"] / 2 >= tail:
        raise ValueError("Two parts of the climber touch.")
    if not d["straw_diameter"] / 2 < d["catch_drop"] < d["straw_diameter"]:
        raise ValueError("A catch tip must rest below the middle of a straw and above the board.")
    if d["catch_free_length"] <= d["rung_pitch"] - d["straw_diameter"] - 0.1:
        raise ValueError("The free half of a catch is too short to reach down between two straws.")
    print(f"Gap between A and B {gap:.2f} cm; side play {play:.2f} cm; wheel above rails {wheel_gap:.2f} cm.")


def assemble() -> None:
    """Check the mechanism and place the climber at number zero."""
    d = dimensions()
    check_transfer(d)
    check_clearance(d)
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
    zero = d["first_rung"] - d["catch_tip_from_tail"]
    for i in range(d["last_number"] + 1):
        line = (zero + i * d["rung_pitch"], -(width - rail_width) / 2, top + rail_height + 0.01)
        sheet("Number line", line, (0.1, rail_width, 0.02), dark)

    car_length, car_width, card = d["car"]
    axle = zero + d["car_tail_to_pin"]
    b_pin = axle - d["wheel_holes"][0] + d["rod_hole_distance"]
    spacer = d["spacer"][2]
    wheel_z = top + card + spacer + card / 2
    for name, pin, finish in (("Card A", axle, blue), ("Card B", b_pin, orange)):
        tail = pin - d["car_tail_to_pin"]
        sheet(name, (tail + car_length / 2, 0, top + card / 2), (car_length, car_width, card), finish)
        sheet("Spacer", (pin, 0, top + card + spacer / 2), (*d["spacer"][:2], spacer), kraft)
    # Boots at the foot of A and eyes at the head of B make the climbing figure readable.
    for y in (-1.7, 1.7):
        disc("Boot", (zero + 0.8, y, top + card + 0.03), 0.6, 0.06, dark)
        eye = b_pin + car_length - d["car_tail_to_pin"] - 0.9
        disc("Eye", (eye, y, top + card + 0.03), 0.65, 0.06, white)
        disc("Pupil", (eye + 0.15, y, top + card + 0.08), 0.3, 0.06, dark)
    disc("Coin", (b_pin - 3.5, 0, top + card + 0.1), 1.1, 0.18, metal)
    disc("Wheel", (axle, 0, wheel_z), d["wheel_diameter"] / 2, card, yellow)
    rod_z = wheel_z + 0.18
    middle = (axle - d["wheel_holes"][0] + b_pin) / 2
    sheet("Rod", (middle, 0, rod_z), d["rod"], white)
    for x, z in ((axle - d["wheel_holes"][0], rod_z), (axle - d["wheel_holes"][1], wheel_z), (b_pin, rod_z)):
        disc("Split pin", (x, 0, z + 0.1), 0.4, 0.12, metal)

    light((-20, -23, 45), (0, 0, 6), 14500, 25)
    light((25, 16, 42), (0, 0, 5), 9800, 23)
