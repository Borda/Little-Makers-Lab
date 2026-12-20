"""Check the cardboard tray and enclosed craft-stick lever in both settings.

Purpose: Check the lever placements and its limited press travel geometrically.
Scope: Dimensions are centimetres. The zip bag is represented by its braced
space and the model checks whether the levers fit under and inside it. The model
does not determine whether the film works as a finger interface, whether the
pom-pom leaves the arm or how far it travels.
Usage: Run make model stick-catapult or make render stick-catapult in the repository root.
Outputs: Add the boxed-in lever in its start pose, scale, support hoops, soft pom-pom and lighting.
Failure: Raise ValueError if either lever collides during the press or if the
bag dimensions cannot accommodate the braced layout.
Used by: The shared Blender studio for this lab's fit check and illustrated opening.
"""

from math import asin, sin

import bpy
from geometry import cardboard_ring, mesh_object
from studio import box, dimensions, light, material


def assemble() -> None:
    """Check both press paths and stage the first setting inside the closed bag."""
    d = dimensions()
    length, width, base_depth = d["base"]
    roof = d["tent_height"]
    bag_length, bag_half_perimeter = d["bag"]
    arm, arm_width, arm_depth = d["stick"]
    block_width, block_length, block_height = d["pivot_block"]
    start, zero = d["stick_start"], d["rest_x"]
    press = d["stop_gap"]
    pom = d["pom_radius"]
    if bag_length <= length + 2 * roof or bag_half_perimeter <= width + roof:
        # Keep spare film at both sealed ends and beside the two long edges.
        raise ValueError("The bag needs extra film around the hoops and base")
    if not 0 < start < zero < start + arm < length or block_length >= width or press >= block_height:
        raise ValueError("The support, arm and stop must fit within the base")
    for pivot in d["pivot_x"]:
        contact = pivot - block_width / 2
        if not start + press < contact < zero - pom:
            raise ValueError("The press and the pom-pom need to be on opposite sides of the pivot")
        angle = asin(press / (contact - start))
        rise = (zero - contact) * sin(angle)
        if block_height + arm_depth + 2 * pom + rise >= roof:
            raise ValueError("The lever and pom-pom must clear the bag roof over the press travel")
        print(
            f"Support at {pivot:g} cm: input stops at {press:g} cm, lever seat lift {rise:.2f} cm (no flight prediction)"
        )

    kraft = material("Cardboard", (0.62, 0.40, 0.19), (7, 11, 12), 0.012)
    stick = material("Birch sticks", (0.84, 0.59, 0.32), (3, 10, 11), 0.01)
    blue = material("Tray", (0.07, 0.37, 0.51), (8, 8, 8), 0.006)
    yellow = material("Rubber bands and tape", (0.93, 0.63, 0.08), (8, 8, 8), 0.01)
    ink = material("Scale ink", (0.035, 0.09, 0.13), (11, 11, 11), 0)
    wool = material("Soft pom-pom", (0.83, 0.07, 0.31), (39, 38, 40), 0.075)
    film = material("Intact zip bag", (0.85, 0.95, 0.98), (7, 7, 7), 0.006, 0.13)
    # Keep a faint film highlight without duplicating the pom-pom in roof reflections.
    nodes, links = film.node_tree.nodes, film.node_tree.links
    shader = nodes.get("Principled BSDF")
    shader.inputs["Roughness"].default_value = 0.42
    transparent = nodes.new("ShaderNodeBsdfTransparent")
    mix = nodes.new("ShaderNodeMixShader")
    mix.inputs[0].default_value = 0.92
    links.new(shader.outputs[0], mix.inputs[1])
    links.new(transparent.outputs[0], mix.inputs[2])
    links.new(mix.outputs[0], nodes.get("Material Output").inputs["Surface"])

    box(
        "Tabletop",
        (length / 2, 0, -base_depth - 0.8),
        (90, 70, 1),
        material("Pale tabletop", (0.66, 0.73, 0.76), (8, 8, 8), 0.008),
        0,
    )
    box("Catch tray", (length / 2, 0, -base_depth - 0.15), (length + 4, width + 4, 0.3), blue, 0.12)
    box("Cardboard scale base", (length / 2, 0, -base_depth / 2), d["base"], kraft, 0.04)
    for tick_x in range(int(zero), int(length)):
        tick = 1.4 if (tick_x - zero) % 5 == 0 else 0.8
        box("Scale tick", (tick_x, -width / 2 + 0.3 + tick / 2, 0.011), (0.05, tick, 0.016), ink, 0)

    pivot = d["pivot_x"][0]
    for i in range(5):
        box("Bundle stick", (pivot, 0, (i + 0.5) * arm_depth), (block_width, block_length, arm_depth), stick, 0.06)
    for y in (-4.2, 4.2):
        box("Rubber band on bundle", (pivot, y, block_height + 0.023), (block_width + 0.09, 0.20, 0.09), yellow, 0.025)
    box("Cardboard start rest", (zero, 0, block_height / 2), (1.3, arm_width + 0.4, block_height), kraft, 0.05)
    stop = block_height - press
    box("Cardboard press stop", (start + 0.35, 0, stop / 2), (0.7, arm_width + 0.4, stop), kraft, 0.04)
    box("Lever arm", (start + arm / 2, 0, block_height + arm_depth / 2), d["stick"], stick, 0.06)
    box(
        "Loose tape over arm",
        (pivot, 0, block_height + arm_depth + 0.10),
        (0.40, arm_width + 0.28, 0.04),
        yellow,
        0.012,
    )
    cardboard_ring("Paper seat", (zero, 0, block_height + arm_depth), arm_width / 2, 0.08, 0.12, kraft)
    bpy.ops.mesh.primitive_ico_sphere_add(
        subdivisions=4, radius=pom, location=(zero, 0, block_height + arm_depth + pom)
    )
    bpy.context.object.name = "Pom-pom"
    bpy.context.object.data.materials.append(wool)

    for x in (0.55, length - 0.55):
        for y in (-width / 2 + 0.2, width / 2 - 0.2):
            box("Hoop upright", (x, y, roof / 2), (1.0, 0.3, roof), kraft, 0.06)
        box("Hoop top", (x, 0, roof - 0.12), (1.0, width - 0.1, 0.24), kraft, 0.06)
    y = width / 2 + 0.35
    outline = [(-0.9, -y, 0.01), (length + 2, -y, 0.01), (length + 2, y, 0.01), (-0.9, y, 0.01)]
    upper = [
        (-0.12, -y, roof + 0.04),
        (length + 0.34, -y, roof + 0.04),
        (length + 0.34, y, roof + 0.04),
        (-0.12, y, roof + 0.04),
    ]
    faces = [(3, 2, 1, 0), (4, 5, 6, 7)]
    faces.extend((i, (i + 1) % 4, (i + 1) % 4 + 4, i + 4) for i in range(4))
    mesh_object("Closed transparent film", outline + upper, faces, film)
    box("Closed zipper strip", (length + 1.3, 0, 0.12), (0.23, width + 0.66, 0.24), blue, 0.025)
    for position, power in [((0, -24, 31), 4700), ((33, 13, 30), 4200)]:
        light(position, (length / 2, 0, 4), power, 22)
