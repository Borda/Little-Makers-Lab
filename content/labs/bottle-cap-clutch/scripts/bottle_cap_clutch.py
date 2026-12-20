"""Check the spacing and load range of the two-cap clutch.

Purpose: Verify that the caps face one another and that the rotating disc clears the support.
Scope: Model rigid parts and fixed drag position. Friction and hand pressure are outside the model.
Usage: Run make model bottle-cap-clutch from the repository root.
Outputs: Add the loaded test setting to the opening scene and report relevant geometric clearances.
Failure: Raise ValueError if the centred weights, bearing or cap faces cannot fit.
Used by: tools/studio.py during model checks and illustrated opening builds.
"""

from math import cos, radians, sin

from geometry import cardboard_ring, flat_disc, plan_stroke
from studio import box, dimensions, material


def assemble() -> None:
    """Place two facing caps on one stationary guide and check the fullest load."""
    d = dimensions()
    base_top = d["base"][2]
    bearing_top = base_top + d["bearing_height"]
    disc_top = bearing_top + d["disc_thickness"]
    contact = disc_top + d["cap_height"]
    cap_top = contact + d["cap_height"]
    cap_radius = d["cap_diameter"] / 2
    disc_radius = d["disc_diameter"] / 2
    bore_radius = d["bore"] / 2
    wall = d["cap_wall"]
    weight_height = d["washer_count"] * d["washer_thickness"]
    margin = min(cap_radius - wall - d["washer_diameter"] / 2, d["cap_height"] - wall - weight_height)
    if margin <= 0 or not d["axle_diameter"] < min(d["bore"], d["washer_bore"]):
        raise ValueError("The washers and moving pieces must slide on the fixed guide and fit inside the upper cap.")
    if d["bearing_diameter"] <= d["bore"] or cap_top >= base_top + d["axle_height"]:
        raise ValueError("Support the lower disc and keep both caps guided on the axle.")
    if disc_radius - cap_radius < 0.7 or d["bearing_height"] <= 0:
        raise ValueError("Keep the output marks and felt contact clear of either cap and the base.")

    kraft = material("Reused cardboard", (0.62, 0.43, 0.22), (14, 14, 11), 0.004)
    teal = material("Teal plastic", (0.09, 0.42, 0.47), (15, 15, 15), 0.001)
    red = material("Red plastic", (0.76, 0.20, 0.12), (15, 15, 15), 0.001)
    cream = material("Pale card disc", (0.84, 0.78, 0.52), (16, 16, 16), 0.002)
    steel = material("Steel washers", (0.49, 0.48, 0.47), (20, 20, 20), 0.001)
    ink = material("Marker ink", (0.04, 0.07, 0.10), (15, 15, 15), 0.001)
    felt = material("Felt brake", (0.27, 0.16, 0.23), (25, 25, 25), 0.006)

    box("Base", (0, 0, base_top / 2), d["base"], kraft, 0.05)
    flat_disc(
        "Fixed blunt dowel",
        (0, 0, (base_top + d["axle_height"]) / 2),
        d["axle_diameter"] / 2,
        base_top + d["axle_height"],
        cream,
    )
    cardboard_ring(
        "Bearing collar",
        (0, 0, base_top),
        d["bearing_diameter"] / 2,
        (d["bearing_diameter"] - d["bore"]) / 2,
        d["bearing_height"],
        cream,
    )
    cardboard_ring(
        "Output disc", (0, 0, bearing_top), disc_radius, disc_radius - bore_radius, d["disc_thickness"], cream
    )
    for name, bottom, face, finish in (
        ("Lower cap", disc_top, contact - wall, red),
        ("Upper cap", contact, contact, teal),
    ):
        cardboard_ring(name, (0, 0, bottom), cap_radius, wall, d["cap_height"], finish)
        cardboard_ring(f"{name} face", (0, 0, face), cap_radius, cap_radius - bore_radius, wall, finish)
    for layer in range(d["washer_count"]):
        bottom = contact + wall + layer * d["washer_thickness"]
        cardboard_ring(
            "Load washer",
            (0, 0, bottom),
            d["washer_diameter"] / 2,
            (d["washer_diameter"] - d["washer_bore"]) / 2,
            d["washer_thickness"],
            steel,
        )
    box("Felt support", (disc_radius + 0.58, 0, (base_top + disc_top) / 2), (0.8, 1.4, disc_top - base_top), kraft, 0)
    box(
        "Felt pad",
        (disc_radius + 0.09, 0, disc_top - d["disc_thickness"] / 2),
        (0.18, 1.1, d["disc_thickness"]),
        felt,
        0,
    )
    for degrees in range(0, 360, 45):
        direction = (cos(radians(degrees)), sin(radians(degrees)))
        start = tuple((disc_radius - 0.38) * value for value in direction)
        end = tuple((disc_radius - 0.05) * value for value in direction)
        plan_stroke("Output disc mark", start, end, disc_top + 0.006, ink)
    plan_stroke("Input mark", (0, -cap_radius + wall), (0, -cap_radius + 0.01), cap_top + 0.01, ink)
    plan_stroke("Base index", (0, -disc_radius - 0.05), (0, -disc_radius - 0.6), base_top + 0.005, ink)
    print(
        f"Bore play {d['bore'] - d['axle_diameter']:.2f} cm across the diameter, "
        f"disc lift {d['bearing_height']:.2f} cm, six washers below rim by {d['cap_height'] - wall - weight_height:.2f} cm."
    )
