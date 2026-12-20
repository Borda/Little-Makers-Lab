"""Check the nominal travel and lane clearance of the tabletop gate.

Purpose: Model a downward output plunger acting on the short end of a barrier, with a separate height stop.
Scope: Dimensions are in centimetres except the marked syringe transfers. Clearances use an ideal liquid stroke and flat arms.
    Geometry does not establish how firmly a taped joint holds or how fast the barrier drifts under load.
Usage: Run make model hydraulic-gate or make lab hydraulic-gate from the project root.
Outputs: Add the box, drive, lane and gate to the studio and report the model clearances at each stroke.
Failure: Raise ValueError if the threshold lies outside the illustrated comparison or the stop extends beyond the mechanism.
Used by: The illustrated standalone lab, chapter and book through tools/studio.py.
"""

from math import atan, pi, tan

from geometry import cardboard_ring, flat_disc, insulated_lead, plan_stroke
from liquids import clear_wall
from studio import box, dimensions, light, material


def assemble() -> None:
    """Check all measured settings and show the closed barrier in the studio."""
    d = dimensions()
    hinge_z = d["hinge_height"]
    radius = d["bore"] / 2
    lane_min = d["lane_offset"] - d["lane_width"] / 2
    short = d["input_lever"]
    arm, arm_width, thickness = d["swing_arm"]
    long = arm - 5
    stop = d["stroke_stop"]
    heights = []
    for volume in d["trials_ml"]:
        travel = volume / (pi * radius**2)
        angle = atan(travel / short)
        clearance = hinge_z + lane_min * tan(angle)
        if travel > stop or lane_min <= 0 or d["lane_offset"] + d["lane_width"] / 2 >= long:
            raise ValueError("The marked stroke must fit below the stop and the barrier must span the lane")
        heights.append(clearance)
        print(f"Transfer {volume} ml: nominal clearance {clearance:.2f} cm at the near lane edge.")
    if not heights[0] < d["toy_height"] < heights[-1] or stop >= hinge_z * short / 5:
        raise ValueError("The toy height must cross the measured range and the short arm must clear the tray")
    cardboard = material("Brown box", (0.66, 0.48, 0.35), (40, 35, 40), 0.025)
    barrier = material("Striped barrier", (0.92, 0.57, 0.16), (25, 30, 25), 0.023)
    tray = material("Dark grey tray", (0.30, 0.36, 0.38), (8, 8, 8), 0.013)
    plastic = material("Clear syringes", (0.85, 0.93, 0.98), (1, 1, 1), 0, 0.2)
    clear_wall(plastic)
    ink = material("White lane marks", (0.9, 0.92, 0.87), (15, 15, 15), 0)
    tube = material("Water tube", (0.18, 0.55, 0.76), (12, 12, 12), 0.002)
    black = material("Dark plunger", (0.09, 0.14, 0.17), (8, 8, 8), 0.01)
    x, y = 9.0, -4.8
    box("Tray with marked lane", (6, -1, -0.3), (33, 22, 0.6), tray, 0.1)
    box("Syringe support", (-1, 0, 8), (18, 8, 16), cardboard, 0.06)
    for position in (x - 0.6, x + long - 0.5):
        box("Card support", (position, y, hinge_z / 2), (1, arm_width, hinge_z), cardboard, 0.02)
    box("Positive stop", (x - short, y, (hinge_z - stop) / 2), (1.2, arm_width, hinge_z - stop), cardboard, 0.02)
    box("Barrier arm", (x + (long - 5) / 2, y, hinge_z + thickness / 2), (arm, arm_width, thickness), barrier, 0.02)
    for lane_x in (x + lane_min, x + d["lane_offset"] + d["lane_width"] / 2):
        plan_stroke("Toy lane line", (lane_x, -9), (lane_x, 4), 0.002, ink)
    for name, position, barrel_base, pad_height in [
        ("A", -6, 8.8, 17.5),
        ("B", x - short, 4.1, hinge_z + thickness + 0.12),
    ]:
        cardboard_ring(f"{name} barrel", (position, y, barrel_base), radius + 0.1, 0.1, 6.4, plastic)
        pad_z = barrel_base + 6.4 if name == "A" else barrel_base
        flat_disc(f"{name} shaft", (position, y, (pad_z + pad_height) / 2), 0.19, abs(pad_z - pad_height), black)
        flat_disc(f"{name} pad", (position, y, pad_height), 0.9, 0.24, black)
        end_z = 8.4 if name == "A" else 10.9
        flat_disc(f"{name} hose tip", (position, y, end_z), 0.21, 0.8, plastic)
        box(f"{name} fixing band", (position, y, barrel_base + 3), (2.9, 1.7, 0.5), barrier, 0.025)
    insulated_lead(
        "Filled hose", [(-6, y, 8.1), (-5, -6.5, 6), (-0.5, -6.8, 7.7), (4.4, -6.8, 12.6), (x - short, y, 11.1)], tube
    )
    light((10, -23, 31), (5, -1, 8), 8000, 23)
    light((-20, 1, 20), (3, 0, 7), 5200, 16)
