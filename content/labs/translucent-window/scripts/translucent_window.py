"""Assemble the baking paper window and measure the three picture positions.

Purpose: Give the lab a dimensioned view of the frame, screen and movable picture on book supports.
Scope: Read centimetres from out/geometry.json and place the paper and picture in vertical, parallel planes.
    Display the middle trial in the saved scene. The paper material illustrates appearance and has no optical calibration.
Usage: Run make model translucent-window or make render translucent-window from the repository root.
Outputs: Add evaluated parts and lights to the scene and report opening overlap, gaps, book contact and ruler clearance.
Failure: Raise an exception for a misplaced frame, obstructed opening, misaligned picture or incorrect separation.
Used by: The lab builder via the shared Blender studio and dimensions stored beside the card.
"""

import bpy
from geometry import check_length
from mathutils import Vector
from studio import box, dimensions, light, material


def _limits(obj, graph):
    """Measure world bounds from the evaluated mesh."""
    evaluated = obj.evaluated_get(graph)
    points = [evaluated.matrix_world @ Vector(vertex) for vertex in evaluated.bound_box]
    return [(min(axis), max(axis)) for axis in zip(*points)]


def _frame(d, kraft, parchment):
    """Build the cardboard ring with one sheet taped flat over the opening."""
    width, height = d["frame"]
    aperture_w, aperture_h = d["opening"]
    screen_w, screen_h = d["screen"]
    gauge = d["card_thickness"]
    stile = (width - aperture_w) / 2
    rail = (height - aperture_h) / 2
    bottom = box("Lower rail", (0, -gauge / 2, rail / 2), (width, gauge, rail), kraft, 0)
    top = box("Upper rail", (0, -gauge / 2, height - rail / 2), (width, gauge, rail), kraft, 0)
    left, right = [
        box(
            "Cardboard stile",
            (side * (aperture_w + stile) / 2, -gauge / 2, height / 2),
            (stile, gauge, aperture_h),
            kraft,
            0,
        )
        for side in (-1, 1)
    ]
    screen_t = d["screen_thickness"]
    screen = box("Baking paper", (0, screen_t / 2, height / 2), (screen_w, screen_t, screen_h), parchment, 0)
    return bottom, top, left, right, screen


def _book(name, d, edge, direction, cloth, pages):
    """Put the spine at the upright card, with the book clear of the line of sight."""
    width, length, height = d["book"]
    center = edge + direction * length / 2
    for z in (0.09, height - 0.09):
        box(f"{name} cover", (0, center, z), (width, length, 0.18), cloth, 0.045)
    spine = box(f"{name} spine", (0, edge + direction * 0.13, height / 2), (width, 0.26, height), cloth, 0.08)
    box(f"{name} pages", (0, center, height / 2), (width - 0.5, length - 0.54, height - 0.36), pages, 0.035)
    return spine


def _picture(d, front, ivory, ink):
    """Add the sample dot and stripes with ink just proud of the white card face."""
    width, height = d["picture"]
    thickness = d["picture_thickness"]
    picture = box("White picture card", (0, front + thickness / 2, height / 2), (width, thickness, height), ivory, 0)
    # Raise the ink a hair above the card so both faces never share one plane and the ink renders dark.
    marks_y = front
    center_z = d["frame"][1] / 2
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=64, radius=d["dot_radius"], depth=0.02, location=(-2, marks_y, center_z)
    )
    dot = bpy.context.object
    dot.name = "Marker dot"
    dot.rotation_euler.x = 1.57079632679
    dot.data.materials.append(ink)
    marks = [dot]
    for index in (-1, 0, 1):
        x = 1.7 + index * d["stripe_pitch"]
        marks.append(box("Marker stripe", (x, marks_y, center_z), (d["stripe_width"], 0.02, 2.4), ink, 0))
    return picture, marks


def _ruler(d, plastic, ink):
    """Lay the ruler beside the picture and tick each centimetre from the back of the frame."""
    width, length, height = d["ruler"]
    x = d["ruler_side"]
    ruler = box("Blue plastic ruler", (x + width / 2, length / 2, height / 2), (width, length, height), plastic, 0.04)
    for tick in range(1, int(length)):
        reach = 1.3 if tick % 5 == 0 else 0.8
        box("Ruler tick", (x + reach / 2 + 0.1, tick, height), (reach, 0.06, 0.01), ink, 0)
    return ruler


def _ruler_fit(d, ruler, picture, support, graph):
    """Check that the ruler starts at the frame, clears the picture and book, and reaches the last gap."""
    rule = _limits(ruler, graph)
    check_length("Ruler zero at frame", rule[1][0], 0)
    if rule[0][0] <= max(_limits(part, graph)[0][1] for part in (picture, support)):
        raise ValueError("The ruler blocks the sliding picture")
    if rule[1][1] < d["gaps"][-1]:
        raise ValueError("The ruler is shorter than the last gap")
    if rule[0][0] >= d["frame"][0] / 2:
        raise ValueError("The ruler must touch the frame")


def _frame_fit(d, parts, support, graph):
    """Check aperture, screen overlap, contact and viewing clearance."""
    bottom, top, left, right, screen = [_limits(part, graph) for part in parts]
    opening = (left[0][1], right[0][0], bottom[2][1], top[2][0])
    x0, x1, z0, z1 = opening
    check_length("Opening width", x1 - x0, d["opening"][0])
    check_length("Opening height", z1 - z0, d["opening"][1])
    for measured, planned in (
        (x0 - screen[0][0], (d["screen"][0] - d["opening"][0]) / 2),
        (screen[0][1] - x1, (d["screen"][0] - d["opening"][0]) / 2),
        (z0 - screen[2][0], (d["screen"][1] - d["opening"][1]) / 2),
        (screen[2][1] - z1, (d["screen"][1] - d["opening"][1]) / 2),
    ):
        if planned <= 0:
            raise ValueError("Baking paper needs an overlap for the tape")
        check_length("Paper overlap", measured, planned)
    check_length("Paper meets cardboard", screen[1][0], bottom[1][1])
    check_length("Cardboard meets book", bottom[1][0], support[1][1])
    check_length("Cardboard meets table", bottom[2][0], 0)
    if support[2][1] >= z0:
        raise ValueError("The support blocks the window")
    return opening, screen[1][1]


def _trial_fit(d, picture, marks, support, opening, screen_back):
    """Measure the picture and marks at each requested gap, then restore the opening pose."""
    near, middle, far = d["gaps"]
    if not near == 0 < middle < far:
        raise ValueError("Start in contact and separate the picture in increasing steps")
    x0, x1, z0, z1 = opening
    graph = bpy.context.evaluated_depsgraph_get()
    moving = (picture, *marks, support)
    for gap in (near, far, middle):
        for part in moving:
            part.location.y += gap - middle
        bpy.context.view_layer.update()
        card = _limits(picture, graph)
        book = _limits(support, graph)
        check_length("Gap behind paper", card[1][0] - screen_back, gap)
        check_length("Picture meets book", card[1][1], book[1][0])
        check_length("Picture meets table", card[2][0], 0)
        for mark in marks:
            x, _, z = _limits(mark, graph)
            if x[0] <= x0 or x[1] >= x1 or z[0] <= z0 or z[1] >= z1:
                raise ValueError("Picture marks must fit inside the window from straight ahead")
        print(f"Window trial: {gap:g} cm, picture and book contact, picture marks inside opening")
        for part in moving:
            part.location.y -= gap - middle


def assemble() -> None:
    """Place the supported frame and picture, then check all three positions."""
    d = dimensions()
    kraft = material("Cut cereal-box card", (0.44, 0.26, 0.12), (9, 9, 14), 0.009)
    parchment = material("Baking paper", (0.84, 0.77, 0.62), (28, 28, 28), 0.008)
    shader = parchment.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Transmission Weight"].default_value = 0.22
    cloth = material("Purple book cloth", (0.20, 0.11, 0.42), (18, 18, 18), 0.007)
    sea = material("Teal book cloth", (0.015, 0.24, 0.24), (18, 18, 18), 0.007)
    ivory = material("Cream page edges", (0.86, 0.80, 0.70), (0.7, 0.7, 22), 0.007)
    white = material("White picture stock", (0.89, 0.90, 0.86), (19, 19, 19), 0.004)
    ink = material("Dark marker", (0.007, 0.012, 0.021), (30, 30, 30), 0)
    parts = _frame(d, kraft, parchment)
    frame_book = _book("Frame book", d, -d["card_thickness"], -1, sea, ivory)
    front = d["screen_thickness"] + d["gaps"][1]
    picture, marks = _picture(d, front, white, ink)
    picture_book = _book("Picture book", d, front + d["picture_thickness"], 1, cloth, ivory)
    bpy.context.view_layer.update()
    graph = bpy.context.evaluated_depsgraph_get()
    opening, screen_back = _frame_fit(d, parts, _limits(frame_book, graph), graph)
    _trial_fit(d, picture, marks, picture_book, opening, screen_back)
    ruler = _ruler(d, material("Blue plastic ruler", (0.10, 0.42, 0.82), (6, 6, 6), 0), ink)
    bpy.context.view_layer.update()
    _ruler_fit(d, ruler, picture, picture_book, bpy.context.evaluated_depsgraph_get())

    # Place visible strips on the outer margins of the screen and on the two support joints.
    tape = material("Honey masking tape", (0.85, 0.63, 0.23), (36, 36, 9), 0.003)
    for sign in (-1, 1):
        x = sign * d["screen"][0] / 2
        box("Screen tape", (x, 0.023, d["frame"][1] / 2), (1.3, 0.064, 3.2), tape, 0.015)
        x = sign * 4.5
        for edge, direction in ((-d["card_thickness"], -1), (front + d["picture_thickness"], 1)):
            book_z = d["book"][2]
            box("Upright tape", (x, edge + direction * 0.02, book_z + 0.64), (1.25, 0.045, 1.28), tape, 0.012)
            box("Support tape", (x, edge + direction * 0.89, book_z + 0.021), (1.25, 1.78, 0.042), tape, 0.012)

    table = material("Pale blue worktop", (0.54, 0.70, 0.76), (6, 6, 6), 0.008)
    box("Table", (0, 0, -1), (150, 150, 2), table, 0.2)
    light((-20, -14, 33), (0, 2, 4), 9600, 24)
    light((17, 18, 26), (0, 2, 4), 5800, 18)
