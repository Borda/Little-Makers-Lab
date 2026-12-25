"""Build the wheel between its collars, the two notched boxes and the gauge on one base.

Purpose: Check the gap under the wheel for each axle hole and the clearances around it.
Scope: Model the assembled stand on its base, in centimetres. Heights start at the top of the base.
    Friction and bending are left out.
Usage: Run make model wheel-gauge-stand.
Outputs: Blender scene and the smallest and largest gap for holes A and B and the outermost choice for C.
Failure: Raise if the wheel or a collar meets the base, the gauge or a box, or if the skewer leaves a notch.
Used by: The lab's studio model and render commands.
"""

from math import cos, hypot, pi, sin, sqrt

import bpy
from geometry import check_length, mesh_bounds, mesh_object
from mathutils import Vector
from studio import box, dimensions, light, material


def _along(name: str, x: float, z: float, radius: float, length: float, finish: bpy.types.Material) -> bpy.types.Object:
    """Place a cylinder along the axle, which runs from left to right."""
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=96, radius=radius, depth=length, location=(x, 0, z), rotation=(0, pi / 2, 0)
    )
    part = bpy.context.object
    part.name = name
    part.data.materials.append(finish)
    return part


def _notched_wall(name: str, x: float, d: dict, finish: bpy.types.Material) -> bpy.types.Object:
    """Cut a V down from the top edge of the wall that faces the wheel."""
    _, width, height = d["box"]
    half, notch = width / 2, d["notch_half_width"]
    outline = [
        (-half, 0),
        (half, 0),
        (half, height),
        (notch, height),
        (0, d["notch_height"]),
        (-notch, height),
        (-half, height),
    ]
    count, wall = len(outline), d["box_wall"] / 2
    points = [(x + side, y, z) for side in (-wall, wall) for y, z in outline]
    # Split each face at the notch so that both halves stay convex.
    halves = [(4, 5, 6, 0), (4, 0, 1), (4, 1, 2, 3)]
    faces = [tuple(i + shift for i in part) for shift in (0, count) for part in halves]
    faces += [(i, (i + 1) % count, (i + 1) % count + count, i + count) for i in range(count)]
    return mesh_object(name, points, faces, finish)


def _carton(side: int, d: dict, card: bpy.types.Material, tape: bpy.types.Material) -> None:
    """Stand an open box outside its line and tape its foot to the base."""
    depth, width, height = d["box"]
    wall = d["box_wall"]
    near = side * d["box_gap"] / 2
    far, middle = near + side * depth, near + side * depth / 2
    _notched_wall("Notched wall", near + side * wall / 2, d, card)
    box("Outer wall", (far - side * wall / 2, 0, height / 2), (wall, width, height), card, 0.02)
    for y in (-1, 1):
        box("Side wall", (middle, y * (width - wall) / 2, height / 2), (depth, wall, height), card, 0.02)
        box("Tape on the box", (middle, y * (width / 2 + 0.01), 0.8), (2, 0.03, 1.6), tape, 0)
        box("Tape on the base", (middle, y * (width / 2 + 0.7), 0.02), (2, 1.4, 0.03), tape, 0)
    box("Box floor", (middle, 0, wall / 2), (depth, width, wall), card, 0.02)


def _gauge(d: dict, white: bpy.types.Material, amber: bpy.types.Material) -> bpy.types.Object:
    """Fold the foot of the printed gauge towards the reader and its narrow side away."""
    width, height = d["gauge"]
    foot, side, x = d["gauge_foot"], d["gauge_side"], d["gauge_gap"] + width / 2
    card = box("Gauge", (x, 0, height / 2), (width, 0.1, height), white, 0)
    for z in range(1, int(height), 2):
        box("Gauge band", (x, -0.055, z + 0.5), (width, 0.02, 1), amber, 0)
    box("Gauge foot", (x, -foot / 2, 0.05), (width, foot, 0.08), white, 0)
    box("Gauge side", (x + width / 2 - 0.05, side / 2, height / 2), (0.1, side, height), white, 0)
    return card


def _collar(side: int, height: float, d: dict, finish: bpy.types.Material) -> None:
    """Press a square of two glued layers against one face of the wheel."""
    width, thick = d["collar"]
    near = d["wheel_thickness"] / 2
    for layer in (0.25, 0.75):
        box("Collar", (side * (near + layer * thick), 0, height), (thick / 2 - 0.02, width, width), finish, 0.03)


def _gap(wheel: bpy.types.Object, hole: float, height: float) -> tuple[float, float]:
    """Turn the finished wheel once about one hole and measure its lowest point above the base."""
    lowest = []
    for step in range(72):
        turn = 2 * pi * step / 72
        wheel.location = (0, -hole * cos(turn), height - hole * sin(turn))
        bpy.context.view_layer.update()
        lowest.append(mesh_bounds(wheel)[2][0])
    wheel.location = (0, 0, height)
    bpy.context.view_layer.update()
    return min(lowest), max(lowest)


def assemble() -> None:
    """Measure one turn about each hole and show the wheel on its centre."""
    d = dimensions()
    radius, offset, axle = d["radius"], d["offset"], d["axle_radius"]
    # A round skewer rests on both sloping edges, slightly above the point of the V.
    rise = d["box"][2] - d["notch_height"]
    height = d["notch_height"] + axle * hypot(rise, d["notch_half_width"]) / d["notch_half_width"]
    kraft = material("Kraft cardboard boxes", (0.55, 0.34, 0.16), (6, 14, 14), 0.014)
    blue = material("Blue printed card", (0.06, 0.36, 0.62), (9, 9, 24), 0.004)
    pale = material("Pale printed card", (0.42, 0.68, 0.82), (9, 9, 24), 0.004)
    red = material("Red printed card", (0.75, 0.05, 0.04), (9, 9, 24), 0.004)
    white = material("White printed card", (0.90, 0.89, 0.84), (9, 9, 24), 0.004)
    amber = material("Amber printed card", (0.90, 0.52, 0.06), (9, 9, 24), 0.004)
    tape = material("Yellow tape", (0.88, 0.62, 0.05), (12, 12, 12), 0.003)
    wood = material("Bamboo skewer wood", (0.72, 0.51, 0.25), (20, 1, 21), 0.005)
    board = material("Corrugated cardboard", (0.66, 0.44, 0.23), (6, 14, 14), 0.014)
    dark = material("Dark hole mark", (0.05, 0.09, 0.14), (9, 9, 9), 0)

    wheel = _along("Card wheel", 0, height, radius, d["wheel_thickness"], blue)
    centred = _gap(wheel, 0, height)
    shifted = _gap(wheel, offset, height)
    chosen = _gap(wheel, d["own_hole_limit"], height)
    check_length("Travel at B", shifted[1] - shifted[0], 2 * offset)
    if chosen[0] <= 0.3:
        raise ValueError("The outermost hole C must keep the wheel clear of the base")
    if shifted[1] >= d["gauge"][1]:
        raise ValueError("The gauge must reach above the largest gap at B")
    side, thick = d["collar"]
    corner = height - side / sqrt(2)
    if corner <= d["gauge"][1] + 0.3:
        raise ValueError("The corners of the collars must turn above the gauge")
    # One collar stays on the mark, so the wheel comes back to the same place for every hole.
    beside = d["gauge_gap"] - d["wheel_thickness"] / 2
    if thick >= beside or d["gauge_gap"] + d["gauge"][0] >= d["box_gap"] / 2:
        raise ValueError("The collar and the gauge must fit between the wheel and the box")
    if d["box_gap"] + 2 * d["box"][0] >= d["base"][0] or d["box"][1] >= d["base"][1]:
        raise ValueError("Both boxes must stand on the base")
    if not d["box_gap"] < d["axle_length"] < d["box_gap"] + 2 * d["box"][0]:
        raise ValueError("Both ends of the skewer must rest inside the boxes")
    print(f"Skewer {height:.2f} cm above the base, collar corners {corner:.2f} cm")
    print(f"Wheel {beside:.2f} cm beside the gauge at every hole")
    for name, (low, high) in (("A", centred), ("B", shifted), ("outermost C", chosen)):
        print(f"Gap at {name}: {low:.2f}-{high:.2f} cm")

    # The wheel face turned towards the camera carries the printed marks.
    face = d["wheel_thickness"] / 2
    _along("Pale circle", face + 0.005, height, d["own_hole_limit"], 0.01, pale)
    hole_b = _along("Hole B", face + 0.012, height, d["hole_radius"], 0.02, dark)
    hole_b.location.y = offset
    dot = _along("Start dot", face + 0.012, height + 5.2, 0.5, 0.02, red)
    dot.location.y = 0
    _along("Skewer", 0, height, axle, d["axle_length"], wood)
    for side in (-1, 1):
        end = side * (d["axle_length"] / 2 - 0.45)
        _along("Taped end", end, height, axle + 0.04, 0.9, tape)
        _collar(side, height, d, board)
        _carton(side, d, kraft, tape)
    _gauge(d, white, amber)
    length, width, deep = d["base"]
    box("Base", (0, 0, -deep / 2), (length, width, deep), board, 0.03)
    for x in (-d["box_gap"] / 2, 0, d["box_gap"] / 2):
        box("Pencil line", (x, 0, 0.005), (0.08, width, 0.01), dark, 0)
    table = material("Pale tabletop", (0.70, 0.74, 0.76), (8, 8, 12), 0.008)
    box("Tabletop", (0, 0, -1 - deep), (120, 100, 2), table, 0.08)
    for position, power in [((-20, -26, 34), 5200), ((24, 14, 30), 2600)]:
        light(position, Vector((0, 0, 6)), power, 22)
