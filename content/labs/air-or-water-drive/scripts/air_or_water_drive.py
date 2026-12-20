"""Check the syringe-driven arm in its start and full-stroke positions.

Purpose: Model a tabletop pair of oral syringes and the loaded arm above the output plunger.
Scope: Dimensions are in centimetres except the marked syringe volumes. The calculated rise is an ideal liquid stroke.
    The model does not predict actual friction, trapped air, tubing compliance or the release response of the arm.
Usage: Run make model air-or-water-drive or make lab air-or-water-drive from the repository root.
Outputs: Add the chassis, syringes, hose and loaded arm to the studio and report the clearances and ideal angular range.
Failure: Raise ValueError if the stroke exceeds barrel travel or the parts cannot meet over the support and tray.
Used by: The illustrated standalone lab, chapter and book through tools/studio.py.
"""

from math import atan, cos, degrees, pi, sin

import bpy
from geometry import cardboard_ring, flat_disc, insulated_lead, mesh_extent
from liquids import clear_wall
from studio import box, dimensions, light, material


def _syringe(d: dict, x: float, y: float, volume: float, plastic, black):
    """Build the vertical oral syringe and return its pad in the calibrated position."""
    radius = d["barrel_bore"] / 2
    bottom, height, wall = d["barrel_bottom"], d["barrel_height"], d["barrel_wall"]
    seal = bottom + volume / (pi * radius**2)
    if seal >= bottom + height:
        raise ValueError("The plunger seal exceeds its barrel travel")
    cardboard_ring("Clear oral syringe barrel", (x, y, bottom), radius + wall, wall, height, plastic)
    cardboard_ring("Barrel flange", (x, y, bottom + height - 0.12), 1.05, 0.30, 0.12, plastic)
    cardboard_ring("Tip", (x, y, bottom - d["tip_length"]), d["tip_radius"], 0.06, d["tip_length"], plastic)
    flat_disc("Syringe seal", (x, y, seal - 0.06), radius - 0.01, 0.12, black)
    length = d["shaft_length"]
    flat_disc("Plunger shaft", (x, y, seal + length / 2), 0.19, length, black)
    return flat_disc("Finger pad", (x, y, seal + length + 0.07), 0.97, 0.14, black)


def assemble() -> None:
    """Check travel, pad contact, rest support and hose overlap."""
    d = dimensions()
    base = material("Reused cardboard box", (0.63, 0.46, 0.26), (35, 18, 30), 0.026)
    arm_finish = material("Cardboard arm", (0.84, 0.54, 0.21), (18, 28, 30), 0.026)
    tray_finish = material("Green tray", (0.19, 0.47, 0.39), (10, 10, 10), 0.015)
    tape = material("Yellow tape", (0.90, 0.72, 0.25), (30, 30, 30), 0.01)
    black = material("Dark plunger plastic", (0.1, 0.15, 0.18), (12, 12, 12), 0.008)
    plastic = material("Clear dispenser and tube", (0.84, 0.93, 0.96), (1, 1, 1), 0, 0.18)
    clear_wall(plastic)
    tray_width, tray_depth = d["tray"]
    width, depth, support_height = d["support"]
    box("Spill tray", (2.5, 0, -0.3), (tray_width, tray_depth, 0.6), tray_finish, 0.1)
    box("Support box", (0, 0, support_height / 2), (width, depth, support_height), base, 0.06)
    input_ml, output_ml = d["air_start_ml"]
    x_b = width / 2 - 1.5
    x_a = x_b - d["barrel_spacing"]
    y = -depth / 2 - 0.93
    _syringe(d, x_a, y, input_ml, plastic, black)
    output = _syringe(d, x_b, y, output_ml, plastic, black)
    for x in (x_a, x_b):
        for z in (10.4, 15.1):
            box("Barrel fixing tape", (x, y, z), (3.4, 1.88, 0.55), tape, 0.05)
    insertion, tip = d["tip_insertion"], d["tip_length"]
    hose_end = d["barrel_bottom"] - tip + insertion
    path = [(x_a, y, hose_end), (x_a, y, 4), ((x_a + x_b) / 2, y, 2), (x_b, y, 4), (x_b, y, hose_end)]
    hose_radius = d["hose_outer_radius"]
    insulated_lead("Soft connecting hose", path, plastic)
    bpy.data.objects["Soft connecting hose"].data.bevel_depth = hose_radius
    horizontal_run = d["barrel_spacing"]
    if not 0 < insertion < tip or d["hose_inner_radius"] >= d["tip_radius"]:
        raise ValueError("Tubing must fit snugly over the model tips")
    if min(z for _, _, z in path) <= hose_radius or d["hose_length"] <= horizontal_run + 2 * (hose_end - 4):
        raise ValueError("The hose needs slack and clearance above the tray")
    pad_bottom, pad_top = mesh_extent(output, 2)
    flange_top = d["barrel_bottom"] + d["barrel_height"]
    shim_height = pad_bottom - flange_top
    if shim_height <= 0:
        raise ValueError("The output pad needs room for the card stop at its start mark")
    # The two pieces rest on the flange and leave the plunger shaft free to rise.
    for offset in (-0.55, 0.55):
        box(
            "Card stop under the output pad",
            (x_b, y + offset, flange_top + shim_height / 2),
            (0.95, 0.44, shim_height),
            arm_finish,
            0.01,
        )
    thickness, length = d["arm_thickness"], d["arm_length"]
    distance = d["hinge_to_contact"]
    hinge_x = x_b - distance
    block_height = pad_top - support_height
    box(
        "Card support built up to the hinge",
        (hinge_x - 0.6, y + 0.8, support_height + block_height / 2),
        (1.2, 3.2, block_height),
        base,
        0.04,
    )
    box(
        "Arm supported by the plunger",
        (hinge_x + length / 2, y, pad_top + thickness / 2),
        (length, d["arm_width"], thickness),
        arm_finish,
        0.02,
    )
    box("Tape hinge", (hinge_x, y, pad_top + thickness), (1, 2.8, 0.04), tape, 0.01)
    bag_x, bag_y, bag_z = d["ballast"]
    box(
        "Taped rice ballast",
        (hinge_x + length - bag_x / 2, y, pad_top + thickness + bag_z / 2),
        (bag_x, bag_y, bag_z),
        tape,
        0.25,
    )
    stroke = d["maximum_stroke_ml"]
    swept_height = stroke / (pi * (d["barrel_bore"] / 2) ** 2)
    angle = atan(swept_height / distance)
    if not 0 < stroke < input_ml or output_ml + stroke >= 10 or distance >= length * cos(angle):
        raise ValueError("The demonstration stroke cannot reach its intended arm position")
    print(f"Ideal liquid stroke {swept_height:.2f} cm; arm rises to approximately {degrees(angle):.1f} degrees.")
    print(f"Output pad height {pad_top:.2f} cm; nominal stop height {shim_height:.2f} cm.")
    print(f"Arm end rises {length * sin(angle):.2f} cm at the model angle.")
    light((10, -26, 35), (0, 0, 9), 10000, 25)
    light((-30, -5, 22), (0, 0, 9), 5100, 19)
