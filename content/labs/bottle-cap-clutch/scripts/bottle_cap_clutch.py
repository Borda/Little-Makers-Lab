"""Check the spacing and load range of the two-cap clutch.

Purpose: Verify that the caps face one another and that the rotating disc clears the base and meets the card brake.
Scope: Model rigid parts and an unbent brake arm. Friction, bending and hand pressure are outside the model.
Usage: Run make model bottle-cap-clutch from the repository root.
Outputs: Show the clutch at its start with the washers beside it on a table and report relevant geometric clearances.
Failure: Raise ValueError if the washers, guide, caps, disc or brake cannot fit.
Used by: tools/studio.py during model checks and illustrated opening builds.
"""

from math import cos, radians, sin

from geometry import cardboard_ring, flat_disc, plan_stroke
from studio import box, dimensions, light, material


def _direction(degrees: float) -> tuple[float, float]:
    """Return the dial direction.

    The start faces the reader and angles grow clockwise from above.
    """
    return -sin(radians(degrees)), -cos(radians(degrees))


def _check(d: dict, cap_top: float, stack_top: float, axle_top: float) -> None:
    """Reject parts that cannot slide, turn freely or stay on the guide."""
    if not d["axle_diameter"] < min(d["bore"], d["washer_bore"], d["straw_diameter"]):
        raise ValueError("The caps, disc, washers and straw must slide on the fixed skewer.")
    if d["washer_diameter"] >= d["cap_diameter"] - 2 * d["cap_wall"] or d["straw_diameter"] <= d["bore"]:
        raise ValueError("The washers must fit inside the upper cap and the straw must carry the disc.")
    if axle_top <= max(cap_top, stack_top):
        raise ValueError("Keep both caps and all washers guided on the skewer.")
    if not d["straw_height"] + d["disc_thickness"] < d["brake_height"]:
        raise ValueError("The brake arm must cover the full edge of the disc.")
    if d["disc_diameter"] / 2 + d["brake_foot"][0] >= d["base"][0] / 2:
        raise ValueError("Keep the brake foot on the base.")


def assemble() -> None:
    """Place two facing caps on one fixed skewer and check the fullest load."""
    d = dimensions()
    base_top = d["base"][2]
    disc_bottom = base_top + d["straw_height"]
    disc_top = disc_bottom + d["disc_thickness"]
    contact = disc_top + d["cap_height"]
    cap_top = contact + d["cap_height"]
    stack_top = contact + d["cap_wall"] + d["washer_count"] * d["washer_thickness"]
    axle_top = d["axle_length"]
    cap_radius, disc_radius, bore_radius = d["cap_diameter"] / 2, d["disc_diameter"] / 2, d["bore"] / 2
    wall = d["cap_wall"]
    _check(d, cap_top, stack_top, axle_top)

    kraft = material("Reused cardboard", (0.62, 0.43, 0.22), (14, 14, 11), 0.004)
    paper = material("White paper dial", (0.86, 0.86, 0.83), (16, 16, 16), 0.001)
    cream = material("Pale card disc", (0.84, 0.66, 0.32), (16, 16, 16), 0.002)
    teal = material("Teal plastic", (0.05, 0.42, 0.38), (15, 15, 15), 0.001)
    red = material("Red plastic", (0.76, 0.20, 0.12), (15, 15, 15), 0.001)
    wood = material("Wooden skewer", (0.72, 0.52, 0.28), (15, 15, 15), 0.001)
    straw = material("White paper straw", (0.80, 0.86, 0.88), (15, 15, 15), 0.001)
    steel = material("Steel washers", (0.49, 0.48, 0.47), (20, 20, 20), 0.001)
    violet = material("Violet card brake", (0.42, 0.30, 0.66), (15, 15, 15), 0.001)
    tape = material("Yellow paper tape", (0.90, 0.62, 0.12), (15, 15, 15), 0.001)
    ink = material("Marker ink", (0.04, 0.07, 0.10), (15, 15, 15), 0.001)
    scarlet = material("Red marker ink", (0.55, 0.05, 0.02), (15, 15, 15), 0.001)

    box("Base", (0, 0, base_top / 2), d["base"], kraft, 0.03)
    box("Dial sheet", (0, 0, base_top + 0.006), (d["base"][0] - 0.04, d["base"][1] - 0.04, 0.012), paper, 0)
    flat_disc("Fixed blunt skewer", (0, 0, axle_top / 2), d["axle_diameter"] / 2, axle_top, wood)
    cardboard_ring("Straw", (0, 0, base_top), d["straw_diameter"] / 2, 0.04, d["straw_height"], straw)
    cardboard_ring(
        "Output disc", (0, 0, disc_bottom), disc_radius, disc_radius - bore_radius, d["disc_thickness"], cream
    )
    for name, bottom, face, finish in (
        ("Lower cap", disc_top, contact - wall, red),
        ("Upper cap", contact, contact, teal),
    ):
        cardboard_ring(name, (0, 0, bottom), cap_radius, wall, d["cap_height"], finish)
        cardboard_ring(f"{name} face", (0, 0, face), cap_radius, cap_radius - bore_radius, wall, finish)
    for degrees in (55, 175, 295):
        a, b = _direction(degrees)
        turn = radians(-degrees)
        flap = box(
            "Tape on disc",
            ((cap_radius + 0.4) * a, (cap_radius + 0.4) * b, disc_top + 0.012),
            (0.9, 0.8, 0.02),
            tape,
            0,
        )
        side = box(
            "Tape on cap",
            ((cap_radius + 0.012) * a, (cap_radius + 0.012) * b, disc_top + 0.35),
            (0.9, 0.02, 0.7),
            tape,
            0,
        )
        flap.rotation_euler.z = side.rotation_euler.z = turn
    for layer in range(d["washer_count"]):
        cardboard_ring(
            "Loose washer",
            (8.8, -1.5, layer * d["washer_thickness"]),
            d["washer_diameter"] / 2,
            (d["washer_diameter"] - d["washer_bore"]) / 2,
            d["washer_thickness"],
            steel,
        )

    arm_x = disc_radius + d["brake_thickness"] / 2
    back = d["base"][1] / 2 - 0.1
    foot_width, foot_length = d["brake_foot"]
    height = d["brake_height"]
    box(
        "Brake arm",
        (arm_x, back - d["brake_length"] / 2, base_top + height / 2),
        (d["brake_thickness"], d["brake_length"], height),
        violet,
        0,
    )
    foot = (arm_x + foot_width / 2, back - foot_length / 2, base_top + 0.03)
    box("Brake foot", foot, (foot_width, foot_length, d["brake_thickness"]), violet, 0)
    box("Brake tape", (foot[0] + 0.2, foot[1], base_top + 0.065), (1.6, 1.6, 0.02), tape, 0)

    for degrees in range(0, 181, 45):
        a, b = _direction(degrees)
        end = degrees in (0, 180)
        plan_stroke(
            "Dial mark",
            (4.2 * a, 4.2 * b),
            (4.9 * a, 4.9 * b),
            base_top + 0.016,
            scarlet if end else ink,
            0.16 if end else 0.1,
        )
    plan_stroke("Disc arrow", (0, -1.9), (0, -3.8), disc_top + 0.01, scarlet, 0.18)
    for side in (-1, 1):
        plan_stroke("Arrow head", (0, -3.8), (side * 0.4, -3.1), disc_top + 0.01, scarlet, 0.18)
    box(
        "Input mark",
        (0, -cap_radius - 0.006, contact + d["cap_height"] / 2),
        (0.16, 0.012, d["cap_height"] - 0.1),
        tape,
        0,
    )
    table = material("Blue worktop", (0.30, 0.46, 0.56), (14, 14, 14), 0.002)
    box("Table", (0, 0, -0.5), (100, 100, 1), table, 0.08)
    light((-16, -12, 26), (0, 0, 1), 7000, 20)
    light((14, 7, 20), (0, 0, 1), 4000, 16)
    print(
        f"Bore play {d['bore'] - d['axle_diameter']:.2f} cm, disc lift {d['straw_height']:.2f} cm, "
        f"skewer above the six washers {axle_top - stack_top:.2f} cm, brake above the disc "
        f"{d['brake_height'] - d['straw_height'] - d['disc_thickness']:.2f} cm."
    )
