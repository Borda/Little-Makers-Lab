"""Model the sorting slope with its books, box, ball and cardboard tube.

Purpose: Check the slope, the catching box and the standing tube, and show the setup before the first test.
Scope: Rigid parts in centimetres. The board rests on the lower edge of the book stack and on the floor. The ball and
    the tube wait on the floor. Friction and rolling are not simulated.
Usage: Run make model rolling-sorter or make render rolling-sorter from the repository root.
Outputs: Populate the shared studio with the slope, the box, the ball and the tube on a wooden floor.
Failure: A slope that tips the standing tube, a board off its supports or a box too small to catch stops generation.
Used by: The local studio workflow for the rolling-sorter lab's illustrated opening.
"""

from math import asin, atan2, cos, degrees, isclose, pi, sin

import bpy
from mathutils import Matrix, Vector
from playroom import floorboards
from studio import box, dimensions, light, material


def _tube(diameter: float, height: float, finish: bpy.types.Material) -> bpy.types.Object:
    """Stand an open cardboard tube on the origin."""
    n, outer, inner = 96, diameter / 2, diameter / 2 - 0.12
    rings = [(outer, 0.0), (outer, height), (inner, height), (inner, 0.0)]
    points = [(r * cos(2 * pi * j / n), r * sin(2 * pi * j / n), z) for r, z in rings for j in range(n)]
    faces = [
        (k * n + j, k * n + (j + 1) % n, (k + 1) % 4 * n + (j + 1) % n, (k + 1) % 4 * n + j)
        for k in range(4)
        for j in range(n)
    ]
    mesh = bpy.data.meshes.new("Cardboard tube")
    mesh.from_pydata(points, [], faces)
    mesh.update()
    mesh.materials.append(finish)
    tube = bpy.data.objects.new("Cardboard tube", mesh)
    bpy.context.collection.objects.link(tube)
    return tube


def _check(d: dict, angle: float) -> None:
    """Compare the slope, the things and the box before anything is drawn."""
    tipping = atan2(d["tube_diameter"], d["tube_height"])
    if angle > tipping / 2:
        raise ValueError("The standing tube needs a slope below half of its tipping angle")
    if angle < asin(0.1):
        raise ValueError("The slope is too gentle to start a light tube reliably")
    if d["box_width"] - 2 * d["box_wall"] <= d["board_width"]:
        raise ValueError("The box opening must span the whole board")
    if d["box_height"] - 2 * d["box_wall"] < 1.5 * d["ball"] or d["box_depth"] <= d["ball"]:
        raise ValueError("The ball must fit into the box")
    if max(d["ball"], d["tube_height"]) > d["board_width"] / 2:
        raise ValueError("The things need free board on both sides")
    if min(d["ball"], d["tube_height"]) < 6 or d["tube_diameter"] < 4.4:
        raise ValueError("Every thing must be too large for a mouth")


def assemble() -> None:
    """Rest the board on the books, close the slope with the box and lay out the two things."""
    d = dimensions()
    length, width, thick = d["board_length"], d["board_width"], d["board_thickness"]
    angle = asin(d["stack_height"] / (length - d["overlap"]))
    _check(d, angle)

    wood = material("Pale birch board", (0.80, 0.58, 0.33), (0.3, 8, 8), 0.006)
    kraft = material("Kraft cardboard", (0.62, 0.38, 0.18), (12, 12, 12), 0.01)
    core = material("Grey cardboard tube", (0.50, 0.40, 0.30), (12, 12, 12), 0.008)
    red = material("Red rubber ball", (0.75, 0.07, 0.04), (6, 6, 6), 0.004, 0.45)
    pages = material("Cream paper pages", (0.90, 0.85, 0.72), (3, 3, 30), 0.01)

    # The lower upper-side edge of the stack carries the board at x = 0.
    colours = [(0.10, 0.36, 0.72), (0.03, 0.45, 0.40), (0.78, 0.16, 0.10), (0.90, 0.58, 0.08)]
    part = d["stack_height"] / d["books"]
    for i, colour in enumerate(colours[: d["books"]]):
        cover = material(f"Book cover paper {i}", colour, (8, 8, 8), 0.004)
        x = -d["book_width"] / 2
        for z in (i * part + 0.1, (i + 1) * part - 0.1):
            box("Book cover", (x, 0, z), (d["book_width"], d["book_length"], 0.2), cover, 0.05)
        box(
            "Pages",
            (x + 0.2, 0, (i + 0.5) * part),
            (d["book_width"] - 0.8, d["book_length"] - 0.6, part - 0.4),
            pages,
            0,
        )
        box("Spine", (-d["book_width"] + 0.1, 0, (i + 0.5) * part), (0.2, d["book_length"], part), cover, 0.05)

    board = box("Board", (length / 2 - d["overlap"], 0, thick / 2), (length, width, thick), wood, 0.12)
    board.data.transform(Matrix.Translation(board.location))
    board.matrix_world = Matrix.Translation((0, 0, d["stack_height"])) @ Matrix.Rotation(angle, 4, "Y")
    bpy.context.view_layer.update()
    corners = [board.matrix_world @ v.co for v in board.data.vertices]
    if not isclose(min(p.z for p in corners), 0, abs_tol=0.01):
        raise ValueError("The lower end of the board must touch the floor")
    foot = max(p.x for p in corners)

    # The box lies on its side with the opening towards the board.
    wall, deep, high, broad = d["box_wall"], d["box_depth"], d["box_height"], d["box_width"]
    middle = foot + 0.1 + deep / 2
    for z in (wall / 2, high - wall / 2):
        box("Box side", (middle, 0, z), (deep, broad, wall), kraft, 0.05)
    for side in (-1, 1):
        box("Box side", (middle, side * (broad - wall) / 2, high / 2), (deep, wall, high), kraft, 0.05)
    box("Box bottom", (middle + (deep - wall) / 2, 0, high / 2), (wall, broad, high), kraft, 0.05)

    front = -width / 2 - 11
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=d["ball"] / 2, location=(17, front, 6))
    ball = bpy.context.object
    ball.name = "Ball"
    ball.location.z = d["ball"] / 2
    ball.data.materials.append(red)
    for face in ball.data.polygons:
        face.use_smooth = True
    _tube(d["tube_diameter"], d["tube_height"], core).location = Vector((38, front, 0))

    # The shared floor is modelled in the same unit, so its boards suit the height of the things.
    floorboards(cool=True)
    light((-40, -70, 90), (25, 0, 5), 90000, 50)
    light((90, -50, 80), (25, 0, 5), 50000, 60)
    rise = d["stack_height"] / (length - d["overlap"])
    print(
        f"Slope {degrees(angle):.1f} degrees, tube tips at {degrees(atan2(d['tube_diameter'], d['tube_height'])):.1f}"
    )
    print(f"Rise {rise:.2f} of the free length, box opening {broad - 2 * wall:g} cm over a {width:g} cm board")
