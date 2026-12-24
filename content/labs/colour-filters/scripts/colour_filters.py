"""Stage the three ink marks and an overlay of red film for the filter card.

Purpose: Give the illustrator a centimetre-scale picture of the materials just before the test.
Scope: Use the project studio and the local dimensions. Check the film over the lower halves of the three strokes,
    then lay it on the blank margin so the opening keeps the result open.
    The simplified film shader conveys the sheet's tint for the artwork. The shader does not predict an ink's
    spectral response or the visibility of the physical marks.
Usage: Run make model colour-filters or make render colour-filters from the repository root.
Outputs: Populate the shared Blender scene with the paper, equal ink marks, film and tabletop.
Failure: Raise ValueError if a stroke misses the paper, the film does not cover exactly half of it in the test, or the
    waiting film touches a stroke.
Used by: Standalone, chapter and book builds through the shared studio.
"""

from math import isclose, radians

import bpy
from geometry import evaluated_box_bounds
from studio import box, dimensions, light, material


def assemble() -> None:
    """Check the film over half of each equal stroke, then lay it beside them for the opening."""
    d = dimensions()
    w, h, t = d["paper_width"], d["paper_depth"], d["paper_thickness"]
    paper = material("White drawing paper", (0.96, 0.94, 0.88), (16, 16, 18), 0.003)
    card = box("Drawing paper", (0, 0, t / 2), (w, h, t), paper, 0.005)
    (left, right), (near, far), (_, surface) = evaluated_box_bounds(card)
    film_mat = bpy.data.materials.new("Transparent red wrapper")
    film_mat.use_nodes = True
    shader = film_mat.node_tree.nodes["Principled BSDF"]
    shader.inputs["Base Color"].default_value = (1, 0.07, 0.10, 1)
    shader.inputs["Transmission Weight"].default_value = 1
    shader.inputs["IOR"].default_value = 1.18
    shader.inputs["Roughness"].default_value = 0.18
    film_t = d["film_thickness"]
    film_d = d["film_depth"]
    ink_t = 0.004
    film = box("Filter", (0, -film_d / 2, t + ink_t + film_t / 2), (d["film_width"], film_d, film_t), film_mat, 0.003)
    (west, east), (start, end), (film_base, _) = evaluated_box_bounds(film)
    length = d["line_length"]
    colours = [("Red", (0.85, 0.02, 0.035)), ("Blue", (0.02, 0.12, 0.65)), ("Black", (0.012, 0.014, 0.018))]
    previous = left
    for index, (name, rgb) in enumerate(colours):
        ink = material(f"{name} ink", rgb, (18, 19, 20), 0)
        x = (index - 1) * d["line_spacing"]
        line = box(f"{name} mark", (x, 0, t + ink_t / 2), (d["line_width"], length, ink_t), ink, 0.002)
        (a, b), (c, e), (base, top) = evaluated_box_bounds(line)
        covered = min(end, e) - max(start, c)
        if not (previous < a < b < right and near < c < e < far and west < a < b < east):
            raise ValueError(f"{name} mark does not fit its paper or overlay")
        if not all(
            isclose(actual, expected, abs_tol=1e-5)
            for actual, expected in ((e - c, length), (covered, length / 2), (base, surface), (top, film_base))
        ):
            raise ValueError(f"{name} mark must touch the paper and be half covered")
        previous = b
        print(f"{name} stroke: {e - c:g} cm long, {covered:g} cm under film")
    # The film waits on the blank right margin, clear of every stroke.
    film.location.x += d["film_wait_x"]
    film.location.y += film_d / 2
    film.rotation_euler.z = radians(d["film_wait_turn"])
    bpy.context.view_layer.update()
    (west, _), _, _ = evaluated_box_bounds(film)
    if not previous < west < right:
        raise ValueError("Waiting film must overlap the blank margin and leave every mark uncovered")
    print(f"waiting film: {west - previous:.1f} cm from the nearest stroke")
    desk = material("Pale sand desktop", (0.62, 0.45, 0.27), (14, 14, 16), 0.008)
    box("Desk", (0, 0, -1), (100, 100, 2), desk, 0.08)
    light((-5, 6, 18), (0, 0, 0), 3300, 10)
    light((10, -5, 14), (0, 0, 0), 1400, 9)
