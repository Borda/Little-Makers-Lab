"""Build the playground wall and measure the four chalk marks on the paved surface.

Purpose: Give the card an editable view of the wall, the string and the marks used in the test.
Scope: Read centimetres from the isolated lab workspace. Measure each mark from the exposed wall face, compare the
    gaps with the string length and verify that the wall, string and marks meet the ground.
Usage: Run make model wall-echo or make lab wall-echo from the repository root.
Outputs: Populate the shared Blender scene with the wall, the string, numbered marks and the paved area.
Failure: Invalid dimensions and misplaced meshes stop the build before publication.
Used by: The local model and print opening for Playground echo. The setup shows geometry for the proposed field
    test. Audibility and the suitability of the site depend on the real experiment.
"""

from itertools import pairwise
from math import isclose, pi

import bpy
from geometry import evaluated_box_bounds
from mathutils import Vector
from studio import box, dimensions, material


def _check(label, measured, expected):
    """Require the planned distance within Blender's centimetre rounding."""
    if not isclose(measured, expected, abs_tol=0.005):
        raise ValueError(f"{label}: measured {measured:g} cm, expected {expected:g} cm")


def _build_wall(d) -> list:
    """Lay staggered bricks in front of a mortar backing."""
    depth, width, height = d["wall_depth"], d["wall_width"], d["wall_height"]
    mortar = material("Mortar", (0.52, 0.45, 0.38), (0.3, 0.3, 0.3), 0.22)
    bricks = [
        material(f"Terracotta {i}", color, (0.16, 0.16, 0.3), 0.4)
        for i, color in enumerate(((0.49, 0.20, 0.11), (0.42, 0.17, 0.10), (0.56, 0.25, 0.14)))
    ]
    box("Mortar backing", (-(depth + 2) / 2, 0, height / 2), (depth - 2, width, height), mortar, 0)
    faces = []
    # Broad courses keep the large wall legible in the small opening illustration.
    course_height, unit = height / 10, width / 16
    for course in range(10):
        joints = [-width / 2]
        joints.extend(-width / 2 + unit * (i + 0.5 * (course % 2)) for i in range(1, 16))
        joints.append(width / 2)
        for i, (left, right) in enumerate(pairwise(joints)):
            center = (-depth / 2, (left + right) / 2, (course + 0.5) * course_height)
            size = (depth, right - left - 6, course_height - 5 if course else course_height)
            faces.append(box("Brick", center, size, bricks[(i * 2 + course) % 3], 1))
    return faces


def _write_number(value: int, distance: float, d, chalk) -> None:
    """Chalk the number beside its mark, upright for a child who faces the wall."""
    bpy.ops.object.text_add()
    digit = bpy.context.object
    digit.name = f"Chalk number {value}"
    digit.data.body = str(value)
    digit.data.size = d["number_height"] / 0.7
    digit.data.offset = 3
    digit.data.materials.append(chalk)
    bpy.ops.object.convert(target="MESH")
    bpy.ops.object.origin_set(type="ORIGIN_GEOMETRY", center="BOUNDS")
    # Stretch the number away from the reader, as road signs do, so that it reads from a low view.
    digit.scale = (1, 1.9, 1)
    digit.rotation_euler = (0, 0, pi / 2)
    digit.location = (distance, d["mark_width"] / 2 + 110, 0.05)


def _shine() -> None:
    """Light the playground with one low sun from the left behind the reader."""
    bpy.ops.object.light_add(type="SUN", location=(2600, -2600, 2700))
    sun = bpy.context.object
    sun.rotation_euler = (-Vector(sun.location)).to_track_quat("-Z", "Y").to_euler()
    sun.data.energy = 3.4
    sun.data.angle = 0.03
    sun.data.color = (1, 0.94, 0.85)


def assemble() -> None:
    """Place the wall, the string and four numbered marks in one row."""
    d = dimensions()
    start, end = d["ground_start"], d["ground_end"]
    asphalt = material("Slate paving", (0.20, 0.22, 0.25), (0.8, 0.8, 0.8), 0.14)
    chalk = material("Yellow chalk", (1.0, 0.72, 0.22), (2, 2, 2), 0.01)
    white = material("White chalk", (0.95, 0.95, 0.92), (2, 2, 2), 0.01)
    cord = material("Orange string", (0.95, 0.30, 0.06), (2, 2, 2), 0.01)
    ground = box("Paved area", ((start + end) / 2, 0, -6), (end - start, d["ground_width"], 12), asphalt, 2)

    bounds = [evaluated_box_bounds(brick) for brick in _build_wall(d)]
    exposed = max(axes[0][1] for axes in bounds)
    ground_x, ground_y, ground_z = evaluated_box_bounds(ground)
    _check("Wall face", exposed, 0)
    _check("Wall base contact", min(axes[2][0] for axes in bounds), ground_z[1])

    # The string is drawn thicker than a real one so that it shows in print.
    string = box("String", (exposed + d["string"] / 2, 0, 1.5), (d["string"], 7, 3), cord, 0)
    x, _, z = evaluated_box_bounds(string)
    _check("String contact with pavement", z[0], ground_z[1])
    reach = [x[0]]
    for value, distance in enumerate(d["marks"], 1):
        size = (d["mark_depth"], d["mark_width"], d["mark_height"])
        x, y, z = evaluated_box_bounds(box("Chalk line", (distance, 0, d["mark_height"] / 2), size, chalk, 0))
        travelled = sum(x) / 2 - exposed
        _check("Distance from the wall", travelled, distance)
        _check("Gap of one string", sum(x) / 2 - reach[-1], d["string"])
        _check("Position on centre line", sum(y) / 2, 0)
        _check("Chalk contact with pavement", z[0], ground_z[1])
        if not (ground_x[0] <= x[0] < x[1] <= ground_x[1] and ground_y[0] <= y[0] < y[1] <= ground_y[1]):
            raise ValueError(f"The mark at {distance:g} cm must fit on the pavement")
        reach.append(sum(x) / 2)
        print(f"Wall echo fit: mark {value} at {travelled:g} cm, sound travels {2 * travelled:g} cm there and back")
        _write_number(value, distance, d, white)

    lawn = material("Muted green lawn", (0.16, 0.30, 0.10), (0.12, 0.12, 0.2), 0.6)
    box("Surround", (2080, 0, -28), (18000, 18000, 32), lawn, 1)
    _shine()
    # The shared framing preserves this camera. Its default 10 m range would hide the playground.
    bpy.ops.object.camera_add()
    camera = bpy.context.object
    camera.data.clip_end = 20_000
    bpy.context.scene.camera = camera
