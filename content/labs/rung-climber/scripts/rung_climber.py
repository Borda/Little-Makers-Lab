"""Check the nominal mechanism and draw the ladder climber.

Purpose: Check the slider stroke and the position of both rung catches.
Scope: Rigid guide geometry and ideal catch transfer without force or friction.
Usage: Run make model rung-climber or make render rung-climber.
Outputs: Log both strokes and the resulting theoretical latch indexes.
Failure: Raise ValueError on a blocked slider, a missed latch or insufficient travel.
Used by: The shared Blender studio.
"""

from math import asin, cos, floor, sin

from geometry import smooth_cylinder
from mathutils import Vector
from studio import box, dimensions, light, material


def assemble() -> None:
    """Check capture margins and place the climber at rung zero."""
    d = dimensions()
    length = d["ladder_length"]
    angle = asin(d["incline_rise"] / length)
    deck_length, deck_width = d["deck"]
    pitch = d["rung_pitch"]
    start, stop = d["start_rung"], d["stop_rung"]
    drive = d["drive_offset"]
    slot_length, slot_width = d["yoke_slot"]
    radius_large = max(d["crank_radii"])
    pin = d["drive_pin_diameter"]
    toe = 1.4
    low, high = d["drive_opening"]
    body_height = d["deck_height"]
    grip = d["rung_height"] - d["tip_height"]
    if not (
        slot_length > pin
        and slot_width > 2 * radius_large + pin
        and low < drive - radius_large
        and high > drive + radius_large + toe
        and high < deck_length - d["body_rear_to_axle"]
        and d["channel_width"] > deck_width
        and grip > 0
    ):
        raise ValueError("A guide, opening or slot blocks motion, or a catch misses the rungs.")
    gains = []
    # Approximate slow motion with an ideal catch at each upper rung edge.
    # After the return stroke, the body settles against the last rung A passed.
    for radius in d["crank_radii"]:
        b_latch = floor((drive + radius) / pitch) * pitch
        a_travel = b_latch - drive + radius
        gain = floor(a_travel / pitch)
        margins = [drive + radius - b_latch, a_travel - gain * pitch]
        if min(margins) <= d["rung_depth"] / 2 or start + 5 * gain * pitch > stop:
            raise ValueError(f"Catch transfer or track length is inadequate at radius {radius:.1f} cm.")
        gains.append(gain)
        print(f"Radius {radius:.1f} cm: stroke {2 * radius:.1f} cm; ideal advance {gain} rung(s) per turn.")
        print(f"B crosses {margins[0]:.2f} cm beyond its rung; A crosses {margins[1]:.2f} cm beyond its rung.")
    if gains != [1, 2]:
        raise ValueError(f"The two settings must index differently in the ideal model: {gains}.")
    print(f"Vertical overlap at each catch {grip:.2f} cm; body side play {d['channel_width'] - deck_width:.2f} cm.")

    kraft = material("Corrugated kraft", (0.62, 0.35, 0.16), (12, 12, 12), 0.012)
    amber = material("Golden card", (0.89, 0.59, 0.15), (10, 10, 10), 0.012)
    orange = material("Slider B", (0.80, 0.26, 0.075), (1, 1, 1), 0)
    blue = material("Crank and catch A", (0.055, 0.36, 0.58), (1, 1, 1), 0)
    paper = material("Tape", (0.89, 0.83, 0.64), (12, 12, 12), 0.02)

    def place(x, y, z):
        """Map board coordinates onto the inclined tabletop scene."""
        return Vector((x * cos(angle) - z * sin(angle) - 25.5, y, x * sin(angle) + z * cos(angle) + 0.17))

    def strip(name, centre, size, finish):
        """Place one rigid sheet or support along the slope."""
        part = box(name, place(*centre), size, finish, 0.025)
        part.rotation_euler.y = -angle
        return part

    box("Table", (0, 0, -0.62), (160, 100, 1.2), paper, 0.04)
    support_x = place(length, 0, 0).x + 4.1
    box("Support box", (support_x, 0, d["incline_rise"] / 2), (8.5, 12, d["incline_rise"]), kraft, 0.08)
    strip("Ramp", (length / 2, 0, -0.08), (length, 12, 0.16), kraft)
    for i in range(round((stop - start) / pitch) + 1):
        strip(
            "Rung",
            (start + i * pitch - d["rung_depth"] / 2, 0, d["rung_height"] / 2),
            (d["rung_depth"], d["rung_width"], d["rung_height"]),
            amber,
        )
    for sign in (-1, 1):
        strip("Side guide", (length / 2, sign * (d["channel_width"] / 2 + 0.2), 0.62), (length, 0.4, 1.24), amber)
        strip("Guide ledge", (length / 2, sign * 4.1, body_height / 2), (length, 1, body_height), kraft)
    axle = start
    rear = axle - d["body_rear_to_axle"]
    deck_mid = rear + deck_length / 2
    # The board remains open between these edges so the driving catch can slide.
    strip("Body main deck", (deck_mid, -1.30, body_height + 0.1), (deck_length, 6.4, 0.2), blue)
    strip("Body far side", (deck_mid, 3.70, body_height + 0.10), (deck_length, 1.6, 0.2), blue)
    for lo, hi in ((rear - axle, low), (high, rear - axle + deck_length)):
        strip(
            "Bridge at end of catch opening",
            (axle + (lo + hi) / 2, 2.4, body_height + 0.10),
            (hi - lo, 1.0, 0.2),
            blue,
        )

    radius = d["crank_radii"][0]
    pin_x = axle - radius
    yoke_length, yoke_width = d["yoke"]
    slider_z = body_height + 0.32
    for lo, hi in ((pin_x - 4, pin_x - slot_length / 2), (pin_x + slot_length / 2, pin_x - 4 + yoke_length)):
        strip("Slider frame", ((lo + hi) / 2, 0, slider_z), (hi - lo, yoke_width, 0.18), orange)
    for y in (-(yoke_width + slot_width) / 4, (yoke_width + slot_width) / 4):
        strip("Slider cross slot end", (pin_x, y, slider_z), (slot_length, (yoke_width - slot_width) / 2, 0.18), orange)
    # Suspend the disc below its axle bridge so a turning pin never crosses the bridge.
    low_bridge_z = slider_z + 0.36
    axle_bridge_z = slider_z + 1.20
    for x, z in ((axle, axle_bridge_z), (axle + 5, low_bridge_z)):
        strip("Guide bridge", (x, 0, z), (1.1, deck_width, 0.16), kraft)
        foot_base = body_height + 0.2
        for y in (-4.25, 4.25):
            strip("Bridge foot", (x, y, (foot_base + z) / 2), (1.1, 0.4, z - foot_base), kraft)
    for x, y, finish in ((axle, -2.0, blue), (pin_x + drive, 2.4, orange)):
        part = strip("Spring paper catch", (x + toe / 2, y, 0.52), (toe, 0.7, 0.10), finish)
        part.rotation_euler.y = -angle - 0.39

    wheel_z = slider_z + 0.59
    for label, x, r, depth, finish in (
        ("Crank", axle, d["crank_disc_diameter"] / 2, 0.28, blue),
        ("Inner straw pin", pin_x, pin / 2, 0.57, paper),
        ("Outer hole mark", axle - radius_large, pin / 2, 0.04, kraft),
    ):
        z = wheel_z if label == "Crank" else wheel_z + 0.16
        if label == "Inner straw pin":
            z -= 0.20
        part = smooth_cylinder(label, place(x, 0, z), r, depth, finish, sides=32)
        part.rotation_euler.y = -angle

    light((-20, -23, 45), (0, 0, 6), 14500, 25)
    light((25, 16, 42), (0, 0, 5), 9800, 23)
