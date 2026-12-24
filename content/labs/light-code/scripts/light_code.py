"""Assemble a tabletop light signal aimed at a paper target.

Purpose: Lean the model flashlight between the paper and the front edge of a book so the lens points down at the paper.
    The yellow card that covers the light lies ready on the table.
Scope: The scene uses centimetres from dimensions.yaml and an ordinary short flashlight as an example.
    Reflected light in the scene illustrates the lit state. Signal lengths are shown separately in the card.
Usage: Run make model light-code for fit output and make lab light-code to render the opening illustration.
Outputs: Save a Blender scene with the flashlight pointing toward the target and report the lens clearance,
    contacts, book thickness and downward angle using the assembled geometry.
Failure: Raise ValueError if the flashlight parts cannot fit, a contact is missing or the central beam misses the target.
Used by: The shared workshop studio in tools/studio.py for standalone lab and publication builds.
"""

from math import asin, degrees, isclose

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _cylinder(name, centre, radius, length, direction, finish):
    """Align a rounded flashlight component to the lamp axis."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=radius, depth=length, location=centre)
    cylinder = bpy.context.object
    cylinder.name = name
    cylinder.rotation_euler = direction.to_track_quat("Z", "Y").to_euler()
    cylinder.data.materials.append(finish)
    bevel = cylinder.modifiers.new("Turned rim", "BEVEL")
    bevel.width = 0.05
    bevel.segments = 4
    cylinder.modifiers.new("Balanced normals", "WEIGHTED_NORMAL")
    return cylinder


def assemble() -> None:
    """Check that the assembled flashlight lens fits its head and points down onto the target."""
    d = dimensions()
    lens = Vector(d["lens_center"])
    aim = Vector(d["spot_center"])
    beam = (aim - lens).normalized()
    width, length = d["sheet"]
    head_length = d["head_length"]
    head_radius = d["head_diameter"] / 2
    body_radius = d["body_diameter"] / 2
    lens_radius = d["lens_diameter"] / 2
    if not 0 < lens_radius < head_radius or not 0 < body_radius < head_radius or beam.z >= 0:
        raise ValueError("Fit the lens and barrel inside the rim and point it down")

    teal = material("Teal anodised casing", (0.06, 0.25, 0.31), (11, 12, 12), 0.012)
    blue = material("Dark textured grip", (0.025, 0.067, 0.11), (11, 11, 6), 0.018)
    cream = material("Pale lens", (0.83, 0.67, 0.35), (14, 14, 14), 0.008)
    ivory = material("White paper", (0.89, 0.86, 0.73), (16, 16, 24), 0.007)
    gold = material("Book binding", (0.67, 0.31, 0.12), (9, 8, 10), 0.021)
    yellow = material("Yellow card", (0.86, 0.55, 0.06), (16, 16, 24), 0.007)
    desk = material("Matte pale blue table", (0.46, 0.60, 0.60), (4, 17, 15), 0.013)

    _cylinder("Flashlight head", lens - beam * head_length / 2, head_radius, head_length, beam, teal)
    window = _cylinder("Lens", lens, lens_radius, 0.09, beam, cream)
    length_body = d["body_length"]
    _cylinder("Barrel", lens - beam * (head_length + length_body / 2), body_radius, length_body, beam, blue)
    # The rim of the head stands on the paper and the barrel leans on the front top edge of the book.
    sideways = beam.cross(Vector((0, 0, 1))).normalized()
    upward = sideways.cross(beam).normalized()
    rim = (lens - upward * head_radius).z
    if abs(rim - 0.02) > 0.03:
        raise ValueError("The rim must rest on the paper")
    if not head_length < d["support_distance"] < head_length + length_body:
        raise ValueError("The book must support the barrel")
    contact = lens - beam * d["support_distance"] - upward * body_radius
    book_height = contact.z
    book_width, book_depth = d["book"]
    book_x, book_y = contact.x - book_width / 2, 2.0
    if abs(contact.y - book_y) >= book_depth / 2:
        raise ValueError("The underside of the barrel misses its support")
    box(
        "Pages of a closed book",
        (book_x, book_y, book_height / 2),
        (book_width - 0.3, book_depth - 0.3, book_height - 0.28),
        ivory,
        0.04,
    )
    for z in (0.13, book_height - 0.13):
        box("Book cover", (book_x, book_y, z), (book_width, book_depth, 0.26), gold, 0.03)
    card = box("Yellow cover card", (*d["card_center"], 0.03), (*d["card"], 0.06), yellow, 0.01)
    if d["card"][1] < d["head_diameter"]:
        raise ValueError("The yellow card must cover the whole lens")
    sheet = box("White target sheet", (*d["sheet_center"], 0.01), (width, length, 0.02), ivory, 0.005)
    if card.location.x + d["card"][0] / 2 > sheet.location.x - width / 2:
        raise ValueError("The yellow card must lie beside the paper")
    intersection = window.location + beam * ((0.02 - window.location.z) / beam.z)
    if abs(intersection.x - sheet.location.x) >= width / 2 or abs(intersection.y - sheet.location.y) >= length / 2:
        raise ValueError("The central beam must reach the paper")
    if not isclose((intersection - aim).length, 0, abs_tol=0.0001):
        raise ValueError("The modeled beam misses its designated point")

    bpy.ops.object.light_add(type="SPOT", location=window.location + beam * 0.2)
    lamp = bpy.context.object
    lamp.rotation_euler = beam.to_track_quat("-Z", "Y").to_euler()
    lamp.data.energy = 5200
    lamp.data.color = (1, 0.74, 0.33)
    lamp.data.spot_size = 0.66
    lamp.data.spot_blend = 0.6
    box("Table", (0, 0, -0.45), (95, 78, 0.9), desk, 0)
    light((-16, -24, 28), (0, 0, 2), 7200, 21)
    light((17, 18, 19), (0, 0, 2), 3400, 16)
    print(
        f"Lens clearance {(head_radius - lens_radius):.2f} cm; "
        f"rim {rim:.2f} cm; book {book_height:.2f} cm; angle {degrees(asin(-beam.z)):.1f}° below level; sheet {width:g} × {length:g} cm; "
        f"nearest target margin {min(width / 2 - abs(intersection.x - sheet.location.x), length / 2 - abs(intersection.y - sheet.location.y)):.2f} cm"
    )
