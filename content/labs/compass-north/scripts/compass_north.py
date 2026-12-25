"""Hang a bar magnet inside an open cardboard box over its hand-drawn direction card.

Purpose: Check that the magnet can turn about a central thread and clear the walls and the bottom of the box.
Scope: Import dimensions in centimetres through the shared studio. Measure each modelled starting angle and
    the clearance through a complete turn. The model omits magnetic torque and real thread resistance.
Usage: Run make model compass-north to check geometry or make render compass-north to make opening images.
Outputs: Add an enclosed bar magnet, a paper direction card, a craft stick and an open box to the Blender scene.
Failure: Raise ValueError if any modelled turn touches the box or the thread is too short to reach the stick.
Used by: The shared Blender studio for the illustrated experiment and chapter artwork.
"""

from math import cos, hypot, isclose, pi, radians, sin

import bpy
from geometry import evaluated_box_bounds
from mathutils import Vector
from studio import box, dimensions, light, material


def _arrow(angle: float, length: float, paper: float, ink: bpy.types.Material) -> None:
    """Draw a pencil arrow on the sheet from the point below the thread."""
    n = length - 0.7
    points = [(0.5, -0.07), (n, -0.07), (n, -0.28), (length, 0), (n, 0.28), (n, 0.07), (0.5, 0.07)]
    c, s = cos(angle), sin(angle)
    mesh = bpy.data.meshes.new("Pencil arrow")
    mesh.from_pydata([(u * c - v * s, u * s + v * c, paper + 0.004) for u, v in points], [], [tuple(range(7))])
    shape = bpy.data.objects.new("Start direction", mesh)
    bpy.context.collection.objects.link(shape)
    shape.data.materials.append(ink)


def _carton(d: dict) -> dict:
    """Put the box on its side with its open side towards the child and a hole in its roof."""
    (width, depth, height), wall = d["carton_size"], d["carton_wall"]
    kraft = material("Corrugated kraft", (0.62, 0.38, 0.18), (31, 31, 31), 0.014)
    walls = {
        "bottom": box("Cardboard bottom", (0, 0, wall / 2), (width, depth, wall), kraft, 0.05),
        "roof": box("Cardboard roof", (0, 0, height - wall / 2), (width, depth, wall), kraft, 0.05),
        "back": box(
            "Cardboard back", (0, (depth - wall) / 2, height / 2), (width, wall, height - 2 * wall), kraft, 0.05
        ),
    }
    for side, name in ((-1, "left"), (1, "right")):
        place = (side * (width - wall) / 2, -wall / 2, height / 2)
        walls[name] = box("Cardboard side", place, (wall, depth - wall, height - 2 * wall), kraft, 0.05)
    bpy.ops.mesh.primitive_cylinder_add(radius=d["hole_diameter"] / 2, depth=3, location=(0, 0, height))
    drill = bpy.context.object
    drill.hide_render = drill.hide_viewport = True
    cut = walls["roof"].modifiers.new("Hole", "BOOLEAN")
    cut.object = drill
    cut.operation = "DIFFERENCE"
    return walls


def _stick(d: dict, tape: bpy.types.Material, ink: bpy.types.Material) -> float:
    """Lay the stick with the wound thread across the hole and return the wound length."""
    height = d["carton_size"][2]
    long, wide, thick = d["stick_size"]
    wood = material("Birch craft stick", (0.90, 0.68, 0.40), (0.5, 7, 7), 0.008)
    stick = box("Craft stick", (0, 0, height + 0.05 + thick / 2), d["stick_size"], wood, 0.09)
    turns = 4
    for i in range(turns):
        spot = (0.11 * (i - (turns - 1) / 2), 0, height + 0.05 + thick / 2)
        box("Thread round the stick", spot, (0.07, wide + 0.08, thick + 0.08), ink, 0.02)
    for side in (-1, 1):
        box("Stick fixing", (side * (long / 2 - 0.9), 0, height + thick + 0.07), (1.4, 3.2, 0.03), tape, 0.01)
        for edge in (-1, 1):
            box("Stick fixing end", (side * (long / 2 - 0.9), edge * 1.6, height + 0.02), (1.4, 1.1, 0.03), tape, 0.01)
    if evaluated_box_bounds(stick)[0][1] - evaluated_box_bounds(stick)[0][0] <= 2 * d["hole_diameter"]:
        raise ValueError("The stick must bridge the hole")
    return turns * 2 * (wide + thick)


def _magnet(d: dict, top: float, tape: bpy.types.Material, paper: bpy.types.Material) -> tuple:
    """Build the enclosed bar magnet with its marked ends and the tape on its S half."""
    long, wide, thick = d["magnet_size"]
    red = material("Brick red plastic", (0.72, 0.055, 0.035), (18, 18, 18), 0.001, 0.34)
    blue = material("Lake blue plastic", (0.035, 0.20, 0.43), (18, 18, 18), 0.001, 0.34)
    halves, marks = [], []
    for name, label, look in (("North end", "N", red), ("South end", "S", blue)):
        halves.append(box(name, (0, 0, top - thick / 2), (long / 2, wide, thick), look, 0.10))
        bpy.ops.object.text_add()
        mark = bpy.context.object
        mark.name = f"{look.name} pole label"
        mark.data.body = label
        mark.data.align_x = mark.data.align_y = "CENTER"
        mark.data.size = 1.3
        mark.data.materials.append(paper)
        marks.append(mark)
    band = box("Thread fixing at magnet", (0, 0, top - thick / 2), (1.5, wide + 0.05, thick + 0.05), tape, 0.02)
    return halves, marks, band


def _clearances(d: dict, walls: dict, halves: list) -> float:
    """Return the smallest gap to the back and side walls through a complete turn."""
    reach = hypot(*d["magnet_size"][:2]) / 2
    sides = (
        evaluated_box_bounds(walls["back"])[1][0],
        evaluated_box_bounds(walls["right"])[0][0],
        -evaluated_box_bounds(walls["left"])[0][1],
    )
    if len(halves) != 2 or min(sides) <= reach:
        raise ValueError("The hanging magnet must clear every wall at all angles")
    return min(sides) - reach


def assemble() -> None:
    """Check the suspension at all three starts and leave the magnet between the drawn arrows."""
    d = dimensions()
    (_, _, height), wall = d["carton_size"], d["carton_wall"]
    long, _, thick = d["magnet_size"]
    backdrop = material("Powder blue table", (0.10, 0.24, 0.32), (0.4, 5, 5), 0.014)
    paper = material("Matte ivory paper", (0.92, 0.88, 0.77), (26, 26, 26), 0.007)
    tape = material("Masking tape", (0.95, 0.74, 0.30), (24, 24, 24), 0.003)
    ink = material("Indigo pencil", (0.024, 0.04, 0.06), (22, 22, 22), 0.001)
    box("Table", (0, 0, -0.5), (140, 140, 1), backdrop, 0)
    walls = _carton(d)
    wound = _stick(d, tape, ink)
    (sheet_x, sheet_y, sheet_z) = d["paper_size"]
    sheet = box("Direction card", (0, 0, wall + sheet_z / 2), d["paper_size"], paper, 0)
    for x in (-1, 1):
        for y in (-1, 1):
            corner = (x * sheet_x / 2, y * sheet_y / 2, wall + sheet_z + 0.012)
            box("Sheet fixing", corner, (1.6, 1.2, 0.024), tape, 0.01)

    top = wall + d["magnet_gap"] + thick
    halves, marks, band = _magnet(d, top, tape, paper)
    hanging = height - top
    thread = box("Thread", (0, 0, top + hanging / 2), (0.05, 0.05, hanging), ink, 0)
    spare = d["thread_length"] - d["thread_on_magnet"] - hanging - wound
    if spare < 1:
        raise ValueError("Leave at least 1 cm of thread to tape on the stick")
    around = _clearances(d, walls, halves)

    for start in (*d["starts"], 35):
        angle = radians(start)
        if start in d["starts"]:
            _arrow(angle, d["arrow_length"], wall + sheet_z, ink)
        axis = Vector((cos(angle), sin(angle), 0))
        for sign, half, mark in zip((1, -1), halves, marks, strict=True):
            half.rotation_euler.z = angle
            half.location = Vector((0, 0, top - thick / 2)) + sign * long / 4 * axis
            mark.location = half.location + Vector((0, 0, thick / 2 + 0.014)) + sign * 0.4 * axis
            mark.rotation_euler.z = angle if cos(angle) > -0.01 else angle + pi
        band.rotation_euler.z = angle
        band.location = Vector((0, 0, top - thick / 2)) - 0.75 * axis
        lower = min(evaluated_box_bounds(part)[2][0] for part in halves)
        upper = max(evaluated_box_bounds(part)[2][1] for part in halves)
        gap = lower - evaluated_box_bounds(walls["bottom"])[2][1]
        if (
            not isclose(gap, d["magnet_gap"], abs_tol=0.001)
            or not isclose(upper, evaluated_box_bounds(thread)[2][0], abs_tol=0.001)
            or lower <= evaluated_box_bounds(sheet)[2][1]
        ):
            raise ValueError("The magnet needs a connected thread and room above the paper")
        if start in d["starts"]:
            print(f"Start {start}°: case {long:.2f} cm, {gap:.2f} cm above the bottom of the box")
    print(f"Hanging thread {hanging:.2f} cm, wound {wound:.2f} cm, spare {spare:.2f} cm")
    print(f"Clearance to the walls across a full turn at least {around:.2f} cm")
    light((-12, -30, 26), (0, 0, 6), 9000, 16)
    light((14, -26, 12), (0, 0, 6), 4200, 12)
