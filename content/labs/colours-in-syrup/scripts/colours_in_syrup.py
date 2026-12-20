"""Check the spacing in a two-cup syrup demonstration.

Purpose: Model the dry support, rotating cup and syrup annulus for the opening illustration.
Scope: Dimensions are in centimetres. The rendered dots are static starting markers and the syrup is a geometric fill.
    The model does not establish fluid trajectories, the actual amount of ballast needed or whether dyes will trace reversibly.
Usage: Run make model colours-in-syrup or make lab colours-in-syrup at the repository root.
Outputs: Add the cups, card collar, ballast, spacer and syrup to the studio and report the critical clearances and depth.
Failure: Raise ValueError if the fit prevents rotation, submersion or access by the pipette tip.
Used by: The illustrated standalone lab, chapter and book through tools/studio.py.
"""

from geometry import cardboard_ring, check_length, flat_disc, mesh_extent, plan_stroke
from liquids import clear_wall, liquid
from studio import box, dimensions, light, material


def assemble() -> None:
    """Check fit and assemble the initial state of the two-cup comparison."""
    d = dimensions()
    outer, inner, wall = d["outer_inside_radius"], d["inner_outside_radius"], d["wall"]
    outer_h, inner_h = d["outer_height"], d["inner_height"]
    spacer, fill = d["spacer_height"], d["fill_height"]
    collar, play = d["collar_radius"], d["collar_clearance"]
    gap = outer - inner
    if gap - play <= 2 * d["pipette_radius"] or collar <= outer + wall or play <= 0:
        raise ValueError("The collar and pipette must clear the inner cup, and the collar must span the outside rim")
    if not wall < spacer < fill < outer_h < spacer + inner_h:
        raise ValueError("The spacer must fit below the syrup and the inner cup must project above the outer rim")
    plastic = material("Clear cups", (0.9, 0.96, 0.98), (1, 1, 1), 0, 0.18)
    clear_wall(plastic)
    syrup = material("Clear glucose syrup", (0.97, 0.87, 0.53), (1, 1, 1), 0, 0.11)
    liquid(syrup, tint=(0.95, 0.88, 0.58), index=1.44, ripple=0.005)
    card = material("Paper collar", (0.85, 0.76, 0.55), (20, 20, 20), 0.01)
    water = material("Clear ballast water", (0.82, 0.92, 0.98), (1, 1, 1), 0, 0.12)
    liquid(water, ripple=0.004)
    cap = material("Red plastic cap", (0.71, 0.13, 0.08), (20, 20, 20), 0.01)
    tray = material("Blue tray", (0.30, 0.60, 0.68), (10, 10, 10), 0.01)
    ink = material("Dark marker", (0.08, 0.13, 0.17), (8, 8, 8), 0)
    cutout = inner + play
    left = cardboard_ring("Wider cup wall", (0, 0, 0), outer + wall, wall, outer_h, plastic)
    right = cardboard_ring("Turning inner wall", (0, 0, spacer), inner, wall, inner_h, plastic)
    under = flat_disc("Wider cup base", (0, 0, wall / 2), outer, wall, plastic)
    flat_disc("Inner cup base", (0, 0, spacer + wall / 2), inner - wall, wall, plastic)
    flat_disc("Clear water ballast", (0, 0, spacer + wall + 3), inner - wall - 0.01, 6, water)
    flat_disc("Supporting bottle cap", (0, 0, (wall + spacer) / 2), d["spacer_radius"], spacer - wall, cap)
    cardboard_ring("Syrup in the side gap", (0, 0, wall), outer - 0.006, gap - 0.012, fill - wall, syrup)
    cardboard_ring(
        "Syrup under the narrow cup", (0, 0, wall), inner + 0.002, inner - d["spacer_radius"], spacer - wall, syrup
    )
    cardboard_ring("Centering card", (0, 0, outer_h), collar, collar - cutout, d["collar_thickness"], card)
    top = outer_h + d["collar_thickness"]
    plan_stroke("Start mark", (0, -collar + 0.12), (0, -cutout), top, ink)
    plan_stroke("Quarter-turn mark", (cutout, 0), (collar - 0.12, 0), top, ink)
    plan_stroke("Moving mark", (0, -inner + wall), (0, -inner), spacer + inner_h, ink)
    for position, color in [((-2.54, -2.76, 3.4), (0.71, 0.04, 0.16)), ((2.54, -2.76, 3.4), (0.04, 0.35, 0.90))]:
        dye = material("Syrup colour marker", color, (1, 1, 1), 0, 0.4)
        flat_disc("Starting dye dot", position, 0.12, 0.14, dye, sides=32)
    box("Tray floor", (0, 0, -0.22), (26, 22, 0.44), tray, 0.05)
    check_length("Measured side gap", mesh_extent(left, 0)[1] - wall - mesh_extent(right, 0)[1], gap)
    check_length("Spacer height", mesh_extent(right, 2)[0] - mesh_extent(under, 2)[0], spacer)
    print(f"Syrup gap {gap:.2f} cm; minimum with collar play {gap - play:.2f} cm; fill height {fill:.2f} cm.")
    light((10, -14, 21), (0, 0, 3), 2800, 10)
    light((-12, 8, 18), (0, 0, 3), 3500, 10)
