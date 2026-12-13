"""Build the paper pendulum and comb in a tabletop scene.

Purpose: Show a tissue ball hanging beside the comb's rounded spine, with a clamped ruler as its support.
Scope: Import dimensions in centimetres through the shared studio and compare the resting, approach and
    contact poses. The model describes placement and free space for motion only.
Usage: Run make model charged-pendulum at the repository root to verify fit, or make render charged-pendulum to make images.
Outputs: Populate the Blender scene for the vector card comparison and illustrated opening. Log both gaps and the ball clearance.
Failure: Reject a stack, ruler or ball placement that invalidates the clamp or prevents the ball from hanging and meeting the comb.
Used by: The Blender studio for the Czech and English cards and the chapter preview.
"""

from math import isclose

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _bounds(obj):
    """Measure the world-axis limits after modifiers."""
    mesh = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    corners = [mesh.matrix_world @ Vector(vertex) for vertex in mesh.bound_box]
    return [(min(axis), max(axis)) for axis in zip(*corners)]


def assemble() -> None:
    """Clamp the ruler, suspend the ball and position the comb sideways."""
    d = dimensions()
    book_x, book_y, book_z = d["book_size"]
    ruler_x, ruler_y, ruler_z = d["ruler_size"]
    overhang = d["overhang"]
    support_z = book_z * (d["book_count"] - 1)
    if not 0 < overhang < ruler_x or ruler_x < book_x + overhang or ruler_y >= book_y:
        raise ValueError("The ruler needs a free tip and room under the top book")

    backdrop = material("Dusty blue tabletop", (0.032, 0.18, 0.24), (0.2, 4, 4), 0.012)
    paper = material("Ivory paper", (0.93, 0.86, 0.72), (24, 24, 24), 0.013)
    cover = material("Mustard bookcloth", (0.77, 0.39, 0.09), (42, 42, 42), 0.006)
    second_cover = material("Burgundy bookcloth", (0.36, 0.035, 0.062), (42, 42, 42), 0.006)
    ruler_wood = material("Beech ruler", (0.73, 0.47, 0.22), (0.3, 5, 6), 0.007)
    white = material("Soft white tissue", (0.97, 0.94, 0.86), (34, 34, 34), 0.016)
    dark = material("Indigo cotton", (0.022, 0.038, 0.08), (20, 20, 22), 0.004)
    plastic = material("Candy green plastic", (0.17, 0.58, 0.19), (15, 15, 15), 0.001, 0.28)
    tape = material("Paper tape", (0.95, 0.73, 0.36), (20, 20, 20), 0.003)

    table = box("Table", (0, 0, -0.5), (120, 120, 1), backdrop, 0)
    for i in range(d["book_count"]):
        z = i * book_z + (ruler_z if i == d["book_count"] - 1 else 0)
        cloth = cover if i % 2 == 0 else second_cover
        box("Pages", (-book_x / 2, 0.08, z + book_z / 2), (book_x - 0.24, book_y - 0.16, book_z - 0.22), paper, 0.08)
        for offset in (0.055, book_z - 0.055):
            box("Book cover", (-book_x / 2, 0, z + offset), (book_x, book_y, 0.11), cloth, 0.05)
        box("Book spine", (-book_x / 2, book_y / 2 - 0.055, z + book_z / 2), (book_x, 0.11, book_z), cloth, 0.05)
    ruler = box("Ruler", (overhang - ruler_x / 2, 0, support_z + ruler_z / 2), d["ruler_size"], ruler_wood, 0.05)
    for tick in range(1, int(overhang) + 1):
        tick_length = 0.6 if tick % 5 == 0 else 0.36
        box(
            "Ruler mark",
            (overhang - tick + 0.2, -ruler_y / 2 + tick_length / 2, support_z + ruler_z),
            (0.055, tick_length, 0.009),
            dark,
            0,
        )
    x = overhang - 0.6
    thread_top = support_z
    ball_top = thread_top - d["thread_length"]
    radius = d["ball_diameter"] / 2
    box("Tape at ruler tip", (x, 0, thread_top + 0.015), (0.9, 0.9, 0.03), tape, 0.02)
    thread = box("Hanging thread", (x, 0, (thread_top + ball_top) / 2), (0.033, 0.033, d["thread_length"]), dark, 0)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=radius, location=(x, 0, ball_top - radius))
    ball = bpy.context.object
    ball.name = "Crumpled tissue ball"
    for vertex in ball.data.vertices:
        ripple = 0.05 * ((vertex.index * 53 % 17) / 8 - 1)
        vertex.co *= 1 + ripple
    ball.dimensions = (radius * 2,) * 3
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    ball.location.z += ball_top - _bounds(ball)[2][1]
    ball.data.materials.append(white)

    comb_length, comb_thickness, comb_height = d["comb_size"]
    spine_height = 0.75
    comb_z = ball_top - radius
    comb_side = _bounds(ball)[1][1]
    for gap in (0, d["sample_gap"]):
        if gap < 0:
            raise ValueError("The comb must stay at the surface or outside the ball")
        y = comb_side + gap + comb_thickness / 2
        spine = box("Comb spine", (x + 2, y, comb_z), (comb_length, comb_thickness, spine_height), plastic, 0.1)
        tooth_height = comb_height - spine_height
        for i in range(25):
            tooth_x = x + 2 + (i - 12) * comb_length / 26
            box(
                "Comb tooth",
                (tooth_x, y, comb_z + (tooth_height + spine_height) / 2),
                (0.18, 0.28, tooth_height),
                plastic,
                0.08,
            )
        gap_measured = _bounds(spine)[1][0] - comb_side
        if not isclose(gap_measured, gap, abs_tol=0.0001):
            raise ValueError(f"Incorrect comb approach: {gap_measured:.3f} cm")
        print(f"Comb spine-to-ball gap: {gap_measured:.2f} cm")
        if gap == 0:
            for part in list(bpy.context.collection.objects):
                if part.name.startswith(("Comb spine", "Comb tooth")):
                    bpy.data.objects.remove(part, do_unlink=True)

    thread_base, measured_top = _bounds(thread)[2]
    clearance = _bounds(ball)[2][0] - _bounds(table)[2][1]
    if (
        not isclose(measured_top - thread_base, d["thread_length"], abs_tol=0.0001)
        or not isclose(thread_base, _bounds(ball)[2][1], abs_tol=0.0001)
        or not isclose(_bounds(ruler)[2][0], measured_top, abs_tol=0.0001)
        or clearance <= 0
    ):
        raise ValueError("The thread must connect the ruler and ball with clearance below")
    print(f"Thread {measured_top - thread_base:.2f} cm, ball clearance {clearance:.2f} cm")
    light((-12, -10, 26), (0, 0, 6), 4500, 14)
    light((10, 8, 20), (0, 0, 6), 2800, 12)
