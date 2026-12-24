"""Show a bar magnet hanging over its hand-drawn direction card.

Purpose: Check that the magnet can turn about a central thread and clear the table and support.
Scope: Import dimensions in centimetres through the shared studio. Measure each modelled starting angle and
    the clearance through a complete turn. The model omits magnetic torque and real thread resistance.
Usage: Run make model compass-north to check geometry or make render compass-north to make opening images.
Outputs: Add an enclosed bar magnet, paper direction marks, ruler, weight and carton to the Blender scene.
Failure: Raise ValueError if any modelled turn interferes with the stand or the suspension disconnects.
Used by: The shared Blender studio for the illustrated experiment and chapter artwork.
"""

from math import cos, hypot, isclose, radians, sin

import bpy
from geometry import evaluated_box_bounds
from mathutils import Vector
from studio import box, dimensions, light, material


def _arrow(x, angle, paper, ink):
    """Draw a pencil arrow on the sheet from the point below the thread."""
    points = [(0.8, -0.07), (5, -0.07), (5, -0.25), (5.7, 0), (5, 0.25), (5, 0.07), (0.8, 0.07)]
    c, s = cos(angle), sin(angle)
    mesh = bpy.data.meshes.new("Pencil arrow")
    mesh.from_pydata([(x + u * c - v * s, u * s + v * c, paper + 0.004) for u, v in points], [], [tuple(range(7))])
    shape = bpy.data.objects.new("Start direction", mesh)
    bpy.context.collection.objects.link(shape)
    shape.data.materials.append(ink)


def assemble() -> None:
    """Check the suspension at all three starts and leave it at the first start."""
    d = dimensions()
    length, _, height = d["carton_size"]
    ruler_x, ruler_y, ruler_z = d["ruler_size"]
    magnet_x, magnet_y, magnet_z = d["magnet_size"]
    overhang = d["overhang"]
    x = overhang - 0.6
    thread_length = d["thread_length"]
    magnet_top = height - thread_length
    paper_height = d["paper_size"][2]
    backdrop = material("Powder blue table", (0.10, 0.24, 0.32), (0.4, 5, 5), 0.014)
    kraft = material("Corrugated kraft", (0.52, 0.30, 0.13), (31, 31, 31), 0.014)
    paper = material("Matte ivory paper", (0.92, 0.88, 0.77), (26, 26, 26), 0.007)
    green = material("Forest bookcloth", (0.047, 0.27, 0.18), (30, 30, 30), 0.007)
    wood = material("Beech ruler", (0.72, 0.48, 0.22), (0.5, 7, 7), 0.008)
    tape = material("Masking tape", (0.88, 0.66, 0.35), (24, 24, 24), 0.003)
    ink = material("Indigo pencil", (0.024, 0.04, 0.06), (22, 22, 22), 0.001)
    red = material("Brick red plastic", (0.72, 0.055, 0.035), (18, 18, 18), 0.001, 0.34)
    blue = material("Lake blue plastic", (0.035, 0.20, 0.43), (18, 18, 18), 0.001, 0.34)

    box("Table", (0, 0, -0.5), (140, 140, 1), backdrop, 0)
    carton = box("Weighted cardboard carton", (-length / 2, 0, height / 2), d["carton_size"], kraft, 0.23)
    box("Carton closure tape", (-length / 2, 0, height + 0.004), (length - 0.4, 2.9, 0.012), tape, 0.01)
    box("Fold seam", (-0.015, 0, height * 0.50), (0.006, 0.06, height - 0.5), ink, 0)
    ruler = box("Ruler", (overhang - ruler_x / 2, 0, height + ruler_z / 2), d["ruler_size"], wood, 0.06)
    for i in range(1, int(overhang) + 1):
        tick = 0.55 if i % 5 == 0 else 0.28
        box("Ruler mark", (i - 0.15, tick / 2 - ruler_y / 2, height + ruler_z), (0.045, tick, 0.012), ink, 0)
    book_x, book_y, book_z = d["book_size"]
    book_bottom = height + ruler_z
    box("Book pages", (-length / 2, 0, book_bottom + book_z / 2), (book_x - 0.2, book_y - 0.18, book_z), paper, 0.06)
    for z in (book_bottom + 0.05, book_bottom + book_z - 0.05):
        box("Book cover", (-length / 2, 0, z), (book_x, book_y, 0.1), green, 0.03)
    box("Book spine", (-length / 2, book_y / 2 - 0.05, book_bottom + book_z / 2), (book_x, 0.12, book_z), green, 0.06)

    sheet = box("Direction card", (x, 0, paper_height / 2), d["paper_size"], paper, 0)
    thread = box("Thread", (x, 0, (height + magnet_top) / 2), (0.039, 0.039, thread_length), ink, 0)
    box("Thread fixing at ruler", (x, 0, height - 0.01), (0.95, 1.05, 0.022), tape, 0.02)
    box("Thread fixing at magnet", (x - 0.75, 0, magnet_top + 0.012), (1.5, magnet_y, 0.024), tape, 0.02)
    for side in (-1, 1):
        edge = x + side * d["paper_size"][0] / 2
        box("Sheet fixing at table", (edge, 0, paper_height + 0.012), (1.6, 1.4, 0.024), tape, 0.02)
    z = magnet_top - magnet_z / 2
    halves = [
        box("North end", (x, 0, z), (magnet_x / 2, magnet_y, magnet_z), red, 0.10),
        box("South end", (x, 0, z), (magnet_x / 2, magnet_y, magnet_z), blue, 0.10),
    ]
    tips = []
    for sign, label, colour in zip((1, -1), ("N", "S"), (red, blue)):
        bpy.ops.object.text_add()
        mark = bpy.context.object
        mark.name = f"{colour.name} pole label"
        mark.data.body = label
        mark.data.align_x = "CENTER"
        mark.data.align_y = "CENTER"
        mark.data.size = 0.86
        mark.data.materials.append(paper)
        tips.append(mark)

    # Even during a turn between the three marked starts, no casing corner can reach the carton.
    radial_clearance = x - evaluated_box_bounds(carton)[0][1] - hypot(magnet_x, magnet_y) / 2
    if radial_clearance <= 0 or thread_length <= 0 or overhang >= ruler_x:
        raise ValueError("The suspended magnet must clear the stand at all angles")
    for start in reversed(d["starts"]):
        angle = radians(start)
        _arrow(x, angle, paper_height, ink)
        for sign, half, mark in zip((1, -1), halves, tips):
            axis = Vector((cos(angle), sin(angle), 0))
            half.rotation_euler.z = angle
            half.location = Vector((x, 0, z)) + sign * magnet_x / 4 * axis
            mark.location = half.location.x, half.location.y, magnet_top + 0.014
            mark.rotation_euler.z = angle
        upper = max(evaluated_box_bounds(part)[2][1] for part in halves)
        lower = min(evaluated_box_bounds(part)[2][0] for part in halves)
        thread_low, thread_high = evaluated_box_bounds(thread)[2]
        clearance = lower - evaluated_box_bounds(sheet)[2][1]
        pole_span = (halves[0].location - halves[1].location).length * 2
        if (
            clearance <= 0
            or not isclose(pole_span, magnet_x, abs_tol=0.0001)
            or not isclose(upper, thread_low, abs_tol=0.0001)
            or not isclose(thread_high, evaluated_box_bounds(ruler)[2][0], abs_tol=0.0001)
        ):
            raise ValueError("The centred magnet needs a connected thread and room above the paper")
        print(f"Start {start}°: case {pole_span:.2f} cm, paper clearance {clearance:.2f} cm")
    print(f"Thread {thread_length:.2f} cm; carton clearance across full turn at least {radial_clearance:.2f} cm")
    light((-12, -16, 29), (0, 0, 6), 5600, 16)
    light((14, 6, 25), (0, 0, 7), 3300, 14)
