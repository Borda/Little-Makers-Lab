"""Build a three-pair quiz on a box lid and its external lamp tester.

Purpose: Show the finished quiz face, the lamp, the holder and the two probes before a test.
Scope: Read representative centimetre dimensions from the studio input. Model six split
    pins through a taped sheet and a lid, insulated links behind it and a single protected AA source.
    Fit checks cover solid mesh dimensions, lid thickness and clearances at contacts.
Usage: Run make model electric-quiz or make render electric-quiz from the repository root.
Outputs: Log checked contact pitches, clearances and cell dimensions. One probe rests on
    question 1 and the other lies on the table, so the lamp is dark.
Failure: Raise ValueError if a pin, terminal or source cannot fit.
Used by: tools/studio.py for standalone and chapter illustrations.
"""

from math import isclose, pi

import bpy
from geometry import beveled_cylinder, insulated_lead, mesh_extent
from mathutils import Vector
from studio import box, dimensions, light, material


def _letter(body, center, size, finish):
    """Put a row mark or answer on the card surface."""
    curve = bpy.data.curves.new(f"Printed {body}", "FONT")
    curve.body = body
    curve.align_x = "CENTER"
    curve.align_y = "CENTER"
    curve.size = size
    curve.materials.append(finish)
    text = bpy.data.objects.new(f"Printed {body}", curve)
    bpy.context.collection.objects.link(text)
    text.location = center


def _riddles(top, column, pitch, dark, gold):
    """Print the marks, three shapes and their numbers of corners in mixed order."""
    question = material("Pale blue print", (0.55, 0.78, 0.88), (35, 35, 35), 0.004)
    answer = material("Pale coral print", (0.95, 0.68, 0.56), (35, 35, 35), 0.004)
    for row in range(3):
        y = (1 - row) * pitch
        for side, finish in ((-1, question), (1, answer)):
            box("Printed field", (side * (column + 2.5), y, top + 0.006), (4.0, 2.5, 0.012), finish, 0)
            _letter(("123" if side < 0 else "ABC")[row], (side * 8.1, y, top + 0.02), 1.7, dark)
        corners = 3 + row
        # Blender puts the first corner of a cylinder on the Y axis.
        turn = pi / 4 if corners == 4 else 0
        bpy.ops.mesh.primitive_cylinder_add(
            vertices=corners, radius=0.95, depth=0.012, location=(-6.05, y, top + 0.02), rotation=(0, 0, turn)
        )
        bpy.context.object.name = "Drawn shape"
        bpy.context.object.data.materials.append(gold)
        for count, line in (((3, 0.3), (2, -0.3)), ((3, 0),), ((2, 0.3), (2, -0.3)))[row]:
            for dot in range(count):
                beveled_cylinder(
                    "Drawn dot", (6.1 + (dot - (count - 1) / 2) * 0.65, y + line, top + 0.02), 0.21, 0.012, dark
                )


def _lid(d, dark, nickel, gold, leads):
    """Seat the six pins in the lid and connect three distinct pairs behind it."""
    width, depth, height, card = d["lid_width"], d["lid_depth"], d["lid_height"], d["lid_thickness"]
    sheet, column, pitch = d["sheet_thickness"], d["contact_column"], d["row_pitch"]
    underside, top = height - card, height + sheet
    board = material("Brown cardboard", (0.72, 0.47, 0.25), (42, 42, 42), 0.008)
    paper = material("White paper", (0.93, 0.92, 0.88), (42, 42, 42), 0.004)
    box("Lid top", (0, 0, height - card / 2), (width, depth, card), board, 0.05)
    for side in (-1, 1):
        box("Lid side", (side * (width - card) / 2, 0, underside / 2), (card, depth, underside), board, 0.04)
        box("Lid side", (0, side * (depth - card) / 2, underside / 2), (width, card, underside), board, 0.04)
    box("Quiz sheet", (0, 0, height + sheet / 2), (d["sheet_width"], d["sheet_depth"], sheet), paper, 0)
    _riddles(top, column, pitch, dark, gold)
    leg = d["leg_length"]
    for side in (-1, 1):
        for row in range(3):
            x, y = side * column, (1 - row) * pitch
            head = beveled_cylinder("Split-pin head", (x, y, top + 0.07), d["head_radius"], 0.14, nickel)
            stem = beveled_cylinder(
                "Split-pin stem", (x, y, (top + underside) / 2), d["stem_radius"], card + sheet, nickel
            )
            tail = box("Spread legs", (x, y, underside - 0.05), (2 * leg, 2 * d["leg_half_width"], 0.1), nickel, 0.02)
            if not all(
                isclose(actual, expected, abs_tol=0.00001)
                for actual, expected in (
                    (mesh_extent(head, 2)[0], top),
                    (mesh_extent(stem, 2)[1], top),
                    (mesh_extent(tail, 2)[1], underside),
                )
            ):
                raise ValueError("Seat the head on the sheet and the legs on the back of the lid")
            if abs(y) + d["head_radius"] >= d["sheet_depth"] / 2:
                raise ValueError("Each split pin needs clearance from the edge")
            clip = column - leg + 0.3
            jaw = box("Rear clip jaw", (side * clip, y, underside - 0.16), (0.5, 0.4, 0.12), nickel, 0.03)
            box("Insulated rear clip", (side * (clip - 0.9), y, underside - 0.28), (1.3, 0.68, 0.4), leads[row], 0.075)
            if mesh_extent(jaw, 1)[0] < mesh_extent(tail, 1)[0] or mesh_extent(jaw, 1)[1] > mesh_extent(tail, 1)[1]:
                raise ValueError("The clip jaw must land on its own legs")
    across, between = 2 * (column - leg), pitch - 2 * d["leg_half_width"]
    if min(across, between) <= 1 or underside <= 1.5:
        raise ValueError("Keep the rear contacts apart and off the table")
    for row, answer in enumerate((1, 2, 0)):
        start, end = (1 - row) * pitch, (1 - answer) * pitch
        strand = underside - 0.7 - row * 0.3
        points = [(-2.0, start, underside - 0.28), (-1, start, strand), (1, end, strand), (2.0, end, underside - 0.28)]
        insulated_lead("Rear link", points, leads[row])
    print(f"Six pins pass {card:.2f} cm card. Columns {2 * column:.2f} cm apart, rows {pitch:.2f} cm apart.")
    print(f"Legs clear by {between:.2f} cm between rows and {across:.2f} cm between columns. Pairs 1-B, 2-C, 3-A.")


def assemble() -> None:
    """Check the lid and AA fit, then arrange the external probe loop."""
    d = dimensions()
    dark = material("Graphite ABS", (0.025, 0.055, 0.065), (18, 18, 18), 0.004)
    nickel = material("Brass contacts", (0.58, 0.40, 0.14), (26, 26, 26), 0.001, 0.3)
    nickel.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value = 0.71
    red = material("Red insulated leads", (0.77, 0.038, 0.027), (14, 14, 14), 0.002)
    teal = material("Blue AA jacket", (0.038, 0.43, 0.47), (18, 18, 18), 0.002)
    socket = material("Teal plastic socket", (0.05, 0.40, 0.36), (18, 18, 18), 0.002)
    blue = material("Blue insulated leads", (0.03, 0.13, 0.42), (14, 14, 14), 0.002)
    green = material("Teal insulated leads", (0.02, 0.24, 0.20), (14, 14, 14), 0.002)
    gold = material("Yellow crayon", (0.95, 0.62, 0.12), (35, 35, 35), 0.004)
    white = material("Dark bulb glass", (0.90, 0.92, 0.90), (16, 16, 16), 0.001, 0.12)
    bench = material("Pale sage tabletop", (0.50, 0.68, 0.61), (10, 10, 10), 0.006)
    _lid(d, dark, nickel, gold, (green, blue, red))

    x, y = d["holder_x"], d["holder_y"]
    span, radius = d["cell_length"], d["cell_diameter"] / 2
    tray = box("Protected AA tray", (x, y, 0.1), (d["holder_length"], d["holder_depth"], 0.2), dark, 0.07)
    cell = beveled_cylinder("AA body", (x - 0.08, y, radius + 0.2), radius, span - 0.16, teal, horizontal=True)
    button = beveled_cylinder("AA button", (x + span / 2 - 0.08, y, radius + 0.2), 0.25, 0.16, nickel, horizontal=True)
    if not isclose(mesh_extent(cell, 2)[0], mesh_extent(tray, 2)[1], abs_tol=0.00001):
        raise ValueError("Place the AA on the holder floor")
    for side in (-1, 1):
        depth = d["holder_depth"]
        box("Holder wall", (x, y + side * (depth / 2 - 0.07), 0.37), (d["holder_length"], 0.14, 0.45), dark, 0.045)
        width = (d["holder_length"] - span) / 2
        pad = box("Holder terminal", (x + side * (span + width) / 2, y, 0.8), (width, 0.72, 0.79), nickel, 0.026)
        if not isclose(
            mesh_extent(pad, 0)[side < 0], mesh_extent(button if side > 0 else cell, 0)[side > 0], abs_tol=0.00001
        ):
            raise ValueError("Seat the AA between both contacts")
        _letter("+" if side > 0 else "−", (x + side * 1.8, y, 0.22 + 2 * radius), 0.46, white)
    print(
        f"AA envelope {mesh_extent(button, 0)[1] - mesh_extent(cell, 0)[0]:.2f} × {d['cell_diameter']:.2f} cm seated."
    )

    socket_x, socket_y, spacing = d["socket_x"], d["socket_y"], d["terminal_spacing"]
    box("Lamp base", (socket_x, socket_y, 0.24), (spacing + 0.55, 2.45, 0.48), socket, 0.13)
    for side in (-1, 1):
        beveled_cylinder("Lamp contact", (socket_x + side * spacing / 2, socket_y, 0.53), 0.27, 0.37, nickel)
    beveled_cylinder("Socket", (socket_x, socket_y, 0.68), 0.75, 0.43, dark)
    beveled_cylinder("Bulb collar", (socket_x, socket_y, 1.02), 0.54, 0.29, nickel)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.79, location=(socket_x, socket_y, 1.73))
    bpy.context.object.name = "Lamp globe"
    bpy.context.object.data.materials.append(white)
    bpy.ops.object.shade_smooth()

    column, pitch = d["contact_column"], d["row_pitch"]
    contact = d["lid_height"] + d["sheet_thickness"] + 0.14
    for tip, tail, row_y, height, finish in (
        (-column + 0.1, -column + 1.2, pitch, contact + 0.24, red),
        (13.6, 14.7, 1.8, 0.24, blue),
    ):
        box("Probe tip", (tip, row_y, height - 0.16), (0.9, 0.42, 0.15), nickel, 0.05)
        box("Insulated probe", (tail, row_y, height), (1.6, 0.8, 0.48), finish, 0.1)
    left, right = socket_x - spacing / 2, socket_x + spacing / 2
    insulated_lead(
        "Lamp to question",
        [
            (-column + 2.0, pitch, contact + 0.24),
            (-0.4, 4.6, contact + 0.1),
            (-2, 6.9, contact + 0.1),
            (-9, 8.2, 0.9),
            (-16, 5, 0.2),
            (left - 1.2, -1.5, 0.2),
            (left, socket_y, 0.72),
        ],
        red,
    )
    insulated_lead(
        "Source to lamp",
        [
            (right, socket_y, 0.72),
            (-12.6, -7.3, 0.2),
            (-7, -8.6, 0.12),
            (7, -8.6, 0.12),
            (12, -7.4, 0.2),
            (x - 2.9, y, 0.9),
        ],
        green,
    )
    insulated_lead(
        "Source to answer",
        [(x + 2.9, y, 0.9), (20.4, -3.4, 0.2), (18.6, -0.9, 0.12), (18, 1.4, 0.15), (15.5, 1.8, 0.24)],
        blue,
    )
    box("Worktop", (0, 0, -1), (100, 100, 2), bench, 0.1)
    light((-12, -11, 23), Vector((0, 0, 0)), 3800, 14)
    light((15, 5, 15), Vector((0, 0, 0)), 1900, 10)
