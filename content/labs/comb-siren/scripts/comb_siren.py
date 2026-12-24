"""Build the fine-toothed comb and show a scrap of card touching its tips.

Purpose: Check the card and the available sweep against a plausible even row of fine comb teeth.
Scope: Read centimetres from out/geometry.json in the lab working directory, with the comb lying flat.
    The card rests on the table and its corner meets the tip of the tooth beside the handle. Each
    following tooth has the same position across the comb, presenting the same nominal contact as
    the card advances along the row.
Usage: Run make model comb-siren or make render comb-siren from the repository root.
Outputs: Add the comb, card, work surface and lights to the current Blender scene.
Failure: Raise ValueError if the teeth or card miss the expected alignment.
Used by: The shared Blender studio for the comb siren lab and chapter opening.
"""

from math import cos, isclose, radians, sin

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def assemble() -> None:
    """Check that the card's leading corner can sweep across one even row."""
    d = dimensions()
    plastic = material("Teal comb plastic", (0.012, 0.36, 0.33), (13, 13, 13), 0.002, 0.29)
    card_stock = material("Marigold carton", (0.85, 0.39, 0.03), (18, 18, 22), 0.004)
    thickness = d["comb_thickness"]
    sweep = (d["teeth"] - 1) * d["pitch"]
    grip = d["grip_length"]
    first = (grip - sweep) / 2
    last = first + sweep
    spine = box(
        "Comb spine and handle",
        ((first + last - grip) / 2, d["spine_width"] / 2, thickness / 2),
        (sweep + grip + 0.45, d["spine_width"], thickness),
        plastic,
        0.10,
    )
    teeth = []
    for index in range(d["teeth"]):
        x = first + index * d["pitch"]
        tooth = box(
            f"Fine tooth {index + 1}",
            (x, -d["tooth_length"] / 2 + 0.06, thickness / 2),
            (d["tooth_width"], d["tooth_length"] + 0.12, thickness * 0.8),
            plastic,
            0.02,
        )
        teeth.append(tooth)

    angle = radians(28)
    card_length, card_width, card_thickness = d["card_length"], d["card_width"], d["card_thickness"]
    # The card lies on the table. Turn it so the hand pulls ahead and the corner trails along the tips.
    tip = Vector((first, -d["tooth_length"], card_thickness / 2))
    corner = Vector(
        (
            (card_width * sin(angle) - card_length * cos(angle)) / 2,
            (card_length * sin(angle) + card_width * cos(angle)) / 2,
            0,
        )
    )
    card = box("Card strip", tuple(tip - corner), (card_length, card_width, card_thickness), card_stock, 0)
    card.rotation_euler.z = -angle
    bpy.context.view_layer.update()
    world = [card.matrix_world @ Vector(vertex) for vertex in card.bound_box]
    peak = max(world, key=lambda vertex: (round(vertex.y, 5), vertex.z))
    if not (isclose(peak.x, first, abs_tol=0.00001) and isclose(peak.y, tip.y, abs_tol=0.00001)):
        raise ValueError("The corner of the card must meet the first tooth")
    for index, tooth in enumerate(teeth):
        corners = [tooth.matrix_world @ Vector(vertex) for vertex in tooth.bound_box]
        centre = tooth.location.x
        if not (
            isclose(centre - first, index * d["pitch"], abs_tol=0.00001)
            and isclose(min(vertex.y for vertex in corners), tip.y, abs_tol=0.00001)
            and max(vertex.y for vertex in corners) > spine.location.y - d["spine_width"] / 2
            and min(vertex.z for vertex in corners) < peak.z < max(vertex.z for vertex in corners)
        ):
            raise ValueError(f"{tooth.name} misses the sweep or the spine")
    print(f"Comb fit verified: {len(teeth)} teeth at {d['pitch']:g} cm pitch, {last - first:g} cm sweep")

    surface = material("Pale blue worktop", (0.57, 0.72, 0.81), (3, 5, 6), 0.009)
    box("Table", (0, 0, -1), (100, 100, 2), surface, 0)
    light((-12, -9, 20), (0, 0, 0), 5200, 18)
    light((10, 9, 13), (0, 0, 0), 2300, 12)
