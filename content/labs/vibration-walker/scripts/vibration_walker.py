"""Model a reversible brush and an intact powered toothbrush.

Purpose: Check the assembled geometry in both bristle directions.
Scope: A static scene in centimetres, with no motor or friction simulation.
Usage: Run make model vibration-walker.
Outputs: Blender scene and support and tray-clearance measurements.
Failure: Raise if the design overruns its support or tray.
Used by: The vibration walker model and render workflow.
"""

from math import cos, radians, tan

import bpy
from geometry import beveled_cylinder, check_length, mesh_extent
from mathutils import Vector
from studio import box, dimensions, light, material


def _bristle(start: tuple, end: tuple, color: bpy.types.Material) -> bpy.types.Object:
    """Connect a brush tuft root to its inclined point of contact."""
    base, tip = Vector(start), Vector(end)
    stem = tip - base
    tuft = beveled_cylinder("Slanted tuft", tuple((base + tip) / 2), 0.095, stem.length, color)
    tuft.rotation_euler = stem.to_track_quat("Z", "Y").to_euler()
    return tuft


def assemble() -> None:
    """Align the brush and saddle and check the same assembly in either orientation."""
    d = dimensions()
    brush_length, brush_width, brush_height = d["brush"]
    saddle_length, saddle_width, card_depth = d["saddle"]
    tray_length, tray_width, wall = d["tray"]
    brush_clearance = d["bristle_length"]
    angle = radians(d["bristle_angle"])
    if not 0 < angle < radians(45):
        raise ValueError("Both bristle orientations must lean outward from vertical")
    if saddle_length < brush_length or saddle_width > brush_width:
        raise ValueError("The saddle must overlap the brush and leave the edges accessible")
    if d["powered_length"] >= tray_length - 6 or brush_width >= tray_width - 6:
        raise ValueError("Leave at least three centimetres of stop clearance around the starting position")
    handle_radius = d["handle_radius"]
    shift = brush_clearance * tan(angle)
    brush_spread = 0.36 * brush_length
    handle_centre = -0.75
    ties = (-2.2, 1.5)
    for direction in (-1, 1):
        tuft_shift = direction * shift
        check_length("Tuft length", brush_clearance / cos(angle), (brush_clearance**2 + tuft_shift**2) ** 0.5)
        if not (-brush_spread + tuft_shift < handle_centre < brush_spread + tuft_shift):
            raise ValueError("The handle centre must stay over the bristle footprint after reversal")
        print(
            f"Bristle setting {direction:+d}, tip shift {tuft_shift:+.2f} cm, footprint width {2 * brush_spread:.2f} cm"
        )

    wood = material("Wooden scrub brush", (0.50, 0.30, 0.13), (6, 14, 14), 0.014)
    blue = material("Blue sealed housing", (0.036, 0.28, 0.63), (9, 9, 22), 0.009)
    white = material("White plastic and brush tufts", (0.91, 0.88, 0.80), (16, 16, 16), 0.002)
    bronze = material("Card saddle", (0.68, 0.47, 0.25), (16, 16, 16), 0.008)
    ochre = material("Yellow straps", (0.83, 0.57, 0.035), (12, 12, 12), 0.003)
    teal = material("Teal ink on the brush end", (0.06, 0.46, 0.40), (12, 12, 12), 0.003)
    ink = material("Marker line", (0.08, 0.17, 0.21), (12, 12, 12), 0.003)
    brush_top = brush_clearance + brush_height
    deck_top = brush_top + card_depth
    box("Scrub brush", (0, 0, brush_top - brush_height / 2), (brush_length, brush_width, brush_height), wood, 0.10)
    box("Card saddle", (0, 0, deck_top - card_depth / 2), (saddle_length, saddle_width, card_depth), bronze, 0.025)
    box(
        "Coloured end",
        (brush_length / 2 - 0.36, 0, brush_top - brush_height / 2),
        (0.75, brush_width + 0.02, brush_height - 0.01),
        teal,
        0.10,
    )
    box("Middle line on the card", (0, 0, deck_top), (0.12, saddle_width + 0.01, 0.01), ink, 0)
    for ix in range(-4, 5):
        for iy in range(-2, 3):
            x = ix * brush_spread / 4
            y = iy * brush_width * 0.17
            _bristle((x, y, brush_clearance + 0.02), (x + shift, y, 0.018), white)

    axis_z = deck_top + handle_radius
    toothbrush = beveled_cylinder(
        "Intact powered toothbrush handle", (handle_centre, 0, axis_z), handle_radius, 9.5, blue, horizontal=True
    )
    check_length("Handle rests on saddle", mesh_extent(toothbrush, 2)[0], deck_top)
    beveled_cylinder("Closed original cap", (-5.7, 0, axis_z), 0.93, 0.45, white, horizontal=True)
    box("Built-in switch", (0.2, 0, axis_z + handle_radius - 0.03), (0.72, 0.48, 0.13), white, 0.06)
    head_centre = d["powered_length"] - 6.925
    neck_start = 3.8
    neck_end = head_centre - 0.75
    beveled_cylinder(
        "Sealed toothbrush neck",
        ((neck_start + neck_end) / 2, 0, axis_z),
        0.41,
        neck_end - neck_start,
        white,
        horizontal=True,
    )
    box("Toothbrush head", (head_centre, 0, axis_z), (2.0, 1.25, 0.52), blue, 0.16)
    for ix in (-1, 0, 1):
        for iy in (-1, 0, 1):
            box(
                "Powered brush tuft",
                (head_centre + ix * 0.43, iy * 0.33, axis_z + 0.50),
                (0.16, 0.16, 0.51),
                white,
                0.035,
            )
    for x in ties:
        band = beveled_cylinder(
            "Tape around handle", (x, 0, axis_z), handle_radius + 0.025, 0.42, ochre, horizontal=True
        )
        band.location.z += 0.01
        box("Tape tabs over saddle", (x, 0, deck_top + 0.01), (0.42, 3.8, 0.02), ochre, 0.005)
    for x in (-3.15, 3.15):
        for side in (-1, 1):
            box(
                "Removable brush tape",
                (x, side * (brush_width / 2 + 0.01), brush_top - 0.16),
                (0.62, 0.025, 0.75),
                ochre,
                0.005,
            )
    floor = material("Pale dry tray", (0.58, 0.69, 0.73), (8, 8, 12), 0.008)
    box("Tray bottom", (0, 0, -0.15), (tray_length, tray_width, 0.3), floor, 0.05)
    for side in (-1, 1):
        box("Tray long rim", (0, side * tray_width / 2, wall / 2), (tray_length, 0.24, wall), floor, 0.05)
        box("Tray short rim", (side * tray_length / 2, 0, wall / 2), (0.24, tray_width, wall), floor, 0.05)
    box("Start tape", (0, -4.0, 0.011), (0.9, 2.0, 0.02), ochre, 0)
    table = material("Dry tabletop", (0.59, 0.49, 0.41), (8, 8, 12), 0.008)
    box("Tabletop", (0, 0, -1.32), (100, 84, 2), table, 0.08)
    for position, power in [((-20, -14, 31), 4800), ((15, 17, 26), 2400)]:
        light(position, Vector((0, 0, 3)), power, 22)
