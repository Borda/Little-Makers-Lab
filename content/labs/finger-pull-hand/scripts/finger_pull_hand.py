"""Model the three independent string routes between card tabs and the fingers of a flat hand.

Purpose: Give the studio a scale opening view and verify that each string fits its own straw and reaches its tab.
Scope: Model the hand glued to a board, three 3 cm paper-straw guides and three folded tabs that slide on the board.
    Represent the crease as a hinge axis. Ignore crease stiffness, flex and friction.
Usage: From the repository root, run make model finger-pull-hand or make render finger-pull-hand.
Outputs: Populate the Blender scene in the flat starting pose and print clearances and string travel for each finger.
    No physical performance measurements are generated.
Failure: Raise ValueError before export if two lanes collide, a straw is too narrow or a tab leaves the board.
Used by: The shared Blender studio for standalone, chapter and book lab openings and preview art.
"""

import sys
from math import cos, radians, sin
from operator import sub
from pathlib import Path

import bpy
from geometry import cardboard_ring, check_length, mesh_extent, mesh_object, plan_stroke, smooth_cylinder
from mathutils import Vector
from studio import box, dimensions, light, material

# Blender runs this file by path, so its folder is not searched for modules.
sys.path.insert(0, str(Path(__file__).parent))
from hand_outline import fixed, moving


def sheet(name: str, outline: list, low: float, thickness: float, surface) -> bpy.types.Object:
    """Extrude a flat outline into a piece of card."""
    count = len(outline)
    corners = [(x, y, z) for z in (low, low + thickness) for x, y in outline]
    walls = [(i, (i + 1) % count, count + (i + 1) % count, count + i) for i in range(count)]
    return mesh_object(name, corners, [tuple(reversed(range(count))), tuple(range(count, 2 * count)), *walls], surface)


def fold_tab(name: str, front: float, y: float, z: float, d: dict, surface) -> None:
    """Fold one strip into two feet and a double upright, with the front edge towards the wrist."""
    width, fold, thick = d["tab_width"], d["tab_fold"], 0.05
    box(f"{name} front foot", (front - fold / 2, y, z + thick / 2), (fold, width, thick), surface, 0.01)
    box(f"{name} upright", (front - fold, y, z + fold / 2), (2 * thick, width, fold), surface, 0.01)
    box(f"{name} back foot", (front - 1.5 * fold, y, z + thick / 2), (fold, width, thick), surface, 0.01)


def write(mark: str, x: float, y: float, z: float, size: float, ink) -> None:
    """Letter a part so that it reads with the fingers pointing right."""
    bpy.ops.object.text_add(location=(x, y, z))
    label = bpy.context.object
    label.data.body = mark
    label.data.size = size
    label.data.align_x, label.data.align_y = "CENTER", "CENTER"
    label.data.materials.append(ink)


def assemble() -> None:
    """Build the tabletop model and measure clearances and string travel."""
    d = dimensions()
    length, width, height = d["board"]
    top = height + d["sheet"]
    pitch, radius, cord_radius, fold = d["lane_pitch"], d["guide_radius"], d["cord_radius"], d["tab_fold"]
    front_edge = max(d["finger_lengths"]) + d["board_margin"]
    back_edge = front_edge - length
    guide_front = -d["guide_setback"]
    guide_back = guide_front - d["guide_length"]
    wrist = -d["palm_length"] - d["wrist_length"]
    centre_z = top + radius
    angle = radians(d["bend_degrees"])
    lane_clearance = pitch - max(2 * radius, d["tab_width"])
    bore_clearance = radius - d["guide_wall"] - cord_radius
    a, b, c = (moving(d, i) for i in range(3))
    finger_gap = min(a[0][1] - b[-1][1], b[0][1] - c[-1][1])
    if min(lane_clearance, bore_clearance, finger_gap) <= 0:
        raise ValueError("The lanes, finger cuts or straw bores leave too little clearance")
    print(f"Lane clearance {lane_clearance:.2f} cm; radial string clearance {bore_clearance:.2f} cm")
    print(f"Gap between the fingers at the crease {finger_gap:.2f} cm")

    board_card = material("Box cardboard", (0.55, 0.33, 0.16), (140, 180, 90), 0.06)
    paper = material("Printed paper on card", (0.99, 0.95, 0.86), (120, 120, 120), 0.02)
    green = material("Paper straw", (0.10, 0.50, 0.38), (100, 100, 100), 0.03)
    tape = material("Paper tape", (0.97, 0.68, 0.19), (100, 120, 100), 0.03)
    blue = material("String and card tabs", (0.10, 0.29, 0.67), (110, 110, 140), 0.03)
    ink = material("Finger marks", (0.08, 0.06, 0.04), (100, 100, 100), 0.01)
    white = material("Tab marks", (0.95, 0.95, 0.95), (100, 100, 100), 0.01)
    tabletop = material("Pale tabletop", (0.80, 0.86, 0.89), (4, 17, 4), 0.02)
    box("Table", (-6, 0, -0.5), (80, 60, 1), tabletop, 0.04)
    board = box("Board", ((front_edge + back_edge) / 2, 0.5, height / 2), (length, width, height), board_card, 0.04)
    check_length("Board length", -sub(*mesh_extent(board, 0)), length)

    palm = sheet("Hand", fixed(d), height, d["sheet"], paper)
    low, high = mesh_extent(palm, 1)
    print(f"Hand {max(d['finger_lengths']) - wrist:.1f} cm long and {high - low:.1f} cm wide")
    if low < 0.5 - width / 2 or high > 0.5 + width / 2:
        raise ValueError("The hand is wider than the board")

    for index, mark in enumerate("ABC"):
        y, digit_length = (1 - index) * pitch, d["finger_lengths"][index]
        outline = moving(d, index)
        finger = sheet(f"Finger {mark}", outline, height, d["sheet"], paper)
        check_length(f"Finger {mark}", -sub(*mesh_extent(finger, 0)), digit_length)
        plan_stroke("Crease", (0, outline[0][1] + 0.1), (0, outline[-1][1] - 0.1), top + 0.004, blue, 0.05)
        guide = cardboard_ring(f"Straw {mark}", (0, 0, 0), radius, d["guide_wall"], d["guide_length"], green)
        guide.rotation_euler.y = radians(90)
        guide.location = (guide_back, y, centre_z)
        check_length(f"Straw {mark}", -sub(*mesh_extent(guide, 0)), d["guide_length"])
        middle = (guide_back + guide_front) / 2
        box("Straw tape", (middle, y, centre_z + radius), (1.0, 0.5, 0.023), tape, 0)
        for side in (-1, 1):
            flap = box("Straw tape", (middle, y + side * 0.42, top + 0.33), (1.0, 0.72, 0.023), tape, 0)
            flap.rotation_euler.x = -side * radians(62)
            box("Straw tape", (middle, y + side * 0.78, top + 0.012), (1.0, 0.5, 0.023), tape, 0)

        anchor = Vector((digit_length - d["tip_free"], y, top + cord_radius))
        front = Vector((guide_front, y, centre_z))
        rise = anchor.z - top
        curled = Vector((anchor.x * cos(angle) - rise * sin(angle), y, top + anchor.x * sin(angle) + rise * cos(angle)))
        span = (anchor - front).length
        travel = span - (curled - front).length
        tab_front = guide_back - (d["cord_length"] - d["cord_on_tab"] - span - d["guide_length"])
        room = tab_front - 2 * fold - back_edge
        if not 0 < travel < room or tab_front > wrist:
            raise ValueError(f"Finger {mark} needs positive travel and a tab that slides on the board behind the wrist")
        tab_end = Vector((tab_front, y, height + 0.05 + cord_radius))
        rear = Vector((guide_back, y, centre_z))
        lying = Vector((tab_front - d["cord_on_tab"], y, tab_end.z))
        for start, end in ((lying, tab_end), (tab_end, rear), (rear, front), (front, anchor)):
            cord = smooth_cylinder("String", (start + end) / 2, cord_radius, (end - start).length, blue, sides=16)
            cord.rotation_euler = (end - start).to_track_quat("Z", "Y").to_euler()
        fold_tab(f"Tab {mark}", tab_front, y, height, d, blue)
        box("Tab tape", (tab_front - 0.6, y, height + 0.14), (0.8, 1.3, 0.024), tape, 0)
        write(mark, tab_front - 1.55 * fold, y, height + 0.06, 1.3, white)
        plan_stroke("Start line", (tab_front, y - 1), (tab_front, y + 1), height + 0.006, ink, 0.07)
        box("Tip tape", (anchor.x, y, top + 2 * cord_radius), (0.8, 1.2, 0.024), tape, 0)
        write(mark, digit_length - 1.15, y, top + 0.012, 1.7, ink)
        print(
            f"{mark}: finger {digit_length:.1f} cm, string travel at {d['bend_degrees']} degrees {travel:.2f} cm, "
            f"tab {wrist - tab_front:.2f} cm behind the wrist with {room:.2f} cm to the edge of the board"
        )

    light((-8, -14, 22), (-6, 0, 0), 2500, 18)
    light((-16, 10, 18), (-6, 0, 0), 1300, 16)
