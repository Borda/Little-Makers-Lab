"""Assemble the tabletop folded roof and its removable end panels.

Purpose: Check the card folds, two supporting book stacks, panel clearance, load placement and the shape after a drop.
Scope: Input dimensions are in centimetres. The open and closed configurations share the same unloaded
    roof shape in the model. The drawings and the rendered view represent ideal sharp folds.
    The model does not determine deflection, tape adhesion or an appropriate load for an actual card.
Usage: Run make model folded-plate-roof or make render folded-plate-roof from the repository root.
Outputs: Save a Blender scene of the closed configuration and print the model clearances.
Failure: Raise ValueError if the panels touch the support or table, or the load would miss one ridge.
Used by: The shared Blender studio and the lab's illustrated opening.
"""

from itertools import pairwise
from math import atan2, hypot, sqrt

import bpy
from geometry import check_length
from studio import box, dimensions, light, material


def _card_surface(name, vertices, faces, thickness, card):
    """Make a thin folded sheet or a flat panel with the specified faces."""
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(vertices, [], faces)
    mesh.update()
    part = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(part)
    part.data.materials.append(card)
    solid = part.modifiers.new("Board thickness", "SOLIDIFY")
    solid.thickness = thickness
    solid.offset = 0


def assemble() -> None:
    """Check that the end panels only contact the roof, with the same load on both ridges."""
    d = dimensions()
    plan, slope = d["projected_panel"], d["panel_width"]
    length, thickness, height = d["length"], d["card_thickness"], d["support_height"]
    rise = sqrt(slope**2 - plan**2)
    bottom = height - d["end_drop"]
    half_width = 2 * plan
    load_width, load_depth = d["load_width"], d["load_depth"]
    profile = [((i - 2) * plan, height + (i % 2) * rise) for i in range(5)]
    for (x1, z1), (x2, z2) in pairwise(profile):
        check_length("Sloped strip", hypot(x2 - x1, z2 - z1), slope)

    overhang = 1
    half_length = length / 2
    overlap = d["support_overlap"]
    if not 0 < overlap < plan:
        raise ValueError("Both long edges must rest on the books")
    if not 0 < thickness < overhang or bottom <= thickness:
        raise ValueError("Both panels must clear the books and the table")
    if not 2 * plan < load_width < 4 * plan or not 0 < load_depth < length - 2 * overhang:
        raise ValueError("The centered box must rest on both ridges and stay clear of the ruler beside the roof")
    ridge = height + rise - d["stop_drop"]
    ridge_x = 2 * plan - sqrt(slope**2 - (ridge - height) ** 2)
    valley = ridge - sqrt(slope**2 - ridge_x**2)
    if valley <= 0:
        raise ValueError("The middle fold must stay above the table when the box reaches the stop height")
    print(
        f"Roof width {4 * plan:g} cm over a {4 * plan - 2 * overlap:g} cm gap. Rise {rise:.2f} cm. Panel clearance {bottom:g} cm above the table"
    )
    print(
        f"Ends clear the book stacks by {overhang - thickness / 2:.2f} cm. "
        f"After a {d['stop_drop']:g} cm drop the middle fold is {valley:.2f} cm above the table"
    )

    card = material("Thin cereal card", (0.66, 0.39, 0.17), (8, 24, 21), 0.007)
    end_card = material("Stiff recycled card", (0.46, 0.28, 0.13), (8, 22, 21), 0.005)
    tape = material("Masking tape", (0.95, 0.65, 0.14), (22, 23, 23), 0.004)
    teal = material("Teal book covers", (0.05, 0.22, 0.28), (32, 32, 32), 0.01)
    green = material("Green paper tea box", (0.03, 0.36, 0.16), (32, 32, 32), 0.006)
    label = material("Cream paper label", (0.9, 0.82, 0.55), (20, 20, 20), 0.004)
    brass = material("Brass coin", (0.75, 0.48, 0.12), (30, 30, 30), 0.004)
    pages = material("Book pages", (0.86, 0.84, 0.74), (20, 20, 20), 0.004)
    surface = material("Table", (0.55, 0.62, 0.63), (0.5, 14, 14), 0.006)
    box("Table", (0, 0, -0.5), (80, 80, 1), surface, 0)
    for sign in (-1, 1):
        book_width = d["support_width"]
        x = sign * (half_width - overlap + book_width / 2)
        for i in range(3):
            lower = i * height / 3
            depth = length - 2 * overhang
            box(
                "Book pages",
                (x, 0, lower + height / 6),
                (book_width - 0.16, depth - 0.15, height / 3 - 0.28),
                pages,
                0.04,
            )
            for z in (lower + 0.07, lower + height / 3 - 0.07):
                box("Book cover", (x, 0, z), (book_width, depth, 0.14), teal, 0.045)
        panel_y = sign * half_length
        vertices = [(px, panel_y, z) for px, z in profile]
        vertices.extend([(half_width, panel_y, bottom), (-half_width, panel_y, bottom)])
        _card_surface("Removable end panel", vertices, [tuple(range(7))], thickness, end_card)
        for px, side in ((-1.5 * plan, -1), (-plan / 2, 1), (plan / 2, -1), (1.5 * plan, 1)):
            join = height + rise / 2
            box("Tape on panel", (px, panel_y + sign * 0.04, join - 0.25), (1, 0.05, 0.8), tape, 0.01)
            strip = box("Tape on fold", (px, panel_y - sign * 0.75, join + 0.07), (1.2, 1.6, 0.035), tape, 0.01)
            strip.rotation_euler[1] = side * atan2(rise, plan)
        box("Tape at outer edge", (sign * (half_width + 0.6), 0, height + 0.03), (1.2, 14, 0.04), tape, 0.01)
    vertices = [(x, y, z) for x, z in profile for y in (-half_length, half_length)]
    _card_surface("Pleated roof", vertices, [(i, i + 2, i + 3, i + 1) for i in range(0, 8, 2)], thickness, card)
    seat = height + rise + thickness / 2
    tall = d["load_height"]
    box("Tea box", (0, 0, seat + tall / 2), (load_width, load_depth, tall), green, 0.08)
    box("Tea label", (0, -load_depth / 2, seat + tall / 2), (5.2, 0.04, 2.8), label, 0.01)
    for x in (-1.5, 1.5):
        for i in range(5):
            bpy.ops.mesh.primitive_cylinder_add(
                vertices=64, radius=1.2, depth=0.2, location=(x + 0.06 * (i % 2), 0, seat + tall + 0.11 + 0.21 * i)
            )
            bpy.context.object.data.materials.append(brass)
    light((-12, -16, 25), (0, 0, 4), 2400, 14)
    light((15, 15, 20), (0, 0, 4), 1100, 12)
