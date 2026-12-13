"""Model two open paper fans with equal projected widths.

Purpose: Check the developed width of two A5 sheets, the pleat counts and the space for the feather trial.
Scope: Dimensions are centimetres. The open fan meshes show the alternating pleats and pinch grip.
    The middle panels taper toward the tape to represent the flex of the paper. Motion, stiffness and
    airflow are outside the geometry check.
Usage: Run make model folded-fan or make render folded-fan from the project root.
Outputs: Log actual open-edge measurements for both fans and leave the models beside the ruler and feather.
Failure: Raise an error if a pleat width does not divide the sheet, the openings differ or a stroke reaches the feather.
Used by: The shared Blender studio for the opening illustration and chapter picture.
"""

from itertools import pairwise
from math import dist, isclose, sqrt

import bpy
from studio import box, dimensions, light, material


def _fan(d, centre, pleat, paper, tape):
    """Fold a periodic profile and measure the material along its far edge."""
    count = round(d["sheet_width"] / pleat)
    if not isclose(count * pleat, d["sheet_width"]):
        raise ValueError(f"{pleat:g} cm pleats must divide the sheet width.")
    projected = d["open_span"] / count
    ridge = sqrt(pleat**2 - projected**2)
    height, grip = d["sheet_height"], d["grip_length"]
    # The bundle gathers at the taped end. The free edge preserves each full pleat width.
    points = []
    for i in range(count + 1):
        across = i / count - 0.5
        ridge_height = ridge * (i % 2)
        points.extend(
            (
                (centre + across * 0.84, -height / 2, 0.15 + d["paper_thickness"] * i),
                (centre + across * 0.84, -height / 2 + grip, 0.15 + d["paper_thickness"] * i),
                (centre + across * d["open_span"], height / 2, 0.20 + ridge_height),
            )
        )
    faces = [(j, j + 3, j + 4, j + 1) for j in range(0, 3 * count, 3)] + [
        (j + 1, j + 4, j + 5, j + 2) for j in range(0, 3 * count, 3)
    ]
    name = f"Paper fan with {pleat:g} cm pleats"
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(points, [], faces)
    mesh.update()
    fan = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(fan)
    mesh.materials.append(paper)
    fan.modifiers.new("Paper", "SOLIDIFY").thickness = d["paper_thickness"]
    bound = box("Tape grip", (centre, (grip - height) / 2, 0.24), (1.1, grip, 0.42), tape, 0.11)
    edge = [vertex.co for vertex in mesh.vertices][2::3]
    developed = sum(dist(a, b) for a, b in pairwise(edge))
    span = edge[-1].x - edge[0].x
    if not (
        isclose(developed, d["sheet_width"], abs_tol=0.00001)
        and isclose(span, d["open_span"], abs_tol=0.00001)
        and isclose(bound.dimensions.y, grip, abs_tol=0.00001)
    ):
        raise ValueError("Check the fold profile, projected width and grip.")
    print(f"{count} panels × {pleat:g} cm; {developed:.2f} cm of paper, open span {span:.2f} cm, tape {grip:g} cm")


def _feather(feather, quill):
    """Leave a small feather beside the ruler without covering its graduations."""
    points = [
        (12, -9.1, 0.13),
        (13.7, -8.0, 0.24),
        (16.1, -8.7, 0.1),
        (18.2, -10.3, 0.06),
        (15.8, -10.0, 0.11),
        (13.1, -9.75, 0.10),
    ]
    mesh = bpy.data.meshes.new("Feather vane")
    mesh.from_pydata(points, [], [(0, 1, 2, 3, 4, 5)])
    mesh.update()
    obj = bpy.data.objects.new("Feather vane", mesh)
    bpy.context.collection.objects.link(obj)
    mesh.materials.append(feather)
    shaft = box("Feather shaft", (14.2, -9.35, 0.18), (6.7, 0.047, 0.047), quill, 0.018)
    shaft.rotation_euler.z = -0.22


def assemble() -> None:
    """Compare the two developed widths and confirm free space ahead of each stroke."""
    d = dimensions()
    if not 0 < d["open_span"] < d["sheet_width"] or not 0 < d["grip_length"] < d["sheet_height"]:
        raise ValueError("Leave a pleated opening and paper beyond the grip.")
    paper = material("Terracotta paper", (0.79, 0.20, 0.095), (16, 16, 16), 0.011)
    tape = material("Cream paper tape", (0.90, 0.68, 0.35), (14, 14, 14), 0.01)
    for centre, pleat in zip((-9.1, 9.1), d["pleat_widths"], strict=True):
        _fan(d, centre, pleat, paper, tape)

    # In the trial, one fan is upright. These flat display positions expose the folds.
    start = d["start_gap"]
    stroke = d["stroke"]
    if not 0 < stroke < start:
        raise ValueError("The end of the fan stroke must stay short of the starting feather.")
    print(f"Common starting gap {start:g} cm; travel {stroke:g} cm; remaining gap {start - stroke:g} cm")

    wood = material("Beech ruler", (0.69, 0.45, 0.22), (1.0, 9, 8), 0.013)
    ink = material("Ruler marks", (0.14, 0.085, 0.055), (14, 14, 14), 0.002)
    box("30 cm ruler", (-3.5, -9.9, 0.13), (30.4, 1.4, 0.26), wood, 0.075)
    for i in range(31):
        length = 0.86 if i % 5 == 0 else 0.43
        box("Ruler centimetre mark", (i - 18.5, -9.3 - length / 2, 0.263), (0.04, length, 0.006), ink, 0)
    _feather(
        material("Russet feather", (0.21, 0.085, 0.040), (2, 26, 11), 0.022),
        material("Quill", (0.81, 0.69, 0.51), (10, 10, 10), 0.007),
    )
    table = material("Pale green worktop", (0.54, 0.69, 0.62), (4, 4, 6), 0.006)
    box("Background table", (0, 0, -1), (125, 150, 2), table, 0.17)
    light((-20, -23, 41), (0, 0, 0), 13800, 25)
    light((22, 16, 32), (0, 0, 0), 7200, 24)
