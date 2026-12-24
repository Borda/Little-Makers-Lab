"""Build and measure a road across two cardboard blocks that slide past one another.

Purpose: Model how a straight road looks before and after sideways motion changes its alignment across a seam.
Scope: Read centimetres from out/geometry.json and place horizontal geometry on two flat-bottomed boxes. Verify the
    shared edge and road contact from world-space mesh bounds in all three trial configurations.
Usage: Run make model fault-road or make lab fault-road from the repository root.
Outputs: Log the measured road offset and length of the common edge for each trial, then display the middle trial.
Failure: Raise ValueError if either road segment misses the seam, the boxes lose contact or the offset is incorrect.
Used by: The shared Blender studio for geometry verification and the illustrated opening.
"""

from itertools import pairwise
from math import atan2, hypot, isclose

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _bounds(obj: bpy.types.Object) -> tuple[tuple[float, float], ...]:
    """Return the extrema of each axis in the common centimetre coordinate system."""
    corners = [obj.matrix_world @ Vector(vertex) for vertex in obj.bound_box]
    return tuple((min(axis), max(axis)) for axis in zip(*corners, strict=True))


def _house(z: float, ink: bpy.types.Material) -> list[bpy.types.Object]:
    """Draw the house that names the sliding box, on the far half of its lid."""
    corners = [(5, 2), (7, 2), (7, 3.3), (7.3, 3.3), (6, 4.5), (4.7, 3.3), (5, 3.3), (5, 2)]
    strokes = [*pairwise(corners), ((5, 3.3), (7, 3.3))]
    parts = []
    for (x1, y1), (x2, y2) in strokes:
        middle = ((x1 + x2) / 2, (y1 + y2) / 2, z)
        line = box("House outline", middle, (hypot(x2 - x1, y2 - y1) + 0.1, 0.12, 0.008), ink, 0)
        line.rotation_euler.z = atan2(y2 - y1, x2 - x1)
        parts.append(line)
    return parts


def assemble() -> None:
    """Check all three relative shifts and keep the two-centimetre case for the opening."""
    data = dimensions()
    width, length, height = data["box"]
    road_width = data["road_width"]
    paper = material("Brown kraft carton", (0.66, 0.36, 0.17), (25, 30, 30), 0.024)
    ink = material("Charcoal drawing ink", (0.035, 0.048, 0.055), (50, 50, 50), 0.004)
    desk = material("Sea blue matte tabletop", (0.065, 0.29, 0.36), (9, 9, 9), 0.008)
    box("Table", (0, 0, -1), (100, 100, 2), desk, 0)
    boxes = []
    roads = []
    right_parts = []
    for side in (-1, 1):
        x = side * width / 2
        carton = box("Cardboard box", (x, 0, height / 2), (width, length, height), paper, 0.055)
        road = box("Road centre line", (x, 0, height + 0.004), (width, 0.1, 0.008), ink, 0)
        lid = box("Folded lid seam", (x, -length / 2 - 0.005, height - 0.32), (width - 0.2, 0.012, 0.03), ink, 0)
        edges = [
            box("Road edge", (x, sign * road_width / 2, height + 0.004), (width, 0.15, 0.008), ink, 0)
            for sign in (-1, 1)
        ]
        boxes.append(carton)
        roads.append(road)
        if side == 1:
            right_parts = [carton, road, lid, *edges, *_house(height + 0.004, ink)]
    for tick in data["shifts"][1:]:
        box("Sliding tick", (-0.55, tick - length / 2, height + 0.004), (1, 0.14, 0.008), ink, 0)
    start = [part.location.y for part in right_parts]

    # Keep trial B last so the proof uses the checked middle placement.
    for index in (0, 2, 1):
        shift = data["shifts"][index]
        for part, y in zip(right_parts, start, strict=True):
            part.location.y = y + shift
        bpy.context.view_layer.update()
        left_box, right_box = map(_bounds, boxes)
        left_road, right_road = map(_bounds, roads)
        seam_positions = left_box[0][1], right_box[0][0], left_road[0][1], right_road[0][0]
        if any(not isclose(position, 0, abs_tol=0.00001) for position in seam_positions):
            raise ValueError(f"Edges must meet at the model fault: {seam_positions}")
        if any(
            not isclose(road[2][0], carton[2][1], abs_tol=0.00001)
            for road, carton in zip((left_road, right_road), (left_box, right_box), strict=True)
        ):
            raise ValueError("Both roads must touch their box tops")
        contact = min(left_box[1][1], right_box[1][1]) - max(left_box[1][0], right_box[1][0])
        offset = (sum(right_road[1]) - sum(left_road[1])) / 2
        if not (contact > 0 and isclose(offset, shift, abs_tol=0.00001)):
            raise ValueError(f"Trial {'ABC'[index]}: invalid contact {contact:g} cm or offset {offset:g} cm")
        print(f"Trial {'ABC'[index]}: road offset {offset:g} cm, shared edge {contact:g} cm")
    light((-15, -16, 29), (0, 0, 0), 14000, 25)
    light((17, 14, 21), (0, 0, 0), 4500, 16)
