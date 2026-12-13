"""Stage the three ink marks and an overlay of red film for the filter card.

Purpose: Give the illustrator a centimetre-scale picture of the controlled comparison.
Scope: Use the project studio and the local dimensions for the same three strokes with and without an overlay.
    The simplified film shader conveys the sheet's tint for the artwork. The shader does not predict an ink's
    spectral response or the visibility of the physical marks.
Usage: Run make model colour-filters or make render colour-filters from the repository root.
Outputs: Populate the shared Blender scene with the paper, equal ink marks, film and tabletop.
Failure: Raise ValueError if any finished stroke misses the paper or is covered by more or less than half.
Used by: Standalone, chapter and book builds through the shared studio.
"""

from math import isclose

import bpy
from mathutils import Vector
from studio import box, dimensions, light, material


def _bounds(obj):
    """Measure finished mesh bounds in the studio coordinate system."""
    evaluated = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    corners = [evaluated.matrix_world @ Vector(vertex) for vertex in evaluated.bound_box]
    return [(min(axis), max(axis)) for axis in zip(*corners, strict=True)]


def assemble() -> None:
    """Check that the film covers exactly half of each equal stroke."""
    d = dimensions()
    w, h, t = d["paper_width"], d["paper_depth"], d["paper_thickness"]
    paper = material("White drawing paper", (0.96, 0.94, 0.88), (16, 16, 18), 0.003)
    card = box("Drawing paper", (0, 0, t / 2), (w, h, t), paper, 0.005)
    (left, right), (near, far), (_, surface) = _bounds(card)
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
    (west, east), (start, end), (film_base, _) = _bounds(film)
    length = d["line_length"]
    colours = [("Red", (0.85, 0.02, 0.035)), ("Blue", (0.02, 0.12, 0.65)), ("Black", (0.012, 0.014, 0.018))]
    previous = left
    for index, (name, rgb) in enumerate(colours):
        ink = material(f"{name} ink", rgb, (18, 19, 20), 0)
        x = (index - 1) * d["line_spacing"]
        line = box(f"{name} mark", (x, 0, t + ink_t / 2), (d["line_width"], length, ink_t), ink, 0.002)
        (a, b), (c, e), (base, top) = _bounds(line)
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
    desk = material("Muted sea-green desktop", (0.065, 0.23, 0.22), (14, 14, 16), 0.008)
    box("Desk", (0, 0, -1), (100, 100, 2), desk, 0.08)
    light((-5, 6, 18), (0, 0, 0), 3300, 10)
    light((10, -5, 14), (0, 0, 0), 1400, 9)
