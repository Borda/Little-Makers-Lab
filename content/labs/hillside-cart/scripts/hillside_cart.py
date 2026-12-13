"""Build the stationary trolley and check both cargo positions.

Purpose: Give the lab a measured model of a cardboard delivery van with an open side and fixed cap wheels.
Scope: Read centimetres from out/geometry.json. Check the flat setup before posing the board on a display
    riser. Both marked positions accept the same eraser. The opening model depicts the high load placement
    and an illustrative slope angle, independently of the tipping threshold.
Usage: Run make model hillside-cart or make render hillside-cart from the repository root.
Outputs: Build the van, position marks, eraser, board, pencil and towel, and report their measured fit.
Failure: Raise ValueError if the cap wheels or pencil do not touch the board or the cargo does not fit.
Used by: tools/studio.py during local model generation and illustrated publication builds.
"""

from math import isclose, pi, radians

import bpy
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material


def _bounds(obj):
    """Measure the world-coordinate limits of a finished object."""
    corners = [obj.matrix_world @ Vector(vertex) for vertex in obj.bound_box]
    return [(min(axis), max(axis)) for axis in zip(*corners)]


def _check_fit(d, floor, roof, wheels, load, board, stop):
    """Measure both support surfaces, all wheels and the pencil on the board."""
    bpy.context.view_layer.update()
    board_x, board_y, (_, deck) = _bounds(board)
    if not isclose(board_y[1] - board_y[0], d["board"][1], abs_tol=0.0001):
        raise ValueError("Board width differs from the stated size")
    for wheel in wheels:
        x, y, (bottom, _) = _bounds(wheel)
        if not (board_x[0] <= x[0] < x[1] <= board_x[1] and board_y[0] <= y[0] < y[1] <= board_y[1]):
            raise ValueError("Both pairs of tires must fit within the board")
        if not isclose(bottom, deck, abs_tol=0.0001):
            raise ValueError("All four caps must touch the same board")
    stop_x, stop_y, (stop_bottom, _) = _bounds(stop)
    for wheel in wheels[:2]:
        x, y, _ = _bounds(wheel)
        if not (stop_x[0] < x[0] < x[1] < stop_x[1] and isclose(stop_y[1], y[0], abs_tol=0.0001)):
            raise ValueError("The stop must flank both downhill wheels")
    if not isclose(stop_bottom, deck, abs_tol=0.0001):
        raise ValueError("The pencil must sit on the board")
    mark_length, mark_width = d["load_mark"]
    if not (d["load"][0] < mark_length < d["cart"][0] and d["load"][1] < mark_width < d["cart"][1]):
        raise ValueError("Both load marks must surround the eraser and fit on the van")
    for name, support in (("Floor", floor), ("Roof", roof)):
        (west, east), (near, far), (_, top) = _bounds(support)
        load.location.z = top + d["load"][2] / 2
        bpy.context.view_layer.update()
        (x0, x1), (y0, y1), (bottom, highest) = _bounds(load)
        if not (
            west < -mark_length / 2 < x0 < x1 < mark_length / 2 < east
            and near < -mark_width / 2 < y0 < y1 < mark_width / 2 < far
            and isclose(x0, -x1, abs_tol=0.0001)
            and isclose(y0, -y1, abs_tol=0.0001)
            and isclose(bottom, top, abs_tol=0.0001)
        ):
            raise ValueError("Keep the eraser centred on the chosen surface")
        if name == "Floor" and highest >= _bounds(roof)[2][0]:
            raise ValueError("The eraser must slide into the open side of the cart")
        print(f"{name} load contact {bottom:.2f} cm above the board")
    print(
        f"Board {board_y[1] - board_y[0]:g} cm across; 4 wheels touch; {stop_x[1] - stop_x[0]:g} cm stop spans both downhill wheels"
    )
    print(f"Centred floor and roof marks: {mark_length:g} × {mark_width:g} cm")


def _paint_van(d, cream, navy):
    """Draw a windscreen, lights, and matching corner marks on the two load surfaces."""
    length, _, height = d["cart"]
    base = d["cart_bottom"]
    front = length / 2 + 0.006
    box("Windscreen outline", (front, 0, base + 0.71 * height), (0.012, 4.45, 1.65), cream, 0)
    for side in (-1, 1):
        y = side * 1.08
        box("Windscreen pane", (front + 0.011, y, base + 0.71 * height), (0.012, 1.98, 1.43), navy, 0)
        box("Headlamp", (front, side * 1.85, base + 0.25 * height), (0.012, 0.85, 0.49), cream, 0)
    box("Radiator grille", (front, 0, base + 0.25 * height), (0.012, 1.52, 0.27), navy, 0)
    half_length, half_width = (size / 2 for size in d["load_mark"])
    stroke = 0.65
    for top in (base + d["wall"], base + height):
        for side in (-1, 1):
            for end in (-1, 1):
                box(
                    "Parcel corner along length",
                    (end * (half_length - stroke / 2), side * half_width, top + 0.004),
                    (stroke, 0.11, 0.008),
                    cream,
                    0,
                )
                box(
                    "Parcel corner across width",
                    (end * half_length, side * (half_width - stroke / 2), top + 0.004),
                    (0.11, stroke, 0.008),
                    cream,
                    0,
                )


def _pose_ramp(d, floor_material):
    """Raise the back of the ramp around the lower underside edge for the opening image."""
    _, width, thickness = d["board"]
    pivot = Vector((0, -width / 2, -thickness))
    slope = Matrix.Rotation(radians(9), 4, "X")
    transform = Matrix.Translation(pivot) @ slope @ Matrix.Translation(-pivot)
    bpy.context.view_layer.update()
    for part in bpy.context.scene.objects:
        part.matrix_world = transform @ part.matrix_world
    rear_edge = transform @ Vector((0, width / 2, -thickness))
    support_height = rear_edge.z + thickness
    box(
        "Display riser beneath the lifted edge",
        (0, rear_edge.y + 2.98, -thickness + support_height / 2),
        (17, 6, support_height),
        floor_material,
        0.018,
    )


def assemble() -> None:
    """Set up the completed trolley with the same eraser ready for the high trial."""
    d = dimensions()
    card = material("Mint delivery carton", (0.055, 0.51, 0.36), (11, 12, 26), 0.017)
    cream = material("Cream marker", (0.98, 0.83, 0.46), (14, 14, 14), 0.002)
    navy = material("Navy marker", (0.028, 0.13, 0.19), (14, 14, 14), 0.002)
    rubber = material("Coral eraser", (0.88, 0.22, 0.12), (9, 8, 8), 0.007)
    polymer = material("Navy caps", (0.035, 0.13, 0.24), (18, 18, 18), 0.008, 0.43)
    hub = material("Blue cap centre", (0.12, 0.31, 0.47), (18, 18, 18), 0.006, 0.40)
    wood = material("Light birch board", (0.74, 0.59, 0.36), (1.4, 17, 30), 0.028)
    gold = material("Pencil lacquer", (0.91, 0.55, 0.014), (12, 10, 9), 0.003)
    tape = material("Paper masking tape", (0.96, 0.81, 0.40), (15, 15, 18), 0.005)
    cloth = material("Blue towel", (0.04, 0.26, 0.55), (11, 19, 21), 0.035)
    table = material("Blue-grey flooring", (0.49, 0.57, 0.62), (8, 11, 8), 0.014)
    length, width, height = d["cart"]
    wall, base = d["wall"], d["cart_bottom"]
    floor = box("Cardboard floor", (0, 0, base + wall / 2), (length, width, wall), card, 0.025)
    roof = box("Cardboard roof", (0, 0, base + height - wall / 2), (length, width, wall), card, 0.025)
    box("Back wall", (0, (width - wall) / 2, base + height / 2), (length, wall, height - 2 * wall), card, 0.025)
    for side in (-1, 1):
        box(
            "End wall",
            (side * (length - wall) / 2, -wall / 2, base + height / 2),
            (wall, width - wall, height - 2 * wall),
            card,
            0.025,
        )
    _paint_van(d, cream, navy)
    wheels = []
    radius, depth = d["wheel_radius"], d["wheel_depth"]
    for side in (-1, 1):
        for x in (-d["wheelbase"] / 2, d["wheelbase"] / 2):
            bpy.ops.mesh.primitive_cylinder_add(
                vertices=96,
                radius=radius,
                depth=depth,
                rotation=(pi / 2, 0, 0),
                location=(x, side * (width + depth) / 2, radius),
            )
            wheel = bpy.context.object
            wheel.name = "Upright cap wheel"
            wheel.data.materials.append(polymer)
            bevel = wheel.modifiers.new("Rounded cap rim", "BEVEL")
            bevel.width = 0.075
            bevel.segments = 4
            wheels.append(wheel)
            bpy.ops.mesh.primitive_cylinder_add(
                vertices=64,
                radius=radius * 0.70,
                depth=0.08,
                rotation=(pi / 2, 0, 0),
                location=(x, side * (width / 2 + depth), radius),
            )
            cap_centre = bpy.context.object
            cap_centre.name = "Moulded cap face"
            cap_centre.data.materials.append(hub)
    board = box("Board", (0, 0, -d["board"][2] / 2), d["board"], wood, 0)
    load = box("Eraser cargo", (0, 0, base + height + d["load"][2] / 2), d["load"], rubber, 0.10)
    pencil_length, pencil_radius = d["pencil"]
    pencil_y = -width / 2 - depth - pencil_radius
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=96,
        radius=pencil_radius,
        depth=pencil_length,
        rotation=(0, pi / 2, 0),
        location=(0, pencil_y, pencil_radius),
    )
    stop = bpy.context.object
    stop.name = "Pencil stop"
    stop.data.materials.append(gold)
    _check_fit(d, floor, roof, wheels, load, board, stop)
    for x in (-7.1, 7.1):
        box("Pencil tape foot", (x, pencil_y, 0.021), (1.05, 2.4, 0.04), tape, 0.015)
        box("Pencil tape on barrel", (x, pencil_y, 2 * pencil_radius + 0.02), (1.05, 0.48, 0.04), tape, 0.018)
    _pose_ramp(d, wood)
    tw, td, th = d["towel"]
    low_y = -d["board"][1] / 2 - td / 2 - 0.20
    for layer in range(3):
        box(
            "Folded towel",
            (0, low_y, -d["board"][2] + th * (layer + 0.5)),
            (tw - 0.32 * layer, td - 0.18 * layer, th),
            cloth,
            0.15,
        )
    for y in range(-48, 49, 16):
        box("Vinyl floor plank", (0, y, -d["board"][2] - 0.7), (150, 15.96, 1.4), table, 0.025)
    for at, power, size in [((-16, -18, 27), 7600, 18), ((13, 16, 20), 4600, 19)]:
        light(at, (0, 0, 2), power, size)
