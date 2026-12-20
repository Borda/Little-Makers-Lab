"""Build the three matching scent cups and check that their lids fit.

Purpose: Model the setup that keeps the ingredients out of sight during the guessing game.
Scope: Dimensions are in centimetres. The covered model shows the three consistent
    openings and checks clearance for the sample below each vent.
Usage: Run make model scent-detective or make render scent-detective from the repository root.
Outputs: Add cups, covered rims, a tabletop and lights to the shared studio scene.
Failure: Raise an error when the sample or lid does not fit, or cups interfere with each other.
Used by: The Little Makers Lab Blender model check and illustrated opening. The meshes
    establish geometry and leave scent strength and usability to a physical trial.
"""

from geometry import cardboard_ring, flat_disc, mesh_extent
from studio import box, dimensions, light, material


def assemble() -> None:
    """Check lid overhang, vent width, sample clearance and cup spacing."""
    d = dimensions()
    cup_radius = d["cup_diameter"] / 2
    lid_radius = d["lid_diameter"] / 2
    vent_radius = d["vent_diameter"] / 2
    height = d["cup_height"]
    wall = d["cup_wall"]
    spacing = d["cup_spacing"]
    cup = material("Opaque teal cup", (0.055, 0.31, 0.34), (9, 9, 9), 0.005)
    card = material("Ivory card", (0.82, 0.72, 0.52), (19, 19, 15), 0.003)
    tape = material("Masking tape", (0.92, 0.64, 0.21), (18, 18, 18), 0.001)
    table = material("Pale wooden tabletop", (0.62, 0.49, 0.33), (1, 18, 18), 0.012)

    if not 0 < vent_radius < cup_radius - wall < cup_radius < lid_radius < spacing / 2:
        raise ValueError("Check cup bore, vent, lid overhang and neighbour clearance")
    clearance = height - wall - d["sample_height"]
    if clearance <= 0:
        raise ValueError("The sample touches the lid")
    for x in (-spacing, 0, spacing):
        flat_disc("Cup base", (x, 0, wall / 2), cup_radius, wall, cup)
        body = cardboard_ring("Cup wall", (x, 0, 0), cup_radius, wall, height, cup)
        lid = cardboard_ring(
            "Vented card lid", (x, 0, height), lid_radius, lid_radius - vent_radius, d["lid_thickness"], card
        )
        # The strips fold down from the lid onto opposite sides of the cup.
        for side in (-1, 1):
            box("Folded tape", (x + side * cup_radius, 0, height - 0.35), (0.04, 0.9, 0.8), tape, 0)
            box(
                "Tape across lid",
                (x + side * (lid_radius - 0.4), 0, height + d["lid_thickness"]),
                (0.8, 0.9, 0.035),
                tape,
                0,
            )
        lid_left, lid_right = mesh_extent(lid, 0)
        body_left, body_right = mesh_extent(body, 0)
        if not lid_left < body_left < body_right < lid_right:
            raise ValueError("The modelled lid does not overlap its rim")

    print(
        f"Scent cups: lid overhang {lid_radius - cup_radius:g} cm, gap {spacing - 2 * lid_radius:g} cm, vent {2 * vent_radius:g} cm, sample clearance {clearance:g} cm"
    )
    box("Tabletop", (0, 0, -0.5), (180, 160, 1), table, 0.2)
    light((-16, -13, 30), (0, 0, 0), 1450, 26)
    light((17, 7, 18), (0, 0, 0), 480, 18)
