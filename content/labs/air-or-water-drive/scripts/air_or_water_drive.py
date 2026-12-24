"""Check the syringe-driven arm at its start and after a full ideal stroke.

Purpose: Model a tabletop pair of oral syringes that lifts a loaded cardboard arm beside a millimetre scale.
Scope: Dimensions are in centimetres except the marked syringe volumes. The water rise is an ideal liquid stroke.
    The air rise allows for the weight of the rice only. Friction, leaks and tubing stretch are left to a trial.
Usage: Run make model air-or-water-drive or make lab air-or-water-drive from the repository root.
Outputs: Add the box, syringes, hose, loaded arm and scale to the studio and report the clearances and both rises.
Failure: Raise ValueError if a part collides, the stroke exceeds barrel travel or the arm leaves the scale.
Used by: The illustrated standalone lab, chapter and book through tools/studio.py.
"""

from math import atan, cos, degrees, isclose, pi, sin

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
    return flat_disc("Finger pad", (x, y, seal + length + 0.07), d["pad_radius"], 0.14, black)


def _hose(d: dict, x_a: float, x_b: float, y: float, plastic) -> None:
    """Hang the hose as a U between the two tips and check its length and clearance."""
    insertion, tip = d["tip_insertion"], d["tip_length"]
    if not 0 < insertion < tip or d["hose_inner_radius"] >= d["tip_radius"]:
        raise ValueError("Tubing must fit snugly over the model tips")
    mouth = d["barrel_bottom"] - tip + insertion
    radius = (x_b - x_a) / 2
    bend = mouth - (d["hose_length"] - pi * radius) / 2
    middle = (x_a + x_b) / 2
    arc = [(middle - radius * cos(i * pi / 48), y, bend - radius * sin(i * pi / 48)) for i in range(49)]
    if bend >= mouth or bend - radius - d["hose_outer_radius"] < 0.25:
        raise ValueError("The hose needs slack and clearance above the tray")
    insulated_lead("Soft connecting hose", [(x_a, y, mouth), *arc, (x_b, y, mouth)], plastic)
    bpy.data.objects["Soft connecting hose"].data.bevel_depth = d["hose_outer_radius"]
    print(f"Hose clearance above the tray {bend - radius - d['hose_outer_radius']:.2f} cm.")


def _swing(d: dict, pad_top: float) -> float:
    """Return the arm angle when its flat underside meets the pad edge nearer the fold."""
    return atan((pad_top - d["support"][2]) / (d["hinge_to_b"] - d["pad_radius"]))


def _arm(d: dict, hinge_x: float, angle: float, card, tape, cloth) -> bpy.types.Object:
    """Add the taped flap, the swinging part resting on B and the bag of rice at its end."""
    length, width, thick = d["arm"]
    flap, top = d["arm_flap"], d["support"][2]
    free = length - flap
    y = -d["support"][1] / 2 - d["arm_overhang"] + width / 2
    box("Cardboard flap", (hinge_x - flap / 2, y, top + thick / 2), (flap, width, thick), card, 0.02)
    for x in (hinge_x - flap + 0.3, hinge_x - 1.2):
        box("Yellow tape on the flap", (x, y + 0.8, top + thick + 0.02), (1.2, width + 1.4, 0.04), tape, 0.01)

    def place(name, along, above, size, finish, radius):
        centre = (
            hinge_x + along * cos(angle) - above * sin(angle),
            y,
            top + along * sin(angle) + above * cos(angle),
        )
        part = box(name, centre, size, finish, radius)
        part.rotation_euler = (0, -angle, 0)
        bpy.context.view_layer.update()
        return part

    arm = place("Cardboard arm", free / 2, thick / 2, (free, width, thick), card, 0.02)
    bag_x, bag_y, bag_z = d["rice_bag"]
    place("Rice bag", free - bag_x / 2, thick + bag_z / 2, (bag_x, bag_y, bag_z), cloth, 0.7)
    return arm


def _scale(d: dict, zero: float, arm_back: float, paper, ink) -> float:
    """Tape the folded scale to the right side of the box just behind the arm."""
    width, height = d["scale_card"]
    flap, right = d["scale_flap"], d["support"][0] / 2
    y, bottom = arm_back + 0.25, zero - d["scale_zero"]
    middle = bottom + height / 2
    box("White paper scale", (right + (width - flap) / 2, y, middle), (width - flap, 0.1, height), paper, 0)
    box("White paper scale flap", (right + 0.05, y + flap / 2, middle), (0.1, flap, height), paper, 0)
    for mm in range(0, d["scale_top_mm"] + 1, 5):
        thick = 0.11 if mm % 10 == 0 else 0.05
        box("Ink line", (right + (width - flap) / 2, y - 0.06, zero + mm / 10), (width - flap - 1, 0.02, thick), ink, 0)
    if y + flap > d["support"][1] / 2 or d["support"][2] - bottom < 4:
        raise ValueError("The flap needs at least 4 cm of box side to hold the scale")
    return right + width - flap


def _check_rises(d: dict, area: float, pad_top: float, start: float) -> None:
    """Compare the ideal water rise with air squeezed by the rice alone."""
    free = d["arm"][0] - d["arm_flap"]
    lever = (free - d["rice_bag"][0] / 2) / (d["hinge_to_b"] - d["pad_radius"])
    pressure = d["rice_grams"] / 1000 * 9.81 * lever / (area / 1e4)
    trapped = d["start_ml"][0] + pi * d["hose_inner_radius"] ** 2 * d["hose_length"]
    lost = trapped * pressure / (101325 + pressure)
    print(f"Rice presses B with {pressure / 1000:.1f} kPa and squeezes {trapped:.1f} ml of air by {lost:.2f} ml.")
    for name, moved in (("Water", d["stroke_ml"]), ("Air", d["stroke_ml"] - lost)):
        angle = _swing(d, pad_top + moved / area)
        rise = 10 * free * (sin(angle) - sin(start))
        if not 0 < rise < d["scale_top_mm"]:
            raise ValueError("The end of the arm must stay on the scale")
        print(f"{name}: B rises {10 * moved / area:.1f} mm, arm end {rise:.0f} mm at {degrees(angle):.1f} degrees.")


def assemble() -> None:
    """Check travel, pad contact, clearances and the reading at the end of the arm."""
    d = dimensions()
    base = material("Teal cardboard box", (0.30, 0.60, 0.52), (35, 18, 30), 0.026)
    card = material("Orange cardboard arm", (0.84, 0.44, 0.17), (18, 28, 30), 0.026)
    tray_finish = material("Grey plastic tray", (0.55, 0.63, 0.67), (10, 10, 10), 0.015)
    tape = material("Yellow tape", (0.90, 0.72, 0.25), (30, 30, 30), 0.01)
    black = material("Dark plunger plastic", (0.1, 0.15, 0.18), (12, 12, 12), 0.008)
    plastic = material("Clear dispenser and tube", (0.84, 0.93, 0.96), (1, 1, 1), 0, 0.18)
    clear_wall(plastic)
    cloth = material("Cream fabric bag", (0.88, 0.80, 0.62), (14, 14, 14), 0.02)
    paper = material("White paper", (0.93, 0.93, 0.90), (20, 20, 20), 0.004)
    ink = material("Dark ink", (0.05, 0.08, 0.12), (1, 1, 1), 0)
    width, depth, top = d["support"]
    box("Spill tray", (2.5, 0, -0.3), (*d["tray"], 0.6), tray_finish, 0.1)
    box("Support box", (0, 0, top / 2), (width, depth, top), base, 0.06)
    input_ml, output_ml = d["start_ml"]
    stroke, area = d["stroke_ml"], pi * (d["barrel_bore"] / 2) ** 2
    if not 0 < stroke < input_ml or output_ml + stroke >= 10:
        raise ValueError("The stroke must stay between the marks on both barrels")
    x_b = width / 2 - d["b_from_right_edge"]
    x_a = x_b - d["barrel_spacing"]
    y = -depth / 2 - d["barrel_bore"] / 2 - d["barrel_wall"] - 0.08
    _syringe(d, x_a, y, input_ml, plastic, black)
    output = _syringe(d, x_b, y, output_ml, plastic, black)
    for x in (x_a, x_b):
        for z in (10.6, 15.0):
            box("Barrel fixing tape", (x, y, z), (3.4, 1.88, 0.78), tape, 0.05)
    _hose(d, x_a, x_b, y, plastic)

    pad_bottom, pad_top = mesh_extent(output, 2)
    if pad_bottom <= d["barrel_bottom"] + d["barrel_height"]:
        raise ValueError("The pad of B must clear its barrel at 0 ml")
    hinge_x = x_b - d["hinge_to_b"]
    if hinge_x - d["arm_flap"] - x_a - d["pad_radius"] < 0.5:
        raise ValueError("The flap must leave room for the pad of A")
    start = _swing(d, pad_top)
    arm = _arm(d, hinge_x, start, card, tape, cloth)
    free = d["arm"][0] - d["arm_flap"]
    zero = top + free * sin(start)
    front, back = mesh_extent(arm, 1)
    if not front < y - d["pad_radius"] < y + d["pad_radius"] < back or back <= -depth / 2:
        raise ValueError("The arm must cover the whole pad and reach over the box")
    if not isclose(mesh_extent(arm, 0)[1], hinge_x + free * cos(start), abs_tol=0.05):
        raise ValueError("The arm end must meet the zero line")
    edge = _scale(d, zero, back, paper, ink)
    if hinge_x + free * cos(start) >= edge - 1:
        raise ValueError("Keep the lines visible beside the end of the arm")
    print(f"Pad of B {10 * (pad_top - top):.1f} mm above the box; arm starts at {degrees(start):.1f} degrees.")
    print(f"Zero line {zero:.2f} cm above the tray; pad centre {y - front:.2f} cm from the front edge of the arm.")
    _check_rises(d, area, pad_top, start)
    light((10, -26, 35), (0, 0, 9), 10000, 25)
    light((-30, -5, 22), (0, 0, 9), 5100, 19)
