"""Model the three independent routes between paper tabs and cardboard fingers.

Purpose: Give the studio a scale opening view and verify that each cord fits its own guide.
Scope: Model the dry tabletop assembly, three 3 cm paper-straw guides, loose folded paper tabs and cardboard digits.
    Represent the tape seam as a hinge axis. Ignore flex, friction and the child's variable hand dimensions.
Usage: From the repository root, run make model finger-pull-hand or make render finger-pull-hand.
Outputs: Populate the Blender scene in the straight starting pose and print lane clearance, cord clearance and
    travel for each digit. No physical performance measurements are generated.
Failure: Raise ValueError before export if the cords cannot move independently or a guide cannot accommodate its cord.
Used by: The shared Blender studio for standalone, chapter and book lab openings and preview art.
"""

from math import cos, radians, sin
from operator import sub

import bpy
from geometry import cardboard_ring, check_length, mesh_extent, smooth_cylinder
from mathutils import Vector
from studio import box, dimensions, light, material


def assemble() -> None:
    """Build the tabletop model and measure guide clearance and cord take-up."""
    d = dimensions()
    length, width, thickness = d["base"]
    gap = d["joint_gap"]
    pitch = d["lane_pitch"]
    digit_width = d["digit_width"]
    radius = d["guide_radius"]
    cord_radius = d["cord_radius"]
    centre_z = thickness + radius
    tab_width = d["tab_width"]
    guide_front = -gap / 2 - 1
    guide_back = guide_front - d["guide_length"]
    angle = radians(d["bend_degrees"])
    lane_clearance = pitch - max(digit_width, 2 * radius, tab_width)
    bore_clearance = radius - d["guide_wall"] - cord_radius
    if min(lane_clearance, bore_clearance, (width - 2 * pitch - digit_width) / 2) <= 0:
        raise ValueError("The lanes, base edges or guide bores leave too little clearance")

    card = material("Box card", (0.60, 0.36, 0.17), (140, 180, 90), 0.06)
    green = material("Paper straw", (0.18, 0.58, 0.46), (100, 100, 100), 0.03)
    tape = material("Paper tape", (0.97, 0.68, 0.19), (100, 120, 100), 0.03)
    blue = material("Cord and paper tabs", (0.10, 0.29, 0.67), (110, 110, 140), 0.03)
    ink = material("Finger marks", (0.08, 0.06, 0.04), (100, 100, 100), 0.01)
    tabletop = material("Pale tabletop", (0.80, 0.86, 0.89), (4, 17, 4), 0.02)
    box("Table", (-7, 0, -0.5), (70, 50, 1), tabletop, 0.04)
    base_x = -(length + gap) / 2
    palm = box("Cardboard palm", (base_x, 0, thickness / 2), (length, width, thickness), card, 0.02)
    check_length("Palm width", -sub(*mesh_extent(palm, 1)), width)
    for side in (-1, 1):
        box("Tape to table", (base_x - 1.35, side * width / 2, thickness), (2.6, 1.7, 0.018), tape, 0)

    print(f"Lane clearance {lane_clearance:.2f} cm; radial cord clearance {bore_clearance:.2f} cm")
    for mark, y, digit_length in zip("ABC", (pitch, 0, -pitch), d["digit_lengths"], strict=True):
        digit = box(
            f"Finger {mark}",
            ((gap + digit_length) / 2, y, thickness / 2),
            (digit_length, digit_width, thickness),
            card,
            0.02,
        )
        check_length(f"Finger {mark}", -sub(*mesh_extent(digit, 0)), digit_length)
        box("Tape hinge", (0, y, 0.012), (2.2, 1.6, 0.02), tape, 0)
        guide = cardboard_ring(f"Guide {mark}", (0, 0, 0), radius, d["guide_wall"], d["guide_length"], green)
        guide.rotation_euler.y = radians(90)
        guide.location = (guide_back, y, centre_z)
        check_length(f"Guide {mark}", -sub(*mesh_extent(guide, 0)), d["guide_length"])
        box("Guide tape", ((guide_back + guide_front) / 2, y, centre_z + radius), (0.9, 1.9, 0.023), tape, 0)

        anchor = Vector((gap / 2 + digit_length - d["tip_free"], y, thickness + cord_radius))
        front = Vector((guide_front, y, centre_z))
        curled = Vector(
            (anchor.x * cos(angle) - anchor.z * sin(angle), y, anchor.x * sin(angle) + anchor.z * cos(angle))
        )
        span = (anchor - front).length
        travel = span - (curled - front).length
        free = d["cord_length"] - span - d["guide_length"]
        if not 0 < travel < free or free < length:
            raise ValueError(f"Finger {mark} needs positive travel and a tab beyond the palm")
        tab_tip = Vector((guide_back - free, y, cord_radius))
        rear = Vector((guide_back, y, centre_z))
        # The free end remains at the edge of the flat tab, on the guide side of its upright face.
        for start, end in ((tab_tip, rear), (rear, front), (front, anchor)):
            cord = smooth_cylinder("Cord", (start + end) / 2, cord_radius, (end - start).length, blue, sides=16)
            cord.rotation_euler = (end - start).to_track_quat("Z", "Y").to_euler()
        foot, wall = d["tab_foot"], d["tab_wall"]
        box("Tab foot", (tab_tip.x - foot / 2, y, 0.035), (foot, tab_width, 0.07), blue, 0.01)
        box("Tab upright", (tab_tip.x - foot, y, wall / 2), (0.06, tab_width, wall), blue, 0.01)
        box("Tip tape", (anchor.x, y, thickness + 2 * cord_radius), (0.6, 0.65, 0.024), tape, 0)

        # The ink mark keeps each fixed input mapped to its moving digit in the rendered view.
        bpy.ops.object.text_add(location=(gap / 2 + digit_length - 1.9, y - 0.65, thickness + 0.016))
        label = bpy.context.object
        label.data.body = mark
        label.data.size = 1.9
        label.data.materials.append(ink)
        print(f"{mark}: digit {digit_length:.1f} cm, cord take-up at {d['bend_degrees']} degrees {travel:.2f} cm")

    light((-5, -12, 21), (-5, 0, 0), 1800, 18)
    light((-14, 8, 18), (-5, 0, 0), 900, 16)
