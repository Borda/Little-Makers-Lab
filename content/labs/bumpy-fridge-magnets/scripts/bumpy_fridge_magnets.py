"""Model the magnet animal on its taped magnet road.

Purpose: Check the sizes, the contact and the overlap in both compared rides and show the finished setup.
Scope: Blender assembles two flexible sheets, a strip of tape and a round sticker with a drawn mouse head on a
    mat. The pole stripes are invisible in real sheets, so the model does not show them. Centimetres throughout.
Usage: Run make model bumpy-fridge-magnets or make render bumpy-fridge-magnets from the repository root.
Outputs: Populate the shared studio with the road, the animal and a kitchen table.
Failure: Small sheets, an animal on the tape or a ride that leaves the road stop model generation.
Used by: The local studio workflow for the bumpy-fridge-magnets lab's illustrated opening.
"""

from math import cos, pi, sin

import bpy
from playroom import kitchen_table
from studio import box, dimensions, material


def _disc(name: str, x: float, y: float, z: float, size: tuple, finish: bpy.types.Material) -> None:
    """Lay a thin round part of the given radius and thickness on the height z."""
    radius, thick = size
    bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=radius, depth=thick, location=(x, y, z + thick / 2))
    disc = bpy.context.object
    disc.name = name
    disc.data.materials.append(finish)


def _line(name: str, points: list, z: float, finish: bpy.types.Material) -> None:
    """Draw a closed pen line on the height z."""
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = 0.035
    spline = curve.splines.new("POLY")
    spline.points.add(len(points) - 1)
    for point, (x, y) in zip(spline.points, points):
        point.co = (x, y, z, 1)
    spline.use_cyclic_u = True
    line = bpy.data.objects.new(name, curve)
    line.data.materials.append(finish)
    bpy.context.collection.objects.link(line)


def _bend(start: tuple, control: tuple, end: tuple) -> list:
    """Sample a quadratic curve without its last point."""
    steps = [i / 16 for i in range(16)]
    return [
        tuple((1 - t) ** 2 * a + 2 * t * (1 - t) * b + t * t * c for a, b, c in zip(start, control, end)) for t in steps
    ]


def _mouse(x: float, z: float, ink: bpy.types.Material) -> None:
    """Draw the same mouse head as the printed pictures, nose along the positive x axis."""
    nose, top, low = (1.1, 0.0), (-0.55, 0.6), (-0.55, -0.6)
    head = _bend(nose, (0.3, 0.85), top) + _bend(top, (-0.95, 0.0), low) + _bend(low, (0.3, -0.85), nose)
    _line("Head line", [(x + a, b) for a, b in head], z, ink)
    for side in (-1, 1):
        # Only the part of each ear outside the head is drawn.
        arc = [(pi * (i / 24 * 1.15 - 0.05)) for i in range(25)]
        ear = [(x - 0.5 + 0.42 * cos(a), side * (0.66 + 0.42 * sin(a))) for a in arc]
        _line("Ear line", ear, z, ink)
        _disc("Eye", x + 0.12, side * 0.27, z - 0.01, (0.1, 0.02), ink)
    _disc("Nose", x + 1.05, 0, z - 0.01, (0.17, 0.02), ink)


def assemble() -> None:
    """Check both rides and lay the sheets flat on each other."""
    d = dimensions()
    length, width, sheet = d["road_length"], d["road_width"], d["sheet"]
    pet_length, pet_width = d["pet_length"], d["pet_width"]
    short, long = d["smallest"]
    if min(width, pet_width) < short or min(length, pet_length) < long:
        raise ValueError(f"Both magnets must measure at least {short:g} × {long:g} cm")
    if length * width <= pet_length * pet_width:
        raise ValueError("The larger magnet must be the road")
    start = d["tape_over"] + d["gap"]
    if d["gap"] <= 0:
        raise ValueError("The animal must start beside the tape, not on it")
    overlaps = {}
    for name, along in (("head first", pet_length), ("head to the side", pet_width)):
        # At the end of the ride at least half of the animal still lies on the road.
        end = start + d["longest_ride"] + along
        overlaps[name] = min(along, along - (end - length))
        if overlaps[name] < along / 2:
            raise ValueError(f"The animal tips off the road in the ride {name}")
    if d["sticker"] >= pet_width:
        raise ValueError("The sticker must fit on the animal")

    left = -length / 2
    rubber = material("Dark magnet rubber", (0.075, 0.09, 0.105), (14, 14, 14), 0.002)
    printed = material("Yellow printed magnet plastic", (1.0, 0.6, 0.03), (8, 8, 8), 0.001)
    paper = material("White sticker paper", (1.0, 1.0, 0.99), (12, 12, 12), 0.001)
    tape = material("Cream masking tape paper", (1.0, 0.88, 0.55), (3, 20, 8), 0.004)
    ink = material("Black pen plastic", (0.01, 0.012, 0.015), (8, 8, 8), 0)
    box("Road", (0, 0, sheet / 2), (length, width, sheet), rubber, 0.02)
    over = d["tape_over"]
    box("Tape on the road", (left + over / 2, 0, sheet + 0.01), (over, width + 0.8, 0.02), tape, 0)
    box("Tape on the table", (left - 0.45, 0, 0.05), (0.92, width + 0.8, 0.1), tape, 0.02)
    centre = left + start + pet_length / 2
    box("Animal dark side", (centre, 0, 1.25 * sheet), (pet_length, pet_width, sheet / 2), rubber, 0.01)
    box("Animal picture side", (centre, 0, 1.75 * sheet), (pet_length, pet_width, sheet / 2), printed, 0.01)
    face = centre + 2.3
    _disc("Sticker", face, 0, 2 * sheet, (d["sticker"] / 2, 0.02), paper)
    _mouse(face, 2 * sheet + 0.03, ink)
    kitchen_table(30, 18, material("Cream cotton", (0.95, 0.86, 0.68), (18, 18, 8), 0.004))
    print("Sheets touch, overlap at the end of a ride:", {k: f"{v:g} cm" for k, v in overlaps.items()})
