"""Check the syringe-driven arm at its start and after a full ideal stroke.

Purpose: Model a pair of oral syringes standing in slots of a box frame. B lifts a loaded arm on a skewer beside a
    millimetre scale.
Scope: Dimensions are in centimetres except the marked syringe volumes. The water rise is an ideal liquid stroke.
    The air rise allows for the weight of the rice only. Friction, leaks and tubing stretch are left to a trial.
Usage: Run make model air-or-water-drive or make lab air-or-water-drive from the repository root.
Outputs: Add the frame, syringes, hose, loaded arm, its holder and the scale to the studio. Report the clearances and
    both rises.
Failure: Raise ValueError if a part collides, the stroke exceeds barrel travel, the arm leaves the scale or the
    frame tips.
Used by: The illustrated standalone lab, chapter and book through tools/studio.py.
"""

from math import cos, degrees, isclose, pi, radians, sin, tan

import bpy
from geometry import cardboard_ring, flat_disc, insulated_lead, mesh_extent, smooth_cylinder
from liquids import clear_wall
from studio import box, dimensions, light, material

#: Outer radius in centimetres of the wings at the top of a barrel.
WING_RADIUS = 1.35
#: Each doubled load must leave this much of the frame's own holding moment unused.
TIP_MARGIN = 1.5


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


def _slotted(d: dict, name: str, size: tuple, centres: tuple, top: float, finish) -> None:
    """Lay a board whose slots open at the front edge of the box.

    Args:
        d: Lab dimensions.
        name: Object name.
        size: Length and depth of the board.
        centres: Positions of the two barrels along the box.
        top: Height of the upper face.
        finish: Cardboard material.

    Raises:
        ValueError: If a barrel does not fit its slot or the wings could fall through.
    """
    length, depth = size
    wide, deep = d["slot"]
    barrel = d["barrel_bore"] + 2 * d["barrel_wall"]
    if not 0 < wide - barrel <= 0.2 or wide > 2 * WING_RADIUS - 0.5:
        raise ValueError("A slot must hold the barrel closely and carry its wings")
    thick, front = d["board"], -d["support"][1] / 2
    z = top - thick / 2
    box(name, (0, front + (deep + depth) / 2, z), (length, depth - deep, thick), finish, 0.02)
    edges = [-length / 2, *(x + side * wide / 2 for x in centres for side in (-1, 1)), length / 2]
    for left, right in zip(edges[::2], edges[1::2], strict=True):
        if right - left < 1.2:
            raise ValueError("Leave at least 12 mm of cardboard beside a slot")
        box(name, ((left + right) / 2, front + deep / 2, z), (right - left, deep, thick), finish, 0.02)


def _frame(d: dict, centres: tuple, finish, card) -> None:
    """Build the box without its front wall and hang the slotted shelf inside."""
    width, depth, height = d["support"]
    thick = d["board"]
    inside = width - 2 * thick
    box("Box floor", (0, 0, thick / 2), (width, depth, thick), finish, 0.02)
    box("Box back wall", (0, depth / 2 - thick / 2, height / 2), (width, thick, height), finish, 0.02)
    for side in (-1, 1):
        box("Box side wall", (side * (width - thick) / 2, 0, height / 2), (thick, depth, height), finish, 0.02)
    _slotted(d, "Box top", (width, depth), centres, height, finish)
    shelf = d["shelf"]
    span = shelf["length"] - 2 * shelf["flap"]
    if not 0 <= inside - span <= 0.5 or shelf["depth"] > depth - thick:
        raise ValueError("The shelf must fit between the side walls")
    _slotted(d, "Shelf", (span, shelf["depth"]), centres, shelf["height"], card)
    for side in (-1, 1):
        x = side * (inside - thick) / 2
        z = shelf["height"] - thick - shelf["flap"] / 2
        box("Shelf flap", (x, (shelf["depth"] - depth) / 2, z), (thick, shelf["depth"], shelf["flap"]), card, 0.02)
    if not d["barrel_bottom"] < shelf["height"] - thick < shelf["height"] < height - 3:
        raise ValueError("The shelf must hold the barrels near their lower ends")
    print(f"Shelf {span:.1f} cm between its folds in a {inside:.1f} cm wide frame, top at {shelf['height']} cm.")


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
    if bend >= mouth or bend - radius - d["hose_outer_radius"] - d["board"] < 0.2:
        raise ValueError("The hose needs slack and clearance above the floor of the box")
    insulated_lead("Soft connecting hose", [(x_a, y, mouth), *arc, (x_b, y, mouth)], plastic)
    bpy.data.objects["Soft connecting hose"].data.bevel_depth = d["hose_outer_radius"]
    print(f"Hose clearance above the floor of the box {bend - radius - d['hose_outer_radius'] - d['board']:.2f} cm.")


def _swing(d: dict, pad_top: float) -> tuple[float, float]:
    """Return the angle at which the arm rests on the pad, and the distance of that contact from the skewer."""
    pivot, half = d["support"][2] + d["holder"]["hole"], d["arm"][2] / 2
    found = []
    for x in (d["pivot_to_b"] - d["pad_radius"], d["pivot_to_b"] + d["pad_radius"]):
        low, high = radians(-45), radians(60)
        for _ in range(60):
            angle = (low + high) / 2
            if pivot + x * tan(angle) - half / cos(angle) < pad_top:
                low = angle
            else:
                high = angle
        found.append((high, x))
    return max(found)


def _arm(d: dict, pivot: tuple, angle: float, finishes: tuple) -> bpy.types.Object:
    """Fold the arm round the skewer, load its end with rice and stand the holder on the box."""
    card, wood, clay, cloth = finishes
    length, width, thick = d["arm"]
    holder, (radius, skewer) = d["holder"], d["skewer"]
    x, y, z = pivot
    top, sheet = d["support"][2], d["board"]
    base = holder["strip"] - 2 * holder["ear"]
    if base - 2 * sheet - width < 0.2:
        raise ValueError("The arm must turn freely between the ears")
    if z - radius - sheet <= top + sheet:
        raise ValueError("The fold of the arm must clear the base of the holder")
    box("Holder base", (x, y, top + sheet / 2), (holder["width"], base, sheet), card, 0.02)
    for side in (-1, 1):
        ear = (x, y + side * (base - sheet) / 2, top + holder["ear"] / 2)
        box("Holder ear", ear, (holder["width"], sheet, holder["ear"]), card, 0.02)
    if skewer - base < 1.5:
        raise ValueError("The skewer must stick out on both sides")
    for name, size, span, finish in (
        ("Skewer", radius, skewer, wood),
        ("Arm fold", thick / 2 + radius, width, card),
    ):
        smooth_cylinder(name, pivot, size, span, finish, sides=48).rotation_euler = (pi / 2, 0, 0)

    for side in (-1, 1):
        end = (x, y + side * (skewer / 2 - 0.2), z)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=0.5, location=end)
        bpy.context.object.name = "Clay ball"
        bpy.context.object.data.materials.append(clay)

    def place(name, along, above, size, finish, rounding):
        centre = (x + along * cos(angle) - above * sin(angle), y, z + along * sin(angle) + above * cos(angle))
        part = box(name, centre, size, finish, rounding)
        part.rotation_euler = (0, -angle, 0)
        bpy.context.view_layer.update()
        return part

    arm = place("Doubled cardboard arm", length / 2, 0, (length, width, thick), card, 0.02)
    bag_x, bag_y, bag_z = d["rice_bag"]
    place("Rice bag", length - bag_x / 2, thick / 2 + bag_z / 2, (bag_x, bag_y, bag_z), cloth, 0.7)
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


def _end_height(d: dict, angle: float) -> float:
    """Return the height of the lower edge at the end of the arm above the skewer."""
    return d["arm"][0] * sin(angle) - d["arm"][2] / 2 * cos(angle)


def _check_rises(d: dict, area: float, pad_top: float, start: float, contact: float) -> None:
    """Compare the ideal water rise with air squeezed by the rice alone."""
    lever = (d["arm"][0] - d["rice_bag"][0] / 2) / contact
    pressure = d["rice_grams"] / 1000 * 9.81 * lever / (area / 1e4)
    trapped = d["start_ml"][0] + pi * d["hose_inner_radius"] ** 2 * d["hose_length"]
    lost = trapped * pressure / (101325 + pressure)
    print(f"Rice presses B with {pressure / 1000:.1f} kPa and squeezes {trapped:.1f} ml of air by {lost:.2f} ml.")
    for name, moved in (("Water", d["stroke_ml"]), ("Air", d["stroke_ml"] - lost)):
        angle, _ = _swing(d, pad_top + moved / area)
        rise = 10 * (_end_height(d, angle) - _end_height(d, start))
        if not 0 < rise < d["scale_top_mm"]:
            raise ValueError("The end of the arm must stay on the scale")
        print(f"{name}: B rises {10 * moved / area:.1f} mm, arm end {rise:.0f} mm at {degrees(angle):.1f} degrees.")


def _check_balance(d: dict, pivot_x: float, x_a: float) -> None:
    """Check that two bags of rice beyond the right edge and a push on A leave the frame standing."""
    edge = d["support"][0] / 2
    beyond = pivot_x + d["arm"][0] - d["rice_bag"][0] / 2 - edge
    load, hold = 2 * d["rice_grams"] * beyond, d["box_grams"] * edge
    if hold < TIP_MARGIN * load:
        raise ValueError("Two bags of rice would tip the empty box")
    if not -edge < x_a - d["pad_radius"]:
        raise ValueError("The push on A must land inside the base")
    print(f"Two bags of rice tip with {load:.0f} g cm; the empty frame alone holds {hold:.0f} g cm.")


def _pivot(d: dict, x_a: float, x_b: float, y: float) -> tuple[float, float, float]:
    """Return the middle of the skewer after checking that the holder clears both syringes."""
    x, half = x_b - d["pivot_to_b"], d["holder"]["width"] / 2
    if x - half - x_a - WING_RADIUS < 0.5:
        raise ValueError("The holder must leave room for the wings of A")
    if x_b - WING_RADIUS - x - half < 0.1:
        raise ValueError("The holder must leave room for the wings of B")
    return x, y, d["support"][2] + d["holder"]["hole"]


def assemble() -> None:
    """Check travel, pad contact, clearances and the reading at the end of the arm."""
    d = dimensions()
    base = material("Teal cardboard box", (0.30, 0.60, 0.52), (35, 18, 30), 0.026)
    card = material("Orange cardboard arm", (0.84, 0.44, 0.17), (18, 28, 30), 0.026)
    tray_finish = material("Grey plastic tray", (0.55, 0.63, 0.67), (10, 10, 10), 0.015)
    wood = material("Pale wooden skewer", (0.78, 0.6, 0.36), (20, 20, 4), 0.01)
    clay = material("Violet modelling clay", (0.42, 0.33, 0.62), (14, 14, 14), 0.01)
    black = material("Dark plunger plastic", (0.1, 0.15, 0.18), (12, 12, 12), 0.008)
    plastic = material("Clear dispenser and tube", (0.84, 0.93, 0.96), (1, 1, 1), 0, 0.18)
    clear_wall(plastic)
    cloth = material("Cream fabric bag", (0.88, 0.80, 0.62), (14, 14, 14), 0.02)
    paper = material("White paper", (0.93, 0.93, 0.90), (20, 20, 20), 0.004)
    ink = material("Dark ink", (0.05, 0.08, 0.12), (1, 1, 1), 0)
    width, depth, top = d["support"]
    box("Spill tray", (2.5, 0, -0.3), (*d["tray"], 0.6), tray_finish, 0.1)
    input_ml, output_ml = d["start_ml"]
    stroke, area = d["stroke_ml"], pi * (d["barrel_bore"] / 2) ** 2
    if not 0 < stroke < input_ml or output_ml + stroke >= 10:
        raise ValueError("The stroke must stay between the marks on both barrels")
    x_b = width / 2 - d["b_from_right_edge"]
    x_a = x_b - d["barrel_spacing"]
    # Each barrel touches the closed end of its slot.
    y = -depth / 2 + d["slot"][1] - d["barrel_bore"] / 2 - d["barrel_wall"]
    _frame(d, (x_a, x_b), base, card)
    _syringe(d, x_a, y, input_ml, plastic, black)
    output = _syringe(d, x_b, y, output_ml, plastic, black)
    if not isclose(d["barrel_bottom"] + d["barrel_height"] - 0.12, top, abs_tol=0.01):
        raise ValueError("The wings must rest on the top of the box")
    _hose(d, x_a, x_b, y, plastic)

    pad_bottom, pad_top = mesh_extent(output, 2)
    if pad_bottom <= d["barrel_bottom"] + d["barrel_height"]:
        raise ValueError("The pad of B must clear its barrel at 0 ml")
    pivot = _pivot(d, x_a, x_b, y)
    start, contact = _swing(d, pad_top)
    arm = _arm(d, pivot, start, (card, wood, clay, cloth))
    zero = pivot[2] + _end_height(d, start)
    front, back = mesh_extent(arm, 1)
    if not front < y - d["pad_radius"] < y + d["pad_radius"] < back:
        raise ValueError("The arm must cover the whole pad")
    over_box = pivot[2] + (width / 2 - pivot[0]) * tan(start) - d["arm"][2] / 2 / cos(start)
    if over_box <= top:
        raise ValueError("The arm must rest on B and not on the box")
    edge = _scale(d, zero, back, paper, ink)
    if mesh_extent(arm, 0)[1] >= edge - 1:
        raise ValueError("Keep the lines visible beside the end of the arm")
    print(f"Pad of B {10 * (pad_top - top):.1f} mm above the box; arm starts at {degrees(start):.1f} degrees.")
    print(f"Arm {10 * (over_box - top):.1f} mm above the edge of the box; zero line {zero:.2f} cm above the tray.")
    _check_rises(d, area, pad_top, start, contact)
    _check_balance(d, pivot[0], x_a)
    light((10, -26, 35), (0, 0, 9), 10000, 25)
    light((-30, -5, 22), (0, 0, 9), 5100, 19)
