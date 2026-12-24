"""Model the low ramp, the toy truck and the box that it pushes.

Purpose: Check that the empty and the loaded truck start alike and meet the box on the flat floor.
Scope: A board rests on two books. A truck with an open bed stands at its upper end, a shoe box waits behind a tape
    line and two bags of rice lie beside the ramp. The scene uses centimetres. Pushing distances are not simulated.
Usage: Run make model heavy-truck-bump or make render heavy-truck-bump from the repository root.
Outputs: Populate the shared studio with the setup before the first run and print the measured clearances.
Failure: A loose contact, a truck wider than the board, cargo that does not fit the bed or a box that the truck
    meets while still on the ramp stops model generation.
Used by: The local studio workflow for the heavy-truck-bump lab's illustrated opening.
"""

from math import asin, atan2, cos, hypot, isclose, pi, sin

import bpy
from mathutils import Matrix, Vector
from playroom import floorboards
from studio import box, dimensions, light, material


def _slope(d: dict) -> float:
    """Return the angle of a board whose lower edge is on the floor and whose underside rests on the books."""
    length = d["board"][0]
    along = length - d["board_on_books"]
    return asin(d["books"][2] / along)


def _check(d: dict, angle: float) -> float:
    """Compare the sizes that decide whether the test is fair and return the floor run before the bump."""
    board_width = d["board"][1]
    radius, tyre = d["wheel"]
    if d["truck_width"] + tyre >= board_width - 6:
        raise ValueError("The truck needs a clear margin between the two foot tapes")
    if d["rear_axle_from_top"] + d["axle_spacing"] + radius >= d["board"][0]:
        raise ValueError("Both axles must start on the board")
    # The belly must clear the bend at the ramp foot, including the 9 cm ramp of the last challenge.
    steepest = asin(9 / (d["board"][0] - d["board_on_books"]))
    if d["chassis_bottom"] <= d["axle_spacing"] / 2 * sin(steepest / 2) + d["board"][2]:
        raise ValueError("The chassis would scrape at the ramp foot")
    bag, inside = d["bag"], d["bed_inside"]
    if any(not 0 < room - size <= 1.2 for room, size in zip(inside, bag)):
        raise ValueError("The bags must fit the bed closely so that they do not slide at the bump")
    if 2 * bag[2] - d["bed_height"] > bag[2] / 2:
        raise ValueError("The upper bag must sit at least half its height inside the bed")
    if d["box"][2] <= d["bed_floor"] or d["box"][1] <= d["truck_width"]:
        raise ValueError("The box must be taller than the bumper and wider than the truck")
    front = d["truck_length"] - d["rear_overhang"]
    gap = d["tape_from_foot"] - front - radius * sin(angle)
    if gap <= 2:
        raise ValueError("All wheels must reach the floor before the truck meets the box")
    return gap


def _wheel(x: float, y: float, d: dict, rubber: bpy.types.Material, rim: bpy.types.Material) -> bpy.types.Object:
    """Stand a tyre with a hub on the local rolling surface."""
    radius, width = d["wheel"]
    turn = (pi / 2, 0, 0)
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=radius, depth=width, location=(x, y, radius), rotation=turn)
    tyre = bpy.context.object
    tyre.name = "Toy tyre"
    tyre.data.materials.append(rubber)
    side = 1 if y > 0 else -1
    hub_y = y + side * width / 2
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=48, radius=0.5 * radius, depth=0.16, location=(x, hub_y, radius), rotation=turn
    )
    bpy.context.object.name = "Moulded wheel hub"
    bpy.context.object.data.materials.append(rim)
    return tyre


def _truck(d: dict) -> list:
    """Build the truck around its rear axle and return its tyres."""
    red = material("Red toy plastic", (0.78, 0.075, 0.045), (14, 14, 14), 0.003)
    yellow = material("Yellow toy plastic", (0.94, 0.58, 0.06), (14, 14, 14), 0.003)
    dark = material("Dark grey plastic", (0.07, 0.10, 0.14), (14, 14, 14), 0.003)
    glass = material("Dark teal glazing", (0.018, 0.20, 0.26), (10, 10, 10), 0.002, 0.35)
    rubber = material("Black rubber", (0.03, 0.04, 0.055), (30, 30, 30), 0.005)
    rim = material("Silver moulded hub", (0.60, 0.65, 0.69), (16, 16, 16), 0.003)
    width, floor, high = d["truck_width"], d["bed_floor"], d["bed_height"]
    low, back = d["chassis_bottom"], -d["rear_overhang"]
    front = back + d["truck_length"]
    box(
        "Truck chassis", ((back + front) / 2, 0, (low + floor) / 2), (front - back, width - 3.8, floor - low), dark, 0.2
    )
    inside, deep = d["bed_inside"]
    wall = (width - deep) / 2
    bed = inside + 2 * wall
    middle = back + bed / 2
    box("Truck bed floor", (middle, 0, floor + 0.2), (bed, width, 0.4), yellow, 0.12)
    for side in (-1, 1):
        box("Truck bed side", (middle, side * (width - wall) / 2, floor + high / 2), (bed, wall, high), yellow, 0.14)
        end = middle + side * (bed - wall) / 2
        box("Truck bed end", (end, 0, floor + high / 2), (wall, width, high), yellow, 0.14)
    cab_low = back + bed + 0.5
    cab, centre = front - cab_low, (front + cab_low) / 2
    box("Truck cab", (centre, 0, floor + 3.9), (cab, width, 7.8), red, 0.7)
    box("Cab side glazing", (centre, 0, floor + 5.3), (cab - 2.4, width + 0.12, 2.9), glass, 0.25)
    box("Windscreen", (front, 0, floor + 5.3), (0.12, width - 1.8, 2.9), glass, 0.05)
    for side in (-1, 1):
        box("Headlamp", (front, side * 3.4, floor + 1.7), (0.3, 1.5, 1.1), rim, 0.12)
    # The wheels sit partly under the body, level with its sides.
    track = (width - d["wheel"][1]) / 2 + 0.3
    return [_wheel(x, side * track, d, rubber, rim) for x in (0, d["axle_spacing"]) for side in (-1, 1)]


def _shoe_box(d: dict) -> None:
    """Stand the open box with its near face at the far edge of the tape."""
    card = material("Brown cardboard", (0.60, 0.38, 0.20), (3, 14, 14), 0.01)
    length, width, high = d["box"]
    x, wall = d["tape_from_foot"], 0.3
    box("Box base", (x + length / 2, 0, wall / 2), (length, width, wall), card, 0.03)
    for side in (-1, 1):
        box(
            "Box long wall", (x + length / 2 + side * (length - wall) / 2, 0, high / 2), (wall, width, high), card, 0.05
        )
        box("Box short wall", (x + length / 2, side * (width - wall) / 2, high / 2), (length, wall, high), card, 0.05)


def _bags(d: dict) -> None:
    """Lay the two closed bags of rice on the floor in front of the ramp."""
    rice = material("White rice in a bag", (0.88, 0.84, 0.70), (9, 9, 9), 0.05)
    zipper = material("Blue plastic zip", (0.05, 0.30, 0.66), (20, 20, 20), 0.002)
    length, width, high = d["bag"]
    for x, y in ((-20, -19), (-3, -22)):
        box("Bag of rice", (x, y, high / 2), (length, width, high), rice, 0.9)
        box("Bag zip", (x - length / 2 - 0.4, y, 0.25), (1.6, width, 0.3), zipper, 0.1)


def assemble() -> None:
    """Seat the board, the truck and the box, then measure their contacts."""
    d = dimensions()
    angle = _slope(d)
    gap = _check(d, angle)
    floorboards()
    birch = material("Birch board", (0.80, 0.60, 0.36), (1.3, 24, 20), 0.012)
    tape = material("Yellow masking tape", (0.93, 0.56, 0.08), (20, 20, 20), 0.004)
    length, width, thick = d["board"]
    frame = Matrix.Rotation(angle, 4, "Y")
    before = set(bpy.context.scene.objects)
    # Local x runs down the board and local z leaves its underside. The lower edge is the origin.
    board = box("Ramp board", (-length / 2, 0, thick / 2), d["board"], birch, 0)
    box("Head tape on board", (-length + 1, 0, thick + 0.015), (2.4, 4, 0.03), tape, 0.01)
    for side in (-1, 1):
        box("Foot tape on board", (-0.8, side * (width / 2 - 1.8), thick + 0.015), (1.6, 3, 0.03), tape, 0.01)
    fixed = set(bpy.context.scene.objects) - before
    tyres = _truck(d)
    rear = d["rear_axle_from_top"] - length
    for obj in set(bpy.context.scene.objects) - before - fixed:
        obj.matrix_world = Matrix.Translation(Vector((rear, 0, thick))) @ obj.matrix_world
    bpy.context.view_layer.update()
    contact = min((tyre.matrix_world @ v.co).z for tyre in tyres for v in tyre.data.vertices)
    if not isclose(contact, thick, abs_tol=0.0001):
        raise ValueError("The wheels must sit on the board")
    for obj in set(bpy.context.scene.objects) - before:
        obj.matrix_world = frame @ obj.matrix_world
    bpy.context.view_layer.update()
    lower = [board.matrix_world @ v.co for v in board.data.vertices if v.co.z < 0]
    if not isclose(min(p.z for p in lower), 0, abs_tol=0.0001):
        raise ValueError("The lower edge of the board must touch the floor")
    top = max(lower, key=lambda p: p.z)
    if not isclose(atan2(top.z, hypot(top.x, 0)), angle, abs_tol=0.0001):
        raise ValueError("The board does not follow the planned slope")

    long, deep, high = d["books"]
    inner = -(length - d["board_on_books"]) * cos(angle)
    if not isclose(-inner * sin(angle) / cos(angle), high, abs_tol=0.0001):
        raise ValueError("The board must rest on the edge of the upper book")
    for level, (name, colour) in enumerate((("Blue", (0.04, 0.25, 0.52)), ("Teal", (0.03, 0.40, 0.37)))):
        cover = material(f"{name} book cover", colour, (15, 15, 18), 0.012)
        pages = material("Cream paper pages", (0.90, 0.85, 0.72), (2, 2, 60), 0.02)
        low, tall = level * high / 2, high / 2
        box(
            "Book pages",
            (inner - long / 2 - 0.15, 0, low + tall / 2),
            (long - 0.6, deep - 0.6, tall - 0.5),
            pages,
            0.02,
        )
        for z in (low + 0.125, low + tall - 0.125):
            box("Book cover", (inner - long / 2, 0, z), (long, deep, 0.25), cover, 0.05)
        box("Book spine", (inner - 0.125, 0, low + tall / 2), (0.25, deep, tall), cover, 0.05)

    for side in (-1, 1):
        box("Foot tape on floor", (0.9, side * (width / 2 - 1.8), 0.02), (1.7, 3, 0.03), tape, 0.01)
    start = d["tape_from_foot"]
    box("Start tape", (start - 1, 0, 0.02), (2, 33, 0.03), tape, 0.01)
    _shoe_box(d)
    _bags(d)
    print(f"Books {high:g} cm, slope {angle * 180 / pi:.1f} degrees, {gap:.1f} cm of flat run left before the bump")
    light((-45, -60, 80), (0, 0, 2), 42000, 50)
    light((50, 35, 70), (0, 0, 2), 22000, 45)
