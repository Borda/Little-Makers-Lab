"""Build the stationary trolley and check both cargo positions.

Purpose: Give the lab a measured model of a cardboard delivery van with a loading door and fixed cap wheels.
Scope: Read centimetres from out/geometry.json. Check the complete flat setup before any tilt, including
    the cap-to-card tape interfaces, the loading aperture and both marked eraser positions. The opening
    depicts the same low load placement as the first trial.
Usage: Run make model hillside-cart or make render hillside-cart from the repository root.
Outputs: Build the van, position marks, eraser, board, pencil, tape hinges and towel, and report their measured fit.
Failure: Raise ValueError if the tape, caps, pencil or eraser do not fit their mating parts.
Used by: tools/studio.py during local model generation and illustrated publication builds.
"""

from math import hypot, isclose, pi

import bpy
from geometry import box_bounds, cardboard_ring, flat_disc, mesh_bounds
from studio import box, dimensions, light, material


def _check_fit(d, floor, roof, wheels, load, board, stop):
    """Measure both support surfaces, all wheels and the pencil on the board."""
    bpy.context.view_layer.update()
    board_x, board_y, (_, deck) = box_bounds(board)
    if not isclose(board_y[1] - board_y[0], d["board"][1], abs_tol=0.0001):
        raise ValueError("Board width differs from the stated size")
    for wheel in wheels:
        x, y, (bottom, _) = mesh_bounds(wheel)
        if not (board_x[0] <= x[0] < x[1] <= board_x[1] and board_y[0] <= y[0] < y[1] <= board_y[1]):
            raise ValueError("Both pairs of tires must fit within the board")
        if not isclose(bottom, deck, abs_tol=0.0001):
            raise ValueError("All four caps must touch the same board")
    stop_x, stop_y, (stop_bottom, _) = box_bounds(stop)
    for wheel in wheels[:2]:
        x, y, _ = box_bounds(wheel)
        if not (stop_x[0] < x[0] < x[1] < stop_x[1] and isclose(stop_y[1], y[0], abs_tol=0.0001)):
            raise ValueError("The stop must flank both downhill wheels")
    if not isclose(stop_bottom, deck, abs_tol=0.0001):
        raise ValueError("The pencil must sit on the board")
    mark_length, mark_width = d["load_mark"]
    if not (d["load"][0] < mark_length < d["cart"][0] and d["load"][1] < mark_width < d["cart"][1]):
        raise ValueError("Both load marks must surround the eraser and fit on the van")
    for name, support in (("Floor", floor), ("Roof", roof)):
        (west, east), (near, far), (_, top) = box_bounds(support)
        load.location.z = top + d["load"][2] / 2
        bpy.context.view_layer.update()
        (x0, x1), (y0, y1), (bottom, highest) = box_bounds(load)
        if not (
            west < -mark_length / 2 < x0 < x1 < mark_length / 2 < east
            and near < -mark_width / 2 < y0 < y1 < mark_width / 2 < far
            and isclose(x0, -x1, abs_tol=0.0001)
            and isclose(y0, -y1, abs_tol=0.0001)
            and isclose(bottom, top, abs_tol=0.0001)
        ):
            raise ValueError("Keep the eraser centred on the chosen surface")
        if name == "Floor":
            opening_width = d["cart"][0] - 2 * d["door_post"]
            opening_height = d["cart"][2] - 2 * d["door_rim"]
            if x1 - x0 >= opening_width or highest - bottom >= opening_height:
                raise ValueError("The eraser must fit through the door before it is lowered to the floor mark")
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


def _check_wheel_bond(side, wall, patch, face, radius):
    """Confirm that both sides of the full tape square actually meet solid, flat surfaces."""
    bpy.context.view_layer.update()
    (x0, x1), patch_y, (z0, z1) = box_bounds(patch)
    (left, right), wall_y, (bottom, top) = box_bounds(wall)
    (face_left, face_right), face_y, (face_bottom, face_top) = box_bounds(face)
    outer = int(side > 0)
    if not (
        left < x0 < x1 < right
        and bottom < z0 < z1 < top
        and isclose(wall_y[outer], patch_y[1 - outer], abs_tol=0.0001)
        and isclose(patch_y[outer], face_y[1 - outer], abs_tol=0.0001)
    ):
        raise ValueError("The entire tape square must be sandwiched between the solid side and cap")
    face_x = (face_left + face_right) / 2
    face_z = (face_bottom + face_top) / 2
    if max(hypot(x - face_x, z - face_z) for x in (x0, x1) for z in (z0, z1)) >= radius:
        raise ValueError("The tape must fit fully within the flat, closed face")


def assemble() -> None:
    """Set up the completed trolley with the eraser visible through the loading door."""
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
    back = box("Back wall", (0, (width - wall) / 2, base + height / 2), (length, wall, height - 2 * wall), card, 0)
    for side in (-1, 1):
        box(
            "End wall",
            (side * (length - wall) / 2, 0, base + height / 2),
            (wall, width - 2 * wall, height - 2 * wall),
            card,
            0.025,
        )
    _paint_van(d, cream, navy)
    post, rim = d["door_post"], d["door_rim"]
    door_y = -(width - wall) / 2
    posts = [
        box(
            "Solid door post",
            (end * (length - post) / 2, door_y, base + height / 2),
            (post, wall, height - 2 * wall),
            card,
            0,
        )
        for end in (-1, 1)
    ]
    for z in (base + (rim + wall) / 2, base + height - (rim + wall) / 2):
        box("Door rim", (0, door_y, z), (length - 2 * post, wall, rim - wall), card, 0)
    wheels = []
    radius, depth = d["wheel_radius"], d["wheel_depth"]
    tape_size, tape_depth = d["wheel_tape"]
    shell = 0.10
    for side in (-1, 1):
        for index, x in enumerate((-d["wheelbase"] / 2, d["wheelbase"] / 2)):
            patch = box(
                "Double-sided wheel tape",
                (x, side * (width / 2 + tape_depth / 2), radius),
                (tape_size, tape_depth, tape_size),
                tape,
                0,
            )
            cap_y = side * (width / 2 + tape_depth)
            face = flat_disc("Closed cap face against tape", (x, cap_y + side * shell / 2, radius), radius, shell, hub)
            face.rotation_euler.x = -side * pi / 2
            wheel = cardboard_ring("Outward-facing open cap rim", (0, 0, 0), radius, shell, depth - shell, polymer)
            wheel.rotation_euler.x = -side * pi / 2
            wheel.location = (x, cap_y + side * shell, radius)
            wheels.append(wheel)
            _check_wheel_bond(side, posts[index] if side < 0 else back, patch, face, radius)
    print(f"Four flat cap faces contact {tape_size:g} × {tape_size:g} cm tape squares on solid cardboard")
    print(f"Clear loading opening: {length - 2 * post:g} × {height - 2 * rim:g} cm")
    pencil_length, pencil_radius = d["pencil"]
    pencil_y = -width / 2 - tape_depth - depth - pencil_radius
    lower_edge = pencil_y - d["pencil_to_edge"]
    board = box("Board", (0, lower_edge + d["board"][1] / 2, -d["board"][2] / 2), d["board"], wood, 0)
    load = box("Eraser cargo", (0, 0, base + height + d["load"][2] / 2), d["load"], rubber, 0.10)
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
    print(f"Pencil axis {pencil_y - box_bounds(board)[1][0]:.2f} cm from the taped lower edge")
    load.location.z = base + wall + d["load"][2] / 2
    for x in (-7.1, 7.1):
        box("Pencil tape foot", (x, pencil_y, 0.021), (1.05, 2.4, 0.04), tape, 0.015)
        box("Pencil tape on barrel", (x, pencil_y, 2 * pencil_radius + 0.02), (1.05, 0.48, 0.04), tape, 0.018)
    hinge_width, hinge_reach, hinge_depth = d["hinge_tape"]
    ground = -d["board"][2]
    for side in (-1, 1):
        x = side * (d["board"][0] - hinge_width) / 2
        on_board = (x, lower_edge + hinge_reach / 2, hinge_depth / 2)
        on_edge = (x, lower_edge - hinge_depth / 2, (ground + hinge_depth) / 2)
        on_floor = (x, lower_edge - hinge_reach / 2, ground + hinge_depth / 2)
        box("Hinge tape on board", on_board, (hinge_width, hinge_reach, hinge_depth), tape, 0)
        box("Hinge tape over edge", on_edge, (hinge_width, hinge_depth, hinge_depth - ground), tape, 0)
        box("Hinge tape on floor", on_floor, (hinge_width, hinge_reach, hinge_depth), tape, 0)
    tw, td, th = d["towel"]
    if tw / 2 >= d["board"][0] / 2 - hinge_width:
        raise ValueError("The towel must lie between the two tape hinges")
    low_y = lower_edge - td / 2 - 0.20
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
