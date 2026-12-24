"""Show a hand-marked compass map and a cased classroom bar magnet.

Purpose: Let readers place the same compass at a known spacing from the ends and side of a fixed magnet.
Scope: Import dimensions in centimetres through the shared studio and measure the three station clearances.
    The compass rests beside the map with an example needle angle, so the opening does not give away a result.
Usage: Run make model pole-map to measure the fit or make render pole-map for the rendered lab opening.
Outputs: Populate the Blender scene with map, magnet, compass and three numbered positions. Log footprints
    and distances for all positions before resting the compass on the table beside the paper.
Failure: Raise ValueError if the compass cannot sit flat and clear the magnet or if a station lies off the paper.
Used by: The shared Blender studio for the illustrated card and the chapter preview.
"""

from math import cos, isclose, pi, sin

import bpy
from geometry import evaluated_box_bounds
from studio import box, dimensions, light, material


def _disk(name, position, radius, depth, finish):
    """Add a level circular part with a matte surface."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=96, radius=radius, depth=depth, location=position)
    piece = bpy.context.object
    piece.name = name
    piece.data.materials.append(finish)
    return piece


def _label(text, position, size, colour):
    """Add an upright plot mark in the plane of the paper."""
    bpy.ops.object.text_add(location=position)
    label = bpy.context.object
    label.name = f"Label {text}"
    label.data.body = text
    label.data.align_x = "CENTER"
    label.data.align_y = "CENTER"
    label.data.size = size
    label.data.materials.append(colour)
    return label


def _needle(position, reach, needle_red, needle_white):
    """Add a two-colour needle with its red tip on the local negative x axis."""
    mesh = bpy.data.meshes.new("Compass needle")
    mesh.from_pydata([(-reach, 0, 0), (0, -0.26, 0), (reach, 0, 0), (0, 0.26, 0)], [], [(0, 1, 3), (2, 3, 1)])
    piece = bpy.data.objects.new("Two-colour needle", mesh)
    bpy.context.collection.objects.link(piece)
    piece.location = position
    mesh.materials.append(needle_red)
    mesh.materials.append(needle_white)
    mesh.polygons[1].material_index = 1
    return piece


def assemble() -> None:
    """Place the same case at each map station and check its clearance and spacing."""
    d = dimensions()
    length, depth, height = d["magnet_size"]
    flat = d["paper_size"][2]
    gap = d["centre_gap"]
    case_radius = d["compass_diameter"] / 2
    case_height = d["compass_height"]
    radius_needle = d["needle_length"] / 2
    if not 0 < radius_needle < case_radius - 0.24 or not 0 < gap - case_radius:
        raise ValueError("The needle needs room in the dial and the case must clear the magnet")

    table = material("Dusty jade tabletop", (0.075, 0.28, 0.23), (0.4, 6, 6), 0.012)
    stock = material("Ivory map paper", (0.97, 0.91, 0.79), (22, 22, 22), 0.007)
    pencil = material("Soft graphite", (0.04, 0.055, 0.065), (18, 18, 18), 0.002)
    case = material("Deep graphite compass case", (0.028, 0.055, 0.075), (19, 19, 19), 0.001, 0.33)
    rim = material("Ochre dial ring", (0.85, 0.47, 0.12), (21, 21, 21), 0.001, 0.3)
    dial = material("Cool compass dial", (0.13, 0.25, 0.31), (22, 22, 22), 0.002, 0.37)
    white = material("Cream markings", (0.96, 0.96, 0.88), (22, 22, 22), 0.001)
    red = material("Red end of magnet", (0.82, 0.055, 0.040), (16, 16, 16), 0.001, 0.31)
    blue = material("Blue end of magnet", (0.038, 0.24, 0.53), (16, 16, 16), 0.001, 0.31)

    box("Table", (0, 0, -0.5), (110, 110, 1), table, 0)
    paper = box("A5 plot sheet", (0, 0, flat / 2), d["paper_size"], stock, 0)
    for sign, finish, letter in ((-1, blue, "S"), (1, red, "N")):
        x = sign * length / 4
        box(f"Case at {letter} pole", (x, 0, flat + height / 2), (length / 2, depth, height), finish, 0.14)
        _label(letter, (x, 0, flat + height + 0.009), 1.0, white)
    for y in (-depth / 2, depth / 2):
        box("Graphite trace", (0, y, flat + 0.004), (length, 0.055, 0.008), pencil, 0)
    for x in (-length / 2, length / 2):
        box("Graphite trace", (x, 0, flat + 0.004), (0.055, depth, 0.008), pencil, 0)

    station_x = length / 2 + gap
    station_y = depth / 2 + gap
    stations = [(-station_x, 0, 1), (station_x, 0, 3), (0, -station_y, 2)]
    base = _disk("Compass case", (0, 0, flat + case_height / 2), case_radius, case_height, case)
    x_limits, y_limits, _ = evaluated_box_bounds(paper)
    for x, y, number in stations:
        base.location.x, base.location.y = x, y
        (left, right), (near, far), (bottom, top) = evaluated_box_bounds(base)
        boundary_gap = {-1: -length / 2 - right, 1: left - length / 2, 0: -depth / 2 - far}
        side = 0 if number == 2 else (-1 if number == 1 else 1)
        clearance = boundary_gap[side]
        if (
            not x_limits[0] < left < right < x_limits[1]
            or not y_limits[0] < near < far < y_limits[1]
            or not isclose(bottom, flat, abs_tol=0.0001)
            or not isclose(clearance + case_radius, gap, abs_tol=0.0001)
        ):
            raise ValueError(f"Station {number} does not fit on the flat map at the required offset")
        arm = d["cross_length"]
        if arm / 2 >= gap or arm <= d["compass_diameter"]:
            raise ValueError("The cross must show around the compass and stay clear of the magnet")
        box("Pencil cross", (x, y, flat + 0.004), (arm, 0.07, 0.008), pencil, 0)
        box("Pencil cross", (x, y, flat + 0.004), (0.07, arm, 0.008), pencil, 0)
        _label(
            str(number),
            (x + (-1.3 if number == 1 else 1.3), y + (0.8 if number == 1 else -1.3), flat + 0.01),
            1.2,
            pencil,
        )
        print(
            f"Station {number}: centre {clearance + case_radius:.2f} cm from magnet, case clearance {clearance:.2f} cm"
        )

    # The compass waits on the table.
    x, y = d["compass_rest"]
    if x - case_radius <= x_limits[1]:
        raise ValueError("The resting compass must lie beside the paper")
    base.location = (x, y, case_height / 2)
    top = case_height
    disk_top = top + 0.08
    _disk("Dial surround", (x, y, top + 0.025), case_radius - 0.07, 0.053, rim)
    _disk("Dial face", (x, y, top + 0.057), case_radius - 0.22, 0.036, dial)
    for i in range(32):
        angle = i * pi / 16
        distance = case_radius - (0.41 if i % 4 == 0 else 0.35)
        tick = box(
            "Dial tick",
            (x + distance * cos(angle), y + distance * sin(angle), disk_top),
            (0.19 if i % 4 == 0 else 0.12, 0.026, 0.01),
            white,
            0,
        )
        tick.rotation_euler.z = angle
    needle = _needle((x, y, disk_top + 0.035), radius_needle, red, white)
    (needle_left, needle_right), _, _ = evaluated_box_bounds(needle)
    if not x - case_radius + 0.22 < needle_left < needle_right < x + case_radius - 0.22:
        raise ValueError("The needle protrudes from its dial")
    needle.rotation_euler.z = pi + d["needle_rest_degrees"] * pi / 180
    _disk("Needle pivot", (x, y, disk_top + 0.058), 0.11, 0.043, rim)
    print(f"Needle length {needle_right - needle_left:.2f} cm in {d['compass_diameter']:.2f} cm case")
    light((-10, -12, 24), (0, 0, 0), 4300, 13)
    light((10, 7, 18), (0, 0, 0), 2400, 10)
