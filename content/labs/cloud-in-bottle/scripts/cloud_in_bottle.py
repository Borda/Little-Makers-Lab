"""Check the viewing space in a flexible bottle in front of a striped panel.

Purpose: Model the dry and wet viewing geometry before squeezing.
Scope: Work in centimetres, with a round bottle, flat water surface and parallel viewing lines.
Usage: Run make model cloud-in-bottle or make render cloud-in-bottle from the project root.
Outputs: Print clearance and water depth and leave the wet set-up in the studio.
Failure: Reject water in the viewing window, a cap too small for the neck or a panel touching the bottle.
Used by: The opening artwork and chapter preview for Cloud in a bottle.
"""

from math import cos, pi, sin, tau

from geometry import beveled_cylinder, mesh_bounds, mesh_object
from studio import box, dimensions, light, material


def _bottle(profile: list, wall: float, surface):
    """Join the outside, neck rim and inside of a transparent bottle shell."""
    sides = 64
    outline = [*profile, *((r - wall, z) for r, z in reversed(profile))]
    vertices = [(r * cos(tau * i / sides), r * sin(tau * i / sides), z) for r, z in outline for i in range(sides)]
    faces = [
        (ring * sides + i, ring * sides + (i + 1) % sides, (ring + 1) * sides + (i + 1) % sides, (ring + 1) * sides + i)
        for ring in range(len(outline) - 1)
        for i in range(sides)
    ]
    part = mesh_object("Clear PET bottle", vertices, faces, surface)
    for polygon in part.data.polygons:
        polygon.use_smooth = True
    return part


def assemble() -> None:
    """Check the cap, water and stripes against the dry bottle's viewing space."""
    d = dimensions()
    profile, wall = d["wall_profile"], d["wall"]
    neck_radius, neck_top = profile[-1]
    if (
        min(r for r, _ in profile) <= wall
        or min(profile[i][1] - profile[i - 1][1] for i in range(1, len(profile))) <= 0
    ):
        raise ValueError("The bottle profile must rise without crossing the inside wall")
    plastic = material("PET", (0.84, 0.95, 0.97), (1, 1, 1), 0, 0.06)
    # Reflect the shoulders and edges while preserving the stripe view through the thin wall.
    tree = plastic.node_tree
    clear = tree.nodes.new("ShaderNodeBsdfTransparent")
    fresnel = tree.nodes.new("ShaderNodeFresnel")
    fresnel.inputs["IOR"].default_value = 1.18
    mix = tree.nodes.new("ShaderNodeMixShader")
    tree.links.new(fresnel.outputs[0], mix.inputs[0])
    tree.links.new(clear.outputs[0], mix.inputs[1])
    tree.links.new(tree.nodes.get("Principled BSDF").outputs[0], mix.inputs[2])
    tree.links.new(mix.outputs[0], tree.nodes.get("Material Output").inputs["Surface"])
    bottle = _bottle(profile, wall, plastic)
    cap_ink = material("Cap green", (0.20, 0.37, 0.045), (4, 10, 4), 0.01)
    cap_h, cap_r = d["cap_height"], d["cap_radius"]
    cap = beveled_cylinder("Fitted green cap", (0, 0, neck_top - 0.25), cap_r, cap_h, cap_ink)
    if cap_r <= neck_radius or not mesh_bounds(cap)[2][0] < neck_top < mesh_bounds(cap)[2][1]:
        raise ValueError("The cap must meet the bottle neck and cover its opening")

    card_w, card_h = d["card_size"]
    card_y, card_floor = d["card_back"], d["card_floor"]
    stripe_h = d["stripe_width"]
    paper = material("Paper", (0.95, 0.95, 0.89), (12, 10, 7), 0.004)
    ink = material("Dark marker", (0.025, 0.039, 0.058), (10, 9, 8), 0.003)
    brown = material("Cardboard box", (0.43, 0.29, 0.16), (4, 14, 14), 0.01)
    box("Box", (0, card_y + 3.02, (card_h + card_floor) / 2), (card_w + 0.6, 6, card_h + card_floor), brown, 0.1)
    box("Paper stripe card", (0, card_y, card_floor + card_h / 2), (card_w, 0.04, card_h), paper, 0.005)
    yellow = material("Tape", (0.93, 0.68, 0.18), (10, 9, 8), 0.003)
    for side in (-1, 1):
        box("Tape", (side * card_w / 2, card_y - 0.03, card_floor + card_h - 0.7), (2.4, 0.012, 1.4), yellow, 0)
    gap = card_y - 0.03 - mesh_bounds(bottle)[1][1]
    if gap <= 0 or card_w <= 2 * max(r for r, _ in profile):
        raise ValueError("Place the card clear of and wider than the bottle")
    for centre in d["stripe_centres"]:
        if not card_floor <= centre - stripe_h / 2 < centre + stripe_h / 2 <= min(card_floor + card_h, profile[2][1]):
            raise ValueError("Keep the full stripes within the straight part of the bottle")
        box("Stripe", (0, card_y - 0.026, centre), (card_w - 0.8, 0.012, stripe_h), ink, 0)

    # A shallow equal-volume disc estimates the water depth at the base.

    inner_r = profile[0][0] - wall
    depth = d["water_volume"] / (pi * inner_r**2)
    window_bottom = min(d["stripe_centres"]) - stripe_h / 2
    if not 0 < depth < window_bottom - wall:
        raise ValueError("Keep the water below the stripe window")
    beveled_cylinder("Bottle base", (0, 0, wall / 2), profile[0][0], wall, plastic)
    water = material("Water", (0.64, 0.86, 0.93), (1, 1, 1), 0, 0.1)
    water.node_tree.nodes.get("Principled BSDF").inputs["Transmission Weight"].default_value = 0.8
    beveled_cylinder("Tablespoon of water", (0, 0, wall + depth / 2), inner_r, depth, water)
    tabletop = material("Table", (0.27, 0.18, 0.12), (6, 4, 4), 0.01)
    box("Table", (0, 0, -0.5), (110, 110, 1), tabletop, 0.2)
    print(f"Card clearance {gap:.2f} cm; nominal water depth {depth:.2f} cm; window starts at {window_bottom:g} cm")
    light((-12, -9, 22), (0, 0, 10), 2000, 8)
    light((10, 6, 25), (0, 0, 10), 1500, 12)
