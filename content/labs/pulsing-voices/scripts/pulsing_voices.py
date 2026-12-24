"""Assemble the three listening positions for the pulsing voices card.

Purpose: Let maintainers inspect the seating arrangement and the listener's equal distance from both voices.
Scope: Resolve three household chairs, the cards for both voices and the listener's note paper using the lab dimensions in centimetres.
Usage: Run make model pulsing-voices to check distances or build the illustrated lab to render the opening.
Outputs: Provide the shared studio with a quiet indoor setup and print the three measured seat-centre distances.
Failure: Raise an error if the seating positions are not equally spaced or the papers do not fit the seats.
Used by: Standalone proofing and opening artwork. The geometric result cannot establish that real voices keep steady near-matching notes or produce countable beats.
"""

from math import atan2, cos, dist, hypot, sin, sqrt

import bpy
from geometry import check_length, mesh_extent
from studio import box, dimensions, light, material


def _turned(
    name: str, seat: tuple, local: tuple, size: tuple, finish: bpy.types.Material, radius: float
) -> bpy.types.Object:
    """Place a part of a chair that faces along the given angle."""
    x, y, angle = seat
    along, across, height = local
    center = (x + along * cos(angle) - across * sin(angle), y + along * sin(angle) + across * cos(angle), height)
    part = box(name, center, size, finish, radius)
    part.rotation_euler.z = angle
    bpy.context.view_layer.update()
    return part


def _chair(seat: tuple, d: dict, wood: bpy.types.Material, finish: bpy.types.Material) -> bpy.types.Object:
    """Build one household chair with its back away from the centre of the triangle."""
    side, height, foot = d["seat"], d["seat_height"], d["foot"]
    inset = (side - foot) / 2
    for along in (-inset, inset):
        for across in (-inset, inset):
            top = d["back_height"] if along < 0 else height - 2
            _turned("Leg", seat, (along, across, top / 2), (foot, foot, top), wood, 0.4)
    for rail in (0.35, 0.8):
        level = height + rail * (d["back_height"] - height)
        _turned("Back rail", seat, (-inset, 0, level), (2, side - 2 * foot, 9), finish, 0.6)
    # The seat ends in front of the back legs.
    _turned("Seat edge", seat, (-inset, 0, height - 1), (foot, side - 2 * foot, 2), finish, 0.3)
    return _turned("Seat", seat, (foot / 2, 0, height - 1), (side - foot, side, 2), finish, 0.6)


def _letter(text: str, x: float, y: float, z: float, ink: bpy.types.Material) -> None:
    """Write the name of a voice on its card, upright for the reader."""
    bpy.ops.object.text_add(location=(x, y, z))
    mark = bpy.context.object
    mark.name = f"Letter {text}"
    mark.data.body = text
    mark.data.size = 17
    mark.data.offset = 0.35
    mark.data.align_x = "CENTER"
    mark.data.align_y = "CENTER"
    mark.data.materials.append(ink)


def assemble() -> None:
    """Check that the two singers are equally far from the listener."""
    d = dimensions()
    side, height, spacing, foot = (d[key] for key in ("seat", "seat_height", "chair_spacing", "foot"))
    if hypot(*d["paper"]) >= side or side + 2 * foot >= spacing:
        raise ValueError("Seats must hold the papers in any direction and leave room between the chairs")

    wood = material("Wooden chair legs", (0.62, 0.39, 0.21), (11, 12, 63), 0.015)
    yellow = material("Yellow painted seat", (0.88, 0.47, 0.05), (11, 11, 15), 0.009)
    blue = material("Blue painted seat", (0.05, 0.27, 0.62), (11, 11, 15), 0.009)
    red = material("Terracotta painted seat", (0.72, 0.16, 0.11), (11, 11, 15), 0.009)
    white = material("White paper", (0.94, 0.93, 0.88), (14, 14, 14), 0.004)
    ink = material("Dark ink", (0.02, 0.05, 0.09), (14, 14, 14), 0.002)
    pencil = material("Yellow pencil", (0.98, 0.74, 0.03), (11, 11, 11), 0.004)
    floor = material("Pale painted floor", (0.62, 0.70, 0.68), (9, 15, 11), 0.009)

    centres = []
    middle = spacing * sqrt(3) / 6
    places = ((-spacing / 2, 0), (spacing / 2, 0), (0, spacing * sqrt(3) / 2))
    for (x, y), finish, voice in zip(places, (yellow, blue, red), ("A", "B", ""), strict=True):
        angle = atan2(middle - y, -x)
        seat = _chair((x, y, angle), d, wood, finish)
        # The seat board stops at the back legs, so add half of the leg depth to reach the middle of the whole seat.
        back = (foot / 2 * cos(angle), foot / 2 * sin(angle))
        centre = [sum(mesh_extent(seat, axis)) / 2 - back[axis] for axis in (0, 1)]
        centres.append(tuple(round(value, 6) for value in centre))
        width, length = d["card"] if voice else d["paper"]
        px, py = x + 3 * cos(angle), y + 3 * sin(angle)
        box(f"Paper {voice or 'for notes'}", (px, py, height + 0.04), (width, length, 0.08), white, 0)
        if voice:
            _letter(voice, px, py, height + 0.12, ink)
        else:
            box("Pencil", (px + width / 2 + 3, py, height + 0.8), (1.6, 17, 1.6), pencil, 0.2)
    for index in range(len(centres)):
        check_length("Seat-centre spacing", dist(centres[index - 1], centres[index]), spacing)
    print(f"Three seat-centre distances of {spacing:g} cm")
    box("Quiet room floor", (0, 35, -1), (700, 700, 2), floor, 0)
    light((-120, -110, 210), (0, 40, 0), 900000, 90)
    light((130, 120, 160), (0, 30, 0), 300000, 70)
