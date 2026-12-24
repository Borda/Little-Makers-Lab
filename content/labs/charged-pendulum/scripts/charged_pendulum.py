"""Build the paper pendulum and comb in a tabletop scene.

Purpose: Show a tissue ball hanging from a clamped ruler with the comb lying ready on the table.
Scope: Import dimensions in centimetres through the shared studio and compare the resting, approach and
    contact poses. The model describes placement and free space for motion only.
Usage: Run make model charged-pendulum at the repository root to verify fit, or make render charged-pendulum to make images.
Outputs: Populate the Blender scene for the illustrated opening. Log both gaps, the clearances and the thread length.
Failure: Reject a stack, ruler or ball placement that invalidates the clamp or prevents the ball from hanging and meeting the comb.
Used by: The Blender studio for the Czech and English cards and the chapter preview.
"""

from math import isclose, pi

import bpy
from geometry import evaluated_box_bounds
from studio import box, dimensions, light, material


def _comb(d):
    """Make the comb with its spine and teeth, ready to be placed."""
    plastic = material("Teal plastic", (0.02, 0.42, 0.36), (16, 16, 16), 0.001, 0.23)
    spine = box("Comb spine", (0, 0, 0), (d["comb_length"], d["comb_depth"], d["spine_height"]), plastic, 0.2)
    size = (d["tooth_width"], d["comb_depth"] * 0.7, d["tooth_length"])
    teeth = [box("Comb tooth", (0, 0, 0), size, plastic, 0.1) for _ in range(d["tooth_count"])]
    return spine, teeth


def _place_comb(d, spine, teeth, left, y, z, flat=False):
    """Put the left end of the comb at one place, teeth down or lying flat towards the reader."""
    drop = d["spine_height"] / 2 + d["tooth_length"] / 2
    pitch = d["toothed_length"] / d["tooth_count"]
    spine.location = (left + d["comb_length"] / 2, y, z)
    for i, tooth in enumerate(teeth):
        x = left + (i + 0.7) * pitch
        tooth.location = (x, y - drop, z) if flat else (x, y, z - drop)
    for part in (spine, *teeth):
        part.rotation_euler.x = -pi / 2 if flat else 0
    bpy.context.view_layer.update()


def _stack(d):
    """Pile the books with the ruler under the top one and return the ruler."""
    book_x, book_y, book_z = d["book_size"]
    ruler_x, ruler_y, ruler_z = d["ruler_size"]
    overhang, count = d["overhang"], d["book_count"]
    support_z = book_z * (count - 1)
    if not 0 < overhang < ruler_x or ruler_x < book_x + overhang or ruler_y >= book_y:
        raise ValueError("The ruler needs a free tip and room under the top book")
    paper = material("Ivory paper", (0.93, 0.86, 0.72), (24, 24, 24), 0.013)
    cloths = (
        material("Mustard bookcloth", (0.77, 0.39, 0.09), (42, 42, 42), 0.006),
        material("Brick bookcloth", (0.6, 0.1, 0.06), (42, 42, 42), 0.006),
    )
    ruler_blue = material("Blue ruler", (0.08, 0.36, 0.78), (12, 12, 12), 0.002)
    ink = material("Ruler ink", (0.022, 0.038, 0.08), (20, 20, 22), 0.004)
    for i in range(count):
        z = i * book_z + (ruler_z if i == count - 1 else 0)
        cloth = cloths[i % 2]
        box("Pages", (-book_x / 2, 0.08, z + book_z / 2), (book_x - 0.24, book_y - 0.16, book_z - 0.6), paper, 0.08)
        for offset in (0.15, book_z - 0.15):
            box("Book cover", (-book_x / 2, 0, z + offset), (book_x, book_y, 0.3), cloth, 0.05)
        box("Book spine", (-book_x + 0.3, 0, z + book_z / 2), (0.6, book_y, book_z), cloth, 0.05)
    ruler = box("Ruler", (overhang - ruler_x / 2, 0, support_z + ruler_z / 2), d["ruler_size"], ruler_blue, 0.05)
    for tick in range(1, int(overhang) + 1):
        length = 0.6 if tick % 5 == 0 else 0.36
        place = (overhang - tick + 0.2, -ruler_y / 2 + length / 2, support_z + ruler_z)
        box("Ruler mark", place, (0.055, length, 0.009), ink, 0)
    return ruler


def _hang_ball(d, ruler):
    """Lead the thread over the ruler end and hang the tissue ball from it."""
    cotton = material("Indigo cotton", (0.022, 0.038, 0.08), (20, 20, 22), 0.004)
    tape = material("Paper tape", (0.95, 0.73, 0.36), (20, 20, 20), 0.003)
    white = material("Soft white tissue", (0.97, 0.94, 0.86), (34, 34, 34), 0.016)
    edge, top = evaluated_box_bounds(ruler)[0][1], evaluated_box_bounds(ruler)[2][1]
    width = 0.05
    x, end = edge + width / 2, top - d["thread_length"]
    thread = box("Hanging thread", (x, 0, (top + end) / 2), (width, width, top - end), cotton, 0)
    box("Thread on ruler", (edge - 0.75, 0, top + width / 2), (1.6, width, width), cotton, 0)
    box("Tape on ruler", (edge - 0.8, 0, top + width + 0.015), (0.95, 0.95, 0.03), tape, 0.01)
    radius = d["ball_diameter"] / 2
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=radius, location=(x, 0, end - radius))
    ball = bpy.context.object
    ball.name = "Crumpled tissue ball"
    for vertex in ball.data.vertices:
        vertex.co *= 1 + 0.05 * ((vertex.index * 53 % 17) / 8 - 1)
    ball.dimensions = (radius * 2,) * 3
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    ball.location.z += end - evaluated_box_bounds(ball)[2][1]
    ball.data.materials.append(white)
    bpy.context.view_layer.update()
    return thread, ball


def assemble() -> None:
    """Clamp the ruler, suspend the ball, check both comb poses and lay the comb on the table."""
    d = dimensions()
    tabletop = material("Pale blue tabletop", (0.3, 0.47, 0.54), (0.2, 4, 4), 0.012)
    table = box("Table", (0, 0, -0.5), (120, 120, 1), tabletop, 0)
    ruler = _stack(d)
    thread, ball = _hang_ball(d, ruler)
    ball_x, _, ball_z = evaluated_box_bounds(ball)
    base = evaluated_box_bounds(table)[2][1]

    spine, teeth = _comb(d)
    for gap in (d["sample_gap"], 0):
        _place_comb(d, spine, teeth, ball_x[1] + gap, 0, sum(ball_z) / 2)
        measured = evaluated_box_bounds(spine)[0][0] - ball_x[1]
        low = evaluated_box_bounds(teeth[0])[2][0] - base
        if not isclose(measured, gap, abs_tol=0.0001) or low <= 0:
            raise ValueError(f"Incorrect comb approach: gap {measured:.3f} cm, teeth {low:.3f} cm above the table")
        print(f"Comb end-to-ball gap: {measured:.2f} cm, teeth {low:.2f} cm above the table")
    _place_comb(d, spine, teeth, d["overhang"] + 2, -1, d["comb_depth"] / 2, flat=True)
    if not isclose(evaluated_box_bounds(spine)[2][0], base, abs_tol=0.001):
        raise ValueError("The comb must lie on the table in the opening")

    thread_base, thread_top = evaluated_box_bounds(thread)[2]
    under_ruler = evaluated_box_bounds(ruler)[2][0] - base
    clearance = ball_z[0] - base
    if (
        not isclose(thread_top - thread_base, d["thread_length"], abs_tol=0.0001)
        or not isclose(thread_base, ball_z[1], abs_tol=0.0001)
        or not isclose(evaluated_box_bounds(ruler)[2][1], thread_top, abs_tol=0.0001)
        or clearance <= 0
    ):
        raise ValueError("The thread must connect the ruler and ball with clearance below")
    print(
        f"Books under ruler {under_ruler:.2f} cm, thread {thread_top - thread_base:.2f} cm, ball clearance {clearance:.2f} cm"
    )
    light((-12, -10, 26), (0, 0, 6), 4500, 14)
    light((10, 8, 20), (0, 0, 6), 2800, 12)
