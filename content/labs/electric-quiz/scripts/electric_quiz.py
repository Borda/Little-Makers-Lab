"""Build a three-pair quiz board and its external lamp tester.

Purpose: Show a quiz face and the relative positions of its two probes and the lamp.
Scope: Read representative centimetre dimensions from the studio input. Model six split
    pins through card, independent insulated links behind it and a single protected AA source.
    Fit checks cover solid mesh dimensions, card thickness and clearances at contacts.
Usage: Run make model electric-quiz or make render electric-quiz from the repository root.
Outputs: Log checked contact pitches, clearances and cell dimensions. Leave one matched
    pair in place for rendering. The lamp glow is an illustration of the predicted result.
Failure: Raise ValueError if a pin, terminal or source cannot fit.
Used by: tools/studio.py for standalone and chapter illustrations.
"""

from math import isclose, pi

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _round_part(name, center, radius, length, finish, *, horizontal=False):
    """Make an axial part for the AA holder or socket."""
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=48, radius=radius, depth=length, location=center, rotation=(0, pi / 2 if horizontal else 0, 0)
    )
    obj = bpy.context.object
    obj.name = name
    obj.data.materials.append(finish)
    bevel = obj.modifiers.new("Soft rim", "BEVEL")
    bevel.width = min(0.026, length / 4)
    bevel.segments = 3
    return obj


def _extent(obj, axis):
    """Return world-coordinate bounds of a fitted mesh."""
    mesh = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    coords = [(mesh.matrix_world @ vertex.co)[axis] for vertex in mesh.data.vertices]
    return min(coords), max(coords)


def _lead(name, coords, finish):
    """Lay an insulated clip lead through a list of positions on the bench."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = 0.095
    curve.bevel_resolution = 4
    spline = curve.splines.new("BEZIER")
    spline.bezier_points.add(len(coords) - 1)
    for point, position in zip(spline.bezier_points, coords):
        point.co = position
        point.handle_left_type = point.handle_right_type = "AUTO"
    curve.materials.append(finish)
    bpy.context.collection.objects.link(bpy.data.objects.new(name, curve))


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


def _board(d, dark, nickel, red):
    """Seat the six heads and connect three distinct rear pairs."""
    width, depth = d["board_width"], d["board_depth"]
    y, z, thickness = d["board_y"], d["board_z"], d["board_thickness"]
    top, underside = z + thickness / 2, z - thickness / 2
    column, pitch, radius = d["contact_column"], d["row_pitch"], d["head_radius"]
    pad_half_width = d["rear_terminal_half_width"]
    paper = material("Ivory card", (0.95, 0.81, 0.584), (42, 42, 42), 0.008)
    stripe = material("Blue question stripe", (0.24, 0.60, 0.69), (35, 35, 35), 0.004)
    sun = material("Coral answer stripe", (0.89, 0.39, 0.24), (35, 35, 35), 0.004)
    box("Card board", (0, y, z), (width, depth, thickness), paper, 0.035)
    for side in (-1, 1):
        box("Card support", (side * 7.8, y, underside / 2), (1.4, depth - 0.7, underside), paper, 0.09)
        for row in range(3):
            row_y = y + (1 - row) * pitch
            x = side * column
            head = _round_part("Split-pin head", (x, row_y, top + 0.07), radius, 0.14, nickel)
            stem = _round_part("Split-pin stem", (x, row_y, z), d["stem_radius"], thickness, nickel)
            tail = box("Folded split pin", (x, row_y, underside - 0.10), (0.96, 2 * pad_half_width, 0.2), nickel, 0.03)
            if not all(
                isclose(actual, expected, abs_tol=0.00001)
                for actual, expected in zip(
                    (_extent(head, 2)[0], *_extent(stem, 2), _extent(tail, 2)[1]),
                    (top, underside, top, underside),
                )
            ):
                raise ValueError("Seat the split-pin head and folded tail on opposite faces")
            if abs(x) + radius >= width / 2 or abs(row_y - y) + radius >= depth / 2:
                raise ValueError("Each split pin needs clearance from the edge")
            card_mark = str(row + 1) if side < 0 else "ABC"[row]
            box(
                "Printed row background",
                (side * 6.2, row_y, top + 0.012),
                (5.0, 1.75, 0.024),
                stripe if side < 0 else sun,
                0.015,
            )
            _letter(card_mark, (side * 8.0, row_y, top + 0.026), 1.0, dark)
            if side < 0:
                for dot in range(row + 1):
                    _round_part("Printed dots", (-5.85 + (dot - row / 2) * 0.55, row_y, top + 0.029), 0.16, 0.01, dark)
            else:
                _letter("312"[row], (5.6, row_y, top + 0.026), 1.28, dark)
            # Rear jaws overlap only their own folded pin. Keep metal tips separate.
            jaw = box("Rear clip jaw", (x, row_y, underside - 0.23), (0.72, 0.56, 0.12), nickel, 0.04)
            box("Insulated rear clip", (x - side * 0.58, row_y, underside - 0.28), (0.84, 0.68, 0.3), red, 0.075)
            if _extent(jaw, 1)[0] < _extent(tail, 1)[0] or _extent(jaw, 1)[1] > _extent(tail, 1)[1]:
                raise ValueError("The clip jaw must land on its own rear contact")
    clear = pitch - 2 * pad_half_width
    if clear <= 0 or 2 * column <= 0.96 or underside <= 0.65:
        raise ValueError("Keep the rear contacts apart and off the worktop")
    for row, answer in enumerate((1, 2, 0)):
        question_y = y + (1 - row) * pitch
        answer_y = y + (1 - answer) * pitch
        # The middle sections cross in plan at three heights, with distinct insulated leads.
        strand_z = 0.31 + row * 0.23
        _lead(
            "Rear link",
            [
                (-column + 0.93, question_y, underside - 0.28),
                (-1.6, question_y, strand_z),
                (1.6, answer_y, strand_z),
                (column - 0.93, answer_y, underside - 0.28),
            ],
            red,
        )
    print(
        f"Six pin fits across {thickness:.2f} cm card. Pitch {2 * column:.2f} cm between columns, {pitch:.2f} cm between rows."
    )
    print(f"Exposed rear contacts clear by {clear:.2f} cm in each column. Hidden pairs 1↔B, 2↔C, 3↔A.")


def assemble() -> None:
    """Check the card and AA fit, then arrange the external probe loop."""
    d = dimensions()
    dark = material("Graphite ABS", (0.025, 0.055, 0.065), (18, 18, 18), 0.004)
    nickel = material("Brass contacts", (0.58, 0.40, 0.14), (26, 26, 26), 0.001, 0.3)
    nickel.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value = 0.71
    red = material("Red insulated leads", (0.77, 0.038, 0.027), (14, 14, 14), 0.002)
    teal = material("Blue AA jacket", (0.038, 0.43, 0.47), (18, 18, 18), 0.002)
    orange = material("Orange socket", (0.85, 0.22, 0.044), (18, 18, 18), 0.002)
    white = material("Ivory glass", (0.97, 0.80, 0.37), (16, 16, 16), 0.001, 0.24)
    shader = white.node_tree.nodes["Principled BSDF"]
    shader.inputs["Emission Color"].default_value = (1, 0.6, 0.2, 1)
    shader.inputs["Emission Strength"].default_value = 0.75
    bench = material("Pale sage tabletop", (0.50, 0.68, 0.61), (10, 10, 10), 0.006)
    _board(d, dark, nickel, red)

    x, y = 4, d["holder_y"]
    span, radius = d["cell_length"], d["cell_diameter"] / 2
    tray = box("Protected AA tray", (x, y, 0.1), (d["holder_length"], d["holder_depth"], 0.2), dark, 0.07)
    cell = _round_part("AA body", (x - 0.08, y, radius + 0.2), radius, span - 0.16, teal, horizontal=True)
    button = _round_part("AA button", (x + span / 2 - 0.08, y, radius + 0.2), 0.25, 0.16, nickel, horizontal=True)
    if not isclose(_extent(cell, 2)[0], _extent(tray, 2)[1], abs_tol=0.00001):
        raise ValueError("Place the AA on the holder floor")
    for side in (-1, 1):
        depth = d["holder_depth"]
        box("Holder wall", (x, y + side * (depth / 2 - 0.07), 0.37), (d["holder_length"], 0.14, 0.45), dark, 0.045)
        width = (d["holder_length"] - span) / 2
        pad = box("Holder terminal", (x + side * (span + width) / 2, y, 0.8), (width, 0.72, 0.79), nickel, 0.026)
        if not isclose(_extent(pad, 0)[side < 0], _extent(button if side > 0 else cell, 0)[side > 0], abs_tol=0.00001):
            raise ValueError("Seat the AA between both contacts")
        _letter("+" if side > 0 else "−", (x + side * 1.8, y, 0.22 + 2 * radius), 0.46, white)
    print(f"AA envelope {_extent(button, 0)[1] - _extent(cell, 0)[0]:.2f} × {d['cell_diameter']:.2f} cm seated.")

    socket_x, socket_y, spacing = d["socket_x"], d["socket_y"], d["terminal_spacing"]
    box("Lamp base", (socket_x, socket_y, 0.24), (spacing + 0.55, 2.45, 0.48), orange, 0.13)
    for side in (-1, 1):
        _round_part("Lamp contact", (socket_x + side * spacing / 2, socket_y, 0.53), 0.27, 0.37, nickel)
    _round_part("Socket", (socket_x, socket_y, 0.68), 0.75, 0.43, dark)
    _round_part("Bulb collar", (socket_x, socket_y, 1.02), 0.54, 0.29, nickel)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.79, location=(socket_x, socket_y, 1.73))
    bpy.context.object.name = "Lamp globe"
    bpy.context.object.data.materials.append(white)
    bpy.ops.object.shade_smooth()

    board_y, pitch, column = d["board_y"], d["row_pitch"], d["contact_column"]
    probe_z = d["board_z"] + d["board_thickness"] / 2 + 0.29
    for side, row_y, finish in [(-1, board_y + pitch, red), (1, board_y, dark)]:
        box("Probe tip", (side * column, row_y, probe_z - 0.08), (0.49, 0.42, 0.15), nickel, 0.05)
        box("Insulated probe", (side * (column + 0.67), row_y, probe_z), (1.16, 0.69, 0.48), finish, 0.1)
    _lead(
        "Source to lamp",
        [(7, y, 0.8), (8.3, -9.1, 0.2), (1, -8.7, 0.18), (-7.5, -8.9, 0.18), (-11, socket_y, 0.63)],
        red,
    )
    _lead(
        "Lamp to question",
        [(-7, socket_y, 0.63), (-12, -3.3, 0.24), (-11.6, 4.5, 0.28), (-column - 1.25, board_y + pitch, probe_z)],
        red,
    )
    _lead(
        "Answer to source",
        [(column + 1.25, board_y, probe_z), (11.4, board_y, 0.45), (11.4, -4.7, 0.20), (4.7, -4.7, 0.18), (1, y, 0.8)],
        dark,
    )
    box("Worktop", (0, 0, -1), (100, 100, 2), bench, 0.1)
    light((-12, -11, 23), Vector((0, 0, 0)), 3800, 14)
    light((15, 5, 15), Vector((0, 0, 0)), 1900, 10)
