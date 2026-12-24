"""Build the coin-powered loading ramp and check all three ramp lengths.

Purpose: Show a toy car on a ramp, with a string over the books to a cup of coins beside the table.
Scope: Use centimetres from out/geometry.json. Each ramp rises to the same stack of books at the table edge.
    The model tests contact, clearances and string length. It does not predict how many coins move the car.
Usage: Run make model loading-ramp or make render loading-ramp at the repository root.
Outputs: Add the longest ramp, tabletop and lighting to the studio scene and print measured geometry.
Failure: Raise ValueError on inconsistent dimensions or measured contact errors before the studio saves the scene.
Used by: The shared Blender studio through the model entry in this lab's metadata.
"""

from math import asin, cos, isclose, pi

import bpy
from geometry import mesh_bounds, smooth_cylinder
from mathutils import Matrix, Vector
from studio import box, dimensions, light, material

KNOTS = 4  # String used up by the tape at the car and the knots at the cup.
START = 1  # Gap between the foot of the ramp and the back of the car.
SLAB = 3  # Thickness of the table top.
CORD = 0.1


def _check(label, measured, expected):
    """Allow for Blender's single precision in centimetres."""
    if not isclose(measured, expected, abs_tol=0.0001):
        raise ValueError(f"{label}: measured {measured:g} cm, expected {expected:g} cm")


def _cord(name, points, finish):
    """Run a round string through straight segments."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = CORD
    curve.bevel_resolution = 4
    path = curve.splines.new("POLY")
    path.points.add(len(points) - 1)
    for point, position in zip(path.points, points, strict=True):
        point.co = (*position, 1)
    curve.materials.append(finish)
    cord = bpy.data.objects.new(name, curve)
    bpy.context.collection.objects.link(cord)
    return cord


def _books(size):
    """Stack two books with their near bottom edge at the origin."""
    depth, breadth, rise = size
    pages = material("Paper edges", (0.95, 0.84, 0.62), (0.3, 0.3, 26), 0.03)
    parts = []
    for i, colour in enumerate([(0.008, 0.32, 0.28), (0.027, 0.12, 0.32)]):
        cloth = material("Cloth binding", colour, (15, 15, 15), 0.02)
        z = (i + 0.5) * rise / 2
        parts.append(box("Pages", (depth / 2, 0, z), (depth - 0.4, breadth - 0.4, rise / 2 - 0.36), pages, 0.04))
        for sign in (-1, 1):
            parts.append(box("Cover", (depth / 2, 0, z + sign * (rise / 4 - 0.09)), (depth, breadth, 0.18), cloth, 0))
    return parts


def _car(size, wheel, deck):
    """Assemble a small car standing on the ramp surface."""
    length, width, height = size
    red = material("Vermilion car", (0.87, 0.068, 0.019), (14, 14, 14), 0.004, 0.3)
    glass = material("Pale windows", (0.55, 0.78, 0.86), (14, 14, 14), 0.002, 0.2)
    tyre = material("Dark tyres", (0.02, 0.025, 0.03), (12, 12, 12), 0.004)
    hub = material("Light hubs", (0.85, 0.87, 0.88), (12, 12, 12), 0.002)
    middle = START + length / 2
    parts = [
        box("Body", (middle, 0, deck + 1.1), (length, width, 1.1), red, 0.28),
        box("Cabin", (middle - 0.4, 0, deck + 1.95), (length * 0.52, width - 0.5, height - 1.5), glass, 0.25),
        box("Roof", (middle - 0.4, 0, deck + height), (length * 0.46, width - 0.6, 0.18), red, 0.08),
    ]
    wheels = []
    for x in (START + 1.4, START + length - 1.4):
        for side in (-1, 1):
            y = side * (width / 2 + 0.05)
            for name, radius, depth, finish in (("Wheel", wheel / 2, 0.55, tyre), ("Hub", wheel / 4, 0.62, hub)):
                part = smooth_cylinder(name, (x, y, deck + wheel / 2), radius, depth, finish, sides=48)
                part.rotation_euler.x = pi / 2
                (wheels if name == "Wheel" else parts).append(part)
    return parts, wheels


def _cup(size, white, blue):
    """Make an open tapered cup with the middle of its rim at the origin."""
    top, base, height = size
    bpy.ops.mesh.primitive_cone_add(
        vertices=64,
        radius1=base / 2,
        radius2=top / 2,
        depth=height,
        end_fill_type="NOTHING",
        location=(0, 0, -height / 2),
    )
    wall = bpy.context.object
    wall.name = "Cup wall"
    wall.data.materials.append(white)
    wall.modifiers.new("Paper", "SOLIDIFY").thickness = 0.06
    floor = smooth_cylinder("Cup base", (0, 0, 0.05 - height), base / 2, 0.1, white, sides=64)
    bpy.ops.mesh.primitive_cone_add(
        vertices=64, radius1=2.27, radius2=2.48, depth=1.6, end_fill_type="NOTHING", location=(0, 0, -2.2)
    )
    band = bpy.context.object
    band.name = "Cup band"
    band.data.materials.append(blue)
    return [wall, floor, band]


def _pose(d, span, moving, books, cup):
    """Lean one ramp on the books and measure every contact."""
    rise = d["books"][2]
    slope = Matrix.Rotation(-asin(rise / span), 4, "Y")
    run = span * cos(asin(rise / span))
    edge = run + d["books"][0]
    for obj, pose in moving:
        obj.matrix_world = slope @ pose
    for obj, pose in books:
        obj.matrix_world = Matrix.Translation((run, 0, 0)) @ pose
    front = START + d["car"][0]
    drop = d["string"] - KNOTS - (span - front) - d["books"][0]
    rim = rise - drop
    for obj, pose in cup:
        obj.matrix_world = Matrix.Translation((edge + CORD, 0, rim)) @ pose
    bpy.context.view_layer.update()

    contact = slope @ Vector((span, 0, 0))
    near = min(mesh_bounds(obj)[0][0] for obj, _ in books)
    top = max(mesh_bounds(obj)[2][1] for obj, _ in books)
    _check("Fold at the near book edge", contact.x, near)
    _check("Fold on the top book", contact.z, top)
    if rim > -SLAB - 1:
        raise ValueError(f"The cup rubs the table on the {span} cm ramp")
    landing = rim - (span - front) - d["cup"][2]
    if landing < -d["table"]:
        raise ValueError(f"The cup reaches the floor before the car reaches the top of the {span} cm ramp")
    print(f"Ramp: {span} cm, rise {top:.2f} cm, rim {-rim:.2f} cm below the table, lowest cup base {-landing:.2f} cm")
    return slope, edge, rim


def assemble() -> None:
    """Check three ramps and leave the longest one in the scene."""
    d = dimensions()
    thick, flap, width = d["thick"], d["flap"], d["width"]
    wood = material("Pale blue table", (0.47, 0.69, 0.86), (4, 17, 15), 0.012)
    card = material("Kraft board", (0.65, 0.37, 0.15), (3, 17, 13), 0.025)
    twine = material("Red string", (0.62, 0.03, 0.03), (22, 22, 22), 0.004)
    gold = material("Brass coins", (0.85, 0.55, 0.12), (12, 12, 12), 0.004, 0.3)
    white = material("White paper cup", (0.93, 0.93, 0.9), (10, 10, 10), 0.003)
    blue = material("Blue band", (0.05, 0.42, 0.75), (10, 10, 10), 0.003)
    yellow = material("Yellow tape", (1, 0.71, 0.01), (13, 13, 13), 0.004)

    books = _books(d["books"])
    body, wheels = _car(d["car"], d["wheel"], thick)
    cup = _cup(d["cup"], white, blue)
    bpy.context.view_layer.update()
    for wheel in wheels:
        _check("Wheel on the ramp", mesh_bounds(wheel)[2][0], thick)
    parts = [[(obj, obj.matrix_world.copy()) for obj in group] for group in (body + wheels, books, cup)]
    for span in d["spans"]:
        slope, edge, rim = _pose(d, span, *parts)

    run = edge - d["books"][0]
    rise = d["books"][2]
    ramp = box("Ramp", (span / 2, 0, thick / 2), (span, width, thick), card, 0)
    bpy.context.view_layer.update()
    ramp.matrix_world = slope @ ramp.matrix_world
    box("Fold", (run + flap / 2, 0, rise + thick / 2), (flap, width, thick), card, 0)
    for side in (-1, 1):
        box("Tape", (run + flap, side * 3.2, rise + thick + 0.02), (2.4, 1.8, 0.04), yellow, 0)
    hitch = slope @ Vector((START + d["car"][0], 0, thick + 1))
    top = rise + thick + CORD
    path = [hitch, (run, 0, top), (edge, 0, rise + CORD), (edge + CORD, 0, rise), (edge + CORD, 0, rim + 2)]
    _cord("Pull string", path, twine)
    for side in (-1, 1):
        _cord("Cup string", [(edge + CORD, 0, rim + 2), (edge + CORD, side * d["cup"][0] / 2, rim - 0.4)], twine)
    for i, (x, y) in enumerate([(9, -11), (12.4, -12.2), (15.2, -10.6), (12.1, -9.4)]):
        smooth_cylinder(f"Coin {i + 1}", (x, y, 0.09), d["coin"] / 2, 0.18, gold, sides=64)
    box("Table", ((edge - 90) / 2, 0, -SLAB / 2), (edge + 90, 120, SLAB), wood, 0)
    for pos, power, radius in [((-8, -24, 38), 15000, 25), ((56, 22, 32), 10500, 30)]:
        light(pos, (25, 0, 2), power, radius)
