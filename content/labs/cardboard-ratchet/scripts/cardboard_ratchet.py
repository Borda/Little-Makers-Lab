"""Build the tabletop card ratchet and check the engagement geometry.

Purpose: Check the card wheel, its split pin and the strip placed beside a tooth.
Scope: Read nominal centimetre dimensions and represent the wheel and strip in the same plane.
    Flex and holding force in real card depend on the material and are outside the static model.
Usage: Run make model cardboard-ratchet from the repository root.
Outputs: Add the geometry, material and lights to the opening scene and print tooth and fit measurements.
Failure: Raise ValueError if the dimensions leave no contact, travel clearance or room on the base.
Used by: tools/studio.py during geometry verification and illustrated lab builds.
"""

from math import cos, isclose, pi, sin

import bpy
from studio import box, dimensions, light, material


def assemble() -> None:
    """Place eight radial tooth faces and seat the pawl beside the bottom one."""
    d = dimensions()
    cx, cy = d["wheel_centre"]
    outer, inner = d["wheel_diameter"] / 2, d["root_diameter"] / 2
    board_length, board_width, board_depth = d["base"]
    strip_length, strip_width, strip_depth = d["strip"]
    thickness = d["wheel_thickness"]
    hole, pin = d["hole_diameter"] / 2, d["brad_diameter"] / 2
    tooth_count = d["teeth"]
    strip_top = cy - (outer + inner) / 2
    board = material("Kraft backing", (0.50, 0.30, 0.15), (22, 23, 24), 0.005)
    gear = material("Blue card", (0.09, 0.48, 0.63), (22, 22, 24), 0.004)
    pawl = material("Red sprung card", (0.77, 0.20, 0.095), (20, 20, 26), 0.004)
    tape = material("Cream tape", (0.94, 0.73, 0.32), (18, 19, 22), 0.002)
    metal = material("Split pin", (0.81, 0.77, 0.65), (8, 8, 9), 0.002)
    floor = material("Pale worktop", (0.62, 0.71, 0.65), (10, 10, 10), 0.007)
    box("Base", (0, 0, board_depth / 2), d["base"], board, 0.06)

    # Each outer point drops radially to the root, followed by a straight rising ramp.
    rim: list[tuple[float, float]] = []
    bore: list[tuple[float, float]] = []
    for tooth in range(tooth_count):
        angle = -pi / 2 + tooth * 2 * pi / tooth_count
        rim.extend((cx + r * cos(angle), cy + r * sin(angle)) for r in (outer, inner))
        bore.extend((cx + hole * cos(angle + offset), cy + hole * sin(angle + offset)) for offset in (-0.004, 0.004))
    count = len(rim)
    vertices = [(x, y, z) for z in (board_depth, board_depth + thickness) for x, y in rim + bore]
    faces: list[tuple[int, int, int, int]] = []
    for i in range(count):
        j = (i + 1) % count
        faces.extend(
            (
                (i, j, j + 2 * count, i + 2 * count),
                (i + count, i + 3 * count, j + 3 * count, j + count),
                (i, i + count, j + count, j),
                (i + 2 * count, j + 2 * count, j + 3 * count, i + 3 * count),
            )
        )
    mesh = bpy.data.meshes.new("Bored sawtooth disc")
    mesh.from_pydata(vertices, [], faces)
    wheel = bpy.data.objects.new("Cardboard wheel", mesh)
    bpy.context.collection.objects.link(wheel)
    wheel.data.materials.append(gear)

    strip = box(
        "Spring strip",
        (cx + strip_length / 2, strip_top - strip_width / 2, board_depth + strip_depth / 2),
        d["strip"],
        pawl,
        0,
    )
    box(
        "Tape over strip anchor",
        (cx + strip_length - 0.55, strip.location.y, board_depth + strip_depth),
        (1.1, 1.65, 0.045),
        tape,
        0.012,
    )
    bpy.ops.mesh.primitive_cylinder_add(
        radius=pin, depth=board_depth + thickness, location=(cx, cy, (board_depth + thickness) / 2)
    )
    bpy.context.object.name = "Split pin shaft"
    bpy.context.object.data.materials.append(metal)
    bpy.ops.mesh.primitive_cylinder_add(radius=0.41, depth=0.085, location=(cx, cy, board_depth + thickness + 0.06))
    bpy.context.object.name = "Split pin head"
    bpy.context.object.data.materials.append(metal)

    bpy.context.view_layer.update()
    strip_vertices = [strip.matrix_world @ vertex.co for vertex in strip.data.vertices]
    tip_x = min(vertex.x for vertex in strip_vertices)
    tip_y = max(vertex.y for vertex in strip_vertices)
    engagement = tip_y - mesh.vertices[0].co.y
    bore_clearance = hole * cos(pi / tooth_count) - pin
    if (
        not isclose(tip_x, mesh.vertices[0].co.x, abs_tol=0.0001)
        or not 0 < engagement < outer - inner
        or bore_clearance <= 0
        or abs(cx) + outer >= board_length / 2
        or abs(cy) + outer >= board_width / 2
        or cx + strip_length >= board_length / 2
        or cy - outer - strip_width <= -board_width / 2
    ):
        raise ValueError("Keep the strip tip on the radial tooth face and leave room for the turning wheel")
    print(
        f"{tooth_count} teeth; radial face {outer - inner:.2f} cm; engagement {engagement:.2f} cm; bore clearance {bore_clearance:.3f} cm"
    )
    box("Worktop", (0, 0, -0.5), (70, 70, 1), floor, 0)
    light((-8, -14, 22), (0, 0, 0), 4700, 13)
    light((11, 12, 14), (0, 0, 0), 2500, 11)
