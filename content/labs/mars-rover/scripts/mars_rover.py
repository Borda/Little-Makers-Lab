"""Build the tabletop Mars rover, its track and the stopping positions.

Purpose: Check the folded card rover, the track, marker spacing and rock fit for the three model radio-delay trials.
Scope: Make a static image of the numbered paper runway, the card rover with a cap under its roof and the paper rock.
    Step counts model a fixed one-way delay. Timing accuracy and communication in a human trial remain empirical
    questions.
Usage: Run make model mars-rover or make render mars-rover from the repository root.
Outputs: Add the parts, camera-ready tabletop and lights to the scene and print rover, track and stop checks.
Failure: Raise an error if the timing cannot be represented in whole steps or parts cannot fit or reach the end.
Used by: The laboratory model workflow in the shared Blender studio.
"""

from itertools import pairwise
from math import isclose

import bpy
from geometry import check_length, mesh_extent, mesh_object
from studio import box, dimensions, light, material


def _number(number: int, x: float, z: float, ink: bpy.types.Material) -> None:
    """Print the track index below its transverse mark."""
    bpy.ops.object.text_add(location=(x, -3.5, z))
    digit = bpy.context.object
    digit.name = f"Label {number}"
    digit.data.body = str(number)
    digit.data.align_x = "CENTER"
    digit.data.size = 2.5
    digit.data.materials.append(ink)


def _sheet(name: str, outline: list, y: float, thickness: float, surface: bpy.types.Material) -> bpy.types.Object:
    """Stand a flat card outline of x and z points upright with its near face at y."""
    count = len(outline)
    points = [(x, y, z) for x, z in outline] + [(x, y + thickness, z) for x, z in outline]
    faces = [tuple(range(count)), tuple(range(2 * count - 1, count - 1, -1))]
    faces += [(i, i + count, (i + 1) % count + count, (i + 1) % count) for i in range(count)]
    return mesh_object(name, points, faces, surface)


def _disc(name: str, place: tuple, radius: float, surface: bpy.types.Material) -> None:
    """Draw one flat round mark on an upright card face."""
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=48, radius=radius, depth=0.012, location=place, rotation=(1.5707963, 0, 0)
    )
    disc = bpy.context.object
    disc.name = name
    disc.data.materials.append(surface)


def _track(d: dict, paper: bpy.types.Material, ink: bpy.types.Material) -> list[float]:
    """Join both strips, draw the numbered lines and return their positions."""
    thickness = d["paper_thickness"]
    length, width = d["track_length"], d["track_width"]
    if not isclose(2 * d["strip_length"] - d["strip_overlap"], length, abs_tol=0.00001):
        raise ValueError("Two overlapping A4 strips must give the stated track length")
    # The right strip lies on the left one, so its marks and numbers sit one sheet higher.
    centre = (length - d["strip_length"]) / 2
    size = (d["strip_length"], width, thickness)
    box("Left strip", (-centre, 0, thickness / 2), size, paper, 0.009)
    box("Right strip", (centre, 0, thickness * 1.5), size, paper, 0.009)
    seam = length / 2 - d["strip_length"]
    marks = []
    left = d["first_mark_from_edge"] - length / 2
    mark_length = d["mark_length"]
    for number in range(d["last_mark"] + 1):
        x = left + number * d["mark_spacing"]
        top = thickness * (2 if x > seam else 1)
        place = (x, (width - mark_length) / 2, top + 0.007)
        mark = box(f"Mark {number}", place, (0.1, mark_length, 0.014), ink, 0)
        marks.append(mark.location.x)
        _number(number, x, top + 0.014, ink)
    if any(not isclose(b - a, d["mark_spacing"], abs_tol=0.00001) for a, b in pairwise(marks)):
        raise ValueError("The numbered marks must be spaced evenly")
    return marks


def _check_stops(d: dict, marks: list[float]) -> tuple[int, list[int]]:
    """Return the moves during the delay and the three stops."""
    delay_steps, remainder = divmod(d["delay_seconds"], d["step_seconds"])
    stop_marks = [mark + delay_steps for mark in d["command_marks"]]
    if remainder or stop_marks != d["expected_stop_marks"] or stop_marks[-1] >= len(marks):
        raise ValueError("A stop must use whole movements and fit on the numbered track")
    if stop_marks[1] != d["target_mark"]:
        raise ValueError("The middle run must park beside the target")
    return delay_steps, stop_marks


def _shell_size(d: dict) -> tuple[float, float, float]:
    """Return the length, width and height of the folded shell after checking its parts."""
    sheet_length, sheet_width = d["shell_sheet"]
    wall = d["shell_wall"]
    length, width = sheet_length - 2 * wall, sheet_width - 2 * wall
    if not isclose(length / d["wheels_per_side"], wall, abs_tol=0.00001) or d["wheel_diameter"] >= wall:
        raise ValueError("Three equal wheels must fill each side wall and stay inside it")
    if d["wheels_per_side"] % 2 == 0:
        raise ValueError("A middle wheel is needed to read the position")
    if 2 * wall > width + 0.00001:
        raise ValueError("The two tabs of one end must fit side by side behind the end wall")
    if d["cap_width"] >= width - 2 * d["card_thickness"] or d["cap_height"] >= wall - d["card_thickness"]:
        raise ValueError("The cap must fit under the roof without touching the track")
    return length, width, wall


def _shell(d: dict, x: float, card: bpy.types.Material, inks: dict) -> tuple[float, float]:
    """Fold the shell over the cap with the middle wheel at x and return its near and far edges."""
    length, width, wall = _shell_size(d)
    card_thickness, lane = d["card_thickness"], d["lane_offset"]
    ground = d["paper_thickness"]
    near, far = lane - width / 2, lane + width / 2
    pitch = length / d["wheels_per_side"]
    half, rise = d["wheel_gap"][0] / 2, d["wheel_gap"][1]
    outline = [(x - length / 2, ground)]
    for gap in (-pitch / 2, pitch / 2):
        outline += [(x + gap - half, ground), (x + gap, ground + rise), (x + gap + half, ground)]
    outline += [(x + length / 2, ground), (x + length / 2, ground + wall), (x - length / 2, ground + wall)]
    for name, y in (("Near side wall", near), ("Far side wall", far - card_thickness)):
        side = _sheet(name, outline, y, card_thickness, card)
        low, high = mesh_extent(side, 0)
        check_length("Measured shell length", high - low, length)
    roof = box("Roof", (x, lane, ground + wall - card_thickness / 2), (length, width, card_thickness), card, 0.015)
    low, high = mesh_extent(roof, 1)
    check_length("Measured shell width", high - low, width)
    for end in (-1, 1):
        place = (x + end * (length / 2 - card_thickness / 2), lane, ground + wall / 2)
        box("End wall", place, (card_thickness, width, wall), card, 0.015)
    middle = d["wheels_per_side"] // 2
    for index in range(d["wheels_per_side"]):
        place = (x + (index - middle) * pitch, near - 0.006, ground + wall / 2)
        _disc(f"Wheel {index}", place, d["wheel_diameter"] / 2, inks["wheel"])
        hub = "mark" if index == middle else "hub"
        _disc(f"Hub {index}", (place[0], near - 0.014, place[2]), 0.42, inks[hub])
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=72,
        radius=d["cap_width"] / 2,
        depth=d["cap_height"],
        location=(x, lane, ground + wall - card_thickness - d["cap_height"] / 2),
    )
    cap = bpy.context.object
    cap.name = "Cap under the roof"
    cap.data.materials.append(inks["cap"])
    check_length("Measured cap centre", cap.location.x, x)
    return near, far


def _mast(d: dict, x: float, card: bpy.types.Material, ink: bpy.types.Material) -> float:
    """Stand the doubled mast on two feet near the front and return its height above the roof."""
    length, width, wall = _shell_size(d)
    strip_length, strip_width = d["mast_strip"]
    foot, lane, card_thickness = d["mast_foot"], d["lane_offset"], d["card_thickness"]
    height = strip_length / 2 - foot
    centre = x + length / 2 - d["mast_from_front"]
    if 2 * foot > width or centre + strip_width / 2 > x + length / 2:
        raise ValueError("Both feet of the mast must rest on the roof")
    roof = d["paper_thickness"] + wall
    half, neck, shoulder = strip_width / 2, d["mast_neck"] / 2, height - d["mast_head"]
    outline = [(-half, 0), (half, 0), (neck, shoulder), (half, shoulder), (half, height)]
    outline += [(-half, height), (-half, shoulder), (-neck, shoulder)]
    placed = [(centre + a, roof + b) for a, b in outline]
    mast = _sheet("Camera mast", placed, lane - card_thickness, 2 * card_thickness, card)
    low, high = mesh_extent(mast, 2)
    check_length("Measured mast height", high - low, height)
    for side in (-1, 1):
        place = (centre, lane + side * foot / 2, roof + card_thickness / 2)
        box("Mast foot", place, (strip_width, foot, card_thickness), card, 0.01)
        _disc("Camera", (centre + side * 0.45, lane - card_thickness - 0.006, roof + height - 0.75), 0.33, ink)
    return height


def assemble() -> None:
    """Set up the paper track and rover and validate the space needed by each stop."""
    d = dimensions()
    paper = material("Warm white paper", (0.85, 0.79, 0.62), (9, 9, 18), 0.007)
    ink = material("Blue pencil", (0.035, 0.09, 0.18), (20, 20, 25), 0.005)
    card = material("Thin brown card", (0.58, 0.33, 0.15), (12, 12, 14), 0.005)
    inks = {
        "wheel": material("Wheel ink", (0.05, 0.08, 0.11), (20, 20, 25), 0.003),
        "hub": material("Hub paper", (0.72, 0.80, 0.84), (20, 20, 25), 0.003),
        "mark": material("Red pencil dot", (0.65, 0.05, 0.03), (20, 20, 25), 0.003),
        "cap": material("Golden orange plastic", (0.95, 0.32, 0.035), (18, 18, 20), 0.009, 0.44),
    }
    rock_material = material("Rough white paper", (0.85, 0.79, 0.62), (11, 11, 12), 0.034)
    table = material("Blue-grey table", (0.16, 0.25, 0.36), (9, 6, 11), 0.013)
    length, width = d["track_length"], d["track_width"]
    marks = _track(d, paper, ink)
    delay_steps, stop_marks = _check_stops(d, marks)
    near, far = _shell(d, marks[0], card, inks)
    height = _mast(d, marks[0], card, inks["wheel"])
    half = _shell_size(d)[0] / 2
    ends_fit = marks[0] - half >= -length / 2 - 0.00001 and marks[-1] + half <= length / 2
    if not ends_fit or far > width / 2 or half >= d["mark_spacing"]:
        raise ValueError("The rover must fit on the track at both end marks and leave the next lines in view")
    line_in_view = near - (width / 2 - d["mark_length"])
    if line_in_view <= 0:
        raise ValueError("The line must show below the middle wheel")

    # The paper ball sits beside the target, with an open strip for the rover.
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=1)
    rock = bpy.context.object
    rock.name = "Crumpled paper rock"
    for vertex in rock.data.vertices:
        vertex.co *= 0.89 + 0.10 * (vertex.index % 7) / 6
    rock.dimensions = (d["rock_width"], d["rock_width"], 2.3)
    rock.location = (marks[d["target_mark"]], d["rock_side_offset"], rock.dimensions.z / 2)
    rock.data.materials.append(rock_material)
    gap = rock.location.y - rock.dimensions.y / 2 - far
    if rock.location.y - rock.dimensions.y / 2 <= width / 2:
        raise ValueError("The rock must stand beside the track without obstructing the rover")
    print(
        f"Rover fit: {len(marks)} marks {d['mark_spacing']} cm apart, {delay_steps} moves in transit, stops {stop_marks}"
    )
    print(
        f"Shell {2 * half:g} x {far - near:g} x {d['shell_wall']:g} cm, mast {height:g} cm, "
        f"{line_in_view:.2f} cm of line below the middle wheel, {gap:.2f} cm to the rock"
    )
    box("Tabletop", (0, 0, -1), (160, 150, 2), table, 0.2)
    light((-20, -18, 28), (0, 0, 0), 11200, 25)
    light((25, 10, 23), (0, 0, 0), 5500, 27)
