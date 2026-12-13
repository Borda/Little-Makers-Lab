"""Build the tabletop Mars rover track and measure its stopping positions.

Purpose: Check the track, marker spacing, rover and rock fit for the three model radio-delay trials.
Scope: Make a static image of the numbered paper runway, the lid standing in for a rover and the paper rock. Step
    counts model a fixed one-way delay. Timing accuracy and communication in a human trial remain empirical questions.
Usage: Run make model mars-rover or make render mars-rover from the repository root.
Outputs: Add the parts, camera-ready tabletop and lights to the scene and print track and stop checks.
Failure: Raise an error if the timing cannot be represented in whole steps or parts cannot fit or reach the end.
Used by: The laboratory model workflow in the shared Blender studio.
"""

from itertools import pairwise
from math import isclose

import bpy
from studio import box, dimensions, light, material


def _number(number: int, x: float, z: float, ink: bpy.types.Material) -> None:
    """Print the track index below its transverse mark."""
    bpy.ops.object.text_add(location=(x, -2.55, z))
    digit = bpy.context.object
    digit.name = f"Label {number}"
    digit.data.body = str(number)
    digit.data.align_x = "CENTER"
    digit.data.size = 0.98
    digit.data.materials.append(ink)


def assemble() -> None:
    """Set up the paper track and validate the space needed by each stop."""
    d = dimensions()
    paper = material("Warm white paper", (0.85, 0.79, 0.62), (9, 9, 18), 0.007)
    ink = material("Blue pencil", (0.035, 0.09, 0.18), (20, 20, 25), 0.005)
    red = material("Golden orange plastic", (0.95, 0.32, 0.035), (18, 18, 20), 0.009, 0.44)
    rock_material = material("Rough grey paper", (0.31, 0.33, 0.34), (11, 11, 12), 0.034)
    table = material("Blue-grey table", (0.16, 0.25, 0.36), (9, 6, 11), 0.013)
    thickness = d["paper_thickness"]
    track = box("Paper track", (0, 0, thickness / 2), (d["track_length"], d["track_width"], thickness), paper, 0.009)
    marks = []
    left = -d["last_mark"] * d["mark_spacing"] / 2
    for number in range(d["last_mark"] + 1):
        x = left + number * d["mark_spacing"]
        mark = box(f"Mark {number}", (x, 0.45, thickness + 0.007), (0.1, 3.4, 0.014), ink, 0)
        marks.append(mark.location.x)
        _number(number, x, thickness + 0.014, ink)

    delay_steps, remainder = divmod(d["delay_seconds"], d["step_seconds"])
    stop_marks = [mark + delay_steps for mark in d["command_marks"]]
    if remainder or stop_marks != d["expected_stop_marks"] or stop_marks[-1] >= len(marks):
        raise ValueError("A stop must use whole movements and fit on the numbered track")
    if stop_marks[1] != d["target_mark"]:
        raise ValueError("The middle run must park beside the target")
    if any(not isclose(b - a, d["mark_spacing"], abs_tol=0.00001) for a, b in pairwise(marks)):
        raise ValueError("The numbered marks must be spaced evenly")

    radius = d["lid_width"] / 2
    height = d["lid_height"]
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=72, radius=radius, depth=height, location=(marks[0], 0, thickness + height / 2)
    )
    lid = bpy.context.object
    lid.name = "Plastic lid rover"
    lid.data.materials.append(red)
    bevel = lid.modifiers.new("Rounded lid lip", "BEVEL")
    bevel.width = 0.08
    bevel.segments = 4
    if not isclose(lid.dimensions.x, d["lid_width"], abs_tol=0.00001):
        raise ValueError("The model rover must have the stated lid diameter")
    if marks[-1] + lid.dimensions.x / 2 >= track.dimensions.x / 2 or lid.dimensions.y >= track.dimensions.y:
        raise ValueError("The rover must fit on the track at both end marks")

    # The paper ball sits beside the target, with an open strip for the lid.
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=1)
    rock = bpy.context.object
    rock.name = "Crumpled paper rock"
    for vertex in rock.data.vertices:
        vertex.co *= 0.89 + 0.10 * (vertex.index % 7) / 6
    rock.dimensions = (d["rock_width"], d["rock_width"], 2.3)
    rock.location = (marks[d["target_mark"]], d["rock_side_offset"], rock.dimensions.z / 2)
    rock.data.materials.append(rock_material)
    if rock.location.y - rock.dimensions.y / 2 <= track.dimensions.y / 2:
        raise ValueError("The rock must stand beside the track without obstructing the rover")
    print(
        f"Rover fit: {len(marks)} marks {d['mark_spacing']} cm apart, {delay_steps} moves in transit, stops {stop_marks}"
    )
    box("Tabletop", (0, 0, -1), (100, 65, 2), table, 0.2)
    light((-20, -18, 28), (0, 0, 0), 11200, 25)
    light((25, 10, 23), (0, 0, 0), 5500, 27)
