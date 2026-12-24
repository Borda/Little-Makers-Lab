"""Check the cup, vent and stiff card before the pressure comparison.

Purpose: Model the perforated cup, the tape over its hole and the centred card at the start of the sink trial.
Scope: Dimensions are in centimetres. The water surface is illustrative, and the clear plastic holder omits hands and the tap.
    The geometry tests physical clearance and coverage. It provides no evidence about leak rates or the reliability of a seal.
Usage: Run make model glass-with-card or make lab glass-with-card from the repository root.
Outputs: Add the prepared cup, tape, card and sink to the studio and print the measurements used to check the fit.
Failure: Raise ValueError when the card cannot span the rim, the tape misses the hole or hides its tab,
    or the vent, walls or sink clearances overlap.
Used by: The standalone lab and illustrated chapter and book builds through tools/studio.py.
"""

from basin import molded_basin
from geometry import cardboard_ring, check_length, mesh_extent, smooth_cylinder
from liquids import clear_wall, liquid
from studio import box, dimensions, light, material


def assemble() -> None:
    """Check fit at the cup opening and show the setup just before turning."""
    d = dimensions()
    radius, height, wall = d["rim_radius"], d["cup_height"], d["wall"]
    vent, side, thickness = d["vent_radius"], d["card_side"], d["card_thickness"]
    sink_length, sink_width = d["sink_size"]
    sink_depth = d["sink_depth"]
    overhang = side / 2 - radius
    if not 0 < vent < radius - wall < radius or overhang <= 0 or side >= min(sink_length, sink_width):
        raise ValueError("The vent must fit inside the cup and the card must cover its rim without crossing the sink")
    tape, tab = d["tape_thickness"], d["tab_length"]
    # Folding the tab back on itself shortens the strip by the length of the tab.
    tape_end = d["tape_length"] - tab - d["tape_start"]
    if not (d["tape_start"] > 2 * vent and d["tape_width"] > 4 * vent and tape_end - tab >= radius):
        raise ValueError("The tape must seal around the hole and its folded tab must reach past the base")
    # Keep the cover on the rim, ready to be pressed by the child's hand before turning.
    clear = material("Clear rigid plastic", (0.84, 0.96, 0.98), (1, 1, 1), 0, 0.1)
    clear_wall(clear)
    clear.node_tree.nodes.get("Principled BSDF").inputs["Alpha"].default_value = 0.9
    sink = material("Pale green sink", (0.65, 0.79, 0.75), (8, 8, 8), 0.005)
    steel = material("Drain cover", (0.30, 0.40, 0.42), (10, 10, 10), 0.005)
    water = material("Water", (0.68, 0.87, 0.94), (1, 1, 1), 0, 0.08)
    liquid(water, tint=(0.42, 0.76, 0.95), ripple=0)
    card_finish = material("Blue plastic lid sheet", (0.04, 0.34, 0.65), (10, 10, 10), 0.007)
    floor = 0.5
    molded_basin(sink_length, sink_width, floor, 0.35, sink_depth, 4, sink)
    smooth_cylinder("Drain cover", (7, 0, floor + 0.05), 1.1, 0.1, steel, sides=32)
    center_x, center_y = -2.0, 5.0
    tape_finish = material("Yellow tape", (0.95, 0.62, 0.10), (10, 10, 10), 0.004)
    strip = box(
        "Tape over the hole",
        (center_x + (tape_end - d["tape_start"]) / 2, center_y, floor + tape / 2),
        (tape_end + d["tape_start"], d["tape_width"], tape),
        tape_finish,
        0.002,
    )
    drain_floor, floor = floor, floor + tape
    cup = cardboard_ring("Clear cup wall", (center_x, center_y, floor), radius, wall, height, clear)
    base = cardboard_ring(
        "Perforated cup base", (center_x, center_y, floor), radius - wall, radius - wall - vent, wall, clear
    )
    # A submillimetre inset leaves the plastic and liquid optical boundaries distinct.
    fill_height = height - wall - 0.02
    smooth_cylinder(
        "Water to rim",
        (center_x, center_y, floor + wall + fill_height / 2),
        radius - wall - 0.01,
        fill_height,
        water,
        sides=64,
    )
    card = box(
        "Card over the cup",
        (center_x, center_y, floor + height + thickness / 2),
        (side, side, thickness),
        card_finish,
        0.02,
    )
    check_length("Tape contact", mesh_extent(strip, 2)[1], mesh_extent(base, 2)[0])
    check_length("Free tape tab", mesh_extent(strip, 0)[1] - mesh_extent(cup, 0)[1], tab)
    check_length("Tape on the sink", mesh_extent(strip, 2)[0], drain_floor)
    check_length("Card contact", mesh_extent(card, 2)[0], mesh_extent(cup, 2)[1])
    drilled_radius = min(
        ((vertex.co.x - center_x) ** 2 + (vertex.co.y - center_y) ** 2) ** 0.5 for vertex in base.data.vertices
    )
    check_length("Vent radius", drilled_radius, vent)
    check_length("Card overhang", mesh_extent(cup, 0)[0] - mesh_extent(card, 0)[0], overhang)
    print(
        f"Vent {2 * drilled_radius:.2f} cm across. Centred card overhang {overhang:.2f} cm per side. Free tab {tab:.2f} cm."
    )
    light((-15, -20, 28), (0, 0, 4), 8200, 18)
    light((20, 12, 21), (0, 0, 5), 5000, 13)
