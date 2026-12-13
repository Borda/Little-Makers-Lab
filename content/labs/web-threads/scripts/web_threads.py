"""Build the shallow box and crossed strings for the tactile spider-web model.

Purpose: Check the common knot, four anchors and the equal string reaches in the listening exercise.
Scope: Read centimetres from the prepared geometry. Represent the knot as a small overlap with a visible bead and
    the tape as short patches over the rim. This stationary model does not simulate vibration or human touch.
Usage: Run make model web-threads or make render web-threads from the repository root.
Outputs: Populate the shared Blender scene with the box, crossed strings and anchor labels, and print measured fits.
Failure: Raise an error before publishing if the anchor spacing, contact or cord length is invalid.
Used by: The shared Blender studio when building the web threads lab.
"""

from math import isclose

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _cord(start, end, radius, fibre):
    """Make a straight thread between the specified attachment centres."""
    start, end = Vector(start), Vector(end)
    axis = end - start
    bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=radius, depth=axis.length, location=(start + end) / 2)
    cord = bpy.context.object
    cord.name = "Cotton thread"
    cord.rotation_euler = axis.to_track_quat("Z", "Y").to_euler()
    cord.data.materials.append(fibre)
    return cord


def assemble() -> None:
    """Stretch two equal strings along perpendicular axes and measure the four reaches."""
    d = dimensions()
    side, height, wall, radius, tape_length = (
        d[key] for key in ("frame_side", "wall_height", "wall_thickness", "cord_radius", "tape_length")
    )
    anchor = side / 2 - wall / 2
    if d["cord_length"] <= 2 * anchor + 2 * tape_length or d["knot_radius"] <= radius:
        raise ValueError("Allow extra string for the knot and both taped ends")
    kraft = material("Terracotta box board", (0.50, 0.25, 0.13), (4, 4, 17), 0.012)
    fibre = material("Indigo cotton", (0.026, 0.13, 0.36), (20, 20, 19), 0.031)
    tape = material("Gold masking tape", (0.91, 0.57, 0.08), (9, 9, 9), 0.01)
    ink = material("Number ink", (0.09, 0.055, 0.04), (3, 3, 3), 0.001)
    box("Base", (0, 0, wall / 2), (side, side, wall), kraft, 0.05)
    z = height + radius
    cords = [
        _cord((-anchor, 0, z), (anchor, 0, z), radius, fibre),
        _cord((0, -anchor, z), (0, anchor, z), radius, fibre),
    ]
    bpy.ops.mesh.primitive_uv_sphere_add(radius=d["knot_radius"], location=(0, 0, z))
    knot = bpy.context.object
    knot.name = "Central knot"
    knot.scale.z = 0.6
    knot.data.materials.append(fibre)
    for i, (x, y) in enumerate(((-1, 0), (0, -1), (1, 0), (0, 1))):
        along_x = bool(x)
        wall_size = (wall, side, height) if along_x else (side - 2 * wall, wall, height)
        rim = box("Box wall", (x * anchor, y * anchor, height / 2), wall_size, kraft, 0.04)
        tape_size = (tape_length, 1.0, 0.06) if along_x else (1.0, tape_length, 0.06)
        patch = box("Tape at rim", (x * anchor, y * anchor, z + radius + 0.03), tape_size, tape, 0.014)
        cord = cords[0 if along_x else 1]
        bpy.context.view_layer.update()
        axis = "x" if along_x else "y"
        sign = x or y
        endpoint = max(sign * getattr(cord.matrix_world @ vertex.co, axis) for vertex in cord.data.vertices)
        half_wall = getattr(rim.dimensions, axis) / 2
        if abs(endpoint - sign * getattr(rim.location, axis)) > half_wall:
            raise ValueError("String misses the wall rim")
        if (
            not isclose(endpoint, anchor, abs_tol=1e-5)
            or abs(endpoint - sign * getattr(patch.location, axis)) > tape_length / 2
        ):
            raise ValueError("String and tape must meet at the anchor")
        if i < 3:
            bpy.ops.object.text_add(
                location=(x * (anchor - 2.8) + (0.8 if i == 1 else -0.5), y * (anchor - 3.3) - 0.4, wall + 0.02)
            )
            label = bpy.context.object
            label.name = f"Anchor {i + 1}"
            label.data.body = str(i + 1)
            label.data.size = 1.8
            label.data.materials.append(ink)
    if any((cord.location - knot.location).length > 1e-5 for cord in cords):
        raise ValueError("Both strings must pass through the central knot")
    print(f"Four taped anchors {anchor:g} cm from the common knot, {2 * anchor:g} cm per taut span")
    table = material("Soft sage tabletop", (0.44, 0.57, 0.49), (5, 5, 7), 0.006)
    box("Table", (0, 0, -0.5), (140, 140, 1), table, 0.1)
    light((-20, -14, 30), (0, 0, 2), 7500, 20)
    light((17, 18, 30), (0, 0, 2), 4500, 20)
