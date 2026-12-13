"""Assemble a tabletop light signal aimed at a paper target.

Purpose: Arrange the model flashlight, paper and book so the lens points down and lands on the paper.
Scope: The scene uses centimetres from dimensions.yaml and an ordinary short flashlight as an example.
    Reflected light in the scene illustrates the lit state. Signal lengths are shown separately in the card.
Usage: Run make model light-code for fit output and make lab light-code to render the opening illustration.
Outputs: Save a Blender scene with the flashlight pointing toward the target and report the lens clearance,
    position and downward angle using the assembled geometry.
Failure: Raise ValueError if the flashlight parts cannot fit or the central beam misses the target.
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
    desk = material("Matte slate table", (0.22, 0.36, 0.40), (4, 17, 15), 0.013)

    _cylinder("Flashlight head", lens - beam * head_length / 2, head_radius, head_length, beam, teal)
    window = _cylinder("Lens", lens, lens_radius, 0.09, beam, cream)
    length_body = d["body_length"]
    barrel = _cylinder("Barrel", lens - beam * (head_length + length_body / 2), body_radius, length_body, beam, blue)
    # A thin band on the added support meets the barrel at its low face.
    bpy.context.view_layer.update()
    low_vertex = min((barrel.matrix_world @ vertex.co for vertex in barrel.data.vertices), key=lambda point: point.z)
    book_height = low_vertex.z + 0.035
    book_x = low_vertex.x - 4.5
    book_y = low_vertex.y + 3.0
    if book_height <= 0 or low_vertex.x >= aim.x:
        raise ValueError("The support must sit underneath the flashlight")
    book = box("Pages of a closed book", (book_x, book_y, book_height / 2), (12.6, 12, book_height - 0.28), ivory, 0.04)
    for z in (0.13, book_height - 0.13):
        box("Book cover", (book_x, book_y, z), (13, 12.5, 0.26), gold, 0.06)
    if abs(low_vertex.x - book.location.x) >= 6.3 or abs(low_vertex.y - book.location.y) >= 6:
        raise ValueError("The underside of the barrel misses its support")
    sheet = box("White target sheet", (9, -1, 0.01), (width, length, 0.02), ivory, 0.018)
    intersection = window.location + beam * ((0.02 - window.location.z) / beam.z)
    if abs(intersection.x - sheet.location.x) >= width / 2 or abs(intersection.y - sheet.location.y) >= length / 2:
        raise ValueError("The central beam must reach the paper")
    if not isclose((intersection - aim).length, 0, abs_tol=0.0001):
        raise ValueError("The modeled beam misses its designated point")

    bpy.ops.object.light_add(type="SPOT", location=window.location + beam * 0.2)
    lamp = bpy.context.object
    lamp.rotation_euler = beam.to_track_quat("-Z", "Y").to_euler()
    lamp.data.energy = 1900
    lamp.data.color = (1, 0.74, 0.33)
    lamp.data.spot_size = 0.30
    lamp.data.spot_blend = 0.45
    box("Table", (0, 0, -0.45), (95, 78, 0.9), desk, 0)
    light((-16, -24, 28), (0, 0, 2), 4900, 21)
    light((17, 18, 19), (0, 0, 2), 2400, 16)
    print(
        f"Lens clearance {(head_radius - lens_radius):.2f} cm; "
        f"angle {degrees(asin(-beam.z)):.1f}° below level; sheet {width:g} × {length:g} cm; "
        f"nearest target margin {min(width / 2 - abs(intersection.x - sheet.location.x), length / 2 - abs(intersection.y - sheet.location.y)):.2f} cm"
    )
